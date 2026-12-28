# A contraction with one scalar parameter

**Candidate extension.** For $160\le N\lt100000$, $K\ge6$ and $D=N-K\ge26$, the three-probability comparison holds. This proof uses the exact integer certificate [large.py](large.py) over boxes, including the full continuum of channel parameters in this range. We use the [independent pair reduction](size.md), keeping its notation. It suffices to check (1) there. All three remaining multiplicities may be assumed to be between three and $1200000000$ by [the finite reduction](absolute.md#an-explicit-finite-reduction).

## One transition

For $0\lt r\le1$ and integer $j\ge0$ let

```math
S_r(j)=\frac{(1+r)^j-1}{r}.
```

Start with $S_1$ for a pair's final common count. Apply the other receivers in reverse order, replacing a function $F$ by

```math
(\mathcal T_i F)(j)=\mathbb E M_m(X) F(X)
```

where $m$ has its law $\pi_i$ and $X$ is the number of the current $j$ positions in its mask. This upper bounds the desired numerator for $A(j)$ in [the pair calculation](size.md#the-distribution-of-the-initial-intersection), since each maximum is evaluated on an intersection at least as large as the final one. The operator is positive.

For $K\le m\lt N$ and $1\le x\le m$ we have

```math
M_m(x)\le M_m(1)b_m^{x-1},\qquad b_m=\exp(1.27\cdot 2^{K-m}/(K-1)).
```

Indeed through $K$ the successive log increments are nondecreasing, and $\log M_m(K)\le 2^{K-m}\log(32/9)$ as in [the previous estimate](absolute.md#a-uniform-contraction). The maximum stays constant beyond $K$. We will use

```math
3m(b_m-1)\le\delta(N-m),
\qquad \delta=\begin{cases}0.066&K\le N/2,\\[0pt]0.154&K\gt N/2.\end{cases} \qquad (1)
```

To check this let $q=m-K$. Convexity bounds $b_m-1$ by $2^{-q}(b_K-1)$. Also $(m/K)D/(D-q)\le2^q$. For $q=1,2$ use $K\ge6,D\ge4$, and for $q\ge3$ use $(1+q/6)(1+q)\le2^q$ by induction. Finally $K(b_K-1)$ decreases with $K$, since both $K/(K-1)$ and $(e^x-1)/x$ at $x=1.27/(K-1)$ decrease. Its value at six is below $1.75$, and at eighty below $4/3$. For example sum through degree four and bound the remaining exponential terms by a geometric series with ratio $x/6$. Now $D\ge80$ in the first case and $D\ge26$ in the second.

For $\delta\le r\le1$, the pointwise bound on $M_m(x)$ gives

```math
M_m(x)S_r(x)
\le M_m(1)\sum_{d=1}^x\binom xd \big(r b_m+2(b_m-1)\big)^{d-1}.
```

This follows by expanding the difference of the powers with exponent $x$ of $b_m(1+r)$ and $b_m$ around one and bounding the resulting divided differences by powers of the sum of the two increments. The formula holds at zero with an empty sum. By (1) the coefficient base is at most $r-\delta+\delta N/m$.

Write $\alpha_i=\mathbb E_{\pi_i}(m M_m(1)/N)$. The expected value of $\binom Xd$ at fixed $m$ is $\binom jd$ times

```math
\frac mN \prod_{l=1}^{d-1}\frac{m-l}{N-l}
```

for $d\le m$, and zero otherwise. Expand $(r-\delta+\delta N/m)^{d-1}$. When $c$ copies of $N/m$ occur, cancel them against the last $c$ ratios, using $(N/m)(m-l)/(N-l)\le1$. The surviving product through $d-1-c$ can be taken zero if its length exceeds $m-1$. For $d\gt m$ we still have an upper bound since the left side vanishes.

The count law weighted by $m M_m(1)$ is stochastically below that weighted just by $m$, because $M_m(1)$ decreases. Under the latter law one specified position has been included. The remaining product averages to the conditional probability of $d-1-c$ more specified inclusions, at most $u_i^{d-1-c}$ by [the decreasing ratios calculation](discount.md#effects-of-the-other-receivers-on-a-pair). Thus

```math
\mathcal T_i S_r\le\alpha_i S_{\delta+(r-\delta)u_i},
\qquad
u_i\le\alpha_i\le 1-0.999(1-u_i).
```

For the last inequality use $m/(2^m-1)\le0.001(N-m)$. At $6\le m\le10$ use $N-m\ge150$, at $11\le m\le N-10$ use $N-m\ge10$, and for larger $m$ use $m\gt150$.

## Bound for a chosen pair

Let $P$ be the product of the upper bounds $1-0.999(1-u_i)$ over all other receivers. Iteration and monotonicity in $r$ show that $A(I)$ is bounded by $P G_r(I)$ with $r=\delta+(1-\delta)P$ and

```math
G_r(I)=\frac{S_r(I)}{2^I-1}
\le \min\left\{\left(\frac{2+r}3\right)^{I-1}, \frac{1+r}{2r}\left(\frac{1+r}2\right)^{I-1}\right\}.
```

The second bound uses $1-(1+r)^{-I}\le1-2^{-I}$. For the first, $G_r(1)=1$ and

```math
G_r(i+1)=\frac{(1+r)(2^i-1)G_r(i)+1}{2^{i+1}-1}.
```

The lower bound $G_r(i)\ge3/((1-r)2^i+1+2r)$ follows by induction from this recurrence. On clearing denominators the slack in the inductive step is $(1-r)(1+2r)(2^{i+1}-1)(2^i-1)$. The lower bound implies $G_r(i+1)\le(2+r)G_r(i)/3$. Hence both bounds can be used as decreasing majorants.

Apply [the two replacements](size.md) and (4) there, putting $w=v'_i v'_j$. We get

```math
\beta_{ij}\le P\min\left\{
(1-(1-r)w/3)^{N-1}, \frac{1+r}{2r}(1-(1-r)w/2)^{N-1}\right\}. \qquad (2)
```

## Certificate for the continuum

Order the three groups by nondecreasing $u_i$. For a chosen pair with $i\le j$ we upper bound the product over **other receivers** as follows. Use the upper endpoint for $u_i$ through group $i$, then the upper endpoint for $u_j$ through group $j$, and one subsequently. Cap each by $1-1/N$. In any group outside the pair take only three copies. A smaller number used in this bound increases $P$, hence increases the majorant $P G_r$ before applying (2).

[large.py](large.py) covers the two relevant multiplicities, the two marginal fractions and $N$ by boxes. Identical groups use a single count and marginal. For $K\gt N/2$ both marginals start at one half. The other case starts at zero. Endpoints of marginal boxes are dyadic with denominator $2^{22}$ and both children include the shared endpoint. All integral intervals split into adjacent integral intervals. The geometric mean used for some integer splits is rounded down by integer square root. The order and the cap may discard empty boxes. The order also raises the lower endpoint of the second marginal to that of the first and lowers the first upper endpoint to the second. The choice of splitting direction affects only runtime. A failed subdivision gives no certificate.

For clarity let $n,h$ be the lower and upper transmission endpoints. The upper product just defined is nondecreasing in $N$, and $(N-1)(1-P)$ is nondecreasing too. For the latter, extend $N$ to a real variable. Each factor is constant or $1-0.999/N$ on every smooth piece. The derivative of $N(1-P)$ is nonnegative because $NP'$ is at most the probability of exactly one failure for independent trials with these factors as success probabilities. This proves the assertion by continuity and multiplication by $1-1/N$.

Use $P(h)$ for the prefactor. With $r_0=\delta+(1-\delta)P(n)$, lower bound $(N-1)(1-r)w$ by $t=(n-1)(1-r_0)w_{\mathrm{low}}$. For $w_{\mathrm{low}}$ use (3) of [the pair estimate](size.md#a-scalar-estimate) at lower marginal endpoints, using $5/h$ for the first term and $n$ for the second. In (2) upper bound $(1+r)/(2r)$ by its value at $r_0$, and $(1-(1-r)w/c)^{N-1}$ by $(1-t/(ch))^h$ for $c=2,3$, since $(1-x/m)^m$ increases with $m\ge x$. All products used in upper bounds are rounded up at scale $10^{40}$ and lower bounds rounded down. Use upper multiplicities for the increasing prefactors in (1) of [the pair estimate](size.md) and lower multiplicities in $P$.

The following entries bound the six terms of that sum in thousandths. Each sum is below one after dividing by a thousand.

| Regime | First pair within a group | First and second | First and third | Within second | Second and third | Within third |
|---|---|---|---|---|---|---|
| $K\le N/2$ | 300 | 159 | 159 | 106 | 159 | 106 |
| $K\gt N/2$ | 130 | 195 | 195 | 130 | 195 | 130 |

This proves the stated extension. The box computation is a part of this proof. The structural reductions and the direction of rounding are hand arguments.
