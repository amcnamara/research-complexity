# The rejected runs can pay on the same retained data

**Refinement of [the rectangle](rectangle.md).** Use its full quantifiers and decrease the constant in (1). For one set of alternatives the following stronger conclusions are simultaneous.

* The support of the changes lies in $O(R)$ input intervals totaling $O(RB)$ positions. The earlier execution changes only within $O(R)$ work tiles totaling $O(RB)$ sites, using $O(RB)$ steps there in the substituted portions. Earlier steps, moves, extreme sites and the cut head and state agree exactly as before.
* At equal targets $`r=\lfloor cDB/K\rfloor`$, on **each** column one can identify $r$ actual later unit moves departing from sites nonblank at the cut, at most $B$ per site. The **same** selected departures, in order, occur on the original YES and every alternative NO on this set. They use the same cut symbols. The choice of departures may depend on the column. This does not require a symbol to remain unedited until its last charged visit.
* Throughout the first $r$ later moves, including the stays before the last of those moves, each modified execution still has $`\Omega(D)`$ nonblank sites. The common earlier tape away from the changed tiles accounts for this lower bound, with later comparisons made in visit order. No synchronization by a clock is assumed.

The construction still supplies the disjoint, independently mixable sets of the rectangle. The extra claims about common departures and occupancy concern one such set at a time, including all of its alternatives. We prove a version for varying targets with a loss of $`O(RB^2)`$ in the common departure count.

## Stop by departures from retained sites

For the moment consider the original prefix. For a work site $v$ strictly between the two earlier extremes, let $`d_T(v,t)`$ count actual unit departures from $v$ after the cut through $t$ on column $T$. Include only sites nonblank **at the cut** in

```math
Y_T(t)=\sum_v \min\{B,d_T(v,t)\}.
```

Every such departure uses an old edge. Each edge has two endpoints, so $`Y_T(t)\le 2 X_T(t)`$ for the clipped edge count of the rectangle. To see this, bound the clipped count at a site by the sum of the two clipped incident crossing counts, then sum over sites.

On each matching column observe through attainment of $`Y_T=2r_T`$ or halt. Insert two earlier observation endpoints at the first $`r_T`$ actual later moves and the first $`X_T=r_T`$, taking halt when necessary. In order these are the ordinary, edge and departure observations, allowing ties. No observation changes the machine. With the budget (1) the final observations satisfy

```math
\sum_T Y_T \le 2c DB .
\qquad (7)
```

A very long excursion in fresh space or on formerly blank sites could be invisible in (7). The proof below does not charge boundary records to the total length of such excursions.

## Control the number of occupied tiles

