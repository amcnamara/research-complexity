# Separating a small cover from weight with bounded degrees

One heavy pair can occupy half the total weight and still occur on a random affine image of a $k$-set with probability of order $`1/m`$. Even the identity of its endpoints can matter. We will allow such pairs, an arbitrary tail of smaller pairs, and weights on the individual vertices at the same time.

Write a score on subsets of $`\mathbb F_m`$ as

```math
P(X)=a+\sum_{1\le |e|\le r} w_e[e\subseteq X],
\qquad a,w_e\ge0 . \qquad (1)
```

All coefficients are real. A threshold compares this score to a real quota. The assigned case has $`r=2`$. The estimates work for each fixed maximum size $r$. An empty product can be collected in $a$, and repeated monomials may be merged. We call an index set $e$ of positive weight an edge.

## A split at any prescribed scale

Fix an integer $`s_0\ge1`$. There exist a portion $`0\le d_e\le w_e`$ of each nonconstant weight and a set $A$ of at most $`r s_0`$ vertices from the edges such that, writing $`M=\sum_e d_e`$,

```math
\sum_{e\ni v} d_e\le M/s_0\quad\text{for every }v,
\qquad w_e\gt d_e\ \Longrightarrow\ e\cap A\ne\varnothing .
\qquad (2)
```

Here $`M=0`$ is allowed. This is a split of the score itself. No bits of the proposed supply circuit are exposed.

Fix the order of the edges. For a real parameter $`t\ge0`$, give every vertex capacity one. In order put mass $`z_e(t)`$ on edge $e$ equal to the minimum of $`tw_e`$ and the unused capacities at its vertices. Subtract this mass at every incident vertex. This is a greedy fractional matching with upper bounds on its edges. At the end every edge receiving strictly less than $`tw_e`$ meets a saturated vertex. The sum of the vertex loads is at most $r$ times the mass $`Z(t)=\sum_e z_e(t)`$.

If there are no edges use zero and the empty set. Otherwise let $`t_*`$ be the reciprocal of the smallest positive weight. There every request is at least one. Each edge meets a saturated vertex, since even a fully served edge consumes at least one unit at every endpoint. If $`Z(t_*)\lt s_0`$, use zero portions and the saturated vertices as $A$.

Otherwise $`Z(0)=0`$ and $Z$ is continuous by the finite sequence of minima and subtractions. Take any $`0\lt t\le t_*`$ with $`Z(t)=s_0`$. Use $`d_e=z_e(t)/t`$ and the saturated vertices as $A$. Then $`M=s_0/t`$, so all degrees are at most $`M/s_0`$, and all unassigned weight meets $A$. Both cases give the claimed cardinality. No monotonicity of $Z$ is needed. Make all choices deterministically, for example by taking the first such $t$ in the second case.

## Controlling the bounded degrees on an adaptive witness

Let $m$ be prime, $`k=\Theta(\sqrt m)`$, and $R$ a product set of sufficiently small fixed density $`0\lt\rho\lt1`$. We take one fresh uniform invertible affine map, writing $`E=W'`$ and $`R'`$ for the images of a set $W$ of size at most $k$ and of $R$. The choice of $W$ may use all earlier data including $R$. Fix the scores and their splits independently of that experiment.

Take

```math
\tau=\rho^r/4,\qquad \alpha=\tau/2,\qquad
D=\lceil16r\tau^{-2}\ln m\rceil,\qquad B(X)=\sum_e d_e[e\subseteq X] .
\qquad (3)
```

We use $B(X)$ only for this part of the score. Let $`s_0`$ be sufficiently large depending on $`\rho,r`$ and at most polylogarithmic in $m$. Then

```math
\Pr[B(E)\gt\tau M]=O_{\rho,r}(1/(m s_0)).
\qquad (4)
```

The estimate holds conditionally on all data before the affine map. It is immediate when $`M=0`$. Otherwise assign each $`d_e`$ to any one of its vertices. Order the resulting loads $`l_1\ge\cdots\ge l_m`$, set $`l_{m+1}=0`$ and let $`A_j`$ denote the first $j$ positions. By (2) we have $`l_1\le M/s_0`$ and

```math
B(E)\le\sum_{j=1}^m (l_j-l_{j+1})|E\cap A_j|,
\qquad \sum_{j=1}^m j(l_j-l_{j+1})=M .
\qquad (5)
```

Put $`q=\lfloor\alpha s_0\rfloor`$. The contribution below $q$ is at most $`q l_1\le\alpha M`$. If $`|E\cap A_j|\le\alpha j`$ for every $`j\ge q`$, the rest is at most $`\alpha M`$. Now apply [the rich prefix estimate (1)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/prefixes.md#a-rich-prefix-of-the-witness) to this one order with density parameter $`8\alpha=\rho^r`$ in that estimate. This parameter sets the prefix fraction there. The estimate is uniform for every fixed $W$ and uses no distributional assumption on the background.

Concretely a violation rounds up to a dyadic length $b$ between $q$ and $`2k/\alpha`$. The inverse affine maps are distinct lines through more than $`\alpha b/2`$ points of $`A_b\times W`$. The pair count gives $`N=O_\alpha(k^2)`$ lines. With shorter side $u$ and longer side $v$ one has $`uN=O_\alpha(k^3)=o(m^2)`$. For $`N^3\ge uv^2`$, [Stevens and de Zeeuw v4, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3) gives $`bN\ll_\alpha b^{3/4} k^{1/2} N^{3/4}+N`$. Absorb the last term for large $q$. Otherwise $`N\lt (uv^2)^{1/3}=O_\alpha((bk^2)^{1/3})`$. Both bounds give $`O_\alpha(k^2/b)`$ lines. Sum over the dyadic lengths and divide by $`m(m-1)`$, giving (4).

## Two ways to obtain the background contribution

The same $`\tau M`$ is a lower bound with a different probability guarantee. For $`s_0\ge D`$,

```math
\Pr[B(R')\lt \tau M]\le m^{-32}. \qquad (6)
```

At **any** scale there is an increasing test $J$ of at most $`rD`$ background bits in the support of $B$ with

```math
\Pr[J(R')=1]\ge2\tau,\qquad
\Pr[J(R')=1,\ B(R')\lt\tau M]\le m^{-32}.
\qquad (7)
```

Use the constant true test for $`M=0`$. Otherwise expose the vertices $C$ of degree greater than $`M/D`$ in the portion $d$. Their number is at most $`rD`$. Put

```math
\mu=\mathbb E[B(R')\mid R'\cap C]
=\sum_e d_e [e\cap C\subseteq R'] \rho^{|e\setminus C|}.
```

The relabelled background has the product law. Changing an unexposed bit affects the count by at most its weighted degree, and the sum of squared bounds is at most $`rM^2/D`$. Thus the probability of falling below $`\mu-\tau M`$ at each exposure is at most $`\exp(-2\tau^2 D/r)\le m^{-32}`$ by [bounded differences](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/density.md#two-background-bounds). If all degrees are small, $C$ is empty and $`\mu\ge\rho^r M=4\tau M`$, proving (6). For (7) test $`\mu\ge2\tau M`$. Its probability is at least $`2\tau`$ by $`0\le\mu\le M`$ and $`\mathbb E\mu\ge4\tau M`$. Unconditioning the uniform lower tail proves (7). This test is used for selecting deletions. No circuit implementing a conditional expectation is assumed.
