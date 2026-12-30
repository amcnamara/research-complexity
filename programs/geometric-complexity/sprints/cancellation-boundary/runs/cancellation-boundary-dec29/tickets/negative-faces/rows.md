# Many vertices on one fixed negative face

**Claim using a published input.** Fix $p\ge1$. For all sufficiently large $n$ there is a price $u$ with coefficients in $`\{-1,0\}`$ and a coordinate selector $\pi$ chosen before the pair, with the following property. For any nonempty real polytopes $`C_n+Q=R`$ and any lift of $R$ with $`b\le n^p`$ inequalities,

```math
\log_2|\mathrm{vert}(\pi F_Q(u))|
\ \ge\ \Omega_p\left(\frac{n^2}{\log\log n}\right).\qquad (3)
```

Here $`F_Q(u)`$ is the **whole** maximizing face. Binary secondary prices on this one projected face already require that many bits to index the different maximizing faces, or any list of points meeting them all. The same bound applies to distinct faces of $Q$ hit by a separate family of **ambient integer** prices with polynomially bounded entries. No small-lift assumption on $Q$ is used. In contrast, [the elementary bound](menus.md) uses entries of magnitude at most two and loses a factor of order $\log n$ from quadratic.

[Göös, Jain and Watson](https://arxiv.org/pdf/1604.07062#page=10) provide the local slack matrices. This claim is independent of the more recent preprint used in [the conditional strengthening](#conditional-strengthening). The proof first gives a general product estimate for local rows, including approximate contact.

## A row family resistant to cheap subfamilies

Let $H$ be a graph on $r\ge1$ labels. Use independent sets $S$ of $H$ as columns. Let $\mathcal W$ be any collection of distinct subsets $W$ of the labels with the same **valid** upper bound $B\ge0$ on $`|W\cap S|`$. The bound need not be tight. Fix $D\ge0$. Denote the nonnegative rank of the following table by $\rho\gt0$.

```math
M(W,S)=B+D-|W\cap S| .
```

There is a nonempty subfamily $\mathcal H$ such that for every $\mathcal A\subseteq\mathcal H$ of row rank at most $a$ in the nonnegative sense,

```math
\frac{|\mathcal A|}{|\mathcal H|}\le\frac{2ra}{\rho} .\qquad (4)
```

To see this let $K(U)$ be the nonnegative rank on rows $U$ and all columns, zero for the empty set. This function is monotone and subadditive by restricting factors and stacking row factorizations padded with zeros. Maximize $`K(U)^r/|U|`$ over nonempty subfamilies. Write $\mathcal H$ for any maximizer and $K=K(\mathcal H)$. Comparing with the entire family gives $K\ge\rho/2$ since there are at most $`2^r`$ rows. Put $`y=K(\mathcal H\setminus\mathcal A)/K`$ and $`f=|\mathcal A|/|\mathcal H|`$. Then $0\le y\le1$ and maximality gives $`y^r\le1-f`$, also true for empty remainder. Thus

```math
f\le 1-y^r\le r(1-y)\le ra/K .
```

This proves (4) without a direct product theorem for nonnegative rank. The set $\mathcal H$ is an existential witness for the counting proof. No method for finding it or computing ranks is assumed.

## A single face with many independent choices of row

Take $g,t\ge1$ with $gr+t\le n$. Use $g$ blocks of $r$ payload bits and $t$ selector bits, leaving the rest unused. Label the payload $`x_{ia}`$ and the selectors $`y_j`$. There are three kinds of conflicting pairs.

1. The two endpoints of any edge of $H$ within one payload block.
2. Any two payload bits from different blocks.
3. Any two different selector bits.

Let $u$ price each conflicting pair at $-1$ and all other entries at zero. Its maximum on the target is zero. The selector $\pi$ keeps just the $grt$ products $`x_{ia}y_j`$, indexed in $gt$ slots $(i,j)$ of length $r$. Then

```math
\pi F_{C_n}(u)=
\mathrm{conv}\bigcup_{i,j}\iota_{ij}\mathrm{STAB}(H) .\qquad (5)
```

Here $`\iota_{ij}`$ places one vector in that slot and zeros elsewhere. A surviving generator activates at most one block, in an independent set, and at most one selector. If either is absent the output vanishes. Conversely, choosing block $i$, set $S$ and selector $j$ gives exactly the desired embedded column. This is a free sum of copies with a shared zero. The projection can forget many tied completions.

Take on $Q,R$ the same maximizing face and projection, writing $`Q_*=\pi F_Q(u)`$, $`R_*=\pi F_R(u)`$. Equation (5) plus $`Q_*`$ equals $`R_*`$. This follows by nonnegativity and additivity of deficits. The lift of $`R_*`$ needs only one additional equation on the positive output and a coordinate readout, with no new inequality.

At a terminal price $w$ choose one binary indicator of a row $`W_{ij}\in\mathcal H`$ independently in each slot. The target support on (5) is at most $B$, since one maximizes over the union in (5). For fixed $`q\in Q_*`$ let $\mathcal L(q)$ be the menus on which $`h_{Q_*}(w)-w\cdot q\le D`$. Project this set onto a slot, getting a set $\mathcal A$ of rows there.

For each $W\in\mathcal A$ choose one menu realizing it. Lift the points $`\iota_{ij}\mathbf1_S+q`$ once per $S$ into the formulation of $`R_*`$. On this row the support slack is

```math
h_{\pi F_{C_n}(u)}(w)+h_{Q_*}(w)-w\cdot q-|W\cap S|.
```

It has nonnegative rank at most $b+1$ over all chosen rows and columns by affine Farkas. Add to each row the nonnegative difference between $B+D$ and its first three terms. This gives exactly the restriction of $M$ to $\mathcal A$, with rank at most $b+2$. In particular **the other slots may affect the support, yet they cannot affect this padded table**. A common upper bound and one additive correction per row suffice.

By (4) the uniform fraction covered in each projection is at most $`2r(b+2)/\rho`$. The probability of $\mathcal L(q)$ under the product of uniform laws is therefore at most that fraction raised to the power $gt$. Just as in [the elementary product argument](menus.md#projection-bound-and-product-count), a list of $J$ points that reaches defect at most $D$ on a fraction $\delta$ must satisfy

```math
J\ \ge\ \delta\left(\frac{\rho}{2r(b+2)}\right)^{gt} .\qquad (6)
```

Taking one point per distinct exposed face, or all vertices, permits $\delta=1$ even for $D=0$. A projected vertex comes from a vertex of the original exposed face. A face in an image pulls back to a face in that face, which is a face of $Q$. The same lower bound thus concerns the original $Q$.

## Ambient prices at a specified scale

There is also a direct version of (6) for $Q,R$ without exposing their faces. Use

```math
v=(n^2+1)u+\pi^\top w .
```

Every target word with a conflict scores strictly below zero, and the zero word is available. Thus all target winners are exactly the winners on (5) with their valid completions. The original version of each slot column, with $S$ in block $i$ and selector $j$, has score $`|W\cap S|`$. Repeat (6) with $q\in Q$, using $`h_Q(v)-v\cdot q`$ as defect. This argument uses no winning gap of $Q$. In particular we do **not** identify the maximizers of $v$ in $Q$ with the secondary face of $`F_Q(u)`$.

The conflict graph takes $g$ copies of $H$, at most $`\binom g2r^2`$ cross edges and $`\binom t2`$ selector edges, with one coefficient per edge. The price selector needs $grt$ copies. Given $H$ and the rows, all probes and projections cost $`O(n^2\log(2n))`$ indexed bits and polynomial printing time. Support values of arbitrary real polytopes, the desired list and the existential hard row set have no printing hypothesis. Equations for faces above are exact real equations. Choosing prices after a recoding requires paying for its transpose and any denominator clearing.


## Published input and choice of sizes

Use [Göös, Jain and Watson, Theorem 3 and Corollary 4](https://arxiv.org/pdf/1604.07062#page=8) and [§§4.3–4.4, inequality (2)](https://arxiv.org/pdf/1604.07062#page=10). Their proof gives more than a lower bound on the full independent-set polytope. For a parameter $s$ we can take a bounded-degree graph $H$ of order $`r=O(s\log(2s))`$, rows of **binary** weights with a common bound $B$, and

```math
\log_2 \rho\ge c s
```

for an absolute $c\gt0$ and sufficiently large $s$, with $D=0$. Specifically the bound in their equation (2) is the number of constraint cliques minus one. On the designated independent sets its slack is the matrix used in their communication lower bound. Adding all remaining independent-set columns cannot reduce its nonnegative rank. Duplicates among the binary rows may be dropped.

For the sizes, one may use [the earlier routing observation](../aggregate-ports/sparse.md#quantitative-regimes) at `2f62840508731f0164fc5c50ef87903676976cf5`. Here are the details ensuring enough orders are available. Use $2s+1$ input terminals of a power-of-two permutation network with $O(s)$ wires per level and $`O(\log s)`$ levels. Such a network recurses on two half-size networks with one switch per adjacent input pair and per adjacent output pair. Each permutation specifies a bipartite graph of degree two between these two switch banks. Alternate colors on the even cycles, sending each color through its own half. A switch routes either bijection and one switch suffices at size two. Represent switches by vertices and wires by edges, subdividing parallel edges if needed. Attach terminal leaves to the inputs. Join adjacent output leaves in pairs. Any partial pairing of terminals extends to a permutation sending the requested pairs onto disjoint output pairs, hence admits edge-disjoint paths. The resulting graph has bounded degree and $`O(s\log(2s))`$ edges, meeting the $s$-routability hypothesis of Theorem 3. Use an odd node labeling as there. The constant alphabet and their §4 reduction give this order bound for $H$ too. Any logarithmic loss in the communication argument is absorbed in $cs$.

For $`b\le n^p`$ choose $`s=\lceil C_p\log_2 n\rceil`$ with $`C_p`$ large enough that $`\log_2(2r(b+2))\le cs/2`$ for large $n$. Set $`t=\lfloor n/2\rfloor`$ and $`g=\lfloor(n-t)/r\rfloor`$. Then $`gt=\Omega(n^2/r)`$, and (6) gives (3) since $`s/r=\Omega(1/\log\log n)`$. The choice of graph and common face depends only on $n,p$. If one fixed family for **all** polynomial budgets is preferable, take $`s=\lceil(\log_2 n)^2\rceil`$. Then the same calculation works eventually for every fixed $p$.

## Conditional strengthening

Assume [Pelleriti and Pokutta, v1, Theorem B.1](https://arxiv.org/pdf/2612.35578v1#page=38) for factor two, called S1 in [the survey](../../../../../../SECOND-LOOK.md) at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6`. This is a preprint premise, including the asserted bounded degree and linear exponent. I checked the formulation statement and its hypotheses. I did not verify its proof or formalization.

For every large $r$ it supplies a bounded-degree graph $H$ for which the table on all binary weights has

```math
\mathrm{rank}_+\!\left[(2B(W)-|W\cap S|)_{W,S}\right]\ge 2^{c' r},
\qquad B(W)=\max_{S\text{ independent}} |W\cap S|
```

for some absolute $c'\gt0$. Indeed a factorization $UV$ of width $l$ gives a polyhedron in coordinates $x,z$ with $l$ inequalities $z\ge0$ and equations $`2B(W)-\mathbf1_W\cdot x=(Uz)_W`$ for all $W$. The point $`(\mathbf1_S,V_{\cdot S})`$ is feasible for every independent set, and the linear readings on $x$ obey the preprint's (B.1). This is just the rank implication for the lower bound.

By subadditivity on rows, one of at most $r$ positive integer levels $B$ has nonnegative rank at least $`2^{c'r}/r`$. The empty weight contributes zero. Also $`B=\Omega(r)`$. Indeed with degree at most $\Delta$ a greedy coloring in $\Delta+1$ colors gives $`|W|\le(\Delta+1)B`$. For a sufficiently small constant $\eta\gt0$, subsets of size at most $\eta r$ number at most $`2^{rH_2(\eta)}\lt 2^{c'r}/r`$ for large $r$. Such a level could not support the required rank. This is an existence proof by partition, with no procedure for identifying that level.

Take $`r=\lfloor n/2\rfloor`$, $g=1$, $t=n-r$ and apply (6) on that one level with $D=B$. For polynomial $b$, even at defect $`D=\Omega(n)`$ the log list size at any fixed positive success probability is $`\Omega(n^2)`$. This holds on a single fixed face and separately on the stated ambient prices. It extends the single stable-set translate test in [PROBES](../../../../../../PROBES.md) at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6` to separate weights for each selector. Nothing here requires constructing a cheap pair.

## Checks and proof boundary

Run `python3 -B rows.py`. The control uses the three edges of a path as payload, with the two conflicts between incident edges. Two copies and two selectors give 27 surviving words with 17 distinct projected images. All 2401 menus give the same ambient and restricted target winners, including 8244 ties counted with multiplicities. There are 625 menus below the common bound. The replay checks 48,020 padding identities with injected scalar errors and 7142 subset estimates using a toy subadditive cost. This does not compute nonnegative ranks.

[Rows.lean](Rows.lean) checks the power inequality, rank-ratio estimate given maximality and subadditivity, strict penalty and padding. Use [the Lean command](menus.md#costs-and-checks) with `Rows.lean`. The four axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The matrix inputs, choice of subfamily, polyhedral geometry and applications remain human arguments. These are author checks.
