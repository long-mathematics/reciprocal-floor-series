# How many progressions can describe the jumps?

This research note concerns the exponent set in equation (4) of the [paper](reciprocal-floor-series.tex). It explains a limitation of one proposed way to simplify the [recursive description](REDUCTION.md). The arguments concern the raw jump indicator, before sign changes, multiplication by $1+z$, or inversion.

## An obstruction at irrational slopes

Fix irrational $0<\delta<1$. In the upper range of the paper, $\delta=2-r$. Write

```math
A_R=\{\lfloor j/\delta\rfloor:j\ge1\}\cap[1,R],\qquad e(x)=\exp(2\pi i x).
```

Suppose $P_i$ are finite arithmetic progressions in $[1,R]$ and $\epsilon_i\in\lbrace -1,1\rbrace$. If

```math
\left\|1_{A_R}-\sum_{i=1}^{m_R}\epsilon_i1_{P_i}\right\|_1=o(R),
```

then $m_R\to\infty$. If $`\lVert d\delta\rVert_{\mathbb R/\mathbb Z}\ge\kappa/d`$ for every positive integer $d$, then $`m_R\gg_{\delta,\kappa}\sqrt R`$. This includes quadratic irrationals.

**Proof.** Membership at $n\ge1$ means that $[n\delta,(n+1)\delta)$ contains an integer. By irrationality this is equivalent to $\lbrace n\delta\rbrace>1-\delta$. Equidistribution gives

```math
\frac1R\left|\sum_{n\in A_R}e(n\delta)\right|
\longrightarrow \left|\int_{1-\delta}^1 e(x)\,dx\right|
=\frac{\sin(\pi\delta)}{\pi}>0.
```

For a progression of step $d$, its sum at the same frequency has modulus at most

```math
\min\left(1+R/d,\ \frac{1}{2\|d\delta\|_{\mathbb R/\mathbb Z}}\right).
```

The second bound follows by summing a geometric progression. Uniformly in $d$ the minimum is $o(R)$, since the second term is bounded for $d\le D$ at fixed $D$, and the first is at most $1+R/D$ for $d>D$. First let $R$ grow and then let $D$ grow. With the stated Diophantine bound, splitting at $d=\sqrt R$ instead gives $O_\kappa(\sqrt R)$. The approximation error contributes only $o(R)$ to the sum. The triangle inequality now proves both claims.

For a quadratic irrational with integer quadratic polynomial $p$, the nearest integer $h$ to $d\delta$ gives $|p(h/d)|\ge d^{-2}$. Bounding $|p'|$ on $[0,1]$ and applying the mean value theorem gives the required lower bound.

## A sufficient condition from bounded variation

Here is a separate elementary application of the shifted rounding argument in [Alsalem, Lemma 2.20, p. 12](https://arxiv.org/pdf/2612.03970v1#page=12). It uses no inverse theorem. All norms are counting norms on the integers.

Let $a$ be finitely supported and integer-valued. Let $b_1,\ldots,b_s$ be finitely supported real sequences, $s\ge1$, and $q_j$ positive integers. Suppose

```math
\left\|a-\sum_j b_j\right\|_2^2\le\varepsilon,\qquad
V=\sum_j\sum_n|b_j(n)-b_j(n-q_j)|.
```

Put $J=\lceil4sV\rceil$ and $M=\lceil V/2+1\rceil$. There exists a signed sum $a'$ of at most $M3^J$ finite progression indicators with squared error at most $16\varepsilon$. Each step is the least common multiple of a nonempty subset of the $q_j$. In particular $\varepsilon<1/16$ forces equality.

**Proof.** Put $h=1/(4s)$ and use a uniform shift $u_j\in[0,h)$ for each sequence. Set $c_j(n)=h\lfloor(b_j(n)+u_j)/h\rfloor$. A pair of values $x,y$ rounds differently with probability at most $|x-y|/h$. Some choice of shifts therefore gives at most $J$ changes in total along the respective residue classes. Zero rounds to zero. Each maximal nonzero constant run starts at a change, so there are at most $J$ progression runs.

Round $\sum c_j$ to the nearest integer with a fixed tie rule to obtain $a'$. The rounding of the individual summands changes the sum by less than $1/4$. At an index with $D=|a-a'|\ge1$, the original error exceeds $D-3/4\ge D/4$. Squaring and summing proves the error bound.

Each $|b_j(n)|$ is bounded by half the variation of $b_j$ along its step, since its residue class starts and ends at zero. Thus $|a'|\le M$. View $a'$ as an integer function of the $l\le J$ run indicators. Set its value to zero on unrealized Boolean patterns. Its value on the empty pattern is zero. By inclusion-exclusion, the multilinear coefficient of a nonempty subset $S$ is a signed sum of $2^{|S|}$ values, hence bounded by $M2^{|S|}$. The sum of their absolute values is at most $M3^l$. Products of indicators correspond to intersections, which are empty or single progressions of the specified steps. Repeating an indicator with its coefficient's sign gives the claim.

**Consequence.** For $a=1_{A_R}$, uniformly bounded $s$ and $V$ cannot yield squared error $o(R)$. Otherwise truncate the resulting signed sum to $[1,R]$. Its integer error has absolute value bounded by its square, contradicting the first result. A fixed number of recursive series can therefore describe jumps that require unboundedly many progression pieces.
