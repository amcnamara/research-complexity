# All prefix splits at once with a linear negative budget

**Author claim.** For $`n\ge5`$ one pair of rational polytopes with $`2n`$ negative and $`O(n^3)`$ positive lift inequalities passes **every split**, every tuple of payload orders, and every perturbation of sum norm less than four, with the entire exposed face. The negative term is an image of $`n`$ independent matching switches. The positive lift contains all sums with the target and works on one fixed column per sum across all probes. With polynomial positive budget, even one order per split forces at least $`n-O(\log^2 n)`$ negative inequalities under the containment hypothesis. This pins down the order of the negative cost of these tests. It does not establish the full identity on unrestricted prices.

Use the [prefix prices and strengthened order branches](intersection.md) at `303343aaeb7b71ffb2e56d747475ff6754f0423b`. The earlier [single-split outer control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` and [pricing by signs](../paired-slack/cone.md) at `38a04aaa192211b9f34e02caa11ada000835d92c` are direct antecedents. The latter gives a criterion for scaling a zonotope and absorbing errors in a price cone. Here the proof is on the displayed point side and gives a specific scale. The construction is a control for restricted contacts, consisting of order constraints, elementary product bounds and matching switches.

## A linear test for the selector set

Take $`t\ge1`$, $`m=n-t\ge2`$, $`P=m^2+1`$ and a central score $`w`$. Singles of selectors and payload have prices $`P`$ and one. Selector pairs have price $`-2P`$, payload pairs two, and cross pair $`(i,j)`$ has price $`1-2a_i(j)`$ with positions starting at one. For an arbitrary price $`v`$ write

```math
 r_i(v)=\sum_{j\ne i}v_{\{i,j\}}-v_i,\qquad
 g_i(v)=\sum_j r_j(v)-n r_i(v).
```

The minus sign on the single matters. With a plus sign and one selector, the selector total is one while the last payload total is zero. Comparing with the mean would mislabel the latter.

At $`w`$ every selector total is $`-2P(t-1)-m^2-P`$. The mean payload total is $`2(m-1)-tm-1`$ and none is less than that mean minus $`t(m-1)`$. Thus with $`\Delta`$ the payload mean minus the selector total,

```math
 \Delta=t(2m^2-m+2)+2m-4,\qquad
 g_i(w)=m\Delta\ \text{on selectors},\qquad
 g_i(w)\le-t(\Delta-n(m-1))\ \text{on payload}.
```

Both magnitudes are at least $`4(n-1)+1`$. For the first use $`\Delta\ge8t`$. For the second put $`x=m-2`$, $`y=t-1`$. Subtracting $`4(n-1)+1`$ from the lower bound on the magnitude gives

```math
 x^2+x-4+8y+y(3x^2+11x)+y^2(2x^2+6x+7)\ge0
```

since $`y\ge1`$ or $`x\ge2`$. Every coefficient in $`g_i`$ has magnitude at most $`n-1`$. Hence at $`v=w+\delta`$, $`\|\delta\|_1\lt4`$, the sign vector still identifies the selector set $`S`$, with magnitude at least one in every slot.

Let $`G`$ be the linear map with rows $`g_i`$, let $`M=4n(n^2+1)`$ and take

```math
 Q=M G^\top [0,1]^n,\qquad s^*=\mathbf1_S .
```

The only winning switch vector is $`s^*`$. Every $`s`$ in the cube loses at least $`Me`$ in the switch score, where $`e=\sum_i |s_i-s_i^*|`$. Each switch is the marked-edge indicator of a disjoint bipartite four-cycle perfect matching. The chosen lift is the product of $`n`$ unit intervals. These choices precede $`t`$, $`S`$, the orders and the perturbation.

## The positive lift

Take variables $`s\in[0,1]^n`$ and a point $`z=(z_i,z_{ij})`$ of the ambient unit cube, with $`z_{ij}\le\min(z_i,z_j)`$ throughout. The positive polytope $`R`$ is the convex hull of the outputs $`z+M G^\top s`$ in the following $`n+2`$ branches.

1. Require $`z_j\le1-s_j`$ for all $`j`$.
2. For one specified $`i`$ require $`s_i=z_i=1`$, $`z_{ij}=z_j`$ and $`z_j\le1-s_j`$ for every $`j\ne i`$. Use one such branch per $`i`$.
3. Relax the products $`u_i=s_i z_i`$, $`a_{ij}=s_i z_{ij}`$ for both orientations, and $`b_{ij}=s_j a_{ij}`$ for $`i\lt j`$. Use the standard [recursive McCormick bounds, Khajavirad v2, section 1.1](https://arxiv.org/pdf/2209.13034v2#page=2). Each occurrence of $`d=sh`$ here means just the linear bounds $`\max(0,s+h-1)\le d\le\min(s,h)`$. Require

```math
 \widehat y=\sum_i u_i\le 2\widehat Y=2\sum_{i\lt j}b_{ij},\qquad
 \widehat Z=\sum_{i\lt j}(a_{ij}+a_{ji}-2b_{ij})\ge2\left(\sum_i z_i-\widehat y\right).
```

For **any** binary switch vector and true word use the number $`l`$ of its selected ones. Count zero uses the first branch. Count one uses the corresponding second branch. At $`l\ge2`$ exact products give $`\widehat y=l`$, $`\widehat Y=\binom l2`$ and $`\widehat Z=l(\sum z_i-l)`$, as required. Taking convex hulls over the independent binary choices proves $`C_n+Q\subseteq R`$. It gives a positive preimage of every sum, independently of any price rows.

## Fractional switches cannot improve or tie

Fix $`v`$ as above. At the exact switch $`s^*`$ the first two types of branches are the order controls for counts zero and one. They have only true winners below radius four by the missing-pair comparison in [the radius proof](intersection.md). For an inexact $`s`$, the first branch and each second branch with $`i\in S`$ can be returned to the exact switch by zeroing the stray selector singles and all pairs incident to them. The other variables $`z`$ are unchanged. The sum of the removed singles is at most $`e`$ by $`z_j\le1-s_j`$. Removing incident pairs only helps the central score. The change in the perturbation score is at most $`4e`$, since every removed coordinate is at most $`e`$. The advantage in $`v\cdot z`$ over the repaired point is at most $`(P+4)e`$, strictly less than $`Me`$ for $`e\gt0`$. A second branch naming $`i\notin S`$ has $`e\ge1`$. Even the crude upper bound $`w\cdot z\le tP+m^2`$ and comparison to a true central winner at $`P`$ leave less than $`Me`$ of possible gain.

For the last branch let $`y,x`$ denote the sums of the actual selector and payload singles of $`z`$ according to $`S`$. Let $`Y,Z`$ denote its actual sums of selector pairs and cross pairs. For the product bounds above, $`|d-s_i^* h|\le |s_i-s_i^*|`$ by the two endpoint inequalities. Applying this twice to $`b_{ij}`$ costs at most the sum of the two endpoint errors. Thus

```math
 |y-\widehat y|\le e,\qquad
 |Y-\widehat Y|\le(n-1)e,\qquad
 |Z-\widehat Z|\le3(n-1)e .
```

The branch inequalities imply $`y-2Y\le(2n-1)e`$ and $`2x-Z\le(3n-1)e`$. Twice the payload pair sum is at most $`(m-1)x`$. Hence

```math
 w\cdot z\le P(y-2Y)+mx-Z
 \le m(m-2)+\big((2n-1)P+3n-1\big)e .
```

The intercept is at least $`2m+1\ge5`$ below $`P`$ and the slope is below $`M`$. Comparing with a true central winner costs less than four in perturbation and the switch loses at least $`Me`$. This entire branch loses strictly, even for $`e=0`$.

It follows that $`h_R(v)=h_{C_n}(v)+h_Q(v)`$ and $`F_R(v)=F_{C_n}(v)+F_Q(v)`$ including every tie. At radius four the identical-order example in the radius proof survives on the exact switch in a second branch, so full tie correctness fails there. The sign and repair bounds above still hold with a closed perturbation bound of four, and the high-count branch still loses. For $`n=3,4`$ the finitely many eligible splits can instead use the ordinary intersection of the strengthened controls.

All branches are bounded. Scaled copies as in [the contact proof](contacts.md) cost $`O(n^3)`$ positive inequalities, variables and nonzeros. The interval lift costs $`2n`$ inequalities. Write $`L=\sum_i s_i`$. The output of $`G^\top`$ has singles $`ns_i-L`$ and pairs $`2L-n(s_i+s_j)`$, so only $`O(n^2)`$ linear operations are needed for the map once on the aggregated $`s`$. Coefficients and indices use $`O(\log n)`$ bits. Integer scaling of all prices scales the radius by the same factor. The count is for lifts, with no assertion about minimum scalar gates.

## One common point can cover few splits

The converse uses only $`C_n+Q\subseteq R`$ and tight **scalar** supports at the tested centers, with $`b`$ positive inequalities and arbitrary $`Q`$. Select one order tuple per tested split. For any fixed $`q\in Q`$ call a split good when $`h_Q(w)-w\cdot q\le P/8`$ at its selected tuple. The selector sets of good splits have VC dimension $`O(\log(b+2))`$.

Indeed if they shatter $`4l-1`$ labels, index rows by all $`l`$-subsets $`A`$ there, choosing a good split with selector trace $`A`$. Use one lifted column for the true word on each $`l`$-subset $`B`$ plus $`q`$. The row's payload count $`m\ge3l-1`$ can vary. Divide the positive slack by the row's $`P`$. The resulting matrix has nonnegative rank at most $`b+1`$ by affine Farkas with one constant term. On disjoint pairs its value lies between $`1-l^2/P`$ and $`1+1/8`$, so for $`l\ge2`$ it is at least $`21/25`$. On singleton intersections there is one active selector and $`l-1`$ active payloads. The largest possible central gap occurs at the last $`l-1`$ positions. Thus its normalized slack is at most

```math
 \frac{2(l-1)(m-l+1)}{P}+\frac18 \le \frac59+\frac18 .
```

Here the sum of the last odd coefficients is $`m^2-(m-l+1)^2`$, and the payload score is $`(l-1)^2`$. In fact $`4/9`$ suffices in place of $`5/9`$.

Apply [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) at $`\epsilon=1/8`$ to each rank-one term. With $`\mathbb E_0,\mathbb E_1`$ uniform on disjoint and singleton-intersection pairs, the functional $`(1-\epsilon)\mathbb E_0-\mathbb E_1`$ is bounded above on each term by $`(1+1/8)2^{-\Omega(l)}`$, since it is bounded entrywise by the table on those pairs. On the whole table the functional is at least $`(7/8)(21/25)-5/9-1/8\gt0`$. Hence $`b+1\ge2^{\Omega(l)}`$. This uses a numerical gap instead of exact shifted entries. Compare the earlier [small-defect argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/defect.md) at `f9b6fcc5152b376414c024ce4ef0616c9196a543` on different intersection rows. The shattering and fixed-point argument are inherited.

The Sauer–Shelah count gives at most $`\sum_{i=0}^{d}\binom ni`$ good splits per point, with $`d=O(\log(b+2))`$ capped at $`n`$. For completeness, the two traces after deleting one coordinate have union shattering only old sets and intersection shattering sets also extendible by the deleted coordinate. Inducting on these two families bounds the family size by its number of shattered sets. With polynomial $`b`$, one point therefore covers at most $`2^{O(\log^2 n)}`$ splits. Already the balanced splits number $`2^{n-O(\log n)}`$. Even allowing a different optimizer at every tie, a list meeting all balanced splits to this tolerance needs $`2^{n-O(\log^2 n)}`$ points. All vertices of $`Q`$ form such a list. A lift with $`c`$ inequalities has at most $`2^c`$ faces by tight sets and each projected vertex pulls back to a distinct face. This gives $`c\ge n-O(\log^2 n)`$.

The lower bound reapplies after redesign with containment and the stated positive budget. Under a common addition any one point has a fixed decomposition for all rows, with both deficits nonnegative. The upper example survives arbitrary common addition at the two additional lift costs. The linear switch budget shows why counting exponentially many optimizers on these tests cannot yield superpolynomial pair cost. For different point choices by column the disjoint slacks can be unbounded, and the last use of Lemma 4 then needs another argument.

## One redesign also handles all conflicts with independence number at most two

The switches alone fail on the equal two-clique example in [the intersection test](intersection.md). At its ambient full menu every label has the same incident total. Every switch ties. Use $`s=0`$ in branch one, all singles one, all cross-clique pairs one and internal pairs zero. The difference of supports is $`k^2`$ instead of one, since no point in the cube can score more. Common addition leaves this gap unchanged.

Keep $`Q`$ and change $`R`$ once. The following extra restriction is independent of both the split and the conflict graph. Let $`T_2`$ be the hull of two pieces in the unshifted coordinates.

* One piece is the simplex of all true words of weight at most two, a total of $`1+n+\binom n2`$ vertices.
* The other has $`z`$ in the unit cube. Require nonnegative weights $`\lambda_U`$ summing to one on **all** label triples, with

```math
 z_{ij}\ge\sum_{U\supseteq\{i,j\}}\lambda_U
 \qquad(i\lt j).
```

Each heavier word has a triple of ones, so $`C_n\subseteq T_2`$. For any conflict graph $`J`$ with independence number at most two every triple contains a conflict. Summing the displayed bounds on the edges of $`J`$ gives at least one unit of conflict in the second piece. At price $`L u_J+\delta`$ with $`u_J`$ equal to minus one on conflicts and zero elsewhere and $`\|\delta\|_1\lt L`$, the second piece loses even to the zero word. Every unpenalized word lies in the first piece. Thus $`T_2`$ passes every such test with **all** ties, for every eligible graph at once. This includes every bipartition into two cliques, every binary cross menu at $`L=n^2+1`$ and the corresponding primary faces. The same argument with subsets of size $`h+1`$ and all words of weight at most $`h`$ works for each fixed independence bound $`h`$, at $`O_h(n^{h+1})`$ inequalities.

Impose $`z\in T_2`$ on the aggregate $`z`$ after convexification in the positive lift. The new positive image contains $`C_n+Q`$ because every pair of binary choices had a witness with its own unshifted word. The image lies both in $`R`$ and in $`T_2+Q`$. Squeezing the maximizing faces at the corresponding common values gives every old prefix tie and every new conflict tie in the **same** pair. The triangle and simplex lifts, including scaling, cost $`O(n^3)`$ inequalities and nonzeros. Thus the linear negative and cubic positive bounds still hold. The tests in [the common display](display.md) can use this pair for the all-bit face by the local face extension, at the additional display costs. None of these upper bounds covers arbitrary growing independence number in the hard conflict rows. For example a single block with a large independent set retains its second moments on the full tie.

## Checks

Here `python3 -B switches.py` checks the two margin bounds for 19,698 choices of counts through $`n=200`$, all 996 order tuples at $`n=5,6`$ up to the choice of selector labels, all 4,096 pairs of binary switches and words at six labels, and 1,364 nested product endpoint comparisons. The plus-sign control above failed the direct price test. The final checks use the minus sign. The replay also verifies constant incident totals at 18 equal two-clique sizes and the triple condition on all 388 eligible five-label graphs.

Run [Switches.lean](Switches.lean) from the root with the [Lean command](contacts.md#verification-and-prior-scope), replacing `Contacts.lean` by `Switches.lean`. With Lean 4.19.0 the printed axiom lists of `margin`, `box` and `surplus` have only `propext`, `Classical.choice` and `Quot.sound`. They cover the margin algebra given the stated totals, the product estimate and the aggregate inequalities given error bounds. The totals, combinatorial arguments, geometry, rank estimates and cost accounting are hand proofs. Priority and independent review remain open.
