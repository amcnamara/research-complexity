# Two rounds with linear dimension across balanced cuts

**Candidate application.** Use the [same fixed host and physical comparison](projection.md), [rank extensions](fork.md) and [repeated restrictions](reduced.md). On each prescribed piece of scale $t$ we construct $m=\Theta(t)$ blocks. For the natural blocks even the best binary tree in (1) has width $\Omega(t)$. The fixed forcing systems of the earlier test require an exponential list even at a **single count**. Yet (11) reaches zero in **two rounds**. This gives the stronger certificate and its single sufficient scalar, including along nested changes of rank. The dimension claim concerns these particular blocks and their aggregate local differences. Repartitioning, changing the fixed part or exploiting the menu structure is allowed to a circuit.

## A small-degree set of shared coordinates

Start in [the disjoint packed pieces](../l3-many-levels/switches.md#tests-in-disjoint-rank-groups) through `0079027df0c55f4d355b505175fe9be5f99a1d14`. We refine [the stationary walk construction](../l3-observation-height/installation.md#obtaining-uniform-local-capacity-without-changing-the-host) at `8c2d4153be33dd8b698a969d387994443207328f`. On the **same** representatives require two routed multigraphs. The first $G$ has expansion at least one. The second $H$ has maximum degree 1200 and linearly many edges on every balanced cut. The degree bound on $H$ will let us prescribe one independent old unit direction per edge of $H$.

Choose fixed walk length $l$ giving mean-zero norm at most $1/4096$ and clusters of sizes in $[C,4C]$ with $`C\ge2^{45}(l+1)^2`$. With $r=\Theta(t)$ clusters draw independent batches of $2^{14}r$ and $96r$ stationary walks. For any partition into two parts with socket densities $a,1-a$, directed crossing probability is at least $`p-\sqrt{p}/4096`$ for $p=a(1-a)$.

* For sides of at least $r/1024$ clusters each, both densities are at least $1/4096$. The first directed mean exceeds $3.9r$. Require at least $3r/4$ crossings.
* For sides of at least $r/5$ clusters each, both densities are at least $1/20$. Count **both** directions in the second batch. Its mean exceeds $9r$. Require at least $4r$ crossings.

The binomial lower tail exponents in units of $r$ are at least $`(3.9-0.75)^2/7.8`$ and $25/18$, both greater than $\ln 2$. Hence both sets of requirements hold with probability tending to one over at most $2^r$ partitions.

In the union of the batches delete colliding walks and those at clusters with more than $2^{38}$ endpoint occurrences. For $W=2^{14}+96$ the expected losses divided by $r$ are bounded by $`W^2/2^{45}+(2W+4(2W)^2)/2^{38}`$ as in the installation. In the second batch also delete walks at clusters with more than 1200 endpoint occurrences there. For such a count $D$ at a fixed cluster, each walk contributes to $D/2$ a variable in $[0,1]$ of mean at most $4/r$. Convexity and independence give $`\mathbb E\exp(uD/2)\le\exp(384(e^u-1))`$. Thus for $u=\ln(4/3)$ the expected endpoint count lost there is at most

```math
 \left(1200+\frac{1}{1-e^{-u/2}}\right)
 \exp(384(e^u-1)-600u)
```

by summing the tail. The three loss bounds together are less than $r/32$ in expectation over all clusters. Choose walks with the crossing guarantees and deletions below $r/8$. Discard loops for free. Connect inside clusters and erase path loops as in the installation. Delete routes meeting earlier marked sockets, including the private-tree exclusions. By the cited packing average and a sufficiently small fixed largest-scale fraction this costs at most $r/16$ additional routes.

Prune the first graph for expansion one as in the installation. If the removed union first reached $r/1024$ vertices it would have size at most $`(1+1/1024)r/2`$ and boundary in the graph before pruning at most its size. But at least $`(3/4-3/16)r`$ edges cross this cut, a contradiction. Keep both graphs on the remaining $m\gt(1-1/1024)r$ vertices. On any cut there with both sides at least $r/5$, extend the partition to all clusters arbitrarily. The second graph still has at least $`4r-3r/16-1200r/1024\gt2r`$ edges crossing. This proves both assertions. In particular linearly many vertices have nonzero $H$ degree.

## Prescribing the directions

Use $G$ and $H$ together as the old graph with $B=4096$ bits per edge. Prescribe old unit directions in a set $R$ as follows.

* Reserve one $b_e$ on each $H$ edge.
* At each vertex $v$ reserve $a_v,c_v$ on any one incident $G$ edge, in disjoint coordinate pairs for its two endpoints.
* Take one extra unit on a further coordinate of an old $G$ edge.

For any $j$-vertex set $J$ of old boundary size $d$, the number of reserved coordinates incident to $J$ is at most $1202j+2d+1$. Indeed there are at most $1200j$ incident $H$ edges. The pairs are charged to their owners within $J$ and to at most one further owner per crossing edge.

Write $s_v=B\deg(v)$. At each vertex take $`s_v/2-1210`$ uniform independent random rows on the incident bits. They will be the nonrepeated part of the draws. We require simultaneously that the dual to their sum space $U_0$ has no nonzero word touching at most $m/2$ vertices and that the rows, restricted **off** $R$, are jointly independent. The latter ensures all reserved units independent modulo $U_0$, including the $m$ permissions $a_v$.

For each connected $J$ of size $j\le m/2$ the probability of a nonzero dual word touching exactly $J$ is at most

```math
 2^{1210j-2048d}\le 2^{-838j}
```

by the internal-bit count and $d\ge j$. In the other direction, consider a dependence of the restricted rows with nonempty coefficient selection at precisely the vertices of $J$. For each such selection the sum is uniform on the union of incident coordinates off $R$, by independence of the local random rows and surjectivity onto this union. Subtracting the size of this union from the total number of local rows bounds the base-two logarithm of the union bound by

```math
 -1210j-2048d+(1202j+2d+1)
 \ \le\ -7j-2046d . \qquad (12)
```

Use this second event locally on the same connected sets. For **all** $j\gt m/2$ combine the second events into one global event. By expansion on the complement, (12) is at most $-7m$ for each such $J$, giving global probability at most $2^{-6m}$. A disconnected small dependence restricts to one connected component since distinct components have disjoint incident edge sets. The same holds for a disconnected small dual witness.

Apply [the conditional avoidance argument](../l3-moving-schedules/adaptive.md#varying-a-linear-number-of-routes-in-place) through `90a92f6166142d2f3a39a16ea56bbc23b6a66f43`. Give each of the two local events bound $2^{-100j}$ and the global event bound $2^{-2m}$. The sum of bounds for events intersecting a set of $k\ge1$ vertices is at most

```math
 2k\sum_{i\ge1}(2^{40})^{2i-2}2^{-100i}+2^{-2m}
 \le k/4
```

eventually. Here disjoint sets use independent rows. Induct on the number of exclusions, first conditioning on the nonneighbors. Avoiding all the remaining neighbors costs a denominator at least $\exp(-k/2)$ by multiplying the smaller conditional bounds for avoidance. For the global event use $k=m$. Each probability above divided by this denominator is below its indicated bound. Therefore all requirements can be met together. Since $s_v\ge4096$, there is a row at each vertex to repeat 1206 times, giving exactly $s_v/2-4$ draws. No additional pin is needed.

## The options and their local ranks

Orient $H$ arbitrarily. At every nonisolated $v$ of $H$ make one block of options. Either leave it idle or activate exactly one extra edge using the [one extra free coordinate](fork.md#either-release-is-legal). Use the following possible shifts at $v$.

```math
 c_v,\qquad c_v+a_v,\qquad
 c_v+b_e\quad(e\ni v,\ e\in H),\qquad
 b_e\quad(e\text{ leaves }v,\ e\in H). \qquad (13)
```

Each shift uses only coordinates at that representative. The new edge for any option follows **one** incident $H$ route chosen at $v$, regardless of which old coordinate is shifted. Give every option its own private labels including coefficient leaves on the old check trees. This needs at most 2402 optional paths per such vertex. Each $H$ route is followed at most $4804$ extra times. The union visits a socket by at most

```math
 2^{38}+1+4804(1200+1)\lt2^{40}
```

paths, since the unextended $H$ paths have disjoint middle walks and at most 1200 endpoint occurrences per cluster. This also bounds endpoint degree. The original label banks and local tree bounds suffice even with the reservations. Use the same singleton idle convention and reserve all occupied rank groups at once. Each option adds $B/2$ free draws at each endpoint and replaces **one** duplicate at its designated end by a row supported on the extra coordinate and the indicated old shift. There is at most one such replacement per vertex even if it receives many new edges. Local check rank increases by $B/2$ at the receiving end and $B/2-1$ at the designated end, added over incident activations. Thus $2$ times rank minus incident count decreases by two at the designated end, violating the nondecreasing condition of [the earlier test](../l3-moving-schedules/coarse.md#marks-with-bounded-neighborhoods).

The sum space after projecting the new coordinates is $U_0$ plus the selected lines, with the full space in the new coordinates independently as in (4). The dual still has no short supported words. In any linear relation modulo $U_0$ with the permissions and the extra unit, each chosen shift using $c_v$ must have zero coefficient by its private coordinate. Each remaining pure $b_e$ can occur at only one end. Its coefficient must also vanish, leaving independent old units. Thus every layout is an independent-switch installation with the original closure orientations, parameter and small-group guarantees. Each nonisolated vertex admits both of the first two choices in (13). Two strings differing there cannot share a fixed forcing enlargement by the simultaneous use of those two options as in (5). This gives $2^{\Omega(t)}$ incompatible full strings at equal count and rank profile. Independent activation also supplies $\Theta(t)$ distinct counts in steps of $B$.

## Width before and after the restrictions

Take one block per vertex consisting of all its optional wiring and the designated permission leaf $a_v$. Isolated vertices of $H$ give singleton permission blocks. For (11) remove the permission leaves to the separate permission set, ignoring any now empty blocks. Whole blocks have bounded order, since the cluster and path bounds, label count, local ranks and tree sizes are absolute constants. On the logical side of the fixed quotient we may calculate with precisely the independent axes $a_v,c_v,b_e$.

To verify this identification, take the combined local homogeneous spaces on the reserved banks, permitting their simultaneous use for the width calculation. Enforce internal agreements within each block, with zero on all unused incidences. Each optional bank has a free extra bit. Given this bit the opposite end can compensate, and all other fresh channel equations can be met with zeros. Any feasible assignment transmits that bit to the indicated coefficient leaves by copying. Its only nonzero effect toward the old system is the corresponding old shift via the old check equations. The permission leaf contributes the ordinary switch bit. On imposing agreement with the fixed part, summing the old parity equations and eliminating copies as in (5) therefore gives exactly membership of the sum of these shifts and switches in $U_0$. Conversely this membership fills all remaining old paths and checks. The same calculation applies to any linear combination of the indicated directions, including multiple options at one site. Thus equality of images in $E$ is exactly equality of their coordinate sums in the stated independent axes. No unused fresh freedom creates additional discrepancy directions. In (11) each actual active bank gives one line and idle banks give zero. The permissions have their required three constant incidences. The true opened problem has a solution on every upper and every tested deletion.

For (1) the block image at $v$ contains its permission, $c_v$ when nonisolated, and each incident $b_e$ since both $c_v$ and $c_v+b_e$ are possible. These directions span it. The intersection across a cut is exactly the span of the crossing $b_e$. A binary tree on these $m$ blocks has a cut with both sides of size at least $m/3$, by descending from the root through a largest child until the first subtree of size at most $2m/3$. Hence this width is at least $2r$. Even splitting the permitted bank directions into separate local options does not lower the aggregate image if the blocks are kept.

For (11) no outside block and no permission supplies $c_v$. Thus all lines involving $c_v$ vanish at round one, **before** adding the retained spaces. Every pure line of an outgoing $b_e$ survives that round since the head initially supplies $b_e$ in its aggregate. Now only the tail supplies it, so it vanishes at round two. This proves the stronger case. The earlier width bound applies to enumeration of the aggregate states. It gives no cost lower bound for (11).

## Coupling the changing profiles

Use the original switch and parameter laws in **each** layout, including its independent translates. To compare a nested sequence, fix the same switch permutation and step, choose the required right sides for each layout from its own coset, and choose a coherent upper row there. Use a row with all switches closed for the fixed case. Translate each upper row to the same uniform internal assignment $\sigma$ with zero boundary, independently per piece as in [the nested coupling](../l3-moving-schedules/adaptive.md#coupling-and-one-schedule). Conditional on all chosen right sides and rows the translation of **each** layout is uniform. No equality of their cosets or distributions before translation is needed.

Turning on one previously idle option only enlarges the local difference lists. The new private directions contain zero. The old check trees use the same parity interiors, the added coefficients are at formerly idle leaves, and no old copy changes. Thus the translated upper lists are nested. On a moving deletion the designated bit is opposite to its $\sigma$ value. On a fixed deletion it is its $\sigma$ value. So each of these deleted lists nests separately as well. The conjugate trials need no common randomness between the two laws.

Use minimum scale at least $`\lceil\ell^2\rceil`$ and $o(P)$, the [parent progression](../l3-many-levels/switches.md#timing-and-laws) and the [same pin](../l3-moving-schedules/fusion.md#a-sweep-wholly-inside-the-remaining-promise) in the reviewed residual. At a tested time one may even insert the entire activation sequence above before advancing to the next time, using the terminal layout thereafter. It starts at the layout grown from the starting row and ends at the one to be released. These extra points are for measuring changes on a nested chain. No bounded-rank jump at the insertion and no new grid inequality are assumed. During the insertion the exterior is frozen. All upper and fixed points have phase six of (7), all the indicated moving deletions phase four. This costs **zero** additional changes for the sufficient timed scalar, including linearly many activations at the peak. Across the original timing the number of changes remains $O(P/\ell)$, with (6) at all original trials. The substitutions in (8) also hide every activation on these upper plateaus because the entire pinned face replaces the active piece there. Global sublinear height of a sufficient observer remains a separate question.

[Wide.lean](Wide.lean) checks the private-coordinate exclusion, closure under summing retained choices, the final injectivity step and three numerical margins. [wide.py](wide.py) checks 58 cuts of seven small multigraphs, 5,432 layouts and 10,548 translated targets after quotienting. It also checks numerical slack in the walk estimates. These tests do not sample the host. The asymptotic existence, routing on the actual host, rank calculations, couplings and resource bounds are hand proofs.
