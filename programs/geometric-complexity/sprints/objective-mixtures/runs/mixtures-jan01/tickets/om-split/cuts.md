# Cut ranks on inequalities paid across two mixtures

**SPLIT · candidate for [faces](../../../../../../OBLIGATIONS.md).** Choose the whole table first, with arbitrary negative body and factorizations as in [the model](../../../../MODEL.md). There are absolute $`c,\delta,\nu\gt0`$ such that for all large $n$ and $`b\lt2^{\delta n}`$ there are at least $`2^{\nu n}`$ anchor mixtures with pairwise disjoint sets of negative winners. The following applies to **every ordered pair** $`g\ne h`$ of these anchors, on both sides.

Mark a coordinate if it gets a positive multiplier at $h$ and is positive on some column of value zero at $g$. Write $`E_{gh}`$ for these coordinates. Thus a marked inequality actually pays on a column winning at the other mixture. Let $`I_g`$ be the union of supports of columns of value zero at $g$. For the admissible direction space $L$ on the side in question and its subspace $`L_{I_g}`$ supported there, the conclusion is

```math
 \begin{aligned}
 E_{gh}\cap E_{hg}&=\varnothing,\\[0pt]
 |E_{gh}|\, w(L)&\ge |E_{gh}|\,w(L_{I_g})
     \ge cD^2 .                                    \qquad (4)
 \end{aligned}
```

When $`|E_{gh}|\le D^2`$ we also prove $`|E_{gh}|w_{gh}\ge cD^2`$. This smaller width $`w_{gh}\le w(L_{I_g})`$ uses **only the marked leaves**, with the tree fixed before a further restriction. In particular each direction costs $`\Omega(D)`$ distinct coordinates, since $`w_{gh}\le |E_{gh}|`$. One can add the two counts in a pair. There is no sum over pairs. The [separate order test](orders.md) gives larger numbers of exclusive positive indices at counting cost but does not require those indices to carry this cut rank.

## Exact hypotheses and width

