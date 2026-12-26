# What a line majority can do to the actual seed answer

In the [earlier control](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/boundary.md#a-positive-vector-outside-the-direct-classification), the outside-plane conjunction forces the actual answer to reject every set of size $k$. That whole answer is a cheap positive control. Moreover a line majority AND a global count is not in general one unweighted threshold on a subset. In that example the [one-witness comparison](colors.md) is automatic since every witness has size at most $k$.

Here is a stronger stress test using **only** the newly allowed inputs. At every sufficiently large length there is a high word with exactly $s$ fixed ones at zero and positive preprocessing of size $`O(m^2)`$. Its actual seed answer $F$ has all the following properties.

* It depends essentially on **every** raw input. There are $`\Theta(m)`$ line majority slots. Each can be the pivotal slot of $h$ on realizable words.
* On $`\Theta(m)`$ raw points $x$, for **every** set $D$ of at most $`\delta k`$ other positions for a fixed $`\delta\gt0`$, there is a word $P$ containing $x$ and disjoint from $D$ with

```math
F(P)=1,\qquad F((P\setminus\{x\})\cup D)=0. \qquad (14)
```

* The answer $F$ itself requires superpolynomial positive size in $n$, and is incomparable with the source seed. The size statement concerns replacing the entire readout by an ordinary positive circuit. Only the data supplied **to** the physical leaf are charged in the ticket.

Thus neither fixed omissions, the earlier [order property](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/swap.md) for the whole answer, nor pricing that answer as one cheap signal is justified in general. For the order test, all but at most $`d^2`$ points of each block have $d$ later choices in each of the $d$ fixed orders. A plane point outside those exceptions exists with the allowed number of blocks. Choose distinct later points greedily and apply (14). This does not exclude every possible semantic factorization.

## Hardness with many positions available for lines

Use a small fixed $`u\gt0`$ and let $C$ be a product set of density $u$ in the **output** positions. Let $E$ be the set of essential variables of $`z\mapsto h(C\cup z)`$, so $`E\cap C=\varnothing`$. With probability $`1-o(1)`$,

```math
|C|\ge um/2,\qquad h(C)=0,\qquad |E|\ge m/4 . \qquad (15)
```

Indeed use [private set extraction with one row](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) over $C$. Its conditional success probability over an independent uniform polynomial image $Y$ is at least $`3/4`$ except on a set of masks of probability $`o(1)`$. Each success makes every one of at least $`k/3`$ private points in $Y$ essential, by deleting that point from the minimizing set. In particular $C$ loses. Conditional on such $C$,

```math
k/4\le\mathbb E_Y |Y\cap E|\le k |E|/m
```

by the union bound over evaluation arguments. Concentration gives the other size assertion. Require also that adding any single point to $C$ still loses. Failure has probability at most $`m^{c+1}u^{s-1}=o(1)`$ by a union bound over points and images, for sufficiently small $u$.

For each $`e\in E`$ choose a set $`T_e\subseteq E`$ of at most $k$ points containing $e$ with

```math
h(C\cup T_e)=1,\qquad h(C\cup(T_e\setminus\{e\}))=0. \qquad (16)
```

Take a pivotal pair and retain from the upper word just $C$ and the essential positions in one witnessing image. Deleting inessential bits never changes the answer with $C$ fixed. That image must use $e$. Every such set $`T_e`$ has at least two elements by the additional condition on $C$.

Take a prime $l$ between $`\alpha\sqrt m`$ and $`2\alpha\sqrt m`$ by Bertrand's postulate, with fixed $`\alpha\gt0`$ sufficiently small. Conditional on (15), choose a uniform $`l^2`$-subset $A$ of $E$. Off (15) put $`A=\varnothing`$. With probability $`1-o(1)`$ all sets $`T_e`$ from (16) meet $A$ in at most $`l/8`$ points. For $`b=\lceil l/8\rceil`$ the probability of at least $b$ hits for one set is bounded by

```math
\binom{k}{b}(4l^2/m)^b\le
(32\exp(1)kl/m)^b ,
```

exponentially small in $l$ for small $`\alpha`$. The pivotal sets are fixed before the draw.

For an independent mask $Z$ of density $u$, the probability of $`h(C\cup A\cup Z)=1`$ is at most

```math
m^c(2u+16\alpha^2)^s=o(1). \qquad (17)
```

Assign the points of each witnessing image to the three sets. Conditional on $C$, any given $j$ points are in $A$ with probability at most $`(4l^2/m)^j`$, even when $E$ depends on $C$. Use independence for the other two sets and sum. Choose $u$ small first, then $`\alpha`$ small enough for both estimates. Fix good $`C,A`$ with conditional probability over $Z$ tending to zero, possible by averaging.

Now $`z\mapsto h(C\cup A\cup z)`$ accepts the uniform image $Y$ with probability $`1-o(1)`$ by the expected $`O(1)`$ pair collisions. By [positive transfer (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) with one image and density $u$, it cannot have circuits of size $`n^a`$ for any fixed exponent $a$ at sufficiently large lengths. The conclusion is uniform over circuits for each exponent.

## An input assignment supporting all the pivotal contexts

Identify $`l^2`$ raw inputs with the points of the affine plane over $`\mathbb F_l`$. Use its $`l^2`$ nonvertical lines $`y=bx+c'`$ in bijection with $A$. Each supplies its majority at threshold $`(l+1)/2`$. Every point is on $l$ such lines, two distinct lines meet in at most one point, and a pair of different points lies on at most one line.

Write $`V=E\setminus A`$. Give each $`v\in V`$ one distinct off-plane input $`z_v`$. Split the remaining $`m-|E|\ge um/2`$ raw inputs into two nearly equal pools, each of size at least $`um/5`$ eventually. Let $`r=\lfloor\eta\sqrt m\rfloor`$ for a sufficiently small fixed $`\eta\gt0`$. Give $v$ a set $`G_v`$ of guards comprising $r$ distinct members of each pool. At position $v$ supply the single unweighted threshold

```math
[\,|P\cap(G_v\cup\{z_v\})|\ge r+1\,] . \qquad (18)
```

We can cover all guard inputs and simultaneously have

```math
\left|G_v\cap
\bigcup_{w\in (T_e\cap V)\setminus\{v\}}G_w\right|
\le r/2 \qquad (v\in V,\ e\in E). \qquad (19)
```

Choose the two uniform subsets independently for each $v$, independently across $v$. As $`|V|\ge m/5`$, the chance of missing a particular guard is at most $`\exp(-r/5)`$. For each pair in (19), expose all sets except $`G_v`$. In each pool the indicated union has fraction at most $`\lambda=5kr/(um)`$. For any $j$ specified draws among the $`2r`$ positions of $`G_v`$ the chance they all hit that union is at most $`\lambda^j`$, by sampling without replacement separately in each pool. The failure probability is at most $`4^r\lambda^{r/2}`$, summable over all pairs by choosing $`\eta`$ with $`4\sqrt\lambda\le 1/2`$ eventually. Fix such sets.

Use exactly $s$ constant ones in $C$. All other positions of $C$ receive a shared threshold on the whole raw input at level $`\min\{r+1,(l+1)/2\}`$. Give the remaining positions outside $`C\cup E`$ zero. Whenever **any** position of $E$ is active, all of $C$ is present. Otherwise the answer is zero since $`h(C)=0`$. Thus if $`Q(P)\subseteq E`$ is the set of active line and off-plane signals, the answer is precisely

```math
F(P)=h(C\cup Q(P)). \qquad (20)
```

In particular, fill the plane and first pool and empty the second pool. Each position of $V$ now reads its own bit. By ignoring positions outside $E$ after fixing $C$, (20) gives the hard restriction following (17). These are projection costs only. Each threshold on $d$ inputs can be built with $`O(d^2)`$ positive binary gates by the unary update for reaching level $j$ using either the old level $j$ or the new bit AND the old level $`j-1`$. The $`l^2`$ plane thresholds total $`O(l^4)`$, those on $V$ cost $`O(mr^2)`$ and the one shared threshold costs $`O(m^2)`$. Count each distinct gate once. No negations or threshold primitives are used.

## A replacement can fail in the answer

Take $`\delta\gt0`$ so small that $`\delta k\le\min(l/8,r/4)`$. Fix a plane point $x$ and a set $D$ as in (14). A line through $x$ avoiding $D$ exists, since each other plane point rules out at most one of the $l$ choices. Let $e$ be its label and $L$ the line.

* Activate all lines indexed by $`(T_e\cap A)\setminus\{e\}`$ by setting their points except those in $`D\cup\{x\}`$. Each still has a majority even after deleting $x$. At most $`l/8`$ points of $L$ are set. Add $x$ and enough further points of $L$ to reach its threshold exactly. Any line outside $`T_e`$ has at most $`l/8`$ points set by this construction and at most $`l/8+|D|`$ after the replacement. The line $L$ loses exactly one point.
* To activate each $`v\in T_e\cap V`$ use $`r+1`$ of its guards outside $D$. Leave all own bits $`z_v`$ off. By (19) each unwanted off-plane threshold sees at most $`r/2`$ inputs initially and at most $`r/2+|D|`$ after replacement.

We have $`Q(P)=T_e`$ and $`Q((P\setminus\{x\})\cup D)=T_e\setminus\{e\}`$, proving (14) by (16). As another signal is still active, the positions in $C$ also stay fixed. With $D$ empty the line can be prescribed in advance. This witnesses every line at the level of the actual answer.

For any off-plane input $x$ choose $`v\in V`$ whose support in (18) includes $x$, using coverage of the guards. For $`T_v`$ activate the prescribed plane lines by taking their union. Activate each required off-plane position other than $v$ by $`r+1`$ guards avoiding $x$. These use at most $`r/2`$ guards of $v$ by (19). Add $x$ and enough of the remaining support of $v$ to reach exactly $`r+1`$. Unwanted positions stay off by (19), since no own bit of an unwanted position is used. Removing $x$ now changes (20) by (16). This proves full dependence.

## Both sorts of errors occur

On a uniform input image $Y$, with probability $`1-o(1)`$ no set supporting a position of $E$ gets as many as $`\lceil\ln m\rceil`$ hits by the argument of [(11)](thresholds.md#only-exceptions-containing-a-selected-private-point-matter). Thus $`F(Y)=0`$ while $`h(Y)=1`$ with high probability.

Conversely a plane witness above with $`D=\varnothing`$ uses at most $`l^2+k(r+1)`$ inputs. Choose $`\alpha,\eta`$ initially so small this is at most $`um`$. Under a uniform permutation of the raw inputs the witness goes to a uniform set of that size. Its probability of winning under $h$ is at most $`m^c u^s=o(1)`$. Fix a permutation making it lose, and relabel all the raw supports of the preprocessing accordingly. All proved properties are unchanged, including the uniform image estimate, which holds for any fixed supports of these sizes. Hence this same high answer can accept a loser and reject a winner.

The construction survives a test that only asks whether the answer is hard, has full support and resists bounded replacements on many points. The [threshold proof](thresholds.md) instead finds comparisons at selected sparse witnesses in one common experiment.
