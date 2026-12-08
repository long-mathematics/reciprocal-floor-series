"""Build the README's self-contained SVGs from formulas and direct inversion.

Run with Python 3.9+ from the repository root. No network, fonts or plotting
packages are needed for generation. All coordinates are in a 960-unit view.
"""

from argparse import ArgumentParser
from fractions import Fraction as F
from math import atan, exp, log, pi
from pathlib import Path
from xml.sax.saxutils import escape

from audit import require
from compare_tan import tan_intervals
from verify import obstruction, original_coefficients

OUT = Path(__file__).resolve().parent / "figures"
BG = "#101e30"
INK = "#f2f6fc"
LIGHT = "#b9cce0"
GRID = "#38516a"
PASS = "#43d5b5"
FAIL = "#ff8874"
GOLD = "#ffd37c"
BLUE = "#91baff"


class Plot:
    def __init__(self, height, title, description):
        self.parts = [
            (
                f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" '
                f'viewBox="0 0 960 {height}" role="img" aria-labelledby="title desc">'
            ),
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="desc">{escape(description)}</desc>',
            (
                '<defs><pattern id="stripe" patternUnits="userSpaceOnUse" width="9" height="9">'
                '<rect width="9" height="9" fill="#e97c70"/>'
                '<path d="M-1 1L1 -1M0 9L9 0M8 10L10 8" stroke="#9e4e51" stroke-width="2"/>'
                "</pattern></defs>"
            ),
            f'<rect width="960" height="{height}" rx="16" fill="{BG}"/>',
            '<g font-family="Arial, Helvetica, sans-serif">',
        ]
        self.text(38, 44, title, 25, INK, "start", 700)

    def text(self, x, y, value, size=18, color=LIGHT, anchor="middle", weight=400):
        self.parts.append(
            f'<text x="{float(x):.2f}" y="{y}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}">'
            f"{escape(str(value))}</text>"
        )

    def rect(self, x, y, width, height, color):
        self.parts.append(
            f'<rect x="{float(x):.3f}" y="{y}" width="{float(width):.3f}" '
            f'height="{height}" fill="{color}"/>'
        )

    def path(self, d, color=GRID, stroke=1.5, fill="none", dash=""):
        style = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<path d="{d}" stroke="{color}" stroke-width="{stroke}" fill="{fill}"{style}/>'
        )

    def dot(self, x, y, color, r=5):
        self.parts.append(
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}" stroke="{BG}" stroke-width="{0 if r < 3 else 1.4}"/>'
        )

    def legend(self):
        for x, color, label in [
            (612, PASS, "Alternates"),
            (787, "url(#stripe)", "Fails"),
        ]:
            self.rect(x, 27, 28, 17, color)
            self.text(x + 39, 42, label, 19, INK, "start")

    def svg(self):
        return "\n".join(self.parts + ["</g>", "</svg>", ""])


def coordinate(x, width, lo, hi, value):
    return x + width * (value - lo) / (hi - lo)


def labels(p, x, width, y, lo, hi, values):
    for v in values:
        t = float(coordinate(x, width, lo, hi, v))
        p.path(f"M{t:.2f} {y}v7", LIGHT)
        p.text(t, y + 28, v, 18, INK)


def lower(i):
    return F(4 * i + 1, 3 * i + 1)


def upper(i):
    return 2 - F(1, i)


def translated(i):
    return 2 + F(2 * i + 1, 3 * i + 2)


def bands(p, x, y, w, h, start, end, first, rule):
    """Alternate cells from their exact half-open boundaries.

    Stop once the bands are narrower than a fraction of a display pixel.
    The grey tail means unresolved stripes, never an extra sign verdict.
    """
    lo = start(first)
    i = first
    while True:
        a, b = start(i), start(i + 1)
        left = coordinate(x, w, lo, end, a)
        right = coordinate(x, w, lo, end, b)
        ok = (i - first) % 2 == 0
        require(
            a < b < end and rule(a) == rule((a + b) / 2) == ok and rule(b) != ok,
            (i, a, b),
        )
        if right - left < F(1, 4):
            p.rect(left, y, x + w - left, h, "#89969e")
            break
        if ok:
            p.rect(left, y, right - left, h, PASS)
        i += 1


