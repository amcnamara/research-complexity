# An exact bound from one projection per signed pair

Use the [source with every input counted](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md) from `sn-counted-inputs`. The sampling idea suggested in the assignment is to remove rare marks and keep enough slack to charge the others, simultaneously on a finite support at a fixed seed word. We will need only **one independent projection per sign and pair** in a block. The concentration takes place across the partners of a position.

## Setup and inputs to the bound

There are $N$ raw coordinates. Take $`1280\le\ell\le N/3`$ for the label length, and impose the [conditional comparison estimate (6)](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#order-with-one-arbitrary-side-fixed) with $`\rho\le1/2048`$. Write

```math
Q=\binom N2,\qquad
b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)},\qquad
\tau=e^{-\ell/256}.
```

Fix a seed word $x$ and one deterministic positive vector $T$ on the $N$ raw inputs. A **block** samples the following for each signed unordered pair independently. Draw a uniform $`\ell`$-element label outside that pair. Draw all the projection coins in [the prescribed distribution](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#random-projections). These choices specify constants and copies of seed bits and do not use $x$ or $T$. Apply the resulting projections at $x$ for this analysis.

* On the positive sign, mark endpoint $i$ if $`T_i(\lambda)=1`$ at the positive projection.
* On the negative sign, mark endpoint $i$ if $`T_i(\mu)=0`$ at the negative projection.

Count a signed pair as covered when it has at least one mark. Let $`C_+,C_-`$ count the covered pairs for the two signs. For this fixed $x,T$ we claim

```math
\Pr\left[C_++C_-\gt Q+\lfloor N^2/4\rfloor\right]
\le 2N^2\tau .
\qquad (1)
```

The threshold on the left is exactly $`2Qb_N`$. We will use the small probability on the right to choose good blocks. We never subtract it from a strict success margin.

## Slack before the draw

Fix a position $i$. Each sign has a total mark weight at $i$, the sum over its $`N-1`$ partners of the probability that $i$ is marked on that signed pair. Choose as minority sign one with total weight at most $`N/32`$. Call the other preferred. Make these choices for all positions using the true probabilities **before sampling the block**. Write $s$ for the number of partners for which the minority mark has probability strictly above $`\tau`$.

Here are the precise inputs from [the parent count (8)–(10)](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/coverage.md#a-charge-at-one-coordinate).

* A minority sign always exists.
* When $`s\gt0`$, on any fixed set of at least $`N/4`$ partners the expected number $M$ of **missing preferred marks at this position** satisfies

```math
M\ge \frac{15}{128}\min(\ell s/2,N).
\qquad (2)
```

For completeness, to obtain (2), treat the negative sign as the one whose probabilities define $s$, regardless of which is smaller. For each of those $s$ partners $k$, all but at most $`N/128`$ partners $j$ have some realized negative mark at $i$ on $`\{i,k\}`$ with $j$ in the label. Otherwise a marking label would have to avoid more than $`N/128-1`$ available positions and have probability at most $`e^{-\ell/256}`$ in total. By double counting, for all but $`N/64`$ partners $j$ there are at least $`s/2`$ such witnesses from distinct $k$.

At each such $j$, keep the witnessing partners up to a cap of $`\lceil8(N-2)/\ell\rceil`$. If $r$ remain, put $`z=\ell r/(N-2)`$. At a fresh positive test on $`\{i,j\}`$ the chance of missing all these $k$ in its label is at most $`e^{-z}`$. For each $k$, condition on including it. The fixed witnessing negative projection has zero signal at $i$. By the conditional comparison estimate and positivity, the fresh positive signal is one with probability at most $`\rho`$ given that inclusion. Thus the positive mark probability is at most $`e^{-z}+z\rho`$ by a union bound. Since $`z\le9`$, this leaves missing probability at least $`\min(z,1)/2`$. For instance use $`1-e^{-z}\ge(1-e^{-1})\min(z,1)`$. The comparison estimate works with a fixed witness of either sign, so the roles may be reversed.

If $`s\le N/64`$ the negative total in this calculation is at most $`s+N\tau\le N/32`$. Otherwise $`z\ge8`$, so the positive total is at most $`N/64+N(e^{-8}+9/2048)\lt N/32`$. This proves existence. Now orient the calculation with the chosen minority sign in the role of negative. At least $`15N/64`$ of the partners in any indicated set satisfy the estimate with $`z\ge\min(\ell s/(2N),8)`$. Summing gives (2). The fixed witnesses in this argument are used to bound probabilities only. They need not occur in the sampled block.


## A realized charge

Let $Z$ count the minority marks at $i$ in a random block. With failure probability at most $`(N-1)\tau`$, none occurs outside the $s$ partners above, so $`Z\le s`$. In addition $`\mathbb E Z\le N/32`$. The summands are independent across partners. Thus

```math
\begin{aligned}
\Pr[Z\gt3N/64]
&\le e^{-3N/256}\mathbb E e^{Z/4}\\[0pt]
&\le \exp(-3N/256+(e^{1/4}-1)N/32)\\[0pt]
&\le e^{-N/768}\le\tau .
\end{aligned}
\qquad (3)
```

For independent indicator variables with probabilities $`p_j`$ the exponential moment of their sum at $a$ is the product of $`1+p_j(e^a-1)`$, bounded by $`\exp((e^a-1)\sum_j p_j)`$. Here $`e^{1/4}\lt4/3`$ by the geometric series.

Let the opposite part consist of positions preferring the other sign. If it has at least $`N/4`$ members and $`s\gt0`$, let $Y$ be the number of missing preferred marks at $i$ against these partners. This set is fixed when sampling. By (2), $`\mathbb E Y=M\ge15\ell/256`$. The independent summands across these partners give

```math
\Pr[Y\lt M/2]\le e^{M/2}\mathbb E e^{-Y}
\le e^{-(1/2-e^{-1})M}\le e^{-M/8}\le\tau .
\qquad (4)
```

Indeed $`1/2-e^{-1}\gt1/8`$ and $`15/2048\gt1/256`$. Outside the three failure events we have

```math
Z\le\min(s,3N/64)
\le\frac{15}{256}\min(\ell s/2,N)
\le M/2\le Y.
\qquad (5)
```

For the middle comparison, when the minimum uses $`\ell s/2`$, use $`15\ell/512\ge1`$. When it uses $N$, use $`3/64\le15/256`$. For $`s=0`$ the first event alone ensures $`Z=0`$. If the opposite part is smaller than $`N/4`$ we use just the absolute bound $`Z\le3N/64`$.

## Summing the signed pairs

A union bound over all positions gives total failure at most $`N(N+1)\tau\le2N^2\tau`$. Dependence between the two endpoints is harmless. On the complementary event let $u,v$ be the sizes of the preferred parts. Credit each signed pair with a preferring endpoint one unit, giving $`Q+uv`$ units. On cross pairs subtract every missing mark of the unique preferring endpoint for that sign. Add all minority marks. This overcounts coverage, since only a minority mark can recover an omitted unit. This is the same [pointwise Boolean charge](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/Counts.lean) as in the parent.

If $`u,v\ge N/4`$, the additions are paid in full by the subtractions by (5), and $`uv\le\lfloor N^2/4\rfloor`$. Otherwise $`uv\le3N^2/16`$ and the additions are at most $`3N^2/64`$. Even without any subtraction the excess over $Q$ is then at most $`15N^2/64\le\lfloor N^2/4\rfloor`$ at these lengths. This proves (1).

For any predetermined list of $t$ vectors, a **single common block** therefore satisfies

```math
C_+(T,x)+C_-(T,x)\le 2Qb_N
\quad\text{for every vector in the list}
\qquad (6)
```

except with probability at most $`2tN^2\tau`$ at the fixed $x$. The preferred parts may depend on both $T$ and $x$. Neither appears in the sampling rule or the [positive decision circuit](decision.md).
