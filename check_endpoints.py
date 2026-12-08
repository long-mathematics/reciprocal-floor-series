"""Integer polynomial checks for the companion note on endpoint ratios."""

from fractions import Fraction as F

from audit import mul, require


def check_poly(r, factor, base, tail):
    """Check factor * D(-z) = base - (-z)^q tail, with reduced denominator q."""
    p, q = r.numerator, r.denominator
    jump = [(-1) ** j * ((j + 1) * p // q - j * p // q) for j in range(q)]
    n = max(len(factor) + len(jump) - 2, len(base) - 1, q + len(tail) - 1)
    rhs = base + [0] * (n + 1 - len(base))
    for j, coeff in enumerate(tail):
        rhs[q + j] -= (-1) ** q * coeff
    require(mul(factor, jump, n) == rhs, r)


def main():
    for M in range(1, 11):
        for d in range(2, 42):
            check_poly(M + 1 - F(1, d), [1, 1], [M, -1], [M + 1])
    for m in range(1, 41):
        check_poly(
            F(4 * m + 1, 3 * m + 1), [1, 1, 0, 1, 1], [1, 0, 0, 0, -1], [1, 0, 1, 2]
        )
    for m in range(40):
        check_poly(
            2 + F(2 * m + 1, 3 * m + 2), [1, 0, 0, 1], [2, -3, 2, -1], [2, -3, 3]
        )
    print(
        "Endpoint polynomial identities passed at 400 upper, 40 lower and 40 Tan endpoints."
    )

    # At 2-1/d the positive growth factor x solves x^(d-1)(x-1)=2.
    # Certify rounding using both rational half-unit boundaries.
    for d, scaled in zip(
        (2, 4, 10, 100, 1000, 10000),
        (2000000000, 1543689013, 1256391805, 1040242890, 1005856304, 1000784719),
    ):
        for direction in (-1, 1):
            a, b = 2 * scaled + direction, 2 * 10**9
            require(direction * ((a - b) * a ** (d - 1) - 2 * b**d) > 0, (d, direction))
    print("Six upper endpoint ratio limits certified to nine decimal places.")

    x = F(89, 100)
    t = 1 / (1 - x) - (1 - x) / (2 - x + x * x)
    require(t > 9 and x**10 * t < 3 and x * x * 9 > 6, (x, t))
    print("Exact bounds at 89/100 passed for the pole comparison near 8/3.")


if __name__ == "__main__":
    main()
