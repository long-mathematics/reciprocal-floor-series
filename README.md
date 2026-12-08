# Kimberling’s reciprocal floor series

Christopher D. Long · 8 December 2026

[Paper (PDF)](output/pdf/reciprocal-floor-series.pdf) · [LaTeX source](reciprocal-floor-series.tex) · [Proof audit](AUDIT.md) · [Ratio limits near 8/3](output/pdf/tan-comparison.pdf) · [Hexagon v1](https://hexagonmath.org/2612.00354v1)

Which slopes $r$ make the coefficients of this reciprocal alternate in sign forever?

$$
\sum_{n\geq 0} c_n(r)x^n =
\left(\sum_{n\geq 0}\lfloor (n+1)r\rfloor x^n\right)^{-1}.
$$

**The answer switches infinitely often as $r$ approaches either $4/3$ or $2$ from below.** The top strip covers $[1,2)$. The two enlargements reveal how the bands narrow near each endpoint.

![Sign alternation across 1 to 2, with separate enlargements of the bands ending at 4/3 and 2.](figures/phase.svg)

Solid teal means $(-1)^n c_n(r)>0$ for every $n$. A single zero or wrong sign puts a slope in a hatched band. Each band includes its left endpoint and excludes its right. The narrow gray ends contain more bands than the drawing can resolve.

[Theorem 1](output/pdf/reciprocal-floor-series.pdf) gives the exact teal intervals and proves that the ratios $c_{n+1}/c_n$ converge on each of them. For each integer $k\geq 1$ the intervals are

$$
\left[\frac{8k-3}{6k-2}, \frac{8k+1}{6k+1}\right)
\qquad\text{and}\qquad
\left[2-\frac{1}{2k}, 2-\frac{1}{2k+1}\right).
$$

The teal intervals occupy about **61.4%** of $[3/2,2)$. Their lengths sum to $1-\log 2$ by the alternating harmonic series, and the entire range has length $1/2$.

## How long can a failing slope look successful?

There is no fixed cutoff. Just below $4/3$, the signed coefficients $a_n=(-1)^n c_n$ can repeat the block $3,3,1,1$ arbitrarily many times before the first failure. Take the two ends of the second teal band in the left enlargement. At $13/10$ and $17/13$ the coefficients agree through $n=11$. At $n=15$ the left endpoint gives 6 and the excluded right endpoint gives zero.

![The signed coefficients at 13/10 and 17/13 share two blocks of 3, 3, 1, 1. The first slope remains positive, while the second reaches zero and then minus one.](figures/cycle.svg)

The [first-failure formulas](AUDIT.md#first-nonpositive-coefficients) explain the delay. For example, at $r=(4m+1)/(3m+1)$ with $m$ a positive multiple of four, the first zero occurs at $n=3m+3$. Increasing $m$ pushes the failure as far out as desired.

## What changes when you add one?

Write $r=M+\alpha$, with integer part $M$. The rows line up slopes with the same fractional part $\alpha$. Strict alternation holds throughout $[3/2,5/3)$. One unit higher, [Tan’s Theorem 4](https://hexagonmath.org/2612.00762v1) gives infinitely many alternating bands of success and failure approaching $8/3$.

![At fractional part 3/5 the gold markers align 8/5, which alternates, with 13/5, where the first gap begins.](figures/shift.svg)

The gold marks pick out the same fractional part $3/5$. At $8/5$ all signed coefficients are positive. At $13/5$ the first failure is $a_9=-959/1024$. Our counterexample lands exactly at the left edge of Tan’s first gap.

## From one limit to every real number

At $r=1.33$, the ratios $c_{n+1}/c_n$ enter a four-step cycle at $n=2$. The pattern breaks at $n=101$. Eventually they settle near $-1.0344$. Increase the slope to $4/3$ and **every real number is a subsequential limit** ([Tan, Theorem 14](https://hexagonmath.org/2612.00762v1)). Pick any target and the ratios return arbitrarily close to it, arbitrarily late.

![Two windows of successive ratios. The points at 1.33 converge to one level, while those at 4/3 remain spread across the vertical scale even after index 2000.](figures/boundary.svg)

The two slopes differ by just $1/300$. Both rows start at $n=8$ to skip the two early zero denominators at $4/3$. The vertical axis uses the arctangent to fit even very large ratios without clipping.

<details>
<summary><strong>Why do the families near 4/3 and 8/3 follow the same curve?</strong></summary>

On all three families of successful intervals the limiting ratio $L(r)$ approaches $-1$. The difference is easiest to see at the left endpoints. For an endpoint with reduced denominator $q$, multiply the distance from $-1$ by $q$.

![Endpoint values of q times the distance from minus one. The 4/3 and 8/3 families approach W(q) together, while the family near 2 approaches W(2q).](figures/ratios.svg)

The markers come from the endpoint polynomials. The dashed curves are the leading terms predicted by [Theorem 5](output/pdf/reciprocal-floor-series.pdf) and the [companion note](output/pdf/tan-comparison.pdf#page=2). Near both $4/3$ and $8/3$, the endpoint lies $1/(3q)$ below the accumulation point and the scaled gap follows $W(q)$. Near $2$ the distance is $1/q$ and the scaled gap follows $W(2q)$. Here $W$ inverts $w\mapsto we^w$ for positive $w$.

</details>

## Research and attribution

On the first upper interval, $[3/2,5/3)$, [KoaOkano](https://github.com/lefttosolve2/open-math-agents/blob/d110bfce22abf3ce17fc242b7173ac68d7136a90/proofs/oeis-a288233.lean#L84-L96) established positivity, strict increase and the Fibonacci lower bound. [Wentao Tan](https://hexagonmath.org/2612.00290v2) recovered the bound and proved the dominant-pole and ratio results. This paper covers the remaining upper intervals, the lower family accumulating at $4/3$, and all intervening gaps. It gives uniform Lambert $W$ estimates at both accumulation points and shows why translating the sign intervals above two fails.

The [comparison and ratio note](output/pdf/tan-comparison.pdf) ([source](tan-comparison.tex)) uses [Tan’s follow-up](https://hexagonmath.org/2612.00762v1) to derive a unique simple dominant pole throughout the admitted intervals in $[5/2,8/3)$, including irrational slopes. It gives the uniform estimate near $8/3$ and tests ratio convergence at three families of endpoints. These deductions carry no claim of priority. Run `make comparison` to rebuild the PDF.

The [jump recursions](REDUCTION.md) include a stopping rule, an analytic tail estimate, weighted positivity certificates and a bounded shift lemma. [Progression approximations](PROGRESSIONS.md) explains why a fixed number of ordinary arithmetic progressions cannot approximate the raw irrational jump indicator with sublinear total error. These are separate research notes.

## Hexagon submission

[Hexagon 2612.00354v1](https://hexagonmath.org/2612.00354v1) is public. The [receipt](submissions/2612.00354v1.json) records its original review status on 3 December. The [exact submitted files](https://github.com/long-mathematics/reciprocal-floor-series/tree/4efbd8a449779110006cf55036b2781e2d7cf7ab) and [public PDF](https://hexagonmath.org/pdf/2612.00354v1) remain available.

The GitHub revision corrects prior credit following Tan’s v2 and links directly to the verifier under `long-mathematics`. The [companion note](REDUCTION.md) treats floor and ceiling jumps, rational ties and weighted recursions separately from the paper. No new Hexagon version has been submitted. A future revision should retain work identifier `2612.00354` and link the exact submitted Git commit in its version comments.

## Reproduce the figures and proof checks

Run `make figures` to regenerate all five SVGs or `make check-figures` to check them without writing files. The [generator](figures.py) uses exact interval boundaries and integer coefficient recurrences. It computes the endpoint ratios numerically by bisection and checks each against the periodic floor increments. All figure and proof checks below run offline with Python 3.9 or newer.

Run the proof checks from the repository root with `make verify` or individually with Python.

```bash
python3 verify.py
python3 audit.py
python3 check_reduction.py
python3 check_weights.py
python3 check_endpoints.py
```

| Check | Scope |
| --- | --- |
| [Original verifier](verify.py) | Five short periods, 18 exceptional cells, 490 rational slopes and the counterexample at $13/5$ |
| [Independent arithmetic](audit.py) | Truncated geometric products and all 3,144 parameter cells through degree 100 |
| [Jump recursions](check_reduction.py) | Total degree 32 at 489 rational slopes and five quadratic irrational slopes |
| [Polynomial weights](check_weights.py) | Euler derivatives through order two, truncation and affine offset bounds |
| [Endpoint ratios](check_endpoints.py) | 480 polynomial comparisons, six certified nine-place values and the bounds at $89/100$ |

The combined check compares the results with the [saved output](verification.txt). The [audit](AUDIT.md) explains why the finite windows start infinite inductions and how the positive pole is isolated. To rebuild the PDF with LaTeXmk, run `make paper`.

The manuscript is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its contribution statement records the human floor-trick idea, Codex’s role in the proof and writing, and the scope of human review.

### Optional comparison with Tan’s exact sign test

Download [Tan’s v1 source archive](https://hexagonmath.org/src/2612.00762v1) and extract it outside this repository. Run the following command with the path to the extracted `anc` directory.

```bash
python3 compare_tan.py /path/to/anc
```

The [comparison script](compare_tan.py) checks the SHA-256 digest of Tan’s `rational_signs.py` before running that code. It compares all reduced slopes of denominator at most 40 in the two ranges with their respective interval formulas and checks each reported first failure by direct inversion. The extra 110 checks compare the center denominator polynomials for integer parts 1 through 10.

| Range | Admitted | Excluded | Disagreements |
| --- | ---: | ---: | ---: |
| $[1,2)$ | 176 | 314 | 0 |
| $[5/2,8/3)$ | 60 | 21 | 0 |

The repository’s default verification runs offline without any third-party source. The submitted paper and the repository revision are separate from this comparison.