Use the [historical numerical assumptions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md#tables-and-spaces) at `37eca07c921aacacf8b7458c253a48b0ae2c019b`. A fixed finite nonempty $Z$ has nonnegative deficits with minimum zero, with affine differences over mixtures and quadratic pure differences. Use nonnegative factors with fixed columns for the positive entries $`G_\lambda(V)+T_\lambda(z)`$ and negative entries $`T_\lambda(z)`$. Allow any lengths $b,a$ respectively, with only the displayed cap on $b$. A side's $L$ contains all column differences, with row pairings affine on mixtures and quadratic on masks. The difference span always works. For actual lifts one may use all feasible slack directions since a zero slack and equation displacement gives a line, hence zero displacement in a bounded image. The support multipliers read minus the objective on output differences. These facts also follow directly for the [full table and transfer](orders.md#prices-losses-and-transfers) at `cf47aff1990803018b363831c81ca6c15104c773`. One can apply the negative conclusion to the positive factors at the common all-zero word, using their original coordinates. No choice of row coefficients, including after signed kernel changes, is excluded. The two sides are charged separately unless they literally use the same indices.

Fix $L$ on each side before the anchors. At each anchor **any** nonnegative multiplier representing the row with the prescribed reading on $L$ is allowed. For the difference span every multiplier representing the row qualifies. All winning columns are taken from the original table, even if other prices can change optimizers. Including additional words beyond the tested subset words is allowed provided the losses are affine, nonnegative and have the stated common winner, as in the model.

For a partition $`\mathcal B`$ of the coordinates of $U$ put
```math
 \kappa(U,\mathcal B)=\dim U-\sum_{J\in\mathcal B}\dim U_J.
```
Use $w$ for the minimum over ternary unrooted leaf trees of the largest two-part charge at an edge, zero with at most one leaf. For $`w_{gh}`$ take a tree on $`E=E_{gh}`$. Use mixtures obtained by moving from $g$ a sufficiently small positive distance toward any distribution on the designated masks of $h$ below. The distance may be arbitrarily small. For each resulting mixture $u$ let $`I_u`$ be the union of supports on its zero columns. Use the spaces

```math
                        U_u=\pi_E(L_{I_u}),                            \qquad (5)
```

where $`\pi_E`$ keeps just those coordinates. Take the maximum edge charge over all such $u$ and edges, then the minimum over trees. More precisely (4) holds for any positive upper limit on the step, reduced if necessary so losing negative columns at $g$ stay excluded. Nonnegative target losses keep every losing word excluded too. Thus $`I_u\subseteq I_g`$. For the abstract positive table a positive step can remove all target winners in the tested subtable, but only steps with selected tight words will be needed.

Shortening to a coordinate subset decreases the charge of a fixed cut, since in a separated sum supported there each summand already obeys the restriction. Projecting away coordinates also decreases the charge when deleting their leaves. The two-part charge equals the dimension of the intersection of the two spans of coordinate functionals on the space, and both spans shrink. Pruning and suppressing degree-two vertices on a tree now gives the first two inequalities in (4). **Shorten before projecting** in (5). A projected shortening need not be a shortening of the projection.

## Anchors and a common set of tests between each pair

Take $`m=8\lfloor r/64\rfloor`$, $`R=\lfloor m/32\rfloor`$. Use exponentially many subsets $`H_g\subseteq[m]`$ of size $`m/2`$ with $`|H_h\setminus H_g|\ge m/8`$ for distinct labels. Indeed each radius $`m/4`$ ball in binary Hamming distance contains at most $`3^{m/4}(1+1/3)^m=2^{(1-\Omega(1))m}`$ strings by weighting. Successive deletion in the middle layer, initially of size at least $`2^m/(m+1)`$, suffices. Thin to the desired small positive exponent.

Reserve a marker $`p_i`$ and five further labels $`l_i^0,l_i^1,d_i^0,d_i^1,e_i`$ per position. Take one side pin and $`m-1`$ side labels, and $r$ fillers. This uses $`7m+r\le3r`$ positions. Pad masks to size $r$ with an initial segment of the fillers. All tested words set the fillers to zero. Define

* $`P_g=\{p_i:i\in H_g\}`$ and $`F_g`$ the five further labels per position in $`H_g`$.
* Main masks of $g$ consist of one member of $`P_g`$ and any subset of $`F_g`$, padded. The size before padding is at most $`1+5m/2\le r`$.
* Side masks consist of the side pin and any subset of the side labels, padded.

Use a generic strictly positive distribution on the main and side masks for each anchor. To get disjoint winners first choose distinct generic regions on the side simplex by the [extra-mask argument](orders.md#making-the-negative-winners-incompatible), with $`d=m-1`$. The extra words need only select the side labels $Y$ and leave the pin off at this step. For small enough $`\delta`$ there are at least $`2^{(m-1)/2}`$ regions with pairwise disjoint minimizing lists. Move a short distance to full relative support on the corresponding main and side simplex. Strict gaps to all outsiders persist in a relatively open set. Finite intersections with the generic conditions below are possible there. Physical disjoint vertex lists mean disjoint exposed faces.

For $`g\ne h`$ choose $`p\in P_h\setminus P_g`$ and $`3R`$ labels in $`F_h\setminus F_g`$. Designate those main masks of $h$ consisting of $p$ and any $R$ of those labels, padded. The same fillers are used throughout. Any such choice works. Use words with side pin and $`P_g`$ on, arbitrary subset $V$ of the $`3R`$ chosen labels on, and everything else off. These words have exactly one hit on every mask at $g$. At a designated mask with chosen subset $B$ they have loss $`g_{\rm loss}(|B\cap V|)`$, where $`g_{\rm loss}(j)=(j-1)(j-2)/2`$.

For $`0\lt\epsilon\lt1`$ sufficiently small, the mixtures
```math
             (1-\epsilon)g+\epsilon\lambda,\qquad
           \lambda\text{ supported on the designated masks},           \qquad (6)
```
exclude every negative outsider at $g$ uniformly by the finite gaps and affine differences. On all the chosen words and all the negative winners of $g$ they give a smaller copy of the two tables after scaling both rows by $`1/\epsilon`$. Their column differences belong to $`L_{I_g}`$. Pairings on that space are still affine and quadratic on the smaller slice by the fixed fillers. The entire convex hull in (6) is essential.

## Why an unmarked direction is free of readings

For every coordinate set $J$ in either representation, consider the affine row pairings of a basis of $`L_J`$ on the full main and side simplex at $h$. If any is nonzero as a function there, avoid its zero hyperplane when choosing $h$. The union is finite even if the table has very many factors. Consequently if an entire $`L_J`$ reads zero at $h$, it reads zero everywhere on this simplex.

Write $`A_h`$ for the positive support of the actual multiplier at $h$. Take $`J=A_h^c`$. Its supported space reads zero at $h$, so all its readings on the designated masks vanish. For $`v\in L_{I_g}`$ the reading at $g$ is zero by contact. If also $`\pi_E v=0`$, then $v$ is supported on $`A_h^c`$ since $`E=I_g\cap A_h`$. Therefore the whole vector of pure readings from (6) vanishes. The argument works simultaneously for every support at $h$. A single direction orthogonal to a single price would not suffice.

In particular the smaller table's readings on $`L_{I_g}`$ factor linearly through $`\pi_E`$. On the subspace where this projection is supported in a part $`J\subseteq E`$ their dimension is at most $`|J|`$, regardless of the number of other coordinates. These are signed linear readings of differences. We have not obtained nonnegative row multipliers using only $E$.

## Rank on a further face

Here we use the [fixed-filler selection](../om-check/selection.md#a-sufficient-selection-statement) and [two rank arguments](../om-check/review.md#tree-cuts-and-the-first-selection) at `35531806184558a5130288d753485d23354ad962`. The independent review there covers the historical products only. The change here is the order of projection, the part sizes and the cost in (4).

Partition $E$ into at most $`R^5`$ parts of size at most $`H=\lfloor R^2/8\rfloor`$. Allow an empty part if $E$ is empty. Prescribe the spaces of pure readings from the preceding paragraph. Apply selection at $R$ with $`t=\lfloor R/2^{40}\rfloor`$. It gives tight tests, words indexed by all $`Y\subseteq[t]`$, and endpoints $`w_B`$ for all $`B\subseteq[t]`$. On those words the rescaled target losses are zero at the tight tests and $`g_{\rm loss}(|B\cap Y|)`$ at the endpoints. Any function in any prescribed space vanishing on the tight tests vanishes on the endpoints, which preserve quadratic dependence on $B$.

Take $u$ from (6) at a generic positive average of the tight tests. Negative ties persist on a relative neighborhood there, by avoiding all nonidentical pairwise equalities on this smaller simplex. Every target word winning at $u$ stays tight throughout that neighborhood by nonnegativity and averaging. Thus all row coefficients on $`I_u`$ vanish throughout it. For every $`v\in L_{I_u}`$ the affine reading vanishes on every tight test. Now take one short positive step from the average toward each endpoint, keeping all mixtures between the resulting tests. Strict gaps still exclude all negative outsiders at $u$. Denote the readings on the new tests by $P$.

On $`L_{I_u}`$, $P$ descends to (5). Any vector in (5) supported in just one part **lifts** to a vector in $`L_{I_u}`$ with projection supported there. Its pure readings belong to the corresponding prescribed space, hence vanish at every endpoint and give zero under $P$. Therefore

```math
                   \mathrm{rank}\,P\le \kappa(U_u,\mathcal B).
```

On the positive side, differences of the selected columns against the empty trace at any one tied negative point supply the singles and pair products on the full test cube by singleton and doubleton differences. The common scale is positive. The rank is at least $`t(t+1)/2`$.

On the negative side set $`R'=\lfloor t/3\rfloor`$, $`H'=\lfloor(R')^2/8\rfloor`$. If the rank were at most $`H'`$, all differences of negative columns tied at $u$ on the new tests would lie in one such space, even including constants. Restrict to $`R'`$-sets on the first $`3R'`$ positions, with the words zero on the remaining trace positions. Apply the same selection at $`R'`$ to that space. At a generic positive average of its tight tests all tied differences vanish on the individual tests, hence also at all second endpoints. By the finite strict gaps, one minimizing column therefore persists on a small step to **every** second endpoint. The twice-restricted words have zero loss at both anchors and yield a common positive multiple of the subset losses on $`\lfloor R'/2^{40}\rfloor`$ bits. The rectangle test gives $`b\ge(3/2)^{\lfloor R'/2^{40}\rfloor}`$, impossible for sufficiently small fixed $`\delta`$. This argument is valid when $a$ is arbitrarily large. The case of a negative copy at the all-zero word uses the same proof.

In either case $`\kappa(U_u,\mathcal B)=\Omega(D)`$. A one-part partition is impossible. If $`|E|\le D^2`$, cut any tree on those leaves into parts of size at most $H$ with at most $`2|E|/H`$ cuts by repeatedly pruning a deepest subtree with more than $`H/2`$ leaves while more than $H$ remain. The part count is eventually less than $`R^5`$. Apply the result to this partition. Each cut costs at most that tree's maximum edge charge on (5) by shortening monotonicity. This gives the stronger projected bound on minimizing over trees.

For $`|E|\gt D^2`$ we only claim the product with $`w(L_{I_g})`$. A zero value there contradicts the [checked zero-width argument](../om-check/review.md#width-zero-and-reducing-the-budget) applied to (6) on all its original coordinates. Indeed one may use $`L_{I_g}`$ for the smaller table with no projection. Its nonnegative factors have fixed columns supported in $`I_g`$, and its parameter is $R$ in place of $r$, still linear in $n$. Choose the exponent cap on $b$ correspondingly small. No cap on $a$ is required. Finally, for each $g$, $`A_g\cap I_g=\varnothing`$ by nonnegativity. This proves the disjointness in (4).

## Checks and limits

[Marked.lean](Marked.lean) proves four auxiliary statements. Given genericity on coordinate subspaces it kills the unmarked readings. It bounds the image dimension via the marked projection kernel and checks the passage from sums of projected local moves to zero reading. It proves disjointness from exact contacts. Lean 4.19.0 passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The combinatorial choice, geometry, second selection and tree estimates are hand proofs. No independent review of this extension or priority claim.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-split
node graph/github_math.cjs "$T/cuts.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Marked.lean"
)
```
