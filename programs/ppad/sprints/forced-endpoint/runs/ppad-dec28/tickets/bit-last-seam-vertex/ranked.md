# An unrestricted bound by ranking the returns

Use the [single-positive square](cone.md), with $`H=4a=2W`$, $`F=3a`$, $`A=W+1`$. Put
```math
T=\lfloor(a-9)/4\rfloor,\qquad M=4T+6,\qquad g=\lfloor11T/7\rfloor .
```

**Theorem.** At least $`W+g`$ adaptive vertex reads are necessary in the worst case, at arbitrary positions. The leading fraction is $`67/112`$. There is no supplied face or circuit access. For every deterministic strategy using at most $`W+g-1`$ probes we give two completions differing only at an unread seam site. Their sole full triangles are positive and on opposite sides.

The [earlier two-direction proof](overlap.md) reserved a full set of future choices for every possible turn. Here a probe that blocks a large turn can also reduce the number of choices a smaller turn will need. We must account for probes that block turns while they are also restricting the first crossing.

## Geometry of the options

Use the same left game, the [moving bands](tilt.md#three-bands) with $`Z=A`$ up through layer $M$, the clamped final background farther right and the [six-step joins](overlap.md#a-join-whose-changed-sites-can-overlap-in-column-but-not-in-height). For a fixed middle path through those bands use the following two candidates for each $`2\le t\le T`$. Write $`D=4t`$ and let $r$ be the number of opportunities for an increase in height when travelling from layer $D$ to zero.

| Band | Provisional return at layer $d$, through $`D+6`$ | $r$ |
|---|---|---|
| Upper | $`F+1+D-d`$ | $D$ |
| Lower | $`T+1-t`$ | $`D/2`$ |

For the optional seam switch use the layer zero site. In the upper join use the moving site in the pair word at every layer, continuing to descend through the entire join. The join envelopes are unchanged. All edge arguments apply since both columns use legitimate successive path positions. For the later choice of a return path keep the part from layer $D$ onwards fixed. To the left of $D$ allow either of the following.

* In the upper band start at $`F+1`$ and stay or rise by one at every step.
* In the lower band start at $`T+1-t`$ and stay or rise by one on the steps with even left layer. Stay on other steps.

The upper possibilities range from $`F+1`$ to the provisional return. The lower possibilities range from their provisional return up to at most $`T+1+t`$. The relevant band bounds are checked by `upper` and `lower` in [Ranked.lean](Ranked.lean).

As in the two-direction proof, mark the colour changes of the provisional candidate relative to the moving background, omitting the shared middle sites. These marks are pairwise disjoint. Indeed, the upper changes occur strictly above the middle path, the lower changes strictly below it. In either band a deeper provisional return is farther from the middle at every shared layer, including in the join. If both joins are active at once, the deeper one starts four steps later. At a mark of the shallower join its envelope leaves the deeper pair unchanged, by the same `hidesUp` and `hidesDn` calculations in [Overlap.lean](Overlap.lean). The deeper return itself is farther out, precluding a common mark.

Order all candidates by **decreasing** $r$, with either order at ties. Now any mark of an earlier candidate is outside the possible return sites of a later one in the layers strictly before the later join, including the seam copy of layer zero. Different bands are separate. In the same band the earlier candidate has larger $D$. Its lower provisional row is below the whole later range. Its upper provisional row is above the whole later range by the formula in the table. This last property uses the descent of the provisional upper path.

## A depth count that changes by at most one

As in the [earlier adversary](overlap.md#adaptive-replies) count $u$ potential left sites through the seam, $b$ potential right middle sites in layers zero through $M$, and $c$ other probes. Use the left path rule and provisional right background initially. For $`0\le m\le M`$ let $`B_m`$ count the $b$ probes through layer $m$, including repetitions. Define
```math
\lambda=\max_{0\le m\le M}(B_m-\lfloor m/4\rfloor).
```

Then $`0\le\lambda\le b`$, and one probe increases it by at most one. If $`b\lt g`$, at most $`\lambda`$ initial middle heights have no continuation through the strip avoiding these probes. This statement concerns the whole set of initial heights before enforcing any left restrictions.

To prove it, work backwards using the [predecessor count](tilt.md#counting-possible-starts). All middle intervals have size greater than $g$ and the missing count increases by at most the number of new prohibitions. In particular no current reachable set is empty. In a full block of four backwards steps the missing count drops by at least one if positive at the start of the block, before charging the prohibitions made in those four layers. Here are details for the needed strict gain.

1. The step from $`4t+3`$ to $`4t+2`$ shifts both interval endpoints up by one. If $S$ is the eligible set in layer $`4t+3`$, then $`S+1`$ is in the preceding interval. If some interior or low site is missing below a member of $S$, the smallest member after such a gap is an extra predecessor. This gives a strict decrease of the missing count before deleting new sites.
2. Otherwise, if there was any missing site, the top site was missing and is still missing after the step. Deletions cannot restore it. In the step to $`4t+1`$ both ends stay fixed. One greater than the current maximum is now an extra predecessor.
3. The other steps need only the weak count. If the missing count is zero at layer $`4t+3`$, a strict gain required by a positive count at layer $`4t+4`$ has already occurred.

Thus if $`m_d`$ counts missing sites at layer $d$ and $`b_d`$ counts probes there, we have
```math
m_{4t}\le\max(0,m_{4t+4}-1)+\sum_{d=4t}^{4t+3}b_d.
```
For the last incomplete block use the weak count. Unrolling gives $`m_0\le\lambda`$. The scalar bookkeeping is `block` in [Ranked.lean](Ranked.lean).

## Commitment

If $`b+c`$ reaches $g$ before commitment, keep the initial rule for the rest of the play. There can be at most $`W-1`$ left probes. Otherwise commit just **before** a query would first raise $`u+\lambda`$ to $W$. If play ends without commitment the two original [first stops](collar.md#all-the-first-crossings) work with the moving background. At commitment the pre-query counts satisfy
```math
u+\lambda=W-1,\qquad b+c\lt g.
```
There are at least $`W-u=\lambda+1`$ reachable heights from the left. Select one with a continuation and fix the path from the left through the whole middle band. It avoids the earlier middle probes.

Take the first candidate in the ordering whose marks missed all probes. At most $`b+c`$ candidates are hit. There are $`2(T-1)\ge g`$ candidates. Let $k$ be the number ahead of our choice. For each of those $k$ distinct candidates select one distinct earlier probe hitting its marks. Say $s$ of these were in the $c$ class. None of these $s$ probes can restrict the chosen return path before its join, by the ordering. Other probes in the $c$ class can forbid return sites.

We have
```math
s+b-\lambda\ge\min(k,T).
```
Indeed fix any depth $m$. If all $k$ candidates ahead of the choice start beyond $m$, every one of their selected probes is either counted in $s$ or is a middle probe in a layer above $m$ in index. A middle mark can occur only during a join. Otherwise some earlier candidate starts at or before $m$. All candidates in **that same band** with start beyond $m$ occur earlier as well. There are at least $`T-\lfloor m/4\rfloor`$ of them because the first such earlier start is at least eight. Consequently
```math
s+b-B_m+\lfloor m/4\rfloor\ge\min(k,T)
```
for every $m$, as required.

All candidates with capacity strictly larger than $r$ were hit. Hence
```math
k\ge T-\lfloor r/4\rfloor+\max(0,T-\lfloor r/2\rfloor),\qquad k\lt g.
```
These imply $`r+1+\min(k,T)\ge g`$ by `quantity` in [Ranked.lean](Ranked.lean). For example, if $`k\ge T`$, the count gives $`r\ge(8T-4k)/3`$ and $`k\lt11T/7`$ leaves enough room.

## Finishing the transcript

Fix the selected join and suffix. Before the join forbid all previously probed return sites and their seam copies. The provisional return is a surviving path. There are at most $`c-s`$ prohibitions. The triggering query was in the left or middle class so it is outside this return range. Reply using the fixed first path and middle path, with $`P_i`$ on the seam. Reply to future possible return probes by forbidding the site if a path remains, otherwise giving its forced switched colour. All other colours are fixed. In $v$ probes after the trigger the terminal count is at least
```math
r+1-(c-s)-v\ge1,
```
since each opportunity adds at least one reachable height before deleting forbidden sites, and $`u+b+c+1+v\le W+g-1`$. This is `finish` in [Ranked.lean](Ranked.lean). In particular a seam or layer zero switch is never forced through the last allowed probe. The [two return stops](collar.md#all-the-returns) now give the two grids with the promised signs.

## Coverage

Each grid costs $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits, for $`P=\lceil\log_2(H+1)\rceil`$, just as for the two-direction construction. [Replay](ranked.py) checks 32 full-budget transcripts at $`H=1152,2304`$, with 28 commitments including twelve lower returns, 10,477 off-seam probes, 18 forced return replies and 2,415 candidates ruled out in total. Both completions were compared with every response and scanned at all 424,673,280 triangle positions with multiplicity. Tests include disabling the first $`g-1`$ choices by probes only of the middle, by seam probes and by probes on the provisional rays. The first grid scan detected reversed clipping masks in the replay. The corrected scan uses the signs of the earlier reference grid. The adversary, disjointness, contraction and size proofs are by hand with the identified arithmetic checks.
