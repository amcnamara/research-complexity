# One cheap addition defeats the depth premise across placements

The [projection bound](projections.md) uses the depth of the support of a particular negative face *after* all the restrictions. A cheap addition can invalidate that premise for every sign word, every arrangement of the [cycle copies](cycle.md) on the prescribed active labels, every exposing score keeping those copies, and every affine decoder injective on the resulting correlation copy. The addition is fixed before any of these choices. One need not know which coordinates will become readers.

This is a counterexample to inferring shallow depth from a supplied short lift. It leaves the [faithful inequality bound](sections.md) intact. In particular it gives no cheap lift of the unrestricted sum. Both terms can be changed by removing the addition.

## A criterion for arbitrary projections

Fix $`r=N(N-3)`$ labels with their third ports present and look at the $2r$ old product coordinates on their first two ports. Partition these candidates into groups of at most $b$ coordinates, $`2\le b\le2r`$, with $`g=\lceil 2r/b\rceil`$ groups. For $`p\ge1`$ place one polygon

```math
 V_p=\mathrm{conv}\{(j,j^2):j=0,1,\ldots,2^p\}
```

on each unordered pair of distinct coordinate axes within each group, choosing their order once and for all. Take the Minkowski sum $U$ of those polygons. It uses at most $`r(b-1)`$ polygons and $`r(b-1)(2p+2)`$ ordinary inequalities by the folded representation below.

Start with any common pair $`P+Q=R`$. Add $U$ to both terms $`Q,R`$. Take any succession of maximizing faces and affine projections on these terms and on the target, carrying affine shifts just once in the sum identity. The choices can depend on the addition. Write $M$ for the linear part of the composite map. Suppose there is a set $J$ of candidate axes satisfying two conditions.

1. Each pulled-back face score annihilates the span of the axes in $J$.
2. The rank of $M$ on that span exceeds $g$.

