# Proof and certificate audit · 8 December 2026

This review found no gap in the classification on $[1,2)$ or the two uniform ratio estimates in the [manuscript](reciprocal-floor-series.tex). The statements above two give examples and necessary conditions. They leave the full classification open in this work.

## First nonpositive coefficients

For $a_n=(-1)^nc_n$, the witnesses in the paper are also the first failures of strict positivity. In the upper range set $d=\lfloor1/(2-r)\rfloor$. In the lower range set $m=\lfloor(r-1)/(4-3r)\rfloor$ and $q=3m+1$.

| Parameter | First index | Value |
| --- | ---: | ---: |
| $1\le r<5/4$ | 3 | 0 |
| $5/4\le r<4/3$, $m\equiv0\pmod4$ | $q+2$ | 0 |
| $5/4\le r<4/3$, $m\equiv2\pmod4$ | $q+3$ | $-3$ |
| $4/3\le r<3/2$ | 2 | 0 |
| $3/2\le r<2$, odd $d$ | $d+1$ | $-1$ |

For the two short initial cases, direct inversion gives the positive prefixes $(1,2,1)$ and $(1,2)$. In an odd upper cell, the uncorrected coefficients from degree two are 4. The first correction subtracts 1 at $d$ and 5 at $d+1$. In an even lower cell the uncorrected coefficients from degree four repeat $3,3,1,1$ by residue modulo four. The first correction subtracts 1 at $q+2$ and 4 at $q+3$. When $m\equiv2\pmod4$ the former coefficient is still 2. No second jump reaches those indices.

## Infinite steps checked

1. **Endpoints.** Counting a level as soon as it is reached gives the ceiling in (3). Counting excess levels strictly below the argument gives the floor in (4). In the second reduction the exceptional index is $\lfloor kt\rfloor$ even when $kt$ is integral. Both parameter maps increase, so the left endpoints are included.
2. **Upper cells.** In an even cell, consecutive negative blocks start at least $d$ apart and have width two. At the positive zero $g$ of $1-z-z^d$, the geometric upper bound for $N(g)$ is strict. For zero fractional part there are no negative blocks. Otherwise some later floor exceeds one. This strictness matters at $d=2$.
3. **Long lower periods.** For $q\ge40$, the first possible negative block costs at most the amount used in the four initial bounds of Lemma 4. From $q+6$ through $2q+2$ each residue gains at least one every four steps. The last four indices receive at least nine gains even at $q=40$. Only the third jump can contribute a new negative block through $2q+21$. It costs at most four in each residue. From $2q+22$ the smallest delayed index is $q+18$.
4. **Short lower periods.** The majorant can have overlapping blocks. Its finite comparison is valid because the inverse of $G$ has nonnegative coefficients. After the certified window one must return to the actual forcing, bounded below by $-4$. At $q=4$ the corresponding bound is $-2$ and the seven final entries suffice. Half-open cells cover irrational parameters as well as their left endpoints.
5. **Poles.** The shifted recurrence dominates the coefficients of $1/G$ after a finite initial segment, so divergence at the positive boundary follows even if cancellation in the original quotient was a concern. The renewal series has consecutive positive degrees. Equality in the triangle inequality then singles out the positive root on its circle. Its derivative is positive, and the numerator is positive there. Removing this simple pole gives the exponential remainder.
6. **Uniform asymptotics.** With $p=d$ or $q$, the first omitted tail relative to the leading jump is bounded by $\rho^p/(1-\rho^p)$. The comparison roots give $\rho^p\to0$ uniformly. The zero equations then give $\rho^p=O(1-\rho)$. For $y=-p\log\rho$, the derivative of $y+\log y$ is at least one. Inverting introduces an error of order $(\log p)/p$ in $y$. The bounded displacement of $p$ in each cell preserves the stated error for the ratio.
7. **Larger integer parts.** The two anchor families have a positive numerator at their interior denominator root. Uniform convergence of the floor series and its derivative on a slightly larger compact disk gives a uniform remainder after pole subtraction. Right continuity fixes the finite prefix. The counterexample at $13/5$ rules out translation of the whole first upper interval.

## Independent arithmetic

The [original verifier](verify.py) uses the coefficient recurrence. The [second check](audit.py) instead multiplies truncated polynomials using

```math
(1-T)^{-1}=\prod_{j\ge0}(1+T^{2^j}),\qquad T(0)=0.
```

The finite product through exponent $2^j$ becomes $1-T^{2^{j+1}}$ after multiplication by $1-T$. This explains the stopping rule. Separate geometric factors retain all multiplicities of the majorant. The five final minima are $959/8$, $717/4$, $251$, $288$ and $739/2$. At $q=4$ the check constructs the Farey partition of order seven and evaluates at interior points, comparing the relevant floors to the included endpoints. The last seven minima are $2,4,4,4,6,7,6$.

A second comparison uses the rational jump formula (8) and multiplies the result by the original floor series with sign-adjusted argument. Through degree 100 every possible breakpoint has denominator at most 101. The Farey partition therefore checks the entire prefix on **3,144 half-open cells**. Of these, 2,010 have a first failure by degree 100. Passing a finite prefix does not establish positivity forever. The infinite inductions above do that work.

For comparison with [Tan’s revised paper](https://hexagonmath.org/2612.00290v2), the check also encloses the golden-ratio zero between the two specified rational test points. It computes the floors by integer square roots and bounds the omitted part of $(1+z)^2 F_r(-z)$ by $z^{121}/(1-z)$ at each point, using the second-difference bound of one. Both signs reproduce the 24-place enclosure. The degree-12 comparison at $21/13$ and $8/5$ and the endpoint cycle at $5/3$ through degree 100 also agree.

## Publication record

The [public Hexagon v1 source](https://hexagonmath.org/src/2612.00354v1) matched the [submitted commit](https://github.com/long-mathematics/reciprocal-floor-series/tree/4efbd8a449779110006cf55036b2781e2d7cf7ab) byte for byte after unpacking. Its file digest agrees with the [original receipt](submissions/2612.00354v1.json). The source-tree digest is the server's separate recorded value. The eight-page public PDF and submitted repository PDF had the same extracted words apart from the added Hexagon identifier.

The working revision credits [KoaOkano’s November proof](https://github.com/lefttosolve2/open-math-agents/blob/d110bfce22abf3ce17fc242b7173ac68d7136a90/proofs/oeis-a288233.lean#L84-L96) as acknowledged by [Tan’s v2](https://hexagonmath.org/2612.00290v2). The Lean statement and induction were inspected for scope. No Lean build is claimed. The corrected credit and direct verifier link do not change the classification or the finite tables.
