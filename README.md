# Kimberling’s reciprocal floor series

[Read the paper (PDF)](output/pdf/reciprocal-floor-series.pdf) · [LaTeX source](reciprocal-floor-series.tex) · [Exact certificate verifier](verify.py)

Christopher D. Long, December 2026. The paper classifies strict sign alternation of the reciprocal floor series for every real parameter in $[1,2)$. It gives a finite obstruction for each excluded parameter and proves convergence of successive coefficient ratios on every included interval.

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

Wentao Tan proved strict alternation and ratio convergence on the first upper interval, $[3/2,5/3)$. The extension covers the other upper intervals, the lower family accumulating at $4/3$, and all intervening gaps. The paper also gives uniform Lambert $W$ estimates at both accumulation points and shows why translating the sign intervals above two fails. [Tan’s original paper](https://hexagonmath.org/2612.00290v1)

## Hexagon submission

Hexagon **2612.00354v1** was received on 2026-12-03 at 19:31:45 UTC. Its status at the repository check was **under review**. [Submission receipt](submissions/2612.00354v1.json) · [Exact submitted source](https://github.com/long-mathematics/reciprocal-floor-series/blob/4efbd8a449779110006cf55036b2781e2d7cf7ab/reciprocal-floor-series.tex)

This is a follow-up to Wentao Tan’s Hexagon 2612.00290v1. Future updates to this paper should use Hexagon’s correction or revision operation for work **2612.00354**, preserving its identifier. The exact source and the server’s source-tree digest are recorded in the receipt.

**For the next paper revision**, update the manuscript’s verifier link to point directly to [verify.py in long-mathematics](https://github.com/long-mathematics/reciprocal-floor-series/blob/main/verify.py). In the Hexagon version comments, link directly to the exact Git commit submitted for that revision using `https://github.com/long-mathematics/reciprocal-floor-series/tree/<commit>`.

## Reproduce the proof checks

Run these commands in the repository root with Python 3 and a TeX installation that includes LaTeXmk.

```bash
python3 verify.py
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build reciprocal-floor-series.tex
```

The verifier reproduces the five short-period rows of Table 1 and the eighteen parameter cells for the first lower interval. It uses exact fractions. The proof specifies why those finite calculations suffice at every later degree and for irrational parameters. The script also checks the coefficient obstructions by direct inversion at 490 rational slopes.

Two steps of the proof matter for interpreting the computation. After the finite comparison in Table 1, the induction returns to the true forcing, whose coefficients are bounded below. Section 5.3 compares the shifted recurrence to the coefficients of a reciprocal polynomial. This proves divergence at the positive boundary and supplies the step needed for the unique dominant pole. Theorem 5 gives the lower-family ratio asymptotic throughout the intervals, including irrational parameters.

The manuscript is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its contribution statement records the human floor-trick idea, Codex’s role in the proof and writing, and the scope of human review.