Then the two resulting terms both have a price line with at least $`1+2^{p-1}`$ necessary affine pieces. In particular a network with the comparison budget $B$ and maximum depth $d$ of [the projection test](projections.md#bound) requires

```math
 (1+B)^d\ge 1+2^{p-1}. \qquad (1)
```

For the proof, some group contains two axes from $J$ whose images are independent. Otherwise summing the group ranks gives at most $g$. Their polygon survives as an entire summand at each step. Indeed the score is constant on its current image, and maximizing a sum maximizes on its two components separately. The polygon image remains two-dimensional since the final images are independent. There is an affine line of prices whose values on those two images are $`(2t,-1)`$ at parameter $t$, by extending dual functionals. The support of this polygon on that line has value $`t^2`$ for each integer $`0\le t\le 2^p`$, by completing the square. The remaining support along the line is convex. Its successive second differences are nonnegative, and an affine translation contributes zero. This argument allows any further common addition.

Thus each open interval $`(2j,2j+2)`$ between successive even samples needs a breakpoint. At each maximum depth, within one affine interval of all earlier levels, each pair of input slots in a maximum can create at most one new breakpoint unless identical, when it creates none. The common partition grows by a factor at most $`1+B`$ per depth including all gates there. This proves (1), including arbitrary reuse. The estimate is exact-input. For an unpriced real decoder the price line need have no small rational description.

## Why the criterion applies to every signed cycle copy

For a chosen sign word and placement, let $C$ denote its correlation copy, either before or after forgetting the third products. Its direction space contains **each individual reader axis**. On inputs zero, the two separate singleton words at $`i,j`$ and their union, take the last reading minus the two singleton readings plus the zero reading. Every constant and literal cancels. The only nonlinear entry involving both bits is the unique reader of their edge. It gives $1$ or $`-1`$ there, according to the complements. Even before deletion the third products are literals or zero. This proof uses the reduced list. On the retained host list take the corresponding expanded axes by the row table. The summand and every price are transported by the same maps.

In particular if a sequence of face restrictions retains all those configurations, every score pulled back through the preceding projections has constant value on the copy and hence vanishes on the reader directions. This includes scoring the signed diagonal, deleting its third products and then applying the old preparation. Any other exposing score retaining these configurations has the same property. An affine isomorphism on the copy keeps the $`\binom N2`$ axes independent. This also holds for any affine surjection from the copy onto $`C_N`$ by equality of dimensions.

Take $`b=4`$. Now $`g=r/2`$ and $`\binom N2=r/2+N`$. The criterion holds even if the reader rank drops by up to $`N-1`$. This gives the assertion for all placements at a cost of at most $3r$ polygons. At $`p=N`$ it forces $`d=\Omega(N/\log N)`$ for polynomial $B$. In fact $`d\log_2(1+B)\gt N-1`$ and the register length $`\lceil\log_2(2NB+1)\rceil`$ exceeds $`\log_2(1+B)`$ by at least one, so the positive-size condition in the projection bound fails. The same addition works if other parts of the map are chosen adaptively. More generally only the all-scores annihilation and rank conditions are needed.

At $`b=2r`$ there is just one group. The argument then tolerates **arbitrary pinnings** of all but three or more input bits, if the images of the remaining subcube of configurations survive the restrictions and the terminal map is injective on its affine hull. In the difference argument use the fixed values of the pinned bits in all four terms. The remaining pair axes still work. More generally on $j$ retained bits it suffices to have rank at least $`j+2`$ on the affine directions of that subcube's correlation copy, since the directions modulo its reader axes have dimension $j$. This option costs at most $`r(2r-1)`$ polygons. A surjective projection with varying completions and no retained subcube need not meet these hypotheses.

## Also saturating the rank test

For the particular $u$ and $`\Gamma_\sigma`$ in [the placement](cycle.md), a supplement of $5r$ segments suffices to make every $`Z_\sigma`$ in [the bound](projections.md#bound) full dimensional, still simultaneously for all signs and all placements on these labels. Keep the prescribed exit to the first bit on one fixed unused row and let $f$ be this exit coordinate. Take one unit segment on each of the $2r$ candidate axes. Also take three segments from zero for every active label $i$, to the points

```math
 2e_{x_i}+e_{w_{i,3}}+2c e_f,\qquad c\in\{0,1,2\},
```

where $`w_{i,3}`$ is its third product. These are summand points, unrestricted by any of the assignment equations. The signed test is zero along all the segments. The old preparation annihilates every reader axis and has coefficient one at $f$. At $`x_i`$ it has coefficient minus the number of bound old ports of that bit. Choosing this number for $c$ makes that segment survive too. In the specified decoder the reader segments span all output pair directions. The surviving segments at the first copies project independently onto the input singles, since the decoder takes those singles directly. Together they span the full space. This uses another $10r$ inequalities and does not weaken the depth argument. The full-rank assertion uses the specific extension of the decoder away from the copy. Depth only needed its behavior on the copy.

## Price and relation to earlier controls

The folded polygon lift and the line argument come from [the matching comparison](https://github.com/amcnamara/research-complexity/blob/bb5e533ce46c6439ec5c783fd82d2e5d04d83891/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md), using [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). For completeness start at $`x=y\in[0,1]`$. Repeat $p$ times

```math
 0\le z\le1-x,\qquad (x',y')=(x/2+z,y/4+z).
```

Scale the last two outputs by $`2^p`$ and $`4^p`$ respectively. At a normalized vertex $`(t,t^2)`$ the endpoints give the normalized vertices at $`t/2`$ and $`1-t/2`$. Both maps are affine on the entire preceding hull, and each intermediate choice lies on their segment. By induction the exact images are the convex hulls on successive dyadic grids. The construction costs $`2p+2`$ inequalities per polygon, $`O(p)`$ variables and equations with constant-sized local coefficients, and final scales of $`O(p)`$ bits. Using doubling equations, sparse indexing for the sum takes $`O(rb p\log(2rbpm))`$ bits before any dense coordinate conversion. The projection onto the old display costs no more inequalities. This is an inexpensive added summand, including when $Q$ starts at zero.

[FACE on fixed selectors](https://github.com/amcnamara/research-complexity/blob/175b98aac0e0136faccf006a10fb3f48b27d72e6/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/survival.md) and [CANCEL on completions](https://github.com/amcnamara/research-complexity/blob/4bb4e25a2fd66276f9e1e2a9c7dd4824aa77d839/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/register.md) protect prescribed terminal coordinates under more general completion choices with logarithmic loss. Here the terminal selector, its linear combinations and even the placement are unknown. The premise about surviving reader directions replaces control of the completions. This tests the first two restrictions directly. It does not assert that large depth survives every subsequent correlation restriction or every change of the underlying common pair.

[Exact checks](grouped.py) isolate all 96 edge and sign combinations at $`N=4`$ among 2937 displayed coordinates. They test the two normal incidences in the rank supplement, all 24 copy permutations at that order and 20 orders each at $`N=5,6,8,12,32`$. They also test the dyadic recurrence through eight folds and all second differences there after two segment additions. The arbitrary-map and network statements are outside these checks.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-reuse
python3 -B "$d/grouped.py"
```