def phase():
    p = Plot(
        324,
        "Where do the signs alternate?",
        "Two magnified strips show strict alternation in solid teal and failure in hatched coral. The bands narrow toward 4/3 and 2. Grey ends mark finer bands.",
    )
    p.legend()

    # The upper strip uses one common linear scale. Both insets also
    # have linear scales, but cover very different lengths.
    def rule(r):
        return obstruction(r) is None

    p.rect(48, 78, 864, 45, "url(#stripe)")
    for start, first, end, dx, detail in [
        (lower, 1, F(4, 3), 48, [1, 2, 3]),
        (upper, 2, F(2), 532, [2, 3, 4, 5]),
    ]:
        x = 48 + int(864 * (start(first) - 1))
        w = int(864 * (end - start(first)))
        bands(p, x, 78, w, 45, start, end, first, rule)
        p.path(f"M{x} 161L{dx} 224h380L{x + w} 161Z", "none", 0, "#1c354b")
        p.path(f"M{x} 161L{dx} 224M{x + w} 161L{dx + 380} 224", "#54728d")
        p.rect(dx, 224, 380, 42, "url(#stripe)")
        bands(p, dx, 224, 380, 42, start, end, first, rule)
        labels(p, dx, 380, 266, start(first), end, [start(i) for i in detail] + [end])
    labels(
        p,
        48,
        864,
        123,
        F(1),
        F(2),
        [F(1), F(5, 4), F(4, 3), F(3, 2), F(5, 3), F(7, 4), F(2)],
    )
    p.text(238, 205, "Near 4/3", 19, INK, "middle", 700)
    p.text(722, 205, "Near 2", 19, INK, "middle", 700)
    return p.svg()


def shift():
    p = Plot(
        278,
        "Same fractional part, different signs",
        "The entire interval from 3/2 up to 5/3 passes. One unit higher, failure begins at 13/5 and alternating bands accumulate at 8/3.",
    )
    p.legend()
    x, w = 154, 746
    lo, hi = F(5, 2), F(8, 3)
    mark = float(coordinate(x, w, lo, hi, F(13, 5)))
    p.rect(x, 83, w, 38, PASS)
    p.rect(x, 182, w, 38, "url(#stripe)")
    bands(p, x, 182, w, 38, translated, hi, 0, tan_intervals)
    for y, m in [(83, 1), (182, 2)]:
        p.text(39, y + 26, f"M = {m}", 22, INK, "start", 700)
        ticks = (
            [lo, F(13, 5), hi] if m == 1 else [lo, F(13, 5), F(21, 8), F(29, 11), hi]
        )
        offset = 2 - m
        labels(p, x, w, y + 38, lo - offset, hi - offset, [v - offset for v in ticks])
    for y in (83, 182):
        p.path(f"M{mark:.2f} {y - 10}v54", BG, 5)
        p.path(f"M{mark:.2f} {y - 10}v54", GOLD, 2.5)
        p.dot(mark, y + 19, GOLD, 6)
    vals = original_coefficients(F(13, 5), 9)
    require(min(vals[:9]) > 0 and vals[-1] == F(-959, 1024), "13/5")
    require(obstruction(F(8, 5)) is None, "8/5")
    return p.svg()


def cycle():
    p = Plot(
        350,
        "A shared beginning, then a zero",
        "For r = 13/10 and 17/13, the signed coefficients coincide up to index 11. At index 15 the second slope reaches zero and the first gives 6.",
    )
    t = original_coefficients(F(13, 10), 16)
    u = original_coefficients(F(17, 13), 16)
    require(
        t[:12] == u[:12] == [1, 2, 1, 1] + [3, 3, 1, 1] * 2 and t[12] != u[12], "prefix"
    )
    require(
        min(t) > 0 and t[15] == 6 and min(u[:15]) > 0 and u[15:] == [0, -1],
        "first failure",
    )
    for x, c, label in [
        (541, BLUE, "Both"),
        (663, PASS, "13/10"),
        (797, FAIL, "17/13"),
    ]:
        p.rect(x, 28, 19, 16, c)
        p.text(x + 28, 43, label, 19, INK, "start")
    x0, step = 82, 50
    y0, unit = 259, 18
    p.text(38, 80, "Signed coefficient", 17, LIGHT, "start")
    for value in [0, 3, 6, 9]:
        y = y0 - value * unit
        p.path(f"M53 {y}H920", LIGHT if not value else GRID)
        p.text(36, y + 6, value, 17, LIGHT)
    for n, (v, w) in enumerate(zip(t, u)):
        x = x0 + n * step
        p.text(x, 310, n, 17, INK)
        if n < 12:
            p.rect(x - 14, y0 - unit * v, 28, v * unit, BLUE)
        else:
            p.rect(x - 18, y0 - unit * v, 16, v * unit, PASS)
            if w:
                p.rect(x + 2, y0 - unit * max(0, w), 16, abs(w) * unit, FAIL)
            else:
                p.dot(x + 10, y0, FAIL, 6)
    for i in (4, 8):
        x = x0 + i * step
        p.path(f"M{x - 14} 188v-8h178v8", BLUE)
        p.text(x + 75, 168, "3, 3, 1, 1", 18, BLUE, "middle", 700)
    p.path("M657 70V282", LIGHT, 1.2, "none", "4 6")
    p.text(641, 84, "First difference", 17, LIGHT, "end")
    p.text(842, 243, "0", 18, FAIL, "middle", 700)
    p.text(482, 336, "Coefficient index n", 17)
    return p.svg()


