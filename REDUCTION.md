# Positive recursions for the floor and ceiling jumps

This companion note develops the continued-fraction reduction from the later floor-series discussion. It gives a way to compute the jump sequence in the [paper](reciprocal-floor-series.tex) and certify certain signed differences. The classification on $[1,2)$ has its own proof. The reduction alone does not classify parameters above two.

## Connecting the jumps to the reciprocal

Let $0<\theta<1$, put $f_n=\lfloor n\theta\rfloor$, $g_n=\lceil n\theta\rceil$, and set $d_n=f_{n+1}-f_n$, $e_n=g_{n+1}-g_n$. Define

```math
\begin{aligned}
U&=\sum_{n\ge0} X^nY^{f_{n+1}}, & V&=\sum_{n\ge0}X^nY^{g_{n+1}-1},\\[3pt]
Z&=\sum_{n\ge0} d_n X^nY^{f_n}, & W&=\sum_{n\ge0} e_{n+1} X^nY^{g_{n+1}}.
\end{aligned}
```

A subscript on a series denotes its slope. For an integer $M\ge1$, summing the increments of the floor in the definition of $F$ gives

```math
(1+z)^2 F_{M+\theta}(-z)=M+(1+z)Z_\theta(-z,1).
```

Specialization at $Y=1$ is valid here because each coefficient of $X^n$ is a polynomial in $Y$. For $Z$ its degree is at most $n$, so total degree $2N$ suffices for the first $N+1$ coefficients of the denominator. Substitution of $-z$ changes signs. A positive formula in $X,Y$ does not automatically prove positivity of the reciprocal in $z$.

## The four recursions

Put $a=\lfloor1/\theta\rfloor$, $\beta=1/\theta-a$, $p_a=1+X+\cdots+X^{a-1}$ and $p_0=0$. For $\beta>0$ use a prime to denote the corresponding series of slope $\beta$ evaluated at $(X^aY,X)$. Then

```math
\begin{aligned}
U_\theta&=p_a+X^aYp_a V'+X^{2a-1}Y W',\\[3pt]
V_\theta&=p_a+X^aYp_a U'+X^a Z',\\[3pt]
Z_\theta&=X^a V',\\[3pt]
W_\theta&=X^{a-1}Y U'.
\end{aligned}
```

**Proof.** Write $S=1+XU$, $T=1+XYV$ and $C=1+XW$. These are the series with terms $X^nY^{f_n}$, $X^nY^{g_n}$ and $e_n X^nY^{g_n}$, respectively. In the last identity use $e_0=1$.

The indices with floor $m$ begin at $\lceil m/\theta\rceil$ and end immediately before $\lceil(m+1)/\theta\rceil$. Their number is $a+e_m(\beta)$. The indices with ceiling $m+1$ begin just after $\lfloor m/\theta\rfloor$ and end at $\lfloor(m+1)/\theta\rfloor$. Their number is $a+d_m(\beta)$. Sum each block using $p_{a+1}=p_a+X^a$ to get

```math
S_\theta=p_a T'+X^a C',\qquad
T_\theta=1+XYp_a S'+X^{a+1}Y Z'.
```

Floor jumps occur at $\lceil m/\theta\rceil-1$ for $m\ge1$, with old value $m-1$. Ceiling jumps occur at $\lfloor m/\theta\rfloor$ for $m\ge0$, with old value $m$. Thus $XY Z_\theta=T'-1$ and $C_\theta=S'$. Substitution gives all four recursions, including rational ties.

## Terminal and irrational cases

At $\theta=1/a$ the floor blocks start at multiples of $a$ and the ceiling blocks after the initial zero start one index later. Summing the resulting geometric series gives

```math
(U,V,Z,W)_{1/a}
=\frac{(p_{a-1}+X^{a-1}Y,\ p_a,\ X^{a-1},\ X^{a-1}Y)}
{1-X^aY}.
```

This is the terminal step of the Euclidean algorithm for rational slopes. For irrational slopes, $g_n=f_n+1$ for all $n\ge1$. Hence $U=V$ and $XW=YZ$ since $d_0=0$. Using the rows for $V$ and $Z$ gives just two equations for $P=U$ and $Q=Z$.

```math
P_\theta=p_a+X^aYp_a P'+X^a Q',\qquad Q_\theta=X^a P'.
```

A monomial of exponents $(i,j)$ maps to exponents $(ai+j,i)$, so substitution never lowers total degree. Every term involving an inner series also gains at least $a$ degrees from its prefactor. After $N+1$ nonterminal steps, replacing the remaining series by zero is exact through total degree $N$. This also gives uniqueness for the infinite system by applying the degree estimate to a difference of solutions. No bound on the partial quotients is needed.

## A signed difference and an endpoint trap

Subtract $p_a+Xp_a W_\theta$ from the second row. The result is $X^a Z'$ at nonterminal slopes and zero at terminal slopes. Thus for every slope in the stated domain,

```math
V_\theta-p_a-Xp_aW_\theta\succeq 0,
```

where the order is coefficientwise. In contrast, $U_\theta-p_a-Yp_aZ_\theta$ equals $X^{2a-1}Y W'$ at nonterminal slopes and **equals** $-X^{a-1}$ at $\theta=1/a$. This is why rational endpoints require a separate formula.

