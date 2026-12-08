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
