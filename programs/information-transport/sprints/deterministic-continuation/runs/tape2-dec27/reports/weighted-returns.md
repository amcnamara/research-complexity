# Where one common pair pays after the marker

**Supervisor candidate · tape2-dec27 · [source and update](../../../../../OBLIGATIONS.md).** The [reviewed tradeoff](../tickets/tape2-check-trade/review.md) at `a25fd2cd27d2204b2334b5d75a723386275c0356` gives total movement on each verdict under one pair law per schedule. The [reviewed common sites](../tickets/tape2-check-joint/review.md) use negatives chosen for one machine. Here one law per schedule preserves actual regions of work on both verdicts for every included machine. It keeps their marker contents and a long part of their local execution **before each region can become sparse**. This is an additional hand argument. Neither review covers it.

## Statement

Take exactly the [trade source and enumeration](../tickets/tape2-source-pairs/trade.md) at `00a6203de16fc16c67f955a248179fc6786e8963`. Write
```math
N=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad Z=S\lceil\log_2 S\rceil,\quad
Q=2^{\lfloor(\log_2 Z)/2\rfloor-8},\quad H=Q\lfloor Q/t\rfloor .
```

Fix rational $`0\lt\mu\lt1/8`$ and an integer schedule $`t\to\infty`$ with $`t\le Q/\sqrt n`$. For large $`n`$, the first half is zero. The second half of the YES is the field projection of $`Q^2`$ independent fair bits. Its consecutive chunks of $`Q`$ letters each see distinct coordinates, with at most $`d=\lceil4/\mu\rceil`$ in common between different chunks. Use [the original ordering and circuit accounting](../tickets/tape2-source-pairs/joint.md#source-and-sizes) with either price for constants. All planted words are YES and the log of the full YES catalogue is at most $`8Z`$.

Use the ordinary [sprint machine](../../../SPRINT.md), deterministic and exact on all inputs, one pausable forward input, one local work head from blank and one verdict. No length, feedback, advice or reset. Normalize early decisions by stationary draining. Separate the real preparation through the advance off the zero half, then count work moves $`P`$ through arrival at the permanent marker and $`T`$ strictly afterwards through halt. Include holds. Differences below are from the tape **after the zero half**, common to both runs. Every step including preparation counts toward total time.

For a sufficiently large fixed $`C`$, include indices $`i\le n`$ with $`j=Ci`$, $`j^{13}\le t`$ and an exact machine with at most $`2^i`$ states and work symbols in the padded enumeration. There is a single choice of a genuine NO within $`33Z`$ suffix positions per seed, made before selecting a particular machine. The YES law is unchanged. Outside **one** original mass $`2^{-\Omega(H)}`$, every included machine satisfies one of the following on this pair.

1. Both reads reach $`R=\lfloor Bt/j^{12}\rfloor`$ moves, including equality on arrival.
2. The read counts agree below $`R`$. Both runs have the same read span. On a common collection of disjoint intervals inside that span the marker images and local histories through the observation below agree. Together those intervals took at least $`B/j^2`$ advances during the read. Both returns pay at least $`\lfloor BH/j^{10}\rfloor`$ moves inside them.

In the second case fix the index as $`n`$ grows. There are $`\Omega_i(B/Z)`$ intervals of width $`\Theta_i(Z)`$. On **each** such interval, before it first has at most $`r=\Theta_i(H/\log(2t))`$ differences, or through halt if it never does, both runs pay the following costs.

* $`\Omega_i(Z)`$ distinct internal edges each have $`\Omega_i(H)`$ post-marker crossings.
* At least $`r`$ sites different at marker arrival each have $`\Omega_i(H)`$ unit departures. The same sites and original symbols work for the pair. An individual symbol can turn over before its last charged departure.

For the first $`\Omega_i(BH)`$ post-marker moves the number of differences is always $`\Omega_i(B/(t\log(2t)))`$, even during pauses. The two charges may overlap. All locations are machine dependent. In particular one law at maximal $`t`$ keeps the unconditional $`\Omega_i(B\sqrt S)`$ conclusion and localizes the larger $`\Omega_i(Bn\sqrt S)`$ return when the read falls short. Changing $`t`$ can change the law. No efficient selection procedure, extra exponent, prescribed wrong column or simultaneous guarantee for all schedules follows.

## Choose the read grids first

Use the [stopped read](../tickets/tape2-source-pairs/joint.md#stop-each-reference-run) on the YES, ending at move $`R`$ or marker arrival with the move stop preferred. For this index set
```math
\begin{aligned}
W&=\lfloor Q^2/j^8\rfloor,\quad V=j^3 W,\quad b=\lfloor W/j^2\rfloor,\quad
a=\lfloor H/(nj^3)\rfloor,\\[0pt]
u&=\lfloor32 H/j^3\rfloor,\quad
r=\lfloor H/(j^3\lceil\log_2(2t)\rceil)\rfloor,\quad G=\lceil B/j^2\rceil.
\end{aligned}
```

These parameters diverge uniformly over included indices. Partition the suffix into complete $`H`$-letter intervals and a remainder. Protect the interval of any exposed unconsumed letter. A remaining interval is unread or entirely consumed. Partition the work line into tiles of $`W`$ cells with one shift per machine. In a tile numbered locally from zero, edge $`e`$ joins $`e-1`$ to $`e`$. Its two bands are the first and last $`b`$ internal edges.

Require that a consumed interval have all its advancing sites in $`[b,W-b)`$ of a single tile. In a random shift the probability of failure is at most $`(2b+2+\ell)/W`$ where $`\ell`$ is the distance walked between its first and last advances. Those walks are disjoint. The expected lost length is at most $`((2b+2)B+HR)/W`$. The expected number of read crossings of grid boundaries is at most $`R/W`$. Choose a shift within four times both bounds, resolving ties deterministically. Write $`X`$ for these crossings. Here $`HR/W=O(B/j^4)`$ since $`tH\le Q^2`$.

Reuse the [full-portion argument](../tickets/tape2-source-pairs/joint.md#a-tile-cannot-account-for-too-many-advances-on-typical-inputs) with this shift. A tile has weight $`v`$ equal to its observed advances. Discard tiles with $`v\ge V`$ and those with more than $`V/Q`$ read visits. For clarity, split a heavy tile after each $`V`$ advances. A full portion with at most $`V/(16Q)`$ visits has a code including both snapshots of length at most $`2iW+O(n+nV/Q)\le V/16`$. At least $`3V/4`$ distinct coordinates occur in full chunks there by the degree bound. Outside mass $`2^{-\Omega(V)}`$ every such record has at least $`2^{V/2}`$ patterns. The two snapshots let all such portions vary independently on this machine while restoring its observed endpoint, hence the remaining accepting computation. Thus these portions account for at most $`16Z`$ letters. Many-visit portions, tails and the other discarded tiles bring total loss to
```math
O(Z+Q(1+X+B/V)).
```
A terminal read fragment at an artificial stop leaves its exposed letter and unread suffix fixed. This argument uses no post-marker record. The constant four in the shift bound only changes the absolute loss constant.

Discard also the two extreme tiles of the observed span, tiles with more than $`a`$ read visits, and tiles with at least $`ba/2`$ internal read crossings counted with multiplicity. The extra lost length is at most
```math
2V+V(1+X)/a+2VR/(ba).
```
The second and third terms apart from $`V/a`$ are respectively $`O(B/j^6)`$ and $`O(B/j^4)`$ since $`nt\le2H`$. Also $`QX=O(Bt/(Qj^4))`$. Each surviving consumed interval has $`H\le v\lt V`$ and lies centrally in a remaining tile. Count every tile with these weight and regularity conditions as eligible. All estimates concern the original seed probability.

## Stop when enough advances are protected

Only for a read below $`R`$, observe the actual post-marker run. On each eligible tile freeze its crossing counts at the first configuration with at most $`r`$ differences on it. Test at marker arrival and after every transition including a stationary edit. If no such configuration has yet occurred use counts to the current observation. Call an internal edge high once it has $`u`$ crossings under this convention. Mark an eligible tile once it meets **both** tests.

1. At least $`\lfloor b/2\rfloor`$ internal edges are high.
2. At least $`r`$ sites different at marker arrival have both incident edges internal and high.

Stop the global observation when marked tiles have total advance weight at least $`G`$, or earlier at true halt. Crossing a single edge affects at most two tiles, so discard all marked tiles at cost at most $`G+2V`$ in letters. The marks are monotone, even if the tape has since been cleaned. We will exclude a deficient halt by a product of accepting mixtures.

Together the losses including at most $`(n+1)H`$ for endpoints and remainder leave at least $`B/(2H)`$ complete intervals common to the list. Indeed $`\sum_i j^{-p}\le2/C^p`$ for $`p\ge2`$, while $`nZ`$, $`\sum_i QB/V`$ and the other polynomial-in-$`n`$ multiples of $`Z`$ are $`o(B)`$. The heavy-tile exceptions sum to $`2^{-\Omega(H)}`$ since $`V\ge H`$ eventually.

## Two records for an unmarked tile

Use one record for each common interval, indexed by its position. Per machine use an unread flag or the following information. During a read stopped by the move cap, use the whole tile through the stop. For a cheap read use one of two choices below. Always describe a single contiguous region during reading, with **all** its read visits from the common starting tape. Save states, sides, positions, flags, move counts, extrema, absolute input cursors and held letters at the ports. Positions are relative to the starting work head. All read quantities fit $`O(n)`$ bits per visit. This fixes the consumed side positions too. Steps, writes, advances and exits belong to the departure cell.

**Too few high edges.** Each band contains an edge with fewer than $`a`$ read crossings and fewer than $`u`$ later crossings through its tile's local endpoint. Otherwise the edges with at least $`a`$ read crossings, fewer than half the band by regularity, together with the high edges would cover it. Use these two edges to crop the tile for the entire read. The central interval of advances is inside the cropped region. It has at most $`2a+1`$ read visits. Donate the same region after marker arrival through the local endpoint.

**Too few charged sites.** Donate the whole tile during the read. For the return use the cells between its two extreme internal edges with fewer than $`u`$ crossings, with empty interior if there are fewer than two. Outside this interior give all marker differences from the common starting tape. Apart from the two boundary cells of the tile and at most two cells touching the extreme low edges, every exterior site has two high internal edges. Thus the exterior list has at most $`r+3`$ entries. This is the [fringe count](../tickets/tape2-motion/Paid.lean) with the two outer cells allowed separately.

For either return region give the ordered list of its visits through the local endpoint, at most $`2u+1`$. Give sides, states and flags at $`O(i)`$ bits per visit. Only initial and interrupted visits need extra offsets. At a sparse endpoint give the exact interior image by listing its at most $`r`$ differences. At a global endpoint without a sparse stop give the stop or terminal tag. Only relative positions inside the read tile are needed. Even an excursion beyond every recorded tile can be arbitrarily long. No elapsed time, remote head position or total later count is sent.

Rank a sparse subset of the tile by size and index and send its symbols. Since $`W/r=O(t\lceil\log_2(2t)\rceil)`$ uniformly, each list costs $`O(n+r(i+\log(2t)))`$ bits. Including all headers the per-index charge is
```math
O(n+na+iu+r(i+\log(2t)))=O(n+iH/j^3).
```
Choose $`C`$ large for the absolute field constants. Summing over $`i`$ gives at most $`H/16`$ including the interval index, since $`n^2=o(H)`$. Unlike a total-time record this price stays finite even when long excursions precede the local payments.

## Supply and replay

For a fixed short descriptor, take as side inputs all letters consumed by each recorded read region outside the chosen interval. In either geometry its region lies in one of the original light tiles. Its positions meet at most $`3V/Q`$ chunks, since this holds for the containing tile by its advance and visit limits. The side positions themselves are specified by the ports. With whole chunks in the target, the number of its unique coordinates absent from the side union is at least
```math
H-d(H/Q)^2-\sum_i3dHV_i/Q^2\ \ge\ 3H/4
```
eventually, writing $`V_i`$ for the individual widths in advances. Indeed $`H/Q^2\le1/t`$ and $`V_i/Q^2\le j^{-5}`$. For fixed side-coordinate values, before conditioning on occurrence of the descriptor, each target pattern has probability at most $`2^{-3H/4}`$. Thus the event that a specific descriptor occurs with fewer than $`2^{H/2}`$ compatible patterns costs at most $`2^{-H/4}`$ after averaging over side values. Union over short descriptors costs at most $`2^{1-3H/16}`$. This prices the adaptively chosen bands, sparse stops and all index choices. It requires no independence between machines.

Select $`m=\lceil32Z/H\rceil`$ common intervals, avoiding reuse of a containing tile within any machine. Each choice removes at most $`1+\sum_i V_i/H=O(1+t)`$ intervals. There are enough since $`B/(Zt)\to\infty`$. For each interval independently use one seed witnessing the joint descriptor, selected pattern and fixed sides. Different intervals may have different witnesses. A machine that stopped before an interval needs no donor there. An exposed stop letter cannot vary.

Replay the reading regions in reference order with the matched read ports. The same held symbol is specified on both sides of a crossing even if the input pauses there. All advances outside the targets consume the old values by the side condition. A donor region starts on the common tape and only its own departures can write it. Its extrema and move totals match. Hence both the span and read price are preserved. An observed move threshold is a lower bound even if it is attained earlier on the mixture.

After arrival, the cropped regions start on their donor contents. In the whole-tile case the exteriors already agree with the reference and only the interior starts from the donor. Split the reference path at region changes and any handoffs inside visits. On each changed interior take its donor visits in order through that interior's own endpoint. At a sparse split match state, landing offset, image and marker phase, then resume the reference. If the sparseness arose on an exterior step, the interior has stayed unchanged since its last completed departure and can hand back there. With no interior departure its marker image already matches. A crossing writes only on departure. For an interior kept through the global endpoint use the complete list with the recorded final flags. This is the [separate-endpoint induction](2026-12-27-172733-local-stops.md), now with a choice of how much of the **read** to replace too. The ordering of sparse times need not agree. Stops serve to select fragments on the reference. They need not trigger on the mixture.

Every retained marked tile is outside all replacement regions. All its departing steps are the reference steps in order, starting from the same marker image. In particular its internal excursions, stationary edits and first sparse test through its last paid step agree. Steps outside the tile cannot make it sparse. This argument applies even when the total elapsed times of different visits change.

The product has at least $`2^{16Z}`$ words within $`mH\le33Z`$ bits of the reference. If a cheap reader halted with insufficient marked weight it would accept **every** word by the same replay through its true halt. The catalogue excludes this. Each other reader reaches its required fragment on each mixture by determinism. Take the first genuine NO in the product in a fixed order, or any of at least $`2^{16Z}-2^{8Z}`$ choices. On exceptional seeds take a genuine NO by varying the first $`33Z`$ bits of the suffix, possible by the same count. This supplies the one claimed law on the original marginal.

## Movement and persistence

There are at least $`G/V`$ protected tiles on either cheap-read execution. In each, select $`\lfloor b/2\rfloor`$ high internal edges and their first $`u-1`$ crossings. On each of $`r`$ marked sites take the first $`u-1`$ unit departures, possible since the incident crossings total at least $`2u`$ and arrivals and departures differ by at most one. Dropping the last available transition makes the payments strict before any clearing transition. Edge lists are disjoint from each other, and departure lists are disjoint from each other. Use the edge lists alone for time. With $`p=\lfloor b/2\rfloor(u-1)`$,
```math
pG/V\ \ge\ BH/j^{10}
```
eventually, since $`\lfloor b/2\rfloor\ge W/(4j^2)`$ and $`u-1\ge16H/j^3`$. Before $`pG/(2V)`$ later moves at most $`G/(2V)`$ tiles can have exhausted these lists. Throughout that interval at least $`G/(2V)`$ have more than $`r`$ differences each. Indeed one can keep the same set by taking the tiles still owing moves at the end. This proves the duration and space assertions without requiring any particular symbol to survive. They hold separately on the two executions.

The [folded-reader obstruction](../tickets/tape2-source-folds/separation.md) concerns matching a fixed positive fraction of $`BZ`$ later moves with a sufficiently dense set of matching boundaries. Here $`H/Z\to0`$ and returns are compared on selected regions. This does not reverse that obstruction. The price of duplicated read records still enters through $`nt\le2H`$.

## Verification

[WeightedReturn.lean](WeightedReturn.lean) checks the two-color covering test for an edge, the one-step overshoot inequality and the protected advance weight still live at an early sample. Lean 4.19.0 with trust zero reports only `propext`, `Quot.sound` and for `port` also `Classical.choice`. [weighted_return.py](weighted_return.py) tested 1,331 band choices, 1,443,096 sparse exterior cases including 6,812 attaining the bound, and 17 schedules with 42,512 included index occurrences. The separate [variable-duration replay](tile_routes.py) again passed 49,152 mixtures. These are local diagnostics. The whole-machine reduction, estimates and joint law are handwritten and await an independent challenge. Priority is open.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j2 "../$d/reports/WeightedReturn.lean")
python3 -B "$d/reports/weighted_return.py"
python3 -B "$d/reports/tile_routes.py"
```
