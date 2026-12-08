"""Cross-check Long, Hexagon 2612.00354v1, against Tan, 2612.00762v1.

Run with Python 3, using the path to the extracted directory anc/ from
https://hexagonmath.org/src/2612.00762v1 as the only argument. The exact
version of rational_signs.py used for this review is checked by SHA-256.
No network access or third-party Python packages are needed.
"""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory


def long_intervals(r):
    # At denominator b, 2-r >= 1/b and (below 4/3) 4/3-r >= 1/(3b).
    # Thus 2k or 6k-2, respectively, cannot exceed b.
    for k in range(1, r.denominator + 1):
        if 2 - F(1, 2 * k) <= r < 2 - F(1, 2 * k + 1):
            return True
        if F(8 * k - 3, 6 * k - 2) <= r < F(8 * k + 1, 6 * k + 1):
            return True
    return False


def tan_intervals(r):
    # 1/(8-3r) >= 3m+2 on the cell, and is at most the denominator.
    for m in range(r.denominator + 1):
        if 2 + F(2 * m + 1, 3 * m + 2) <= r < 2 + F(2 * m + 3, 3 * m + 5):
            return m % 2 == 0
    raise ArithmeticError(r)


def direct(r, n):
    # Exact division of the original signed floor series.
    f = [(-1) ** i * ((i + 1) * r.numerator // r.denominator) for i in range(n + 1)]
    a = [F(1, f[0])]
    for i in range(1, n + 1):
        a.append(-sum(f[j] * a[i - j] for j in range(1, i + 1)) / f[0])
    return a


def compare(grid, rule, test, expected):
    counts = Counter()
    for r in grid:
        verdict, certificate = test(r)
        if verdict != rule(r):
            raise ArithmeticError((r, verdict, certificate))
        if not verdict:
            a = direct(r, certificate)
            if min(a[:-1]) <= 0 or a[-1] > 0:
                raise ArithmeticError((r, certificate, a))
        counts[verdict] += 1
    if (counts[True], counts[False]) != expected:
        raise ArithmeticError((rule.__name__, counts))
    print(rule.__name__, len(grid), "included", counts[True], "excluded", counts[False])


def centers():
    # Compare the periodic signed jump polynomial with the denominator
    # from Long Proposition 6, coefficient by coefficient, in every degree.
    # At the reduced center M+a/b, (1+z)D(-z) = M-z^s-(M+1)z^b.
    count = 0
    for M in range(1, 11):
        for a, b, s in [(1, 4, 3)] + [(d - 1, d, 1) for d in range(2, 21, 2)]:
            D = [(-1) ** i * (M + (i + 1) * a // b - i * a // b) for i in range(b)]
            if [D[0]] + [D[i] + D[i - 1] for i in range(1, b)] + [D[-1]] != [
                M * int(i == 0) - int(i == s) - (M + 1) * int(i == b)
                for i in range(b + 1)
            ]:
                raise ArithmeticError((M, a, b))
            count += 1
    print(count, "center polynomial identities passed")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("anc", type=Path, help="Tan v1 extracted anc directory")
    path = parser.parse_args().anc / "rational_signs.py"
    src = path.read_bytes()
    if (
        sha256(src).hexdigest()
        != "7d0f0405fc39b4085ba56fb609ad5a8a917258e045848b795fcaff14c68685c7"
    ):
        raise ValueError("Expected rational_signs.py from Tan v1")
    # Run precisely the checked bytes, bypassing any local .pyc cache.
    with TemporaryDirectory() as tmp:
        checked = Path(tmp) / "rational_signs.py"
        checked.write_bytes(src)
        test = run_path(str(checked))["classify_signs"]
    grid = sorted({F(p, b) for b in range(1, 41) for p in range(b, 2 * b)})
    compare(grid, long_intervals, test, (176, 314))
    compare(
        [r + 1 for r in grid if F(3, 2) <= r < F(5, 3)], tan_intervals, test, (60, 21)
    )
    if direct(F(13, 5), 9)[9] != F(-959, 1024):
        raise ArithmeticError("13/5 witness")
    centers()