Use [the slice with bounded internal motion](../tape2-prefix-compress/return.md#choosing-the-physical-copies) at `f764294eae518ddf7e41a07f1ed1dfafe218ddff`. Choose a common grid of the previous width $w$ with earlier crossing count $`C\le P/w`$. At most $C=o(M)$ of the $M=D/(4q)$ chunks on any one slice are split. Choose one of the $R/2$ physical slices whose total earlier work motion **inside** its $`D/(4P_0)`$ contiguous runs of the low address field is at most $`2 A_0D`$, using their disjoint motion intervals. The number of tiles meeting these advancing sites satisfies

```math
U\le 2D/(4P_0)+2 A_0D/w\le C_*D/B .
\qquad (8)
```

Every intervening walk still counts in $C$ and the earlier visits. Form groups and marks as before. Only the chosen slice contributes representatives. Its ordinal fits in $O(n)$ bits. Equations (3) and the projection remain valid, regardless of this choice.

Flag tiles containing an extreme, the cut head, any later advancing departure through the final observations or any of the three endpoint heads on any column. This flags $`O(1+K(3+b))=o(D/B)`$ tiles. Only their final owners are lost. All later visits used below have the input stationary and start and end outside the observed region.

## One exterior description shared across all columns

On each remaining used tile count crossings of every internal and both bounding edges through the final observation, **aggregated over the columns**. Call an edge cheap if this aggregate is less than $`\gamma B`$, for fixed small $`0\lt\gamma\lt1`$. Use the interval between first and last cheap edges as the middle, empty in case of a single cheap edge. With no cheap edge the entire tile is exterior. Each exterior site is incident to an expensive edge. Indeed the left exterior has an expensive edge to the left of each of its sites, and symmetrically on the right.

For each exterior site nonblank at the cut, an incident expensive edge implies

```math
\sum_T \min\{B,d_T(v)\}\ \ge \min\{B,(\gamma B-K)/2\}\ \ge\ \gamma B/3
\qquad (9)
```

eventually. On each finite walk the numbers of crossings in the two directions of one edge differ by at most one. Departures from this site include one direction. The sum of individually clipped nonnegative counts dominates the clip of the total. [Retained.lean](Retained.lean) checks this charge for walks projected to the two sides of the edge, with the lower bound rounded down to an integer. Here $K=o(B)$. Thus the total number of these exterior sites over all unflagged used tiles is at most $`6cD/\gamma`$ by (7). Flag also any such tile with more than $`\sigma B`$ exterior nonblanks. At most $`6cD/(\gamma\sigma B)`$ are added.

Send the cut symbols on the exterior **once per retained final portion**, by the number and rank of the subset of nonblanks and their symbols. It costs

```math
O\big(n+\sigma B(g+\log(1/\sigma))\big)
```

bits per tile, by the subset bound used in [the sparse handoff](../tape2-prefix-compress/timing.md#truncating-the-tile-record). The blank start matters here. For the middle send the ordered visits with entry and exit sides, states and held letter as in the [joint record](rectangle.md#joint-record), split into the three observation phases per column. The **total** number of later visits at this tile is at most $`2\gamma B`$. Indeed each has an entrance across one of the two cheap edges. With no cheap edge the middle is empty.

The middle has one donor on all columns. The exterior reverts to the reference at the cut. This uses the [sparse exterior idea](../tape2-motion/opposite.md#only-encode-changes-outside-two-low-edges) at `c3d7149bb75bc159b316d5b0d1400e402fd13e09`. Applying it to **separate** middles on different columns could require sending the same cut data $K$ times. Aggregation before choosing the two edges avoids this.

## Which prices are preserved?

For each middle and column record the following totals, in $O(n)$ bits each.

1. Record actual moves and steps departing from the middle through the ordinary observation. Before that observation there are at most $`r_T`$ moves and $b$ advances, so the bound on consecutive double stays applies.
2. Record the sum of clipped crossings on **internal edges of the middle** through the edge observation.
3. Record the sum of clipped departures **originating in the middle** at its donor's cut-nonblank sites through the final observation. Include departures leaving the middle. This sum is at most $Bw$.

All observation endpoints are outside the changed tiles. At each endpoint replay the middle visits of that phase with matching ports. The exterior and everywhere else follow the reference in the later execution. Thus the first totals equal the reference at the first join. The second totals, together with the individually matched entry and exit edges, restore $`X_T`$ at the second. At the third, the modified cut symbols in the middle are the donor's actual symbols, so the third totals restore $`Y_T`$ **computed with the modified cut**. The matched old grid crossings still agree through each join. The joins may differ from first hitting times of clipped sums. A halting join would again force acceptance of an actual NO.

The sum of record lengths is at most

```math
2gwG+o(D)+O_{\mathcal M}\left(UB\big(\gamma+\sigma(g+\log(1/\sigma))\big)\right).
```

Here $nKU=o(D)$ by (8) and the other earlier headers have the bounds from (5). First choose $`\gamma,\sigma`$ small using (8) so that this price is at most $Gh/16$ for large $n$. Then choose $c$ sufficiently small to lose at most $G/8$ groups to flags. This argument does not assume a bound on the number of later crossings of the original grid.

Keep the same short-record exception calculation. In selecting small supports, omit groups with more than $`16(C+G+1)/G=O(R)`$ earlier visits, or more than $`16/G`$ times the entire earlier step count. Each omission loses at most $G/16$ groups. This bounds **both** the step cost of substituted portions and the support by $O(RB)$, and their number of contiguous input ranges and touched tiles by $O(R)$, even after forming a constant-size batch. The matching earlier summaries preserve those prices. Site bounds concern the scanned sites, with adjacent landing sites included at constant additional cost. Apply the same product, forbidden projection and early verdict contradiction. This proves the rectangle with the strengthened stops.

## What is common to the opposite verdicts?

Fix one batch. Its affected tiles have total length $O(RB)$ and are fixed before choosing among its alternatives. On each reference column their contribution to $`Y_T`$ is at most $`O(RB^2)`$. Discard those tiles' departures. Everywhere else the same earlier cut contents and reference later transitions persist, apart from delays while the head is away. Hence at least $`2r_T-O(RB^2)`$ distinct unit departures from common nonblank sites can be selected on that column, with at most $B$ selections per site. For the equal targets this is at least $r$ for large $n$ since

```math
\frac{RB^2}{DB/K}=\frac{KR^2B}{N}=o(1).
```

These moves may occur after the ordinary observation. No claim places them all among the first $r$ moves.

For the simultaneous occupancy claim use [the earlier retention bound](../tape2-prefix-compress/timing.md#simultaneous-retention) on the original YES runs, adjoining its exceptional seeds to the ones above. For equal targets the ordinary endpoint lies within its guaranteed interval. Before and at that endpoint every modified configuration agrees **off the affected tiles** with a reference configuration no later than that endpoint. During a substituted visit use the reference entry configuration away from its tile, with reference order at the intervening visits. The endpoint has exactly $r$ later moves on both histories. Removing the affected tiles costs only $O(RB)=o(D)$ sites. Thus the modified runs also retain $`\Omega(D)`$ nonblank sites through this observation. No storage, edit or movement charges from different verdicts have been added.
