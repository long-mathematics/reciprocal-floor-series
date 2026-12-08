"""Check Euler derivatives, early stopping and affine offsets in REDUCTION.md."""

from collections import Counter
from math import comb, isqrt

from audit import farey, require
from check_reduction import D, direct, step


def rational(t):
    p, q = t.numerator, t.denominator
    return direct(lambda n: n * p // q, lambda n: -(-n * p // q))


def check_jets(a, inner, outer, label):
    # Each term (i,j,k) denotes X^i Y^j times inner component k
    # evaluated at (X^a Y,X). A missing component denotes the constant 1.
    p = [(i, 0, None) for i in range(a)]
    rows = [
        p + [(a + i, 1, 1) for i in range(a)] + [(2 * a - 1, 1, 3)],
        p + [(a + i, 1, 0) for i in range(a)] + [(a, 0, 2)],
        [(a, 0, 1)],
        [(a - 1, 1, 0)],
    ]
    for k, row in enumerate(rows):
        for i, j in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)):
            expected = {
                (x, y): v * x**i * y**j
                for (x, y), v in outer[k].items()
                if v * x**i * y**j
            }
            actual = Counter()
            for b, c, index in row:
                src = {(0, 0): 1} if index is None else inner[index]
                for (x, y), value in src.items():
                    if b + c + (a + 1) * x + y > D:
                        continue
                    # Distribute derivatives between the prefactor and the
                    # inner series, then expand (a D_u + D_v)^l.
                    factor = sum(
                        comb(i, l)
                        * comb(j, m)
                        * b ** (i - l)
                        * c ** (j - m)
                        * comb(l, s)
                        * a**s
                        * x ** (s + m)
                        * y ** (l - s)
                        for l in range(i + 1)
                        for m in range(j + 1)
                        for s in range(l + 1)
                    )
                    if factor:
                        actual[b + a * x + y, c + x] += value * factor
            require(dict(actual) == expected, (label, k, i, j))


def check():
    n = 0
    for t in farey(40):
        if not t or t.numerator == 1:
            continue
        a = int(1 / t)
        check_jets(a, rational(1 / t - a), rational(t), t)
        n += 1
    print(
        f"Euler derivatives through order 2 agree at {n} nonterminal rational slopes."
    )
    for a in (1, 2, 3, 7, 33):

        def floor(n, a=a):
            return (isqrt((a * a + 4) * n * n) - a * n) // 2

        full = direct(floor, lambda n: floor(n) + int(n > 0))
        check_jets(a, full, full, a)
        cut = ({}, {}, {}, {})
        for depth in range(1, D // a + 2):
            cut = step(a, cut)
            for approx, target in zip(cut, full):
                require(approx.items() <= target.items(), (a, depth))
                require(
                    all(x + y >= depth * a for x, y in target.keys() - approx.keys()),
                    (a, depth),
                )
    print(
        f"Derivative and truncation checks passed at five quadratic slopes through degree {D}."
    )
    for d in range(2, 13):
        for a in range(1, d):
            for b in range(-5, 6):
                K = (abs(b) + d - a - 1) // (d - a)
                for j in range(-K, K + 1):
                    for n in range(-d, d):
                        diff = (a * (n + j) + b) // d - a * n // d
                        require(
                            diff == (a * n % d + a * j + b) // d and -K <= diff <= K,
                            (a, b, d, n, j),
                        )
    print(
        "Affine offsets checked for denominators 2 through 12 and intercepts -5 through 5."
    )


if __name__ == "__main__":
    check()
