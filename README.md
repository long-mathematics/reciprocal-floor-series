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

## Reproduce the proof checks

Run these commands in the repository root with Python 3 and a TeX installation that includes LaTeXmk.

```bash
python3 verify.py
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build reciprocal-floor-series.tex
```

The verifier reproduces the five short-period rows of Table 1 and the eighteen parameter cells for the first lower interval. It uses exact fractions. The proof specifies why those finite calculations suffice at every later degree and for irrational parameters. The script also checks the coefficient obstructions by direct inversion at 490 rational slopes.

Two steps of the proof matter for interpreting the computation. After the finite comparison in Table 1, the induction returns to the true forcing, whose coefficients are bounded below. Section 5.3 compares the shifted recurrence to the coefficients of a reciprocal polynomial. This proves divergence at the positive boundary and supplies the step needed for the unique dominant pole. Theorem 5 gives the lower-family ratio asymptotic throughout the intervals, including irrational parameters.

## Related research

- Counting floor and ceiling jumps recursively gives a continued-fraction method for bivariate generating functions. A related investigation constructs four auxiliary nonnegative series (two at irrational slopes). A signed reciprocal still needs its own positivity argument. Sections 3–5 of the paper supply that argument here. [Bugeaud and Laurent on Hecke–Mahler series](https://arxiv.org/abs/2203.12901)
- A separate line of inquiry applies finite recurrences and generating functions to rare values in octal game 4.045 and to Grundy’s game. Eventual periodicity remains unresolved in that investigation. No game-theoretic result is used in the paper.
- Alsalem’s Proposition 3.22 applies to the finite exponential sums over the Beatty exponents in the first jump identity. It controls an integral over the unit circle. The coefficient and dominant-pole arguments in the paper take place inside the disk. [Alsalem’s preprint](https://arxiv.org/html/2612.03970v1)

The manuscript is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its contribution statement records the human floor-trick idea, Codex’s role in the proof and writing, and the scope of human review.
