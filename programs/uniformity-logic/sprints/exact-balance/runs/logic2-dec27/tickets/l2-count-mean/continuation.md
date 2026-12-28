# Continuing the number of copies at a fixed number of names

Keep the [ball and vote conventions](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) with **all** preorder data deleted. Name one is the sole isolate. There is no inventory, designation of other winners or moment condition. Use $`R=10c(W+5)`$, with $W$ the maximum rule walk length. Every queried ball is named, closed and induced, including its boundary edges. Laws on sets of at most $k$ centres must restrict exactly and every positive answer must have a simultaneous graph extension on the prescribed names.

For every fixed $`C\gt0`$ take $`k=\lceil C\log_2 n\rceil`$ and the sufficiently large accepting sizes in [the packing lemma](patches.md). There are consistent nonnegative laws with **strictly more than half** the votes in expectation. There are also such laws with exactly half in expectation and a strictly positive split penalty. In both assertions the laws may be invariant under all permutations fixing one.

## A signed family with no local defects

Fix the target $n$ and $k$ first. Cut a $t$ by $t$ block from the unmarked plane of the packing lemma. Close both directions cyclically and encode the letters using [ordinary port cells](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#intended-graph) with unshortened tails. This gives a simple subcubic graph $`G_t`$ on $`g=2ct^2`$ vertices. At the closing edges letter rules may fail. At fixed distance from the seams only $`O(t)`$ vertices are involved. All other local checks hold.

Initially use one isolate and $m$ copies of $`G_t`$ for a positive integer $m$. Give the nonisolated vertices the $`N=mg`$ names other than one by a uniform bijection. Work soon with $`N=n-1`$, even though $`m=(n-1)/g`$ is then generally fractional.

An answer specifying $a$ distinct nonisolated names, centres included, has probability
```math
 \frac{P_t(m)}{(mg)_{\underline a}},\qquad
 (N)_{\underline a}=N(N-1)\cdots(N-a+1). \qquad (1)
```
The numerator counts injections of those **specific** names into the copies giving the exact tuple of balls. Each injection allows $`(N-a)!`$ bijections on the other names. No factor for the automorphisms of a ball enters. Delete the isolate's deterministic response if requested. Give intrinsically inconsistent tuples zero. One may use the same finite list of patterns up to renaming at all large $N$. The maximum number of exposed nonisolated vertices is $`k(3\cdot2^R-2)`$, less than $`n-1`$ at the sizes in question.

Here are two descriptions of the polynomial $`P_t`$.

1. Group the maps by the partition of visible names according to which copy they use. A partition into $b$ blocks contributes a constant times $`(m)_{\underline b}`$. Each ball is contained in a single block. This description proves polynomiality and shows that a nonzero polynomial requires an actual realization in a sufficiently large integer number of copies.
2. First connect centres when their balls **share a name**, taking transitive closure. Within each resulting component require the complete tuple exactly and injectively. Initially allow two such components to reuse vertices. Use inclusion and exclusion on all collisions of visible names across distinct components. In each term, group components linked by imposed collisions. For each resulting group the number of choices is $`m b_t`$, where $`b_t`$ counts placements inside a single copy with the imposed equalities. Multiply over groups. There is no constraint on unseen edges between disjoint balls. In particular a placement must already have the correct *actual* ball at every centre before excluding collisions. This prevents enlarging the set of compatible placements at the rim.

Each group is connected by actual ball overlaps. Its possible images lie within distance $`2Rk+R`$ of its first centre. Thus $`b_t=O(t^2)`$, with constants allowed to depend on the fixed target. At $`m=(n-1)/g`$ each factor is bounded. Moreover if a component cannot occur away from the seams in the infinite array, its group has only $`O(t)`$ placements, by taking the first centre within bounded distance of a seam. Then **every** term for this tuple tends to zero. This argument uses the second description before taking any limit. The separate terms of the first description need not remain bounded.

## Restriction on the same names

For a fixed partial answer and one additional specified centre, sum (1) over its extensions. In this polynomial identity distinguish whether the new centre is already visible, is the isolate, or is a specified fresh name. Fix the names in the partial answer and the additional centre. An extension using $b$ other distinct names contributes a multiplicity $`(N-a')_{\underline b}`$ divided by the order of its symmetry group on those $b$ placeholders, where $`a'`$ counts the fixed nonisolated names. This is just grouping the sum over fully labelled tuples. The group acts freely on injections of placeholders. It does **not** divide the numerator in (1) for a specified answer.

Hence restriction is a rational identity in $m$ valid at all sufficiently large positive integers. Clearing denominators gives the identity at $`m=(n-1)/g`$, since all the needed falling factorials there are positive. The same argument starts at the empty answer of mass one. This covers the case where a removed centre remains as a named vertex of a retained ball. It also covers removal of the only ball linking two others.

Take a common convergent subsequence as $`t\to\infty`$ in this bounded finite table at the target. The limit $Q$ has mass one, invariance and restriction consistency. It can have negative entries. For each nonzero entry, **each separate overlap component** occurs in the infinite array. The occurrences need not be simultaneous. The packet coordinates spanned by a component, with room for all its queried balls, fit inside a rectangle of side $`10(R+1)(k+1)`$, since one graph edge changes either cell coordinate by at most one. Taking the entire rectangle fixes all required cells and joins. A margin of one more cell, if needed, fits the same bound by the distance estimate above.

Use [packing](patches.md) to place those at most $k$ rectangles in disjoint windows of one genuine accepting square. Keep the locations of **all** visible vertices in each component. Give them their specified names, use name one for the isolate and complete the bijection arbitrarily. The common square has exactly $`2cs^2=n`$ vertices including the isolate and the shortened corner. The margin ensures that no path of length at most $R$ from a queried vertex can use a changed join and that edges between reached vertices agree. Thus every tuple with nonzero signed mass has a simultaneous extension in a balanced graph on the required names. This is the step that uses absence of intercomponent comparisons.

## Vote and split of the signed table

For one nonisolated name the probability of success before continuation is the fraction of successful vertices in $`G_t`$, independently of $m$. It tends to $`1/2`$ since exactly $c$ tail positions out of $`2c`$ vote in each cell away from the seams. Thus $`L_Q[B]=(n+1)/2`$.

For clarity also take two distinct nonisolated names. If the number of successes in $`G_t`$ is $f$, their joint success probability is $`(mf)_{\underline 2}/(mg)_{\underline 2}`$ for all large integer $m$, hence at the continuation as well. This use of a vote bit is legitimate because of the fixed radius and guards. With $`N=n-1`$ and $`J=B-1`$ we get
```math
 L_Q[J]=N/2,\qquad L_Q[J(J-1)]=(N/2)(N/2-1).
```
In particular $`L_Q[(n-2B)(n+1-2B)]=0`$. Equivalently the local defect sum is zero on the unmarked components. None of this assumes a nonnegative law on the full graph.

## Nonnegative laws and two distinct failures

Take an invariant honest law $P$ giving positive mass to every balanced labelled graph with the prescribed sole isolate, for example uniform on this finite nonempty set. Every coordinate of $Q$ with negative sign has a positive coordinate in $P$ by the packing argument. Therefore a sufficiently small **positive** $`\varepsilon\lt1`$ makes
```math
 P_+=(1-\varepsilon)P+\varepsilon Q
```
nonnegative on every set of centres at once. For example take less than the minimum of $`P(e)/(P(e)-Q(e))`$ over negative entries $e$, also bounded by one. Normalization, restriction and simultaneous extendibility follow, including for coincidences of names between answers. In fact every positive tuple is individually realizable by a balanced graph. We have
```math
 L_+[B]=n/2+\varepsilon/2,\qquad
 L_+[(n-2B)(n+1-2B)]=0. \qquad (2)
```
This also shows why an argument that first fixes a corner may lose mass. In $Q$ the mass of each corner reading is zero. In $`P_+`$ the total corner mass is $`1-\varepsilon`$, and all observations retaining a corner come from the honest part. The exact conditional incidence counts with a retained corner cannot be projected back with unit weight.

For the second failure take $`P_-`$ from a randomly named cycle on all $`n-1`$ nonisolates with the same isolate. No hub occurs, so $`B=1`$. Give this law weight $`\varepsilon/(n-2+\varepsilon)`$ and $`P_+`$ the remaining weight. The resulting mean is **exactly** $`n/2`$. The split is strictly positive, namely that weight times $`(n-2)(n-1)`$. The two failures require no additional winner classes or prescribed populations. Real table entries suffice. If rational laws are desired, fix the supports and use density of rational points in the rational affine space of equalities near the strictly positive entries, imposing the respective exact equality and preserving the strict inequality.

The known [ordered strip argument](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#count-starts-even-at-a-broken-strip) has more information. Already in (2) there is zero mass of failed eligible positions and uncovered names. So a repair limited to charging broken predecessors cannot prove the proposed ordinary mean inequality. Even a long strip far from every observed cut may be compatible with different rows of an honest square in different tuples.
