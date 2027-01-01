# Exact losses near every visible winner for at most one extra factor

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate from `4ce78d680d65694271cee11418ba7cfc8a0eabf3`. Use [the original direct table](../../../../TRANSFER.md#1-the-actual-table), with every probability mixture of masks and all pairs of a word and an original vertex. Graph distance below is in the polytope of **visible readings**.

**Yes, even at every prescribed radius of polynomial bit length.** Fix size $n$, integer $`R\ge0`$ and real $`\epsilon\gt0`$. There is a real body $Q$ with

```math
 a=\mathrm{xc}(Q)\le\mathrm{poly}(n,\log(R+2)),\qquad
 t\le\min_Y\mathrm{rank}_+(Y)\le t+1,\qquad
 t=\mathrm{rank}_+(T_Q)\le a.                                    \qquad (1)
```

Here the one comparison $Y$ must be nonnegative and lie between $`(1-\epsilon)S`$ and $`S=M+T_Q`$ on the whole continuum. It must equal $S$ for every zero-word column, every contact and every pair whose original vertex projects to a vertex within $R$ edges of **any** projected winner at the row. Include all ties. The cost bound is uniform over positive tolerances. We allow the dilation to depend on the tolerance.

One common row function, the minimum normalized nonzero word form, supplements the deficit dictionary. The key is to require many intermediate sign comparisons between each pair of word forms. An edge in the projected polytope can reverse at most one of their distinct intervening hyperplanes. The construction uses no invisible slot.

For $`R\ge1`$ the [deficit column criterion](cone.md) shows why a supplement is necessary when using only nonnegative combinations of deficit columns at polynomial cost. It leaves the gap of one in (1) for unrestricted rank. The [finite replay](replay.md) includes projected ties, duplicate images, nonvertices and adverse rows.

## The price space and the comparisons

Write $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$ and $`D=n(n+1)/2`$. Let $X$ be the convex hull of the pair incidence vectors of all masks, with price $`w\in X`$. The singleton frequencies are incident sums divided by $r-1$ and the coordinate sum is $`\binom r2`$. Thus each physical point $z$ has reading $`w^\top\pi z`$ under a fixed linear map $`\pi:\mathbb R^D\to\mathbb R^d`$. Negating the label-pair block and zeroing the remaining slots embeds any coefficient polytope with exactly its given readings. The pure price vectors span pair space by the [triangular mask array](../tp-check-contacts/review.md#how-one-vertex-sees-a-full-triangle). Hence taking the vector of **all** pure readings gives a linearly isomorphic image of the pair-space projection, preserving the graph.

By the [direct formula](../../../../../objective-mixtures/MODEL.md), for every word $x$ we have

```math
 L=r(r-1),\qquad M_x(w)=w^\top a_x\ge0,\qquad b_x=L a_x\in\mathbb Z^d.
```

Indeed $L$ clears both denominators above. The coefficients of $`b_x`$ have polynomial magnitude by the displayed objective there. Set $`N_x=\|b_x\|_1`$, $`B_0=\max_x N_x`$. Exclude identically zero forms only when normalizing. Define

```math
 u_x=b_x/N_x,\qquad \alpha_x=N_x/L,\qquad
 g(w)=\min_{y:N_y\gt0} w^\top u_y.                                \qquad (2)
```

Pair words alone make the set nonempty. For $`N_x\gt0`$ we have $`0\le\alpha_x g(w)\le M_x(w)`$. Proportional nonzero forms have identical normalizations since they are nonnegative on a spanning set. The minimum can be zero even though every form used is nonzero as a vector.

Use a polytope $H$ in pair space whose **full** vertex normal cones each give a constant weak sign to every integer form of $`\ell_1`$ norm at most

```math
 B=2(R+1)B_0^2 .
```

In particular we retain each $`b_x`$ and all

```math
 (R+1)N_y b_x \ \pm\ j N_x b_y,\qquad 1\le j\le R+1.             \qquad (3)
```

The latter have the signs of $`u_x\pm(j/(R+1))u_y`$ for nonzero forms. Only nonzero comparisons matter. On the interior of any vertex cone each such sign is strict.

**Input and charge.** Use [ESCAPE §3](../tp-escape/flags.md#3-a-polynomial-lift-refining-all-the-required-signs) at `0472b75f210815668f2ea2896af33010f7d6fefd` with this integer bound. Its cost $p$ is polynomial in $d$ and $`\log(2B)`$. See [CHECK](../tp-check-contacts/review.md#turning-comparisons-into-one-physical-body) at `53953758afc181a0f8088cba385858107269c6dc` for the input construction and [TUPLE §§3–5](../tp-tuple/tuple.md#3-geometry-needed-on-a-closed-cell) at `27815582f29028e04a66c9dc9cb876ceb2a97056` for the full-cone argument. We use the sign construction independently of any flag coloring.

To specify the domain of this input, the finite list in ESCAPE succeeds simultaneously on **all real vectors**. Its choice counts sign patterns of the graphs including endpoint tests, with failure probability at most $`1/4`$ per vector for a random graph. The count has logarithm polynomial in $d$ and $`\log(2B)`$. Each retained convex maximum costs two inequalities, and their support sum makes every signal linear on each normal cone. In a full vertex cone choose an interior point and a graph succeeding there. Endpoint identities persist on the cone by weak signs of the digit slacks. The nonnegative violation comparisons vanish throughout by linearity, as does the terminal norm. Thus the same integers apply through the last nonzero round, with update $`U'=qU-sv`$, $`s=\|U\|_\infty`$, $`q\ge1`$, $`\|U'\|_\infty\le s/(4B)`$. For an integer test $b$ the first nonzero $`b^\top v`$ determines the weak sign since $`|b^\top U'|\le s/4`$ and the earlier pairings merely scaled by positive integers. If there is no such round, termination implies zero. This uses no positive-price restriction. A refinement only on $X$ would leave a gap at vertices with no legal winning row.

We may add any other physical body $K$ to the embedding of $H$, paying $`p+\mathrm{xc}(K)`$ via a product lift. More generally use any physical realization $`Q_0`$ whose projection $`P=\pi Q_0`$ has the full sign property. In the sum example $`P=H+\pi K`$ has it because every vertex cone lies in a vertex cone of $H$. To see this, expose a vertex by a functional. Every decomposition uses maximizers, and each maximizing summand face must be a point. Those same points must maximize at every functional exposing a face containing the vertex. Arbitrary further refinements of this normal fan preserve the property.

## What a short visible path forces

Fix $`v\in\mathrm{vert}(P)`$. Let $`C_v=\{c:c^\top v=h_P(c)\}`$, and choose $`c_v`$ strictly exposing $v$. For a nonzero word form call the sign at $v$ positive or negative according to $`c_v^\top u_x`$. This choice is intrinsic to the vertex. Each cone has ambient interior by strict exposure, even for lower dimensional polytopes.

**Edge count.** If a retained form has opposite strict signs at two adjacent vertices, it vanishes throughout their common normal cone. That cone spans the hyperplane perpendicular to the edge. Indeed a functional exposing exactly the edge can be perturbed slightly within this hyperplane, preserving strict inequalities against the finite list of other vertices. Thus one projected edge reverses at most one member of any list of pairwise nonproportional forms. This argument needs no simplicity. Splitting the transition into extra edges or adding other walls cannot shorten the required count of sign reversals.

**Minimum lemma.** If $x$ has negative sign at $v$ and $v$ is within $R$ edges of any winner at $w$, then

```math
 w^\top u_x=g(w).                                                \qquad (4)
```

Otherwise take $y$ with $`w^\top u_x\gt w^\top u_y\ge0`$. The vectors are independent. Choose $`z=u_y`$ or $`z=-u_y`$ so $`c_v^\top z\le0`$. The $R+1$ forms

```math
 u_x+\frac{j}{R+1}z,\qquad j=1,\ldots,R+1,
```

are pairwise nonproportional, positive at $w$ and negative at $`c_v`$. Every winner's cone contains $w$, so every winner has strict positive interior signs on this whole list, even when $w$ lies on other walls. A path from **any** winner to $v$ takes at least $R+1$ edges by (3) and the edge count. This proves (4).

As a check on the need for intermediate comparisons, start with the unit square and nonnegative prices. At $`w=(1,0)`$ the vertex $`(0,1)`$ is adjacent to a winner. Its interior normals read the first coordinate negatively, yet the first coordinate of $w$ exceeds the second. Mere sign refinement of the two coordinates would fail (4).

## Paying every prescribed column

There is one number $`\gamma\ge1`$ such that for every vertex and nonzero word

```math
 \begin{array}{ll}
 v-a_x/\gamma\in P & \text{for a positive sign},\\[0pt]
 v+a_x/\gamma\in P & \text{for a negative sign}.
 \end{array}                                                     \qquad (5)
```

In the first case $`a_x`$ is nonnegative on $`C_v`$, which is defined by the inequalities $`c^\top(v-z)\ge0`$ for all vertices $z$. Hence $`a_x`$ is a nonnegative combination of $v-z$ by polyhedral duality. In the second case apply this to $`-a_x`$. Take $`\gamma`$ at least every coefficient sum in a fixed finite list of such representations. Equation (5) follows by convex combination. In particular, writing $`T_v(w)=h_P(w)-w^\top v`$ in undilated units, the negative sign implies $`M_x(w)\le\gamma T_v(w)`$ for every actual row.

Choose $`0\lt\delta\le\min(\epsilon,1/2)`$ and set $`Q=\lambda Q_0`$ with $`\lambda\ge\gamma/\delta`$. Graphs, cones and lift cost are unchanged up to scaling. For the column over a projected vertex $v$ use

```math
 Y_{x,v}=
 \begin{cases}
 \lambda T_v & N_x=0,\\[0pt]
 \lambda T_{v-a_x/\lambda} & \text{positive sign},\\[0pt]
 \lambda T_v+\alpha_x g & \text{negative sign}.
 \end{cases}                                                     \qquad (6)
```

The positive case uses a point of $P$ by (5) and pays $`\lambda T_v+M_x`$ exactly **on every row**. The negative case leaves

```math
 0\le S_{x,v}-Y_{x,v}=M_x-\alpha_xg
 \le M_x\le\gamma T_v\le\delta S_{x,v}.                          \qquad (7)
```

This is zero throughout the prescribed ball by (4), as well as wherever the vertex wins.

For **every original vertex** $q$ of $`Q_0`$, fix a convex representation of $`\pi q`$ in vertices of $P$. Interpolate (6) with those weights for every word. Both $S$ and the deficit are affine in that point at fixed row, so the bounds persist. At a contact all positive-weight constituents win. If the image is a vertex there is only that projected vertex in the representation. Every zero word still gives the precise original column at every row. This handles nonvertices, repeated projections and all coincident sums.

**Width.** Every point of $P$ is a convex combination of images of original vertices. Thus every deficit column in (6), after scaling, is a fixed convex combination of columns of $`T_Q`$. In matrix notation

```math
 T_Q=YJ,\qquad Y=T_Q A+g b^\top,\qquad A,J,b\ge0 .              \qquad (8)
```

Here $J$ selects zero-word columns, $A$ is column stochastic, and $b$ uses $`\alpha_x`$ only on negative signs before interpolation. These choices are independent of the row. Apply the first column map to any feasible comparison to get the lower bound in (1). Apply the second to **any refactorization** of the actual deficit matrix and add one outer product. Duality gives $`t\le\mathrm{xc}(P)\le a`$ by fixing a lift point for each projected column and pairing the slacks with optimal row multipliers. This costs inequalities only, allowing free equations, real coefficients, arbitrary affine images and unbounded fibers. For the witness take $K=0$ in the sum construction. This proves (1).

## Which losing values are still unpaid?

For each word separately, if a vertex wins anywhere at positive word loss, its sign there forces the positive case of (6) on **all rows**. In particular, a vertex winning at a full-support mixture has all its entries exact. This extends to an original vertex projecting to a nonvertex by the same positive-constituent rule. Any strict winner also wins at a full-support mixture by perturbation.

The stronger prescription covering every vertex that **ever** wins, including at a boundary tie, can fail for (6). Take the pair word reading $`w_{12}`$, so $`a_x=u_x=e_{12}`$. Choose a pure price $`w_0`$ with $`(w_0)_{12}=0`$. Some projected vertex $v$ wins at $`w_0`$ with negative sign for this word. Indeed take a sequence of generic ambient exposing directions with negative first pair coordinate tending to $`w_0`$. There are finitely many vertices, so one repeats along a subsequence. Its closed cone contains the limit. This uses arbitrary directions only to certify the graph and its signs. The tested rows are legal.

At a pure price $`w_1`$ containing labels 1 and 2 but missing 3, the pair word for 13 gives $`g(w_1)=0`$. The column over $v$ for the first word now misses exactly one by (7). An original vertex over $v$ exists by taking a vertex in its preimage face. Equation (4) places $v$ farther than $R$ from **every** winner there. This is a concrete separation of the two prescriptions for this comparison. It leaves the optimum under the stronger prescription open.

## What simultaneous placements can charge

Formula (8) applies to every row restriction and at arbitrary refitted widths. For instance, with an auxiliary nonnegative matrix $U$ and paired products,

```math
 \mathrm{rank}_+(T_Q\otimes U)\le\mathrm{rank}_+(Y\otimes U)
 \le\mathrm{rank}_+(T_Q\otimes U)+\mathrm{rank}_+(U).
```

Tensor the column maps with the identity and expand the last outer product. No free splitting of a factor is involved.

Take $`h=t+1`$. Prescribe any finite $`G(n)\ge1`$ before dilation and use $`\delta\le 1-2^{-1/G(n)}`$. After seeing the body, choose any number of finite placements $F$, cut weights $`\omega`$ and restrictions. For each comparison hold the placement and cut weights fixed. Freeze the exact entries required here at their actual values and write $`S[\tau]`$ for scaling the other entries by $`0\lt\tau\le1`$. Require order preservation in these remaining entries and $`F(S[\tau])\ge\tau^j F(S)`$. Positive polynomials may use the frozen entries freely, with at most $j$ other occurrences per monomial including repetitions. Then for the [placed price](../../../../TRANSFER.md#2-a-price-that-allows-different-cuts)

```math
 2^{-j/G(n)} F(S)\le F(Y)\le F(S),\qquad
 F_\omega(F(S))\le2^{j/G(n)}F_\omega(F(Y)).                     \qquad (9)
```

This follows from $`S[1-\delta]\le Y\le S`$. The supports coincide. At each cut any dominated mixture on the smaller output remains feasible on the larger. Each logarithmic loss rises by at most $`j/G(n)`$ at each **common law**. Average then optimize. Zero outputs are immediate. Thus an upper charge $`C(a+\mathrm{rank}_+(Z))^s`$ on admissible inputs gives at most $`C(2(a+h))^s`$ on the actual price when $`s\gt0,\ j/s\le G(n)`$. The same $Y$ applies simultaneously. The charge must include all operations in the placement.

For the [independent positive substitutions and crossing costs](../tp-cut/square.md#how-far-positive-placements-can-go) at `106f2317c4d09192dcb186216eaa5a22cbbb921b` no degree bound is needed. The ordinary dominated cover of $S$ costs at most $`h/(1-\delta)\le2h`$ by scaling weights of the terms of $Y$. Charge each crossing occurrence its cover cost and each copied index its alphabet size with exponent the total normalized weight of cuts separating its sites. This uses independent substitutions. The scaled cover need not obey the exact constraints, for which (9) uses the unscaled comparison. Bounds exploiting equations on remote losing columns or unrestricted degree per charge after dilation remain outside this inference. Compare [the sharp calibration](../tp-cut/powers.md#return-to-the-dilation) at `1022e030821e04b7907e0a6fd341c64205cc4124`.

If desired, take $K$ to include the [layers](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) and [deletion](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) opponents at `73eda8e451684e494278509b412b321342d633b1` and `af28ad3b023e1458a2a48d836fe4fc93dbe14f5e`. For these, dilate **only** the sign-refining summand by $`\lambda`$, leaving their exact payments at the proposed scales. At a projected sum vertex use its $H$ component for (5). Thus a translation in (5) scaled by $`\lambda`$ works directly in the sum, and the negative case gives $`M_x\le(\gamma/\lambda)T_Q`$. The sign cones still refine those of $H$. All preceding bounds apply. To pay entire rows on the union of the two proposed domains as well, partition by the first applicable opponent. Pay its word-plus-deficit table and the other two deficits, keeping (6) on the complement. Fixed vertex decompositions and zero padding cost at most the sum of the two proposed widths plus twice the sum of the three lift costs beyond (1). This extra union claim uses the earlier candidate payments for logarithmic moment rank including uniform segments, and the deletion families. The visible-ball statement uses neither. No count of optimizer changes is used.

The construction rules out a superpolynomial obstruction by this partial price or by the charged comparisons above. It leaves room above $`D\log D`$. Exact $`B(n)=\min_Q(\mathrm{xc}(Q)+\mathrm{rank}_+(S))`$ requires **every** remaining loss. Duality on a lift of $`C_n+Q`$ gives $`B(n)\le V(C_n)`$, with $V$ charging that full sum lift and the added body. There is no new upper bound for either minimum here.

## Sources, scope and replay

The [earlier CUT argument](../tp-cut-losers/proof.md) at `5b5fb803f40fba40ead830830a2787758abfab3d` separated physical edges by an unused coordinate. Projecting erased that separation. The [alignment report](../../reports/2027-01-01-175045-alignment.md) at `a11a073d0ab5b235fa28d62f8c8a97b77ebf0c94` already restores every zero-word column in that test by [TUPLE's column maps](../tp-tuple/deficits.md#move-one-column-at-a-time) at `e1468ae76746bdbe557650258361657781c45ad2`. Here both signs of a translation are useful. On the negative side, many comparisons force exact agreement with a **single minimum** within the visible distance budget. The remaining error is outside that budget. The [earlier visible traces](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `afe712a79fcef49b23a46c522943143dcc62852c` count projections on a fixed target edge wall with a different exact positive table.

Separation by hyperplanes is classical. Compare [Reiner and Roichman, v3, §2, Definition 2.1](https://arxiv.org/pdf/0906.4768v3#page=5) for the chamber graph. Our vertex cones can refine those chambers arbitrarily. We prove the needed one-edge bound directly. The [journal version](https://doi.org/10.1090/S0002-9947-2012-05719-9) has a different title and its numbering was not collated. The polynomial sign construction uses the established rational comparison input cited in ESCAPE and its review. No new external conjecture is assumed.

For attribution I checked the shared programs and combined history by normal cones, sign arrangements, zonotope distances and visible walls, including semantic search with a stale local shard warning. I searched the academic title index for chamber distances, zonotopes and tope graphs and checked public text. The index uses S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 with updates through 29 December and Crossref to arXiv of July 2026. Neither identifier of the chamber comparison yielded usable local citation or reference links. These checks do not settle priority.

[Walls.lean](Walls.lean) checks the count of distinct sign reversals, the ensuing two-form inequality (4), and the scalar charge in (7). For `Shared` on each edge take a common normal on which the two independent forms do not both vanish, possible by the spanning argument. The positive predicate records the strict interior signs. A reversal forces evaluation zero at this normal. For `shortPath` take $R+1$ different slopes from (3) and the signed second form in (4). In `price` use $`G=\alpha_xg`$ and the dilated scale for the argument named `L`. All three trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. The geometry, full-cone application of the prior input, factorization and placements are hand arguments. The CHECK of the input did not review this result.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-visible
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walls.lean")
```
