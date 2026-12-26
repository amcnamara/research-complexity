# Putting the masks inside polynomial witnesses

Use the [seed parameters](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md) at every sufficiently large length. Let $t$ be fixed. For each $`j\in[t]`$ take a disjoint list $`H_j`$ of size $`h_0=\Theta(k)`$ with Boolean tests $`J_x`$ on at most $`(\log m)^{O(1)}`$ positions $`D_x`$ excluding $x$. Suppose with probability at least $`\delta\gt0`$ over a product background $R$ all lists have passing fraction at least $`b\gt0`$. The constants must be independent of length. Use density small enough that the [row construction over a background](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) applies.

Fix any desired number $a$ of rows. Sample a sufficiently large **fixed** number $L$ of images of independent uniform polynomials of degree below $c$ and write $U$ for their union. Independently draw $R$ and a uniform invertible affine map $`\phi`$. Write $`R'=\phi(R),U'=\phi(U)`$. The two transformed objects have their original independent laws.

With probability bounded below by a positive constant we can restrict the seed inside $`[R',R'\cup U']`$ to an OR of $a$ disjoint conjunctions, each with a private point $`x_{ij}\in H_j`$ for every $j$, satisfying

```math
J_{x_{ij}}(R')=1,\qquad D_{x_{ij}}\cap U'=\varnothing. \qquad (5)
```

In particular the entire restriction fixes the tested positions as in $`R'`$. This matters because the conjunctions are chosen **after** the background is known.

## Hitting every large subset

For each list write $`I_{jy}(\phi)`$ and $`P_j(\phi)`$ as in [the incidence calculation](incidence.md), and put $`p=h_0/m`$. For a fixed $R$ let $`\mathcal A`$ be the event on maps that $`P_j(\phi)\ge bp`$ for all $j$. Averaging over $R$ gives $`\mathbb E_R\Pr_\phi[\mathcal A]\ge\delta`$. Thus for a set of backgrounds of probability at least $`\delta/2-o(1)`$,

```math
\Pr_\phi[\mathcal A]\ge\delta/2\quad\text{and (3) holds for every list.}
```

Fix any such background. For one polynomial with evaluations $`Y(i)`$, there is probability at least $`3/4`$ that **every** subset $K$ of its image of size at least $`k/3`$ satisfies

```math
\Pr_\phi[\mathcal A\ \text{and for each }j
   \text{ some } y\in K\text{ has } I_{jy}(\phi)=1]\ge\beta \qquad (6)
```

with $`\beta\gt0`$ uniform in the background. We give details modifying the [fixed-set proof](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/hits.md#independent-blocks-of-evaluations).

Use $`q=\lfloor k/r_0\rfloor`$ full blocks of $`r_0=\lfloor c/t\rfloor`$ evaluation indices. Any $t$ distinct blocks together are independent uniform samples. Let $`\lambda=1/8`$. For a set $A$ of indices put $`N_j(A)=\sum_{i\in A} I_{j,Y(i)}`$. With probability $`1-o(1)`$ every full count, for every map and list, is at most $`M=\lceil\ln m\rceil`$. Indeed the indicators are dominated by membership in the fixed list under the map, so $`t m^2\binom{k}{M}p^M=o(1)`$ since $`kp=O(1)`$ and $`M\le c`$.

For an ordered choice of $t$ distinct blocks and subsets $`A_j`$ of size at least $`\lambda r_0`$ in them, grow $W$ from $`[\mathcal A]`$ by successively multiplying by $`N_j(A_j)`$. At step $j$ consider only previous choices with

```math
0\le W\le M^{j-1},\qquad
\mu=\mathbb E_\phi W\ge(\delta/2)(b\lambda r_0p/4)^{j-1}.
```

Then $`\mathbb E_\phi W P_j\ge bp\mu`$, since $W$ vanishes outside $`\mathcal A`$. The fraction of field points satisfying $`\mathbb E_\phi W I_{jy}\lt bp\mu/2`$ is by (3) at most

```math
O(k^{-1/4})\, M^{2(j-1)}/(b^2\mu^2)=o(1), \qquad (7)
```

using $`r_0p=\Theta(1/\log k)`$. Denote a uniform upper bound tending to zero by $`e_k`$. Given the previous blocks, the chance the next block contains at least $`\lambda r_0/2`$ such bad indices is at most $`2^{r_0}e_k^{\lceil\lambda r_0/2\rceil}`$. Even summing over at most $`t q^t 2^{(t-1)r_0}`$ orders, steps and preceding subset choices gives $`o(1)`$. The bound on the maximum count is imposed only after this independent-block estimate. Thus every next eligible subset multiplies the mean by at least $`b\lambda r_0p/4`$.

For any such $K$ choose one index per value, forming $A$. At least $`q/8`$ blocks then have at least $`\lambda r_0`$ of these indices, since otherwise $`|A|\le q r_0/4+r_0\lt k/3`$ eventually. Summing the product estimate over at least $`(q/16)^t`$ ordered choices of dense blocks counts disjoint families of tuples. We obtain

```math
\mathbb E_\phi\left[[\mathcal A]\prod_j N_j(A)\right]
 \ge (\delta/2)(bq\lambda r_0p/64)^t\ge d_0\gt0.
```

The full counts over all $k$ indices have bounded $`2t`$-th moments averaged over $`Y,\phi`$ by grouping tuples by their number of distinct indices and using $`2t\le c`$, $`kp=O(1)`$. Hölder bounds the second moment of the product of the full counts by a constant $C$. With probability at least $`7/8`$ over $Y$ this moment over maps is at most $`8C`$. This also bounds the second moment for every subset. Cauchy–Schwarz gives (6) with $`\beta=d_0^2/(8C)`$ on an event of probability at least $`3/4`$.

## Common minimization, one map and unchanged pins

Take $L$ with $`\beta L/4\ge a`$. Conditional on any of the good backgrounds, at least half the rows have (6) with probability at least $`1/2`$ by Markov's inequality. Intersect with the event of probability $`1-o(1)`$ **unconditionally** from [the background construction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background). We still have probability at least $`\delta/4-o(1)`$. That construction uses the [polynomial overlap estimate](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md) to assign each qualifying support inside $`R\cup U`$ a unique row, then [minimizes one set retaining every row](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md#one-common-minimization) subject to retaining $R$. It gives private sets $`K_i`$ of at least $`k/3`$ positions each in their own images outside $R$. On the resulting interval the seed is exactly the OR of the events that $`K_i`$ is full.

Apply (6) to those sets. The expected number of successful rows under **one** map is at least $`\beta L/2`$, so the probability that at least $a$ succeed is at least $`\beta/4`$. Relabel everything by this map, which preserves the seed by postcomposition. Disable all other rows by deleting their private sets. The selected rows satisfy the first part of (5).

For the second part, a fixed pair of distinct positions belongs to $`U'`$ with probability at most $`(Lk/m)^2`$, by assigning evaluation arguments and using independence through order two. Thus the probability that any listed $x$ and any of its tested positions both lie in $`U'`$ is at most

```math
t h_0 (\log m)^{O(1)}(Lk/m)^2=o(1).
```

This last estimate is unconditional. It suffices because the rest of the construction succeeds with probability bounded below. This proves (5), for example with total success probability at least $`\kappa=\delta\beta/32`$ eventually.
