# Kimberling’s reciprocal floor series

[Read the revised paper (PDF)](output/pdf/reciprocal-floor-series.pdf) · [LaTeX source](reciprocal-floor-series.tex) · [Exact certificate verifier](verify.py)

Christopher D. Long · GitHub revision, 8 December 2026. The paper classifies strict sign alternation of the reciprocal floor series for every real parameter in $[1,2)$. It gives a finite obstruction for each excluded parameter and proves convergence of successive coefficient ratios on every included interval.

[Proof audit and first obstructions](AUDIT.md) · [Continued-fraction recursions for the jumps](REDUCTION.md) · [Hexagon v1](https://hexagonmath.org/2612.00354v1)

## The result

Define the coefficients by

$$
\sum_{n\geq 0} c_n(r)x^n =
\left(\sum_{n\geq 0}\lfloor (n+1)r\rfloor x^n\right)^{-1}.
$$

For $1\leq r<2$, the inequalities $(-1)^n c_n(r)>0$ hold for all $n$ exactly on two families of half-open intervals. For each integer $k\geq 1$ the intervals are

$$
\left[2-\frac{1}{2k}, 2-\frac{1}{2k+1}\right)
\qquad\text{and}\qquad
\left[\frac{8k-3}{6k-2}, \frac{8k+1}{6k+1}\right).
$$

On the first upper interval, $[3/2,5/3)$, [KoaOkano](https://github.com/lefttosolve2/open-math-agents/blob/d110bfce22abf3ce17fc242b7173ac68d7136a90/proofs/oeis-a288233.lean#L84-L96) established positivity, strict increase and the Fibonacci lower bound. [Wentao Tan](https://hexagonmath.org/2612.00290v2) recovered the bound and proved the dominant-pole and ratio results. This paper covers the remaining upper intervals, the lower family accumulating at $4/3$, and all intervening gaps. It gives uniform Lambert $W$ estimates at both accumulation points and shows why translating the sign intervals above two fails.

## Companion research

The [comparison and ratio note](output/pdf/tan-comparison.pdf) ([source](tan-comparison.tex)) uses [Tan’s follow-up](https://hexagonmath.org/2612.00762v1). Tan classifies strict alternation on $[5/2,8/3)$ and gives a general criterion for ratio convergence. The note derives a unique simple dominant pole throughout the admitted intervals, including irrational slopes, and a uniform Lambert $W$ estimate as $r$ approaches $8/3$ from below. It also treats ratio convergence at three families of endpoints. These deductions use Tan’s results and the arguments in the original paper. They carry no claim of priority. Run `make comparison` to rebuild this separate PDF.

The [jump recursions](REDUCTION.md) include a stopping rule, an analytic tail estimate, weighted positivity certificates and a bounded shift lemma. [Progression approximations](PROGRESSIONS.md) explains why a fixed number of ordinary arithmetic progressions cannot approximate the raw irrational jump indicator with sublinear total error. These are separate research notes.

## Hexagon submission

[Hexagon 2612.00354v1](https://hexagonmath.org/2612.00354v1) is public. The [receipt](submissions/2612.00354v1.json) records its original review status on 3 December. The [exact submitted files](https://github.com/long-mathematics/reciprocal-floor-series/tree/4efbd8a449779110006cf55036b2781e2d7cf7ab) and [public PDF](https://hexagonmath.org/pdf/2612.00354v1) remain available.

The GitHub revision corrects prior credit following Tan’s v2 and links directly to the verifier under `long-mathematics`. The [companion note](REDUCTION.md) treats floor and ceiling jumps, rational ties and weighted recursions separately from the paper. No new Hexagon version has been submitted. A future revision should retain work identifier `2612.00354` and link the exact submitted Git commit in its version comments.

## Reproduce the proof checks

Run these commands from the repository root with Python 3.9 or newer. All five scripts use only the standard library.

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

`make verify` runs all five and compares the results with the [saved output](verification.txt). The [audit](AUDIT.md) explains why the finite windows start infinite inductions and how the positive pole is isolated. To rebuild the PDF with LaTeXmk, run `make paper`.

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
