# Wall rank under a rational change of directions

**Every cone-preserving pullback in the assignment gives a valid comparison bound.** It suffices that the *cone* of the images of the tight normals is the smaller cone. Some images can vanish. The rank has a geometric expression using only changes of tangent slopes within a wall and the departures of the two height readings from a fixed reference. These parts give a joint test for a deficit, even for comparisons with two indispensable inputs.

This is a candidate for [signed reuse](../../../../../../OBLIGATIONS.md) in the [exact apex model](../../../../SPRINT.md). It extends the [wall record argument](../../reports/wall-rank.md) at `7f71c903cfc97f875f0634547ac8c871c8c4bb04`. The growth of the minimum is open.

The [first separation](folding.md) gives an unbounded factor over ordinary deletion and slot bypasses. In the [reverse example](survival.md) every direct pullback retains a $`1-2^{-\Omega(k)}`$ fraction of the comparisons in value rank alone. This persists under [repeated projections with rank compression](survival.md#repeating-the-rank-test). Both examples are globally irredundant under bypasses and have full original record rank. Both exceed the minimum.

## Statement

Use $`p(z)`$ for the vector of bits and all distinct pair products and $`H_z=(1,-p(z))`$. The graph on $k$ positions is fixed on all real prices, with coordinates and zero free, binary addition and maximum, arbitrary depth, reuse and discarded wires. Slope polytopes use point inputs, Minkowski sums and hulls of unions. On every simple wall $`H_z\cdot w=0`$, $`H_{z'}\cdot w\gt0`$ for all other labels, remove proper cuts by equalities between vertices in any one wire. Coverage requires a physical maximum with a nonpoint exposed face throughout the remainder. There is no designated output or tolerance.

Take a full graph with $g$ maxima and $s$ total physical gates. Write $`M(k)`$ for the minimum of the first count, $`L(k)`$ for the minimum of the second. Let $`2\le n\le k`$, $`N=1+n(n+1)/2`$. Use one high center $c$ with $`H_z\cdot c\ge0`$ for every $z$, possibly zero. Put $`S=\{z:H_z\cdot c=0\}`$. Choose one rational linear map $T$ from the smaller prices to the original prices, satisfying

```math
 \mathrm{cone}\{T^\top H_z:z\in S\}
                 =\mathrm{cone}\{H_x:x\in\{0,1\}^n\}.                \qquad (1)
```

Expose every wire at $c$, bypass the $t$ strict maxima there, and apply $`T^\top`$ to the faces. This is the residual graph with linear inputs given by the rows of $T$. At a dense set of prices on each smaller simple wall, stack one column per wire consisting of its values and two scalar height readings per price. Use these rules for each of the two assignments.

* A raw row has its coefficient of smaller height as reading. The zero wire has zero. Add readings at sums.
* At a strict comparison take the larger input's reading. At a tie take any rational convex combination. Use a single reading of each physical wire at every use within one assignment.
* At every sample at least one wire must have different readings in the two assignments.

Such records exist, even with pure choices. Let $`\rho`$ be rational column rank modulo the smaller raw coordinate columns. Then

```math
                       M(n)\le\rho\le g-t.                            \qquad (2)
```

Using the linear input columns instead gives the same quotient. The smaller normals span by evaluating at the empty word, singletons and pairs. Hence (1) forces $T$ to have full column rank. In particular, (2) holds for any common rational change satisfying (1), with choices of witnesses allowed to vary across samples.

## Why a projected direction survives

Fix a simple smaller price $v$ for label $x$. Write $`H_x`$ as a nonnegative combination of the image normals. Each image is itself a nonnegative combination of smaller normals. Pair the identity with $v$. The only terms that can occur with positive total coefficient are copies of $`H_x`$. Comparing heights gives total coefficient one. Thus some $`z\in S`$ has

```math
                         T^\top H_z=\lambda H_x,\qquad \lambda\gt0.
```

At $`c+\epsilon Tv`$ for all sufficiently small positive $`\epsilon`$, all original gaps are nonnegative and $z$ remains tight. Approach this price on the full simple $z$ wall. To do so add a vanishing positive multiple of Hamming distance from $z$ to the full gaps, placing the constant in the height. Avoid the finitely many proper cuts on that wall. Finiteness gives one maximum and one pair of distinct vertices recurring along a subsequence. They still attain at the perturbed price, with difference $`dH_z`$ for some $`d\ne0`$.

The choice of $`\epsilon`$ can ensure that at *every* wire the exposure is the second exposure of its $c$ face in direction $`Tv`$, by finiteness of the vertex sets. The pair maps to two attaining points with height difference $`d\lambda\ne0`$. This is why choosing an arbitrary tight extension without checking its image could fail. Strict bypasses at $c$ pass the chosen child face, ties take the hull of the two faces, and sums add faces. The image of a nonpoint pair can lie on a wire that was bypassed. Positive height width descends through such identities and sums to a remaining maximum, since inputs are points. The two extreme exposed heights propagate by pure choices, consistently even on reconverging paths. This proves the record condition for every simple $v$.

For instance at the origin retain $n$ positions and an extra bit $b$. Set $`T^\top H_{(x,b)}=H_x+bU`$, where $U$ is any rational element of the smaller cone. This is linear in the original normal coordinates. A positive combination of all smaller normals gives interior images for $`b=1`$. For a zero image, use $`H_x+b(|x|-1)H_{\varnothing}`$ instead. The coefficient uses only a single bit and pair products. At $`b=1`$ the empty word maps to zero and all other images remain in the cone.

## Counting physical gates

In the record table keep each maximum column exactly when it is independent of the smaller raw columns and earlier retained columns. Addition and linear input columns introduce no new dimension. There are $`q=\rho`$ retained maxima. Express both inputs at each retained maximum as rational combinations of the smaller raw coordinates and earlier retained columns on the **whole** table. This includes all negative or nonintegral input coefficients from $T$. A single expression is used at all samples for values and for both readings.

For clarity, the [signed realization](../../reports/wall-rank.md#eliminating-dependent-columns) applies verbatim to those expressions. Give each retained variable a pair with difference equal to a positive integer scale times that variable. Start the smaller raw coordinates at scale one with second slot zero. Use a common positive scale for both inputs of a retained maximum, clearing denominators including earlier scales. Use binary additions, doublings and swaps of slot references for negative coefficients. Output the pair

```math
             \left(\max(u^++v^-,v^++u^-),\ u^-+v^-\right).
```

The two cross sums, second-slot addition and single maximum are paid, once per retained comparison. No signed source or multiplication gate is free. The construction need not preserve the old functions away from the samples.

Values agree by induction after dividing the slot differences by scale. If every physical maximum of this new graph had zero exposed height width at a sample, every wire would have a unique exposed height there. At a tie the attaining cross sums would have the same exposed height. Subtracting the common second-slot height gives identical input readings, even for mixed assignments. At a strict choice the chosen cross sum fixes the output reading as well. Induction forces both assignments to agree on the retained columns and hence on all columns. This contradicts the record requirement. Positive width on some physical maximum is closed, by finiteness and closedness for each attaining pair. Thus density covers all simple prices, including every generic price for the new graph, proving (2).

Put $`p=N+q`$. With arbitrary rational mixtures, let $B$ bound the bit lengths of the numerators and common denominators for the two expressions per step. Running products of the step denominators give scales and multiplier bit lengths $`O(qB)`$. The graph has exactly $q$ physical maxima and $`O(q^2pB)`$ additions. This uses $`q\ge1`$, forced by (2). There is no uniform denominator assumption on mixtures.

For pure choices a bound independent of sample precision is available. Write $`T=A/D`$ with common positive integer denominator and integer entries of $A$ and $D$ of bit length at most $`\tau`$. Complete each sample twice by its attaining choices. The corresponding formal slopes have denominator dividing $D$ and numerators of bit length $`O(s+\tau+\log(2+k))`$, by repeated sums. Group samples on each wall by both choices and discard groups contained in proper linear subspaces of that wall hyperplane. Only finitely many groups occur and density persists. In the remaining groups a table relation holds exactly when it holds on the formal slope vectors for both choices. Indeed values give the relation on the entire wall hyperplane and the height reading tests the missing direction. This can only lower rank. Use $q$ and $p$ for the resulting counts. Clearing $D$ also for the smaller raw rows, a nonsingular minor for each expression gives

```math
       B=O\big(p(s+\tau+\log(2+k+p))\big).
```

This follows by the determinant expansion including the right-hand side. Hence total cost is $`O(q^2p^2(s+\tau+\log(2+k+p)))`$. These addition estimates give no fractional saving in $L$.

## A local test for the exact rank

Index columns by the $`g-t`$ residual maxima. Write $F$ for their vector of actual values. Subdivide each simple smaller wall into cells of common linearity. Use a finite rational subdivision, for instance from all within-wire slope equalities that cut the wall properly. For each adjacent pair of top cells **inside one wall**, the change of tangent linear forms of $F$ across their common facet has the form $`j\ell`$. Here $`\ell`$ is a nonzero rational defining form in the wall hyperplane, and $j$ is a rational column of coefficients, one per maximum. This follows from continuity. Use the span $J$ of all these $j$ over all walls, in the space indexed by physical maxima. Refinement and the choice of scale for $`\ell`$ do not affect the span.

For an anchor take two distinct walls $0,1$ with normals $`H_0,H_1`$. Choose rational vectors $`u_i\in H_i^\perp`$ with $`u_0+u_1=e`$, the smaller height direction. The two distinct hyperplanes sum to the whole price space. Take one top cell on each of these walls and apply its tangent linear map $`D_i`$ to $`u_i`$. Put $`b=D_0u_0+D_1u_1`$. Use linear extensions **within** each hyperplane, so these vectors need not be actual prices of the chosen cells. For each recorded height vector $h$ across the residual maxima, include $`h-b`$ in a second list. Then

```math
        \rho=\dim_{\mathbb Q}\left(J+
              \mathop{\mathrm{span}}\nolimits_{\mathbb Q}
                      \{h-b:\text{both readings at every sample}\}\right).
                                                                      \qquad (3)
```

To prove this, a rational combination of columns equal in values to a raw form on a dense sample is equal there on all simple walls by continuity. It annihilates every tangent change. Conversely a combination killing $J$ has one linear restriction on each wall, since the top cells of a convex relatively open wall are connected by facet steps. For the latter fact join two interior points by a path inside the wall avoiding codimension at least two in the finite subdivision.

These linear forms glue to a **single** ambient linear form. Every pair of distinct labels $x,y$ has a relatively open joint contact in $`H_x^\perp\cap H_y^\perp`$. Use as gaps the product of Hamming distances from the two labels, a legal quadratic on bits. This joint contact lies in both closures, by a small additional penalty against one of the two. Thus ambient extensions of the two forms differ by an element of $`\mathrm{span}(H_x,H_y)`$. Adjust by the normals to make the first two extensions agree. Every third extension differs from this common one by a vector in both $`\mathrm{span}(H_0,H_x)`$ and $`\mathrm{span}(H_1,H_x)`$. Three distinct normals are independent since their singleton projections are three distinct cube points and no three are collinear. The difference is therefore a multiple of $`H_x`$, as needed. Everything can be done over the rationals.

The height of that unique raw form is the same combination applied to $b$. Agreement on both readings is precisely annihilation of all $`h-b`$. This proves (3) by taking codimensions. In particular the contribution beyond tangent changes is only the dimension of the anchored readings **modulo** $J$. It cannot be dropped. A comparison with a flat restriction to each wall can still supply a nonzero exposed height width.

## Required saving

Suppose for one graph with $`g=M(k)`$ there are a common center, a rational map satisfying (1), admissible records and a rational space of dimension $d$ containing all the vectors in (3). Then $`M(n)\le d`$. Equivalently a collection of independent coefficient vectors annihilating both lists pays one lost maximum each, in addition to the strict bypasses. No term counts a label twice. At $`n=k`$ with the identity and origin, (2) forces (3) to span the entire space in every comparison minimum, for **all** admissible records.

For $`n=k-\lceil\sqrt k\rceil`$, a deficit $`g-d\ge g f(k)/\sqrt{k}`$ with $`f(k)\to\infty`$ at every large size excludes every polynomial bound. Otherwise for any exponent $b$ above a polynomial bound on $M$, at arbitrarily large record lows of $`M(k)/k^b`$ every allowed rank is at least $`(n/k)^b M(k)`$. For $`f(k)=\Omega(k^\delta)`$, $`0\lt\delta\le1/2`$, summing the logarithmic recurrence down to half the size gives $`L(k)\ge M(k)\ge2^{\Omega(k^\delta)}`$. Neither deficit is proved here.

## Controls, prior work and replay

For the original graph and each physically realized full cover, let $P$ be the sum of **all** its physical maximum polytopes once. The [exact subtraction control](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) gives $`P+C=Q+K`$ with $`Q=P\cap(P+C-e)`$, using the corresponding dimension. No cost for $Q$ is inferred, and commuting intersection with projection is unnecessary. Fixed approximation precision can miss every generic wall of weight at least two. The nonzero pair argument uses arbitrary positive margins. The [last-comparison control](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) permits shared suppliers. A single witness can suffice and several can coexist. The readings are consistent across all uses. The [extraneous breaks](../../../../TRANSFER.md#failure-test-for-b) may occur exponentially often. There is no charge per break and no assumption of a small number of cells.

The [prior zero lift](../../reports/wall-rank.md) gives rank compression and the determinant estimate for coordinate deletion. The [full projection proof](../ac-charge-pruning/pruning.md#the-choices-in-the-infimum) uses a common high center. Here (1) allows general rational rows, including zero and interior images, and (3) identifies the value quotient via changes **within** the simple walls, using their pairwise contacts. For the related use of wall changes in convex support functions see [Ardila, Castillo, Eur and Postnikov, v2, Lemma 2.11](https://arxiv.org/pdf/1904.11029v2#page=7) and the [journal edition](https://doi.org/10.1016/j.aim.2020.107039). That criterion tests convexity on a fan. The rank calculation also needs gluing across different wall hyperplanes and the two readings.

I checked the published run and program index, semantic arXiv search on deformation cones and wall crossings, the primary statement and offline links under both identifiers on December 31, 2026. The academic graph uses arXiv 316 with changes through December 29, the November 10 CS subset with citing years from 2020 and July Crossref links. The preprint had no useful citation neighborhood in this subset and the journal DOI was missing there. Edition reconciliation, priority and independent review are open.

[Lean](Transfer.lean) verifies the positive coefficient after pairing with a simple price, survival of a scaled height difference, gluing from the two link conditions and the anchor identity. The five reports list only `propext`, `Classical.choice` and `Quot.sound`. Exposure, compatibility on the whole fan, rational rank and gate accounting are written proofs. [Finite tests](transfer.py) verify 360 linear image identities and 540 prescribed wall cases for $`2\le n\le5`$, including zero and interior images and margins down to $`2^{-157}`$.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge-rank
python3 -B "$d/transfer.py"
node graph/github_math.cjs "$d/transfer.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Transfer.lean")
```
