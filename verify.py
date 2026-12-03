"""Reproduce the finite parts of the proof using only Python's standard library.

Run with python3 verify.py. All arithmetic in the certificates is exact.
"""

from fractions import Fraction


def quotient(forcing, steps):
    """Divide a polynomial by 1 - sum(weight * z**shift), through its degree."""
    coefficients = []
    for n, value in enumerate(forcing):
        value += sum(weight * coefficients[n - shift]
                     for shift, weight in steps if shift <= n)
        coefficients.append(value)
    return coefficients


def add_block(forcing, start, weights):
    for n, weight in enumerate(weights, start):
        if n < len(forcing):
            forcing[n] += weight


def short_period(q):
    bound = 4 * q + 25
    forcing = [0] * (bound + 1)
    add_block(forcing, 0, (1, 2, 1))
    # Expand z^(q+3) / ((1-z^q)(1-z^(2q+6))), counting multiplicities.
    for first in range(q + 3, bound + 1, 2 * q + 6):
        for start in range(first, bound + 1, q):
            add_block(forcing, start, (-2, -4, -2))
    half = Fraction(1, 2)
    values = quotient(forcing, [(4, 1), (q + 2, half), (q + 3, 1),
                                (q + 4, half)])
    return bound, min(values), min(values[-(q + 6):])


def exceptional_period():
    bound, q = 25, 4
    max_k = 1 + bound // q
    left_ends = sorted({Fraction(j, k) for k in range(1, max_k + 1)
                        for j in range(k)})
    columns = []
    for v in left_ends:
        forcing = [0] * (bound + 1)
        add_block(forcing, 1, (1, 1))
        for k in range(2, max_k + 1):
            level = k * v.numerator // v.denominator
            if level % 2:
                add_block(forcing, (k - 1) * q + 3 * level, (-1, -2, -1))
        columns.append(quotient(forcing, [(4, 1), (6, 1), (7, 1)]))
    minima = list(map(min, zip(*columns)))
    return len(left_ends), min(minima), minima[-7:]


def original_coefficients(r, degree):
    """Direct inversion of F_r(-z), independent of all floor reductions."""
    floors = [((n + 1) * r.numerator) // r.denominator for n in range(degree + 1)]
    if floors[0] == 1:
        values = [1]
        for n in range(1, degree + 1):
            values.append(sum((-1)**(j + 1) * floors[j] * values[n - j]
                              for j in range(1, n + 1)))
        return values
    values = [Fraction(1, floors[0])]
    for n in range(1, degree + 1):
        values.append(sum((-1)**(j + 1) * floors[j] * values[n - j]
                          for j in range(1, n + 1)) / floors[0])
    return values


def obstruction(r):
    """Return the index and value of the proof's obstruction, if any."""
    if r < Fraction(5, 4):
        return 3, 0
    if r < Fraction(4, 3):
        t = (r - 1) / (4 - 3 * r)
        m = t.numerator // t.denominator
        q = 3 * m + 1
        if m % 4 == 0:
            return q + 2, 0
        if m % 4 == 2:
            return q + 3, -3
    elif r < Fraction(3, 2):
        return 2, 0
    else:
        t = 1 / (2 - r)
        d = t.numerator // t.denominator
        if d % 2:
            return d + 1, -1
    return None


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def main():
    expected = [Fraction(959, 8), Fraction(717, 4), 251, 288, Fraction(739, 2)]
    for q, target in zip((10, 16, 22, 28, 34), expected):
        bound, low, window = short_period(q)
        print(f"q={q}, last degree={bound}, minimum={low}, window minimum={window}")
        check(low >= 0 and window >= 4, f"short-period certificate failed at {q}")
        check(window == target, f"reported window minimum differs at {q}")
    cells, low, window = exceptional_period()
    print(f"q=4, cells={cells}, minimum={low}, window={window}")
    check((cells, low, window) == (18, 0, [2, 4, 4, 4, 6, 7, 6]),
          "exceptional-period certificate failed")

    # Supplementary checks of the indexing, endpoint conventions and obstructions.
    slopes = sorted({Fraction(p, b) for b in range(1, 41) for p in range(b, 2 * b)})
    for r in slopes:
        witness = obstruction(r)
        degree = max(100, witness[0] if witness else 0)
        values = original_coefficients(r, degree)
        if witness:
            n, value = witness
            check(values[n] == value, f"obstruction failed at {r}, {n}")
        else:
            check(min(values) > 0, f"direct positivity test failed at {r}")
    value = original_coefficients(Fraction(13, 5), 9)[9]
    check(value == Fraction(-959, 1024), "13/5 counterexample failed")
    print(f"Direct inversion checked {len(slopes)} rational slopes; a_9(13/5)={value}.")


if __name__ == "__main__":
    main()
