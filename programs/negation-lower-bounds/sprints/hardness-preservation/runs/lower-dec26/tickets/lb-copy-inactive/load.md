# A common walk per path with linear total capacity

Use the [digit boxes and two graphs](walk.md). Consider $p$ vertex-disjoint paths, each of length at most $L$, with

```math
p/N\le J^{-20}.
\qquad (4)
```

In particular this includes **every** prescribed global system of $`m=\lfloor hJ^3/D_0\rfloor`$ paths on $t$ copies since $`m/(tn)=O_\delta(J^3/2^J)`$. For one copy the bound is a local sparsity assumption. Choose an orientation of each path and pad it at its last vertex by stays to length $L$.

For every path we will choose one word of $s$ walk instructions. Count visits to boxes in the following resources, separately for each box.

* At each prefix length $`i=0,\ldots,s`$ count first endpoints and last endpoints in two separate resources.
* For each position $`a=0,\ldots,L`$ count vertices at that position after the **whole** word. These are separate resources even if some positions coincide from padding.

We claim a choice with each prefix load at most $`C_i`$ and each position load at most $`C_*`$, where

```math
\begin{aligned}
C_i&=\left\lceil V\left(1024(i+1)^4\rho^{2i}+J^{-8}\right)\right\rceil,\\[0pt]
C_*&=\lceil V/J^6\rceil .
\end{aligned}
\qquad (5)
```

In particular $`C_{i-1}\le2C_i`$, $`C_s\le C_*`$ and $`\sum_{i=0}^s C_i\le2^{102}V`$ eventually. For the sum, use $`(i+1)^4\le24\binom{i+4}4`$ and $`1-\rho^2\ge2^{-16}`$. Also $`\rho^{2s}\le J^{-128}`$ by (1) and (2). Bounds are intentionally loose.

## Prices of the resources

Fix any nonnegative real price on each resource. For one type of visit let $y(x)$ denote the price of the box containing $x$. The $p$ starting points associated to that type are distinct, even at a padded position. For an $i$-step random word let $`Q_\epsilon(x)`$ be the largest possible price threshold met or exceeded with probability at least $`\epsilon`$ from $x$. The probability of paying strictly more is at most $`\epsilon`$.

For the set $A$ where $`y\ge u`$, let $`\alpha=|A|/|\Omega|`$. If $`\alpha\lt\epsilon/2`$, any start with $`Q_\epsilon(x)\ge u`$ has $`K^i1_A(x)-\alpha\ge\epsilon/2`$. By (2) the number of such starts is at most $`4\rho^{2i}|A|/\epsilon^2`$. If $`\alpha\ge\epsilon/2`$, use $`p\le 2(p/N)|A|/\epsilon`$. Integrating over positive thresholds, equivalently summing the gaps between consecutive price levels, gives

```math
\sum_{\text{starts }x} Q_\epsilon(x)
\le V\left(4\rho^{2i}/\epsilon^2+2(p/N)/\epsilon\right)
\sum_{\text{boxes }B} y(B).
\qquad (6)
```

Take $`\epsilon_i=1/(8(i+1)^2)`$ at both endpoints and $`1/(4(L+1))`$ for each position. The sum of these failure allowances for a path is less than one. So one word for that path pays at most its quantile on **every** visit, regardless of correlations between visits. The coefficient including $V$ in (6) is at most half the corresponding capacity in (5), eventually. For prefixes the first term inside the parentheses is $`256(i+1)^4\rho^{2i}`$ and the second at most $`16(s+1)^2 J^{-20}`$. For positions take $`i=s`$ with the new allowance and use $`L=O(J)`$.

For every price vector there is consequently a choice of words with total price at most the price of half the capacities. There is a fractional choice with **all** expected loads simultaneously at most half capacity. Indeed the convex hull of the finitely many joint load vectors plus the nonnegative orthant is closed. If it omitted the half-capacity vector, separation would give a price functional strictly smaller there than on the hull plus orthant. Its coefficients must be nonnegative. This contradicts the preceding price bound. Take the marginals on the separate path choices.

## From fractional to actual words

There are $`u=2(s+1)+L+1`$ incidences per choice. Start from those marginals, with nonnegative entries summing to one within each path. Freeze zero and one entries. Preserve every path sum and preserve every resource sum with more than $`2u`$ currently fractional entries. With $f$ fractional entries there are at most $`f/2`$ nontrivial path equations and strictly fewer than $`f/2`$ such resource equations when $`f\gt0`$. Thus a nonzero direction maintains the equations. Move until a further entry reaches zero or one and repeat.

When a resource first has at most $`2u`$ fractional entries its load can increase by at most $`2u`$ from then on, because each entry has coefficient zero or one and frozen entries never change. This covers resources small at the outset too. The minimum half capacity exceeds $`2u`$ eventually. This proves (5) with one deterministic word per path.

No union bound across all boxes is needed. In particular the number of copies can be much larger than an exponential in the box volume. Choices are made for path systems alone, with no knowledge of endpoint values or inactive sites.
