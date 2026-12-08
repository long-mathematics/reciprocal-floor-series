"""Check the floor and ceiling identities in REDUCTION.md by exact arithmetic."""

from collections import Counter
from math import isqrt
from audit import farey, require

D = 32
ONE = {(0, 0): 1}


def combine(*terms):
    result = Counter()
    for t in terms:
        result.update(t)
    return {k: v for k, v in result.items() if v}


def shift(series, i, j=0, scale=1):
    return {
        (x + i, y + j): v * scale for (x, y), v in series.items() if x + y + i + j <= D
    }


def block(series, a):
    return combine(*(shift(series, i) for i in range(min(a, D + 1))))


def substitute(series, a):
    return {(a * x + y, x): v for (x, y), v in series.items() if (a + 1) * x + y <= D}


def direct(floor, ceil):
    u, v, z, w = {}, {}, {}, {}
    for n in range(D + 1):
        u[n, floor(n + 1)] = 1
        v[n, ceil(n + 1) - 1] = 1
        if floor(n + 1) > floor(n):
            z[n, floor(n)] = 1
        if ceil(n + 2) > ceil(n + 1):
            w[n, ceil(n + 1)] = 1
    return tuple(shift(s, 0) for s in (u, v, z, w))


def step(a, inner):
    u, v, z, w = [substitute(s, a) for s in inner]
    p = block(ONE, a)
    return (
        combine(p, shift(block(v, a), a, 1), shift(w, 2 * a - 1, 1)),
        combine(p, shift(block(u, a), a, 1), shift(z, a)),
        shift(v, a),
        shift(u, a - 1, 1),
    )


def terminal(a):
    g = {(a * k, k): 1 for k in range(D // (a + 1) + 1)}
    return (
        combine(block(g, a - 1), shift(g, a - 1, 1)),
        block(g, a),
        shift(g, a - 1),
        shift(g, a - 1, 1),
    )


def reduce_slope(theta):
    a = int(1 / theta)
    beta = 1 / theta - a
    return step(a, reduce_slope(beta)) if beta else terminal(a)


def check_signed(a, f, terminal_case):
    u, v, z, w = f
    p = block(ONE, a)
    diff = combine(v, shift(p, 0, 0, -1), shift(block(w, a), 1, 0, -1))
    other = combine(u, shift(p, 0, 0, -1), shift(block(z, a), 0, 1, -1))
    if terminal_case:
        require(not diff and other == shift(ONE, a - 1, 0, -1), "terminal tie")
    else:
        require(
            all(x > 0 for x in (*diff.values(), *other.values())), "signed inequality"
        )


def check():
    count = 0
    for t in farey(40):
        if not t:
            continue
        p, b = t.numerator, t.denominator
        expected = direct(lambda n: n * p // b, lambda n: -(-n * p // b))
        actual = reduce_slope(t)
        require(actual == expected, t)
        check_signed(b // p, actual, p == 1)
        count += 1
    print(f"Four series agree through total degree {D} at {count} rational slopes.")
    # The positive root of t^2+a*t=1 has constant continued-fraction digit a.
    for a in (1, 2, 3, 7, 33):

        def lo(n):
            return (isqrt((a * a + 4) * n * n) - a * n) // 2

        expected = direct(lo, lambda n: lo(n) + int(n > 0))
        f = ({}, {}, {}, {})
        P, Q = {}, {}
        for _ in range(D + 1):
            f = step(a, f)
            p, q = substitute(P, a), substitute(Q, a)
            P, Q = (
                combine(block(ONE, a), shift(block(p, a), a, 1), shift(q, a)),
                shift(p, a),
            )
        require(f == expected and (P, Q) == (f[0], f[2]), a)
        check_signed(a, f, False)
    print("Four- and two-series reductions agree at five quadratic irrational slopes.")


if __name__ == "__main__":
    check()
