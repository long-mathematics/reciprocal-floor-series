"""Independent finite checks for the paper. Python 3, standard library only."""

from fractions import Fraction as F
from math import gcd, isqrt

from verify import exceptional_period, obstruction, short_period


def require(ok, where):
    if not ok:
        raise ArithmeticError(where)


def mul(a, b, n):
    """Multiply modulo z^(n+1)."""
    out = [0] * (n + 1)
    for i, x in enumerate(a[: n + 1]):
        if x:
            for j, y in enumerate(b[: n + 1 - i]):
                if y:
                    out[i + j] += x * y
    return out


def inverse_step_sum(steps, n):
    """Compute 1/(1-T) by doubling the number of geometric terms."""
    out, power = [1], steps
    while any(power):
        require(power[0] == 0, "noncontracting step")
        term = power.copy()
        term[0] = 1
        out = mul(out, term, n)
        power = mul(power, power, n)
    return out


def farey(order):
    """All consecutive left endpoints in [0,1), including 0."""
    a, b, c, d = 0, 1, 1, order
    while a < b:
        yield F(a, b)
        k = (order + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b


def certificates():
    for q in (10, 16, 22, 28, 34):
        n = 4 * q + 25
        inv = inverse_step_sum([0] * 4 + [1] + [0] * (q - 3) + [F(1, 2), 1, F(1, 2)], n)
        # Construct the majorant from two separate geometric sums.
        u = mul(
            [int(j % q == 0) for j in range(n + 1)],
            [int(j % (2 * q + 6) == 0) for j in range(n + 1)],
            n,
        )
        numerator = [1] + [0] * (q + 2) + [-2 * c for c in u]
        b = mul(mul([1, 2, 1], numerator, n), inv, n)
        row = n, min(b), min(b[n - q - 5 :])
        require(row == short_period(q) and row[1] == 0 and row[2] >= 4, (q, row))
    inv = inverse_step_sum([0, 0, 0, 0, 1, 0, 1, 1], 25)
    cells = list(farey(7)) + [F(1)]
    columns = []
    for lo, hi in zip(cells, cells[1:]):
        # Compute at the interior and compare every floor to its left endpoint.
        v = (lo + hi) / 2
        neg = [0] * 26
        for i in range(2, 8):
            level = int(i * v)
            require(level == int(i * lo), (lo, hi, i))
            start = 4 * (i - 1) + 3 * level
            if level % 2 and start <= 25:
                neg[start] += 1
        f = [-c for c in mul([1, 2, 1], neg, 25)]
        f[1] += 1
        f[2] += 1
        columns.append(mul(f, inv, 25))
    minima = list(map(min, zip(*columns)))
    require((len(columns), min(minima), minima[19:]) == exceptional_period(), "q=4")
    require(
        len(columns) == 18 and min(minima) == 0 and min(minima[19:]) >= 2,
        "q=4 thresholds",
    )
    print("Independent geometric products passed for five rows and 18 cells.")


def rational_prefix(r, n):
    """Equation (8), using jump locations rather than the original floors."""
    M, p = divmod(r.numerator, r.denominator)
    b = r.denominator
    sign = (-1) ** b
    den = [M] + [0] * b
    den[b] = -M * sign
    for j in range(1, p + 1):
        e = (j * b - 1) // p
        den[e] += (-1) ** e
        den[e + 1] += (-1) ** e
    num = mul([1, 2, 1], [1] + [0] * (b - 1) + [-sign], n)
    terms = [(i, c) for i, c in enumerate(den) if i and c]
    values = []
    for k, x in enumerate(num):
        v = x - sum(c * values[k - i] for i, c in terms if i <= k)
        values.append(v if M == 1 else F(v, M))
    return values


def prefix_cells():
    n = 100
    # Breakpoints of floor((j+1)r), 0<=j<=n, have denominator <=n+1.
    cells = list(farey(n + 1))
    require(
        len(cells) == sum(gcd(p, b) == 1 for b in range(1, n + 2) for p in range(b)),
        "count",
    )
    bad = 0
    for t in cells:
        r = 1 + t
        first = obstruction(r)
        a = rational_prefix(r, n)
        hit = next(((k, x) for k, x in enumerate(a) if x <= 0), None)
        require(hit == (first if first and first[0] <= n else None), (r, hit, first))
        bad += int(hit is not None)
        # Check the inverse by multiplication against the defining floor series.
        f = [(-1) ** k * ((k + 1) * r.numerator // r.denominator) for k in range(n + 1)]
        require(mul(f, a, n) == [1] + [0] * n, ("product", r))
    require(rational_prefix(F(13, 5), 9)[9] == F(-959, 1024), "13/5")
    print(
        f"Degree {n}: {len(cells)} half-open cells, {bad} with an obstruction by this degree."
    )


def first_interval():
    """Recheck the numerical comparisons cited from Tan, Hexagon 2612.00290v2."""
    # Multiply F_phi(-z) by (1+z)^2. Beyond the initial terms the
    # coefficients are signed differences of two jumps in {1,2}.
    f = [(-1) ** (j - 1) * ((j + isqrt(5 * j * j)) // 2) for j in range(1, 122)]
    b = mul([1, 2, 1], f, 120)
    q = F("1.688924110769165206686359")
    for x, lo, hi in [(1 / (q + F(1, 10**24)), 2, 3), (1 / q, -5, -4)]:
        require(x > 0 and x + x * x < 1, "outside renewal disk")
        v = 0
        for c in reversed(b):
            v = x * v + c
        tail = x**121 / (1 - x)
        require(
            lo < 10**25 * (v - tail) <= 10**25 * (v + tail) < hi,
            "golden ratio enclosure",
        )
    require(
        rational_prefix(F(21, 13), 12)[12] == 1285
        and rational_prefix(F(8, 5), 12)[12] == 1286,
        "degree 12",
    )
    endpoint = rational_prefix(F(5, 3), 100)
    require(endpoint[3:8] == [3, -1, -8, -14, -12], "endpoint")
    require(
        all(endpoint[j + 4] == -4 * endpoint[j] for j in range(3, 97)), "endpoint cycle"
    )
    print(
        "Tan v2: golden-ratio enclosure, degree-12 comparison and endpoint prefix passed."
    )


if __name__ == "__main__":
    certificates()
    prefix_cells()
    first_interval()
