# When the two endpoints have to use the same selectors

**Signed · conditional theorem.** The individual inequalities in [the first comparison](cuts.md) allow two different selector origins to supply the endpoints of a pair. Enforcing an upper bound conditional on the selector gives a larger rank test on a single incident face. This applies in particular to the exact correlation face. It only concerns **actual continuations through specified further ties**. An arbitrary choice of one lift per vertex, used irrespective of the second price, need not obey the same test.

## A linear strengthening and a counterexample

Use the [same matching tests](product.md#the-contract), with $b$ selectors and $b$ labels on each of two sides. At a fixed primary price $w$ for a partial permutation $A$, retain every true winning word as a vertex of the exposed face. For a gradient $g$ on this face, write $`g_{iu}`$ for the coordinate of selector $i$ with payload label $u$, and $`g_{uv}`$ for a same-side pair. For each such pair require

```math
g_{uv}\le\sum_{i\in S}g_{iu}+\sum_{i\notin S}g_{iv}\qquad\text{for every selector subset }S.                       \qquad (1)
```

Equivalently $`g_{uv}\le\sum_i\min(g_{iu},g_{iv})`$ by choosing the cheaper entry independently at each selector. For this proof one needs (1) only on the prefix-to-target pairs below. It holds on the true face by linearity and the one-selector rule. It also holds if every incident gradient has one selector, gives that selector its payload singles and the other selectors zero payload readings, and obeys the individual upper pair inequalities. Fractional singles are allowed. More generally the bound permits fractional selector allocations.

**Separation.** Take two true winning words with different selectors, using their respective matched left sets and right sets $`\{u\}`$ and $`\{v\}`$. Average them, then change just the right pair $`g_{uv}`$ from zero to one half. The two singles are one half. All four individual bounds still hold for every pair on both sides and the projection omitting same-side pairs is **unchanged**. The right side of the minimum form of (1) is zero. Every primary test gives the modified point the same score as the unmodified average, since same-side prices vanish. As a geometric nonimplication one can append the point to the convex hull of the original words. It is outside that hull by (1) on this face, becomes a vertex, and all original binary vertices remain extreme by the unit box. This argument uses no support algorithm for that hull.

Conversely (1) does not impose the full face. With one selector and its matched left set, take the average over right subsets of three labels with equal independent inclusion probabilities, then set their three pair values to zero. All three singles are one half and (1) holds. The triangle disagreement test in [the cut comparison](cuts.md#the-established-fractional-control) rules out membership in the actual face. Thus even with the original joint projection the strengthening is strictly intermediate.

## Statement

Fix an exact all-real support graph with $G$ maxima and arbitrary signed affine reuse. Use its homogeneous limit first for globally bounded absolute error. At the price $w$, let $T$ be the set of tied physical gates. Fix a linear section $S$ of the full raw gradient map on its image, even after seeing the graph and $w$. For any two incident executions with gradient difference $x$, let $u$ be the corresponding backward coefficient difference after normalization, so the correction is $`u-Sx`$. We will measure the rank of a matrix of corrections restricted just to $T$.

Put $`p=\lfloor b/\log b\rfloor`$ using natural logs and $q=b-p$, for sufficiently large $b$. Below are $N$ independently chosen prefix lengths, each uniform in $`\{1,\ldots,p\}`$, with

```math
2(b-1)q-q\le N\le 2(b-1)q,\qquad N=(2-o(1))b^2 .
```

They specify a second price family at the primary face, and $`N+2\binom q2`$ comparison columns. Each is a difference of two genuine vertex gradients, or a signed sum of two such differences. Each column of corrections is defined by the same combination of actual coefficients minus $S$ on the resulting gradient difference. Write $r$ for the rank of these columns on $T$. Using separate columns for the two differences can only increase rank.

* If $`G=O(b^2\log b)`$, with probability tending to one **every** open realizing patch of the second family and every choice of compatible incident executions has $`r\ge(1-o(1))N`$.
* If for a constant fraction of choices some patch and executions give $`r\le(1-\epsilon)N`$ for fixed $`0\lt\epsilon\lt1`$, then

```math
G\ge b^{2+\epsilon/(1-\epsilon)-o(1)}.                                   \qquad (2)
```

In particular, collecting **all** such incident corrections at any primary matching price forces rank at least $`(2-o(1))b^2`$ at the counting budget, for **every** section. Different sections may have different exceptional arrays. No summation of this rank across prices is justified.

## Second prices on both sides

On each side partition the labels into $p$ prefix labels and $q$ target labels. Reserve one selector as a dummy. If it has a left match, include that match among the left prefix labels. At each selector on each side fix an ordering of the prefix labels. Put that selector's matched left label first on the left if it is a prefix label. Write $`S_i`$ for the singleton left match or the empty set. Use $k$ for a prefix label and $j$ for a target label on the same side. Each selector places $j$ after the first $`\lambda_{ij}`$ prefix labels. The side is implicit in the label.

* For the dummy take all right lengths zero. On the left take all lengths one if matched and zero otherwise.
* At a nondummy selector, fix the length of its matched left target to zero if present. All other lengths on both sides vary independently from one to $p$. These are the $N$ cells. At most $q$ cells are fixed by matches outside the dummy.

For each prefix-to-target pair use its own independent weight $`X_{kj}\in(1,2)`$. At this pair take the price on gradients

```math
X_{kj}\left(g_{kj}-\sum_{i:\ k\text{ before }j}g_{ij}-\sum_{i:\ j\text{ before }k}g_{ik}\right).
```

Sum over all such pairs on both sides. Denote the linear price map by $`W_\lambda X`$. Every term is nonpositive by (1). On a true one-selector word the loss occurs exactly when the later endpoint is included without the earlier one. Thus prefixes of the indicated orders have zero loss. Targets at the same length can use any fixed order.

For a variable right cell at selector $i$, take the two words just before and through the right target, keeping the left set $`S_i`$. That left singleton, if present, is a valid first element by construction. For a variable left cell, take the analogous increment with **all** rights included. The left prefix before a variable target already contains the matched label, if any. A matched target at length zero is first. These are true primary winners by [the parent characterization](../permutation-masks/local.md#1-a-tractable-binary-reference). All maximize the second price too.

At the dummy, choose any subset of right targets without right prefix labels and keep $`S_i`$ on the left. Or take any subset of left targets in addition to $`S_i`$ and keep all rights. All are primary and secondary winners. On either side take the four subsets empty, first target alone, second alone and both, with signs $+,-,-,+$. This supplies the **pure target-target coordinate** for every such pair. This is why no target-target dimension must be paid in the span bound.

## Restricting an arbitrary section

Differentiate the graph at $w$, routing all strict gates linearly and retaining exactly the tied labels $T$. The resulting graph computes the support of the primary exposed face. Further exposure in direction $`W_\lambda X`$, then toward one of the specified secondary vertices, gives actual incident full-dimensional executions of the original graph. Indeed use a sufficiently small step for the first perturbation and a still smaller one for the next. The finite strict inequalities persist, and the first-order circuit is exact locally. A generic last direction exposes the desired vertex and avoids every nonpersistent internal equality. Persistent equalities on a full-dimensional region can use either slot consistently.

Write $`\Lambda`$ for the raw gradient map of this derivative graph, and $P$ for coordinate projection of backward vectors to $T$. Normalizing first and substituting the fixed strict choices leaves exactly the same backward coefficients on the retained labels, by reverse substitution in the triangular recurrence. Thus for any of the specified differences $`\Lambda P u=x`$. Choose a linear right inverse $J$ of $`\Lambda`$ on its image, extended linearly to the ambient space. Define

```math
R=PS+J(I-\Lambda PS).
```

This is a section on the derivative image, and

```math
Pu-Rx=(I-J\Lambda)P(u-Sx).                                           \qquad (3)
```

The rank of the repaired corrections is bounded by $r$. This step is needed because projecting an optimized full section need not give a section after eliminating the strict gates. All maps are fixed before the second prices.

## Active span

Let $D'$ be a pair of prefix-by-target arrays, of total dimension $h=2pq$. Let $C$ be an array on the $N$ variable cells, and $Z$ an array on the two sets of target-target pairs. Define the linear embedding $`F(D',C,Z)`$ into full gradient coordinates as follows.

* Insert $D'$ and $Z$ on the two indicated types of within-side pairs.
* For a unit cell $`C_{ij}`$, insert the selector-target entry and the target singleton. Also insert its cross-side pairs with $`S_i`$ for a right increment and with **all rights** for a left increment. Extend by linearity.

This is independent of the lengths. Its image lies in the span of primary vertex differences, hence in the derivative raw image. For pure within-side pairs use four primary words with that pair of bits varied. On the left choose a selector matching neither bit, which exists for $`b\ge3`$, and keep all rights and its required left match. On the right use any selector and its matched left set. For a unit cell take the primary increment with no optional bits on its own side. Subtract any resulting pure within-side terms. A matched left target never occurs as a variable at its own selector.

Let $`M_\lambda`$ send the weights to their prefix sums at the variable cells. Then

```math
\langle F(D',C,Z),W_\lambda X\rangle=\langle D',X\rangle-\langle C,M_\lambda X\rangle .
```

A through-minus-before increment at cell $a$ is $`F(M_\lambda^\top e_a,e_a,Z_a)`$, where $`Z_a`$ consists of the earlier same-side targets paired with the added one. The dummy columns are $`F(0,0,e_l)`$.

Apply [the two-slot identity and span argument](../permutation-masks/sections.md#2-one-list-of-rows-that-must-span-many-graphs) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117` to the derivative graph. Here are the needed calculations. If its positive parts are $`v=[s]_+`$ with $`s=Lw'+Hv`$, then $`\Lambda=L^\top`$ and $H$ is strictly lower triangular. On an open weight patch with fixed record, write dots for variation in $X$. Set

```math
U=\begin{pmatrix}\dot v\\[0pt]\dot v-\dot s\end{pmatrix},\qquad B=\begin{pmatrix}H^\top-I\\[0pt]I\end{pmatrix},\qquad B^\top U=-L W_\lambda.
```

Take the first position at a strictly positive gap and the second at a strictly negative one, neither at persistent ties. These active positions support $U$. Any difference $Pu$ of backward coefficients of the compatible executions satisfies $`(BPu)_{\mathrm{active}}=0`$. This follows because a positive gate passes its entire incoming coefficient and a negative gate passes zero. It holds also for the four-word combinations.

Write the rows of $BRF$ as triples acting by
$`-\langle D'_v,D'\rangle+\langle C_v,C\rangle+\langle Z_v,Z\rangle`$. The list has at most $`2|T|`$ members. By $`\Lambda RF=F`$ and the identity above, the span of the active triples contains

```math
\{(X,M_\lambda X,0):X\in\mathbb R^h\}.
```

Evaluate those rows on all the prescribed columns. The resulting rank is at most $r$ by (3) and the active vanishing. The evaluation map on triples is

```math
(D',C,Z)\longmapsto\left(C-M_\lambda D'+(\langle Z,Z_a\rangle)_a,\ Z\right).
```

Its kernel is exactly the displayed graph. Thus the active span has dimension at most $h+r$. Its vertical space of $C$ with $`(0,C,0)`$ in the span has dimension at most $r$. Only the extra executions at the dummy remove all the $Z$ ambiguity here.

## Count and cost

For any integer $`r_0\ge0`$, the number of arrays admitting some choices with $`r\le r_0`$ is bounded by

```math
p^{r_0}\sum_{l=0}^{h+r_0}\binom{2|T|}{l}.                            \qquad (4)
```

Indeed choose a basis from the fixed list. For each resulting span, all differences of the possible maps $`M_\lambda`$ have image in its vertical space. Fix at most $`r_0`$ coordinates separating that space. At each such cell the row functional is specified by its prefix length, with at most $p$ choices. These readings determine the whole map, and the full map recovers every length. The argument allows arbitrary choices of patches and continuations before the basis is chosen.

There are $`p^N`$ arrays. For $`r_0\le(1-\epsilon)N`$ and $`G=O(b^2\log b)`$, the log of the sum in (4) is $`O(b^2\log\log b)`$, whereas the lost information is at least $`\epsilon N\log p`$. The exceptional fraction is $`\exp(-\Omega_\epsilon(b^2\log b))`$ for fixed $`\epsilon`$. One may take $`\epsilon=1/\sqrt{\log b}`$ for the asymptotic claim. If $`G\le b^{2+\delta}`$ instead with constant $`\delta\ge0`$, the sum costs at most $`((1-\epsilon)\delta+o(1))N\log b`$ in log by the binomial estimate, since $`h=o(N)`$. Positive constant coverage requires $`(1-\epsilon)\delta\ge\epsilon`$ in the limit. This proves (2) and even the corresponding conditional bound on $`|T|`$.

**Scope.** This strengthens [the earlier alternating-order estimate](../permutation-masks/sections.md#5-almost-full-rank-for-interleaved-orders) for the enlarged family of columns by retaining the two dummy calculations, using a small prefix group, and working on both sides under the selector inequalities. A fixed section is allowed to exploit all sharing. High correction rank can still fit in a large common kernel. The result gives no unconditional super-counting lower bound and the basic individual pair inequalities do not imply (1).

## Verification

[nested.py](nested.py) checks 7,580 arrays over all 209 four-label partial matchings, including exhaustive length assignments on three matchings. It checks 86,378 full-coordinate target increments, the two dummy four-word identities, the opposite-side conditions, distinguishability by cells in coordinate vertical spaces, and the fractional separation. [Nested.lean](Nested.lean) verifies the section repair identity, the kernel with the extra coordinates, distinguishing a map by vertical readings, and equivalence of the subset and minimum conditions. All four lemmas report `propext`, `Classical.choice` and `Quot.sound`. The incident realizations, gate substitution, coefficient identities and counting applications are hand arguments.