def lambert(t):
    """Positive solution of w exp(w) = t on the plotted range 1 <= t <= 20000."""
    w = 1.0
    for _ in range(15):
        w -= (w + log(w) - log(t)) / (1 + 1 / w)
    require(abs(w * exp(w) / t - 1) < 1e-13, t)
    return w


def scaled_gap(limit, q):
    # Denominators in tan-comparison.tex, page 3. For even periods
    # there is exactly one positive root inside the disk in each case.
    def denominator(z):
        if limit == 2:
            return 1 - z - 2 * z**q
        if limit == F(4, 3):
            return 1 - z**4 - z**q * (1 + z * z + 2 * z**3)
        return (1 - z) * (2 - z + z * z) - z**q * (2 - 3 * z + 3 * z * z)

    lo, hi = 0.0, 1.0
    for _ in range(55):
        z = (lo + hi) / 2
        if denominator(z) > 0:
            lo = z
        else:
            hi = z
    require(denominator(lo) >= 0 >= denominator(hi) and hi - lo < 1e-15, (limit, q))
    return q * (1 / hi - 1)


def jump_word(slope):
    p, q = slope.numerator, slope.denominator
    return [(i + 1) * p // q - i * p // q for i in range(q)]


def check_gap(slope, gap):
    # Independent numerical check from the actual jump word. The signed
    # jump polynomial must change sign within 1e-6 vertical plot units.
    word = jump_word(slope)
    for side in (-1, 1):
        z = 1 / (1 + (gap + side * 1e-6) / len(word))
        value = 0.0
        for digit in reversed(word):
            value = digit - z * value
        require(side * value > 0, (slope, gap))


def ratios():
    p = Plot(
        450,
        "Three approaches to −1",
        "At admitted left endpoints of denominator q, multiply the distance from −1 by q. The samples near 2 follow W(2q). The samples near 4/3 and 8/3 follow W(q).",
    )

    def x(q):
        return 68 + 755 * log(q / 2) / log(5000)

    def y(v):
        return 372 - 35 * v

    p.text(38, 81, "q  ×  distance from −1", 18, LIGHT, "start")
    for j in range(0, 9, 2):
        p.path(f"M68 {y(j)}H823", GRID)
        p.text(49, y(j) + 6, j, 17)
    for q in (2, 10, 100, 1000, 10000):
        a = x(q)
        p.path(f"M{a:.2f} 92V372", GRID, 1)
        p.text(a, 398, f"{q:,}", 18, INK)
    p.text(449, 432, "Endpoint denominator q   (log scale)", 18)
    for scale, label in [(2, "W(2q)"), (1, "W(q)")]:
        qs = [2 * 5000 ** (j / 160) for j in range(161)]
        line = "M" + " L".join(f"{x(q):.2f} {y(lambert(scale * q)):.2f}" for q in qs)
        p.path(line, LIGHT, 2, "none", "6 5")
        p.text(844, round(y(lambert(scale * 10000))) + 6, label, 18, INK, "start", 700)

    def marker(a, b, limit):
        if limit == 2:
            p.dot(a, b, GOLD, 5.6)
        elif limit == F(4, 3):
            p.path(f"M{a:.2f} {b - 7:.2f}l7 7 -7 7 -7 -7Z", BG, 1.3, BLUE)
        else:
            p.path(f"M{a:.2f} {b - 7:.2f}l7 12h-14Z", BG, 1.3, PASS)

    # Stagger the two lower tracks so their nearly equal values remain visible.
    data = [
        (
            2,
            [
                2,
                4,
                6,
                8,
                10,
                14,
                20,
                30,
                44,
                66,
                100,
                150,
                220,
                330,
                500,
                750,
                1000,
                1500,
                2200,
                3300,
                5000,
                7500,
                10000,
            ],
        ),
        (F(4, 3), [4, 10, 16, 28, 52, 100, 196, 382, 754, 1510, 3022, 6004, 10000]),
        (F(8, 3), [2, 8, 14, 20, 38, 74, 140, 272, 536, 1070, 2138, 4274, 8150]),
    ]
    for i, (limit, qs) in enumerate(data):
        a = 530 + 133 * i
        marker(a, 37, limit)
        p.text(a + 15, 43, f"Near {limit}", 18, INK, "start")
        for q in qs:
            slope = limit - F(1, q if limit == 2 else 3 * q)
            require(q % 2 == 0 and slope.denominator == q, (limit, q))
            require(
                tan_intervals(slope) if slope > 2 else obstruction(slope) is None, slope
            )
            g = scaled_gap(limit, q)
            require(0 < g < 8, (limit, q))
            check_gap(slope, g)
            marker(x(q), y(g), limit)
    return p.svg()


def coefficients(slope, degree):
    # For the two slopes with integer part one, D(x) C(x) = (1-x)(1-x^q)
    # where D is the jump polynomial, and C is the original reciprocal.
    word = jump_word(slope)
    q = len(word)
    require(word[0] == 1, slope)
    values = []
    for n in range(degree + 1):
        rhs = int(n == 0) - int(n == 1) - int(n == q) + int(n == q + 1)
        values.append(
            rhs - sum(word[i] * values[n - i] for i in range(1, min(n + 1, q)))
        )
    direct = original_coefficients(slope, 210)
    require(values[:211] == [(-1) ** i * v for i, v in enumerate(direct)], slope)
    return values


def boundary():
    p = Plot(
        504,
        "A change of just 1/300",
        "The same two windows of consecutive ratios at 1.33 and 4/3. The first slope settles near −1.0344. At the second, every real number is a subsequential limit. Equal arctangent scales compress large ratios.",
    )
    p.text(920, 42, "Successive ratios  ·  arctan scale", 19, LIGHT, "end")
    windows = [(8, 199, 86, 570), (2000, 2095, 673, 248)]
    for a, b, x, w in windows:
        p.text(x + w / 2, 83, f"n = {a:,}–{b:,}", 18, INK, "middle", 700)
    for row, (slope, name, color) in enumerate(
        [(F(133, 100), "r = 1.33", PASS), (F(4, 3), "r = 4/3", GOLD)]
    ):
        vals = coefficients(slope, 2096)
        require(all(vals[8:]), slope)
        if row == 0:
            require(
                all(
                    3 * vals[n + 1] == (-3, -1, -3, -9)[n % 4] * vals[n]
                    for n in range(2, 101)
                )
                and 3 * vals[102] != -vals[101],
                "period four",
            )
            limit = -1 - scaled_gap(F(4, 3), 100) / 100
            require(abs(limit + 1.034437) < 0.0000005, "limit at 1.33")
            require(
                all(
                    abs(vals[n + 1] / vals[n] - limit) < 0.0001
                    for n in range(2000, 2096)
                ),
                "late ratios",
            )
        else:
            require([n for n in range(8) if vals[n] == 0] == [2, 7], "early zeros")
        y0 = 176 + 194 * row

        def height(v, center=y0):
            return center - 152 * atan(v) / pi

        for a, b, x, w in windows:
            p.rect(x, y0 - 76, w, 152, "#152a40")
            for v in (-3, -1, 0, 1, 3):
                h = height(v)
                p.path(f"M{x} {h:.2f}h{w}", "#607690" if not v else GRID, 1)
                if x == 86:
                    p.text(69, round(h) + 5, str(v).replace("-", "−"), 16)
            for n in range(a, b + 1):
                p.dot(
                    x + w * (n - a) / (b - a),
                    height(vals[n + 1] / vals[n]),
                    color,
                    2.35,
                )
        if row == 0:
            # The coefficient at degree 102 first departs from the limiting
            # pattern, so the first affected consecutive ratio is at n=101.
            a, b, x, w = windows[0]
            xbreak = x + w * (101 - a) / (b - a)
            p.path(f"M{xbreak:.2f} 116v67", GOLD, 1.6, "none", "4 4")
            p.text(xbreak + 12, 135, "Cycle breaks at n = 101", 17, GOLD, "start", 700)
        p.text(86, y0 + 101, name, 19, color, "start", 700)
        p.text(
            921,
            y0 + 101,
            [
                "Converges to about −1.0344",
                "Every real number is a subsequential limit",
            ][row],
            18,
            INK,
            "end",
        )
    return p.svg()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Compare generated figures with tracked files without writing",
    )
    args = parser.parse_args()
    for name, draw in [
        ("phase", phase),
        ("cycle", cycle),
        ("shift", shift),
        ("ratios", ratios),
        ("boundary", boundary),
    ]:
        content = draw().encode("utf-8")
        path = OUT / (name + ".svg")
        if args.check:
            require(
                path.read_bytes() == content, f"{name}.svg is stale, run make figures"
            )
        else:
            OUT.mkdir(exist_ok=True)
            path.write_bytes(content)
    print(
        "All five README figures checked."
        if args.check
        else "Generated five README figures."
    )


if __name__ == "__main__":
    main()
