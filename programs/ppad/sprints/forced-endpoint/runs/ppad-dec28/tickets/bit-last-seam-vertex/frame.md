# A two-batch saving would need a large first batch

Use [the fixed exterior and sole-positive side problem](cone.md). If two batches together use at most $`H-2`$ probes and always suffice, the first batch must have size at least
```math
H/4-15.
```
This raises the leading fraction in the [previous first-batch condition](batch.md) from one eighth to one quarter. It does not bound the initial batch when more than two are allowed.

## Changing the direction of approach

We construct a frame six steps wide. In the inner square use a half-turn of the construction in [the two-batch proof](batch.md) with
```math
H'=H-12,\qquad a'=a-3,\qquad W'=W-6,\qquad F'=3a'.
```
Here $`a=H/4`$, $`W=H/2`$ and $`F=3a`$. The construction works here for an integral quarter side. In the [collar](collar.md) the parity tests on the last columns use that the half side is even. The only sizes needed for clearance and for the bands and sparse columns in these two proofs are already satisfied by $`a'\ge285`$. The map from the large square to inner coordinates is
```math
(x,y)\longmapsto (H-6-x,H-6-y).
```
It preserves the diagonal and orientations, interchanges the sides and preserves the seam. All labels in the frame, including the inner rim, can be chosen once, with **no** full faces in the frame.

Here are the details of the last assertion. Use the [canonical path criterion](corners.md) with a temporary positive in the lower left triangle of cell $`(W,W)`$, well inside the inner square. On its corners going counterclockwise from the lower left give the lifts $`0,1,-1`$. The upward diagonal across its ray contributes one crossing, giving the three required increments. Use the outer lifts prescribed there. On the inner rim in large coordinates use two except at $`x=H-6`$, where the lift is
```math
\begin{cases}
3 & y\le W,\\[0pt]
0 & W\lt y\lt H-9,\\[0pt]
1 & y\ge H-9 .
\end{cases}
```
These residues are the rotated required exterior.

Check both orders of each anchor pair. In increasing height order require $`|h(v)-h(u)+3t(R_{uv})|\le |R_{uv}|`$ on the canonical path. For equal heights the crossing is zero. For distances at least six this always holds. Lifts range from minus one through three, and in a crossing the lower lift is nonnegative. This includes all pairs on distinct rims, and all corner to rim comparisons.

For shorter distances on the same side of a rim use the side itself, whose increments have magnitude at most one with exactly the indicated crossing correction. On different sides of the same rim the points must be at a common corner or within five steps along the two sides from that corner. There is no ray crossing. The lifts differ by at most one, with two exceptions. At the inner upper right a zero on the right compared with a two on top is at least four rows below it. At the outer lower left a zero on the left compared with a two on the bottom is at least four rows above it. This establishes the distance inequalities. Thus the criterion provides a colouring. Discard the interior of the small square with its temporary positive, keeping its rim. Any of the rotated grids can now be inserted without changing a triangle outside it. Storing the frame explicitly takes $`O(HP)`$ gates with $`P=\lceil\log_2(H+1)\rceil`$, within the [same size guarantee](batch.md#counting-seam-pivots) including the extra logarithmic factor for printed wires.

## Which reads matter

Write $q$ for the first-batch size. Count all first probes strictly between bottom and top in the indicated range, including repetitions.

* Let $b$ count those in $`[W+2,F-1]`$ and $l$ those among them at heights at most $`a+2`$.
* Let $r,s$ be the corresponding counts **in inner coordinates** in $`[W'+2,F'-1]`$ at interior inner heights, using the low cutoff $`a'+2`$. This range lies at $`x\le W-2`$ in the original coordinates, so $`b+r\le q`$.

For a saving the original [weighted count](batch.md) requires $`b+l\ge a-4`$. If $`l\le11`$ this gives $`q\ge a-15`$ already.

Otherwise the $l$ low probes from the original count can all be ignored in the rotated argument. In the frame their replies are fixed. Inside, they have $`x'\le W'-2`$ and $`y'\ge3a-8\gt F'`$. The incoming path never reaches such a height. The background at these sites is the same for every choice in the inner construction.

Consequently if $`r+s\le a'-5`$, the inner batch proof would give a common first reply vector with at least
```math
H'-1-(q-l)\ge H-1-q
```
pivots. Indeed $`q-l\le H'-2`$ and any further ignored frame probes only help. The final batch misses one of those pivots, contradicting correctness. Hence $`r+s\ge a-7`$. Using $`l\le b`$ and $`s\le r`$ gives $`2q\ge 2a-11`$, or $`q\ge a-5`$ on this branch.

[Frame.lean](Frame.lean) verifies the long-distance estimate, the inactive probe region, separation, pivot and budget arithmetic. [Replay](frame.py) uses the canonical formula for the frame on two small controls, inserts 56 opposite pairs and scans all triangles. It also exercises 48 inner pivot pairs at the two large sizes. The geometry of the argument and its use of the first batch are by hand.