## Polynomial weights

Use the Euler derivatives $D_X=X\partial_X$ and $D_Y=Y\partial_Y$. For $u=X^aY$ and $v=X$ the chain rule gives

```math
D_X^iD_Y^j H(u,v)=
\sum_{s=0}^i\binom{i}{s}a^s
(D_u^{s+j}D_v^{i-s}H)(u,v).
```

Each derivative preserves the degrees of surviving monomials. The product rule and the displayed formula preserve nonnegative transfer coefficients and the same degree gain. Through derivative order $d$ one needs $4\binom{d+2}{2}$ components, or half as many at irrational slopes. If this count is $m$, polynomial expressions of degree at most $k$ in the components use at most $\binom{m+k}{k}$ monomials. The recurrence is affine in the inner components, so substitution preserves that bound. Treat the constant monomial as forcing.

These are bounds on the number of expressions. The slope orbit may be infinite. A signed target still needs an identity exhibiting it as a nonnegative combination.

[Exact checks](check_reduction.py) compare both recursions to the defining series, including terminal slopes and the signed differences. The irrational tests use integer square roots for the positive roots of $\theta^2+a\theta=1$.

## Exact stopping and error estimates

The same proof works for a sequence of vector equations
$F_j=B_j+M_j(F_{j+1}\circ\Phi_j)$ of fixed dimension. Assume all entries of $B_j,M_j$ are nonnegative formal series, each entry of $M_j$ has zero constant term, and each substitution coordinate is a nonconstant monomial with nonnegative exponents. The transfer $L_j H=M_j(H\circ\Phi_j)$ raises the minimum total degree by at least one. In the expansion

```math
F_0=\sum_{k=0}^{N-1} L_0\cdots L_{k-1} B_k + L_0\cdots L_{N-1}F_N
```

the empty product is the identity. The partial sums increase coefficientwise. Each degree stabilizes, and the same construction starting at any level gives a solution. The remainder estimate applied to a difference proves uniqueness.

For our four streams the gain is at least the sum $A$ of the partial quotients used before cutting off the tail. Let $H^{[N]}$ denote any one of the four streams with the remaining vector set to zero after $N$ nonterminal steps. Each defining series has coefficients in $\lbrace 0,1\rbrace$. Its omitted coefficients therefore lie between zero and one and vanish below degree $A$. For $|X|,|Y|\le r<1$ this gives

```math
|H-H^{[N]}|\le \sum_{m\ge A}(m+1)r^m
=\frac{r^A((A+1)-Ar)}{(1-r)^2}.
```

The degree guarantee also applies after Euler differentiation. For derivative order $d$ one may multiply each summand by $m^d$ to bound the analytic error. For a rational slope one may instead finish at its exact terminal expression.

## Coefficients allowed in a positive representation

Allow coefficients built by sums and products from nonnegative rational polynomials and factors $(1-X^iY^j)^{-1}$ with $i,j\ge0$ and $i+j>0$. These expressions stay in the class under the monomial substitutions and Euler derivatives. For example,

```math
D_X(1-X^iY^j)^{-1}=iX^iY^j(1-X^iY^j)^{-2}.
```

An identity expressing a target as a polynomial of degree at most $k$ in the derivative components with these coefficients certifies coefficientwise nonnegativity. The bounds above still apply to the number of component monomials. The existence of such a representation for a general signed target is a separate question.

## Two direct identities before introducing carries

For any $t>0$, write $S_t=\sum_{n\ge0}X^nY^{\lfloor nt\rfloor}$ and $T_t=\sum_{n\ge0}X^nY^{\lceil nt\rceil}$. Removing an integer part $b=\lfloor t\rfloor$ substitutes $(XY^b,Y)$ into the corresponding series at $t-b$. For $0<\theta<1$,

```math
\begin{aligned}
(1-X)S_\theta(X,Y)&=1+(Y-1)\frac{T_{1/\theta}(Y,X)-1}{Y},\\[3pt]
(1-X)T_\theta(X,Y)&=1+(Y-1)X S_{1/\theta}(Y,X).
\end{aligned}
```

The floor first reaches level $m\ge1$ at $\lceil m/\theta\rceil$. The ceiling first reaches it at $1+\lfloor(m-1)/\theta\rfloor$. Each jump replaces $Y^{m-1}$ by $Y^m$, giving the displayed differences. The quotient by $Y$ is exact. This distinction also recovers all rational ties.

## A bounded offset for affine reductions

For an integer map $f(n)=\lfloor(an+b)/d\rfloor$, take $1\le a<d$, $|b|\le B$ and $K\ge\lceil B/(d-a)\rceil$. For each integer $|j|\le K$,

```math
f(n+j)-\lfloor an/d\rfloor=\left\lfloor\frac{(an\bmod d)+aj+b}{d}\right\rfloor\in[-K,K].
```

The numerator ranges from at least $-dK$ to at most $dK+d-1$. Taking the largest required $K$ works for a finite family of such maps. This bounds the offset around each unshifted quotient. It does not by itself bound the number of slope or intercept states in a continued-fraction reduction.

See [Progression approximations](PROGRESSIONS.md) for an obstruction to replacing these recursive formulas by bounded sums of arithmetic progressions.
