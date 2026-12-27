# Common real edits on a genuine pair after marker arrival

**MOTION · candidate for [update](../../../../../../OBLIGATIONS.md).** Yes. One law selected before the particular machine gives a linear number of common later edited sites on both verdicts after a linear read. Each belongs to a heavily crossed constant-length block with a common marker difference. Both kinds of site can be selected distinctly within their own lists. The [spacing control](spacing.md) shows why the two lists need not intersect.

## Exact statement

Use the [density marginal and conventions](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#law-and-costs). Use binary logarithms and a fixed rational $`0\lt\mu\lt1/8`$. For large $n$ set

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad
Z=S\lceil\log S\rceil,\\[0pt]
Q&=2^{\lfloor(\log Z)/2\rfloor-8},\qquad
t=\lfloor Q/\sqrt n\rfloor,\qquad H=Q\lfloor Q/t\rfloor .
\end{aligned}
```

Use increasing binary addresses, binary AND and OR and unary NOT at unit price, free primary inputs, fan-out and output selection. Either free or unit-cost constants work. In the YES suffix $y$, each consecutive chunk of $Q$ positions has its own field polynomial $f$ with high address bits as padded coefficients. At low field argument $x$ the bit is $`U_{x,f(x)}`$ for $`Q^2`$ independent fair seed bits $U$. Use the exact ordering of the [source proof](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes). A chunk uses distinct coordinates and two chunks share at most $`d=\lceil4/\mu\rceil`$ by the root bound. I use the circuit and catalogue calculations there. Field evaluation costs $`O_\mu(n^2)`$, the subset lookup costs at most $`S/4096+o(S)`$ and one AND masks the first half. Thus all $Fy$ are YES. The entire YES catalogue has size at most $`2^{8Z}`$ by padding and counting gate lists, also with free constants.

The machine is a fixed exact deterministic full-domain decider with one blank two-way work tape and a separate pausable forward input ending in a permanent marker. One transition can replace only the scanned work symbol and move each head by at most one. There is no supplied length, clock, reset, position signal, advice or feedback. There is one final verdict. Charge every step including stays through halt. Drain an early answer with stationary work head and unchanged work symbols. This changes no edit or move count.

The common cut is just after advancing off $F$, before any suffix inspection. The entire prefix preparation from blank really runs and is charged separately without a cap. Measure differences from this machine's actual tape then. Write $`P^\pm`$ for the subsequent work moves through the advance onto the marker and $`T^\pm`$ for the moves strictly after arrival. A **later edit** changes a work symbol on a transition starting in the marker phase, including a restoration or stationary change. A same-symbol write does not count.

There is one choice of a genuine NO $Fz$ at distance at most $33Z$ from $Fy$ on **every** seed, keeping the YES marginal unchanged. It can change the negative selection in the earlier law. For each fixed machine, except on original seed mass $`2^{-\Omega(H)}`$, the following hold for large $n$.

* Each of $`P^++T^+`$ and $`P^-+T^-`$ is $`\Omega(B\sqrt S)`$.
* If $`P^+\le AB`$ for any fixed $A$, then $`P^-=P^+`$. There are $`\Omega(B)`$ **disjoint** blocks of constant length in the old read span. On both executions every such block contains the same chosen marker difference with the same symbol at arrival and the same chosen site of a real later edit. The edit from one symbol to another agrees. Every internal and both bounding edges have $`\Omega(H)`$ later crossings on each execution.
* In particular each execution edits $`\Omega(B)`$ distinct sites after arrival. It also spends $`\Omega(BH)`$ moves there, since at least $u$ crossings on both sides of a site force at least $u$ departures. Entrances exceed departures by at most one. Use one edited site per block for this count. Departures have unique origins, and an editing move can already be included in this bill.

Constants may depend on the machine and exponent and, in the capped conclusion, $A$. The exceptional probability is before conditioning on the read. No comparison of the clocks of the two executions is needed.

### Growing actual load

For some fixed $`c_{\mathcal M}\gt0`$ the following more detailed conclusion holds whenever $`P^+\lt\lfloor c_{\mathcal M} Bt\rfloor`$. Put
```math
a=1+\lfloor P^+/B\rfloor,\qquad \ell=\lceil\log(2a)\rceil .
```

Reads have the same move count and span, and $`\Omega(B/(aH))`$ common disjoint tiles of width $`\Theta(aH)`$ inside this span have the properties below. Together the tiles carry $`\Omega(B)`$ actual suffix advances. Inside **each** tile consider the common disjoint blocks of length $`\Theta(a)`$ certified below. Through that tile's first configuration with at most $`s=\Theta(H/\ell)`$ differences, or through halt if no such configuration occurs, we have the following on the pair.

1. Every certified block contains a marker difference and a later edit. All edges incident to the block have $`\Omega(H)`$ later crossings. Together the blocks in the tile contain $`\Omega(H)`$ distinct later edited sites. Each of them is within $`O(a)`$ of a marker difference.
2. At least $`\Omega(H/\ell)`$ pairs of a marker difference and an edited site can be matched within blocks, without repetition on either side. There are at least $`\Omega(H/a)`$ distinct certified blocks in the tile.
3. Across the whole tile $`\Omega(aH)`$ internal edges each have $`\Omega(H)`$ later crossings. This last set can extend beyond the certified blocks.

All selected sites, symbols at arrival, edits and departures through the witnessing fragments agree across the pair. A move causing the first sparse configuration may be counted. Thus in total there are $`\Omega(B/a)`$ distinct common edited sites and $`\Omega(B/(a\ell))`$ common matched pairs. The old edges alone supply $`\Omega(BH)`$ moves on each word. A fixed subcollection of order $`B/(aH)`$ tiles stays above $s$ on both paths throughout their first $`\Omega(BH)`$ post-marker moves, including pauses. Individual changed symbols can turn over.

## Use one stopping rule for all the local charges

This combines the [original advance weights and two cheap bands](https://github.com/amcnamara/research-complexity/blob/fe7179d28968a451b208a3bdc72169903355d5ed/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/weighted-returns.md#choose-the-read-grids-first) with the adaptive read width of density.md. Constants below are deliberately loose.

Enumerate normalized deciders with padding so that at index $i$ there are at most $`2^i`$ states and at most $`2^i`$ work letters. For a sufficiently large fixed integer $C$ set $`j=Ci`$ and $`G=2^{2i+10}j`$. Include exactly the exact deciders with $`1\le i\le n`$, $`j^{13}\le t`$ and $`G\le\sqrt n`$. Every fixed decider is eventually included. This semantic filtering is only for existence.

On the reference YES stop the read after $`R=\lfloor Bt/j^{12}\rfloor`$ moves or upon marker arrival, giving the move stop priority. Use $`p=\min(P^+,R)`$ in place of $`P^+`$ in $a,\ell$ for all parameter choices. Thus $`c_{\mathcal M}=j^{-12}`$. For this index choose

```math
\begin{aligned}
W&=j^4aH,\quad V=j^3W,\quad \beta=W/j^2,\quad
L=\lfloor H/(nj^3)\rfloor,\\[0pt]
u&=\lceil32H/j^3\rceil,\quad s=\lfloor H/(j^4\ell)\rfloor,\quad
b=G j^8 a,\quad h=\lfloor H/(G j^4)\rfloor,\quad M=\lceil B/j^2\rceil .
\end{aligned}
\qquad (1)
```

Here $W$ is tile width, $V$ is a cutoff in advances, $L$ a read crossing threshold and $b$ a small block length. From $`Q^2/2\le tH\le Q^2`$ and $`nt^2\le Q^2`$ we have $`nt\le2H`$ and

```math
a\le 2t/j^{12},\qquad V/H=j^7a\le 2t/j^5,\qquad
p/W\le B/(j^4H),\qquad b/H\le4/(j^4\sqrt n).
\qquad (2)
```

In particular even a full block at a cut fits an individual record. All scales needed in denominators tend to infinity uniformly except ones deliberately allowed to be constant.

### Reading geometry and discarded advances

Divide the suffix into consecutive intervals of $H$ bits made of whole $Q$-chunks, plus a remainder. Omit the remainder and intervals containing the exposed unconsumed letter of any move stop. Cost at most $`(n+1)H`$. Each remaining interval is entirely consumed or entirely unread for each index.

Use one translate of the grid of width $W$ on the work line per index, relative to the head at the common cut. Number cells of a tile from zero and let edge $e$ join $`e-1`$ to $e$. Require all advancing sites of each consumed interval to lie in $`[\beta,W-\beta)`$ of one tile. Under a uniform translate an interval with walk length $l$ from its first to its last advancing departure fails with probability at most $`(2\beta+2+l)/W`$. The translation must avoid a band of bad starts enlarged by at most the range of the walk. The walks are disjoint in time. The expected lost length and expected read grid crossings are therefore at most

```math
((2\beta+2)B+Hp)/W,\qquad p/W .
```

Fix a translate within four times both bounds by averaging. This choice uses only the read. Let $X$ denote its read grid crossings.

Give each tile weight $v$ equal to the number of its observed suffix advances. Exclude tiles with $`v\ge V`$ or more than $`V/Q`$ read visits. The [full-portion bound](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#repeated-use-of-a-small-work-region) applies. The pertinent details are as follows.

* Split the local read history every $V$ advances. A full portion with at most $`V/(16Q)`$ visits has a description with both tile snapshots and all visit ports of at most $`2iW+O(n+nV/Q)\le V/16`$ bits. These ports have the read data specified below, including interior cuts. Among the fixed consumed positions, complete chunks cover at least $`7V/8`$ letters. Pair collisions remove at most $`d(V/Q)^2/2`$ distinct bits, leaving at least $`3V/4`$ by (2) and large $C$.
* If that description admits fewer than $`2^{V/2}`$ patterns then its occurrence has original probability at most $`2^{-V/4}`$. Union over descriptions and even all integral sizes $`V\ge H`$ costs $`2^{-\Omega(H)}`$. This covers the adaptive choice.
* Otherwise all such portions on this index vary independently. Matching snapshots and ports restore the actual read history at joins. Their consumed positions are disjoint. Take the original unread suffix and continuation even for a read stop. All mixtures are accepted, so the catalogue bounds these portions by $`16Z`$ advances. Other full portions use fewer than $`16Q`$ advances per visit on average. The remainders on heavy tiles at most double that total full-portion allowance. The other excluded tiles cost at most $Q$ advances per visit. Splitting gives $`O(1+X+B/V)`$ visits, hence loss $`O(Z+Q(1+X+B/V))`$.

Now exclude both extreme tiles of the observed read span, tiles with more than $L$ read visits, and tiles with at least $`\beta L/2`$ internal read crossings including multiplicities. Further lost advances number at most

```math
2V+V(1+X)/L+2Vp/(\beta L).
\qquad (3)
```

In fact $`VX/L=O(B/j^6)`$ and $`Vp/(\beta L)=O(B/j^4)`$ using $`V/W=j^3`$, $`p\le Bt/j^{12}`$ and $`nt\le2H`$. An eligible tile passes these restrictions and has $`H\le v\lt V`$. Delete intervals using any excluded tile. Each already lies wholly on one tile, so this costs no more than the lost advances. No interval uses a tile with fewer than $H$ advances.

### Local scores and global endpoint

For reads reaching $R$ take no later record. Otherwise at arrival and after **every** later step, including stationary edits, test each eligible tile for at most $s$ differences from its own initial tape at the common cut. Freeze that tile's counts through this first sparse configuration. If no such configuration has yet occurred, use counts through the current configuration. An edge is high when it has at least $u$ post-marker crossings through this local endpoint.

Partition cells $`[1,W-1)`$ into full blocks of length $b$ from the left plus a remainder. For each full block $J$ let $`d_J`$ be its number of differences at marker arrival and $`e_J`$ the number of distinct sites actually edited after arrival through the local endpoint. Its incident edges include both bounding edges, all internal to the tile. Define

```math
w_J=\begin{cases}
\min(e_J,\ell d_J) & \text{if every incident edge is high},\\[0pt]
0 & \text{otherwise}.
\end{cases}
\qquad (4)
```

Mark an eligible tile once **both** conditions hold through its own endpoint.

* At least $`\lfloor\beta/2\rfloor`$ internal edges are high.
* $`\sum_J w_J\ge h`$.

Wait for total marked advance weight at least $M$, or earlier halt. Include the last transition. Use a separate flag for a real halt, allowing a terminal landing with no action. Marking is monotone and a step can newly mark at most one tile, since a change and an internal crossing belong to the departure tile. Delete all intervals using marked tiles. This costs at most $`M+V`$ advances even if the last mark arises from a large jump in (4). The clipped motion will follow from the first test inside the protected tiles. No later global trigger can force us to keep observing an unmarked tile after its budget has failed.

By (2) the centrality and marked losses summed over indices cost $`O(B\sum_i j^{-2})+o(B)`$. The heavy and visit losses preceding (3) total $`O(nZ+nQ+BQ/H)=o(B)`$, using $`Q/H\le 2/\sqrt n`$ and the summable powers of $j$ in $X$ and $`B/V`$. The terms in (3) are summable as well, with $`V\le2Q^2/j^5`$. Since $`\sum_i j^{-k}\le2/C^k`$ for $`k\ge2`$, large $C$ then large $n$ leave at least $`B/(2H)`$ input intervals simultaneously.

## One local description per surviving interval and index

Give the interval index. At each machine give an unread flag, or pick a read region as follows. It will be a single interval within the containing tile embracing all the chosen advances. Read donations are on this whole region. A move stop uses the whole tile.

**Too few high edges.** Take this case first on a below-cap read if the first marking test fails. In each of the two bands of $\beta$ internal edges closest to the respective tile ends, some edge has fewer than $L$ read crossings and fewer than $u$ later crossings through the tile's local endpoint. Indeed the edges with at least $L$ read crossings number fewer than $`\beta/2`$ in total. Together with the high edges they cannot cover either band. Use the cells between the two chosen edges for both reading and later donation. They include the central cells. There are at most $`1+2L`$ reading visits.

**Too little score.** Otherwise the second test fails. Use the whole tile for reading. For the return take as middle the cells between the first and last internal edges with fewer than $u$ crossings through the local endpoint, or the empty set if fewer than two exist. This middle uses later donation. The exterior uses the block code below.

### Ports and endpoints

Transmit grid, tile and region locations relative to the cut head, observation type, $p$, necessary counts and endpoint data. Use the [read replay fields](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#local-records-and-replay). Give **every** read visit of the chosen region, including those without advances. Include sides, states, start and exit positions, input cursors, held symbols at both ends, move counts and both work extrema. Protect the exposed letter at a move stop. These fields take $`O(n)`$ bits per visit or header since $`p\le N^2`$. A crossing belongs to its departure cell, including any simultaneous write or input advance. Record a terminal landing when needed. Never send an absolute hold time. Split even a continuing visit at marker arrival.

For either later donation give all visits through the local endpoint, also truncated at the global endpoint. There are at most $`1+2u`$, each using sides, states and flags for $`O(i)`$ bits. Only the permanent marker can be held. Supply offsets and states for starts or interrupted visits inside, the sparse or global endpoint kind, and any true terminal flag. At a sparse handoff give the **whole tile image** at that instant. Its at most $s$ differences from the fixed initial tape are specified by count, subset rank and symbols, costing

```math
O(n+s(i+\log(eW/s)))=
O\left(n+\frac{H(i+\log(2j)+\ell)}{j^4\ell}\right)
\qquad (5)
```

since $`W/s\le 2j^8a\ell`$ eventually. In the cropped case only the matching part inside the donated region is needed. Only bounded local positions are sent, even if later travel is unbounded.

### Exterior code for the score case

Use the actual full-block partition from (4). Give the raw marker symbols of the exterior part of the following exceptions.

* Include both tile ends and any remainder.
* Include blocks meeting either extreme low edge, where meeting means containing an endpoint. This covers split blocks, both sides of a lone low edge, and exterior cells next to a low edge. No such exceptions are needed if all edges are high.
* Include blocks containing the head at marker arrival or at this tile's observation endpoint when it is in the tile.

There are only constantly many exceptions. Their locations and symbols cost $`O(n+ib)`$. In each remaining exterior block all incident edges are high and all reference visits through the endpoint are complete. Encode it by a tag and one of two rules.

1. If $`\ell d_J\le e_J`$, give each marker difference by position inside the block and symbol. On the common starting tape this recovers the exact marker contents. Cost $`O(1+d_J(i+\log(2b)))`$ including a unary count.
2. Otherwise mark the $`e_J`$ cells ever edited through this endpoint. Give a unary count and their **initial and final symbols in spatial order**, where initial means at marker arrival and final means at the local endpoint. Give a table for each of the $`e_J+1`$ unchanged gaps, including both end gaps. Distinguish the empty gap. For a nonempty gap give the relation from an entry side and state to an exit side and state by a finite traverse that never changes any symbol there. Same-symbol writes and stays are allowed. With the marker fixed the relation has at most $`4\cdot 2^{2i}`$ bits. Send neither gap lengths nor edited offsets. Cost $`O(G(1+e_J))`$ including symbols.

The gap device is from [PREFIX's edit count](https://github.com/amcnamara/research-complexity/blob/2314ea47bf190742ada296cf53fb3d2025854276/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix/result.md#how-much-must-each-part-of-the-tape-explain). The final symbol list allows a handoff on a changed layout. The [earlier short-block test](https://github.com/amcnamara/research-complexity/blob/f764294eae518ddf7e41a07f1ed1dfafe218ddff/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-compress/return.md#describing-the-cut-in-a-tile) treats unedited blocks and sends exact symbols for qualifying blocks. Here a block can grow with load, so a single edit must not incur the price of all its symbols.

Since $`\log(2b)=O(G\ell)`$, the total for regular exterior blocks is at most
```math
O\left(G(W/b+\sum_J w_J)\right)=O(H/j^4).
\qquad (6)
```
This includes the price of every empty or unedited block. By (1)–(6) the **per interval** price of the whole record for this index, in every case, is bounded by

```math
O\left(n+nL+iu+ib+
 \frac{H(i+\log(2j)+\ell)}{j^4\ell}+\frac{H}{j^4}\right).
```

Counts and fixed fields determine record boundaries. The sum over included indices plus the interval number is at most $`H/16`$ for sufficiently large $C$ then $n$, using $`n^2=o(H)`$ and convergent sums of $`i/j^3`$ and $`\log(2j)/j^4`$. This direct length bound holds even if the same tile supplies $`V/H`$ separate records. Expensive tiles have already been removed at their original advance weights.

## Why the mixed trajectories really run

Take disjoint donated regions on distinct tiles for a given index. The input positions consumed by each are fixed by the read visits. Use the reference interleaving of regions and the matching visits from each donor in local order. Starting from the actual common cut, only a departure can write in its own region. Entry states and sites agree. At each read join the cursor and held symbol agree, including a chain of nonadvancing visits. If an advance and a crossing coincide, the landing uses the protected new letter. Within a visit the mixture supplies the donor's consumed letters. The read move count and span agree by the port fields, even with different elapsed time. A move stop witnesses the moves already taken. Later letters beyond its exposed letter are free. At arrival each substituted region has its donor marker image, all other regions the reference image.

### Complete visits to a block with relocated edited sites

In the second exterior rule match the reference edited sites to the donor edited sites by rank. They may be in different positions. At entry the corresponding symbols agree initially. On each step at one of these matched cells take the identical transition, maintaining equality of the matched symbols. This includes every edit, even a change immediately undone. A move toward the next such cell or boundary either lands there directly on both layouts or enters a nonempty gap on both, by the empty flags.

Every entry to a nonempty gap in the reference sequence in question ends by exiting the gap. There is no start or observation end inside these blocks. The reference never changes a gap symbol. Invoke the matched table on the donor gap with that entry side and state, obtaining the same exit side and state, with no update to the gap. This includes a passage returning to the same side. The landing is now at the appropriate matched cell or the corresponding physical block boundary. Induction over all the block visits thus realizes the reference port sequence. Each fixed block occupies the same interval, so states, sides and positions at exterior interfaces agree. No clock or interior position signal is available.

At a sparse handoff **the resulting block is exactly the reference block at that instant**. Indeed the mutable symbols now equal the reference final list by the step induction. By the extra final list in the record, this is also the donor's own final list on its own edited sites. Every donor gap still has its initial contents, which are its own final contents as well. Thus the replayed block equals the donor's actual final image in donor coordinates. The complete sparse image then identifies it with the reference in actual coordinates. The donor's own history of calls need not have matched. Matching only the initial ordered symbols would not supply this last inference.

### Different local endpoints

For a cropped return region or a middle use that region's donor visits in order through the specified stop. At each interface the departing move writes only on its own side. Exact exterior pieces and the unmodified complement take the reference steps. Gap-coded pieces use the complete-visit argument. These replacements can be interleaved even on adjacent regions. Outside the modified tiles the ordered sequence of actual transitions is unchanged.

If a sparse stop splits a middle or cropped visit, include its triggering step and match landing, state, marker phase and image, then use the reference remainder of that visit. This also covers a stationary change. A stop on exit leaves the last update in that region. If the stop is caused elsewhere the region has its last completed image, or its initial one with no departures. A mere landing makes no edit. Exterior pieces cut by the head endpoints were sent exactly. Thus every piece of this tile is ready to return to the reference at the specified handoff. This is the [separate local endpoint argument](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/persistence.md#local-handoff-when-visits-have-different-lengths) with an extra way to restore an exterior image. A sparse stop at arrival requires no post-marker action. At a global endpoint without an earlier handoff, there is no later access to justify. Record the final control and halt verdict if relevant.

The hybrid need not become sparse in the same order, or hit the observer's global threshold at the chosen stop. This is a legal fragment of an actual run, forced by determinism. A true halt stays a true halt.

## One choice across all machines

Apply the [joint side-value argument](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#one-choice-of-edits-works-for-all-the-readings). For a fixed binary record of one input interval let the side positions be the union, over all indices, of the **other** letters consumed by its read regions. At each index the original containing tile covers fewer than $V$ advances in at most $`V/Q`$ visits. Its advance positions meet at most $`3V/Q`$ chunks, bounding the side chunks even if a cropped region has many short visits. Side chunks are disjoint from the target's whole chunks. At least
```math
H-d(H/Q)^2-\sum_i 3dHV_i/Q^2
\ \ge\ H(1-d/t-6d\sum_i j^{-5})\ \ge\ 3H/4
```
positions in the interval have distinct seed bits unique there and absent on the sides.

Fix only the seed values used on those side positions. If fewer than $`2^{H/2}`$ patterns of the target occur with these sides and this record, the probability of the record is at most $`2^{-H/4}`$ by union over patterns. Average over side values **before** imposing occurrence of the record. Union over binary strings of length at most $`H/16`$ adds only $`2^{-\Omega(H)}`$ exceptional original mass. On the remaining references this gives at least $`2^{H/2}`$ choices on each surviving interval.

Choose $`m=\lceil32Z/H\rceil`$ intervals with no containing tile shared at any index where consumed. Greedy choice suffices since each excludes at most $`1+\sum_i V_i/H=O(1+t)`$, and $`B/(Zt)\to\infty`$. For each selected pattern choose one witness seed with the full matching record and side values. Supply its region to **every** machine that consumed that interval. No other selected position is consumed in that region. An unread change lies beyond an exposed stop letter. Thus every machine sees exactly the same input mixture, in spite of its own grid and stopping times.

There are at least $`2^{mH/2}\ge2^{16Z}`$ different words within $`mH\le33Z`$ positions. If a below-cap reference halted short of the mark target it would accept every mixture by the replay, contradicting the full YES catalogue. Thus every included reader either made the move stop or paid the marked-tile cost. At least $`2^{16Z}-2^{8Z}`$ mixtures are genuine NOs. Use fixed tie-breaking and take the first such one. On exceptional seeds vary the first $33Z$ suffix bits instead and take a NO there by the same count. This defines one law, with semantic choices that need not be computable. The genuine rejection is compulsory because a deterministic decider has a single execution. With local guesses even the existence of an expensive replayed branch cannot preclude an immediate rejecting branch on every input.

## Extracting disjoint charges

Marked tiles were excluded from every donation on that index. Their complete marker images and histories up through the witnessing observations agree on the YES and **all** the mixtures. In particular any first sparse instant on such a tile is determined by its own departing steps and initial contents. Interior edges and every edited cell in (4) are entirely on the protected tile. There is no loss from edits on the opposite side of a substituted boundary.

Let $k$ be the number of marked tiles on a below-cap read. They have at least $M$ advances and each has fewer than $V$, so $`k\ge M/V=\Omega_{\mathcal M}(B/(aH))`$. Each supplies at least $`\lfloor\beta/2\rfloor`$ distinct internal high edges. Selecting their first $u$ crossings pays at least
```math
(M/V)\lfloor\beta/2\rfloor u \ \ge\ BH/j^{10}
```
for large $n$, with no edge used more than $`u\le W`$ times. These are common old-edge movements. The move-stop alternative gives $R$ read moves on each verdict. Since $`t=\Theta_\mu(\sqrt S)`$ and $`H=\Theta_\mu(n\sqrt S)`$, the unconditional bound follows.

Call the blocks with $`w_J\gt0`$ certified. In every marked tile

```math
\sum_{\text{certified}} e_J\ge h,\qquad
\sum_{\text{certified}}\min(e_J,d_J)\ge h/\ell,\qquad
\#\{\text{certified blocks}\}\ge h/b .
```

This follows term by term from (4). Within a block pair an arbitrary subset of the larger set bijectively to the smaller one. For fixed index $`h=\Theta(H)`$ and $`b=\Theta(a)`$. At bounded load, taking just one pair per certified block proves the constant-length conclusion. Choose the first genuine post-marker change at each selected edited site. One transition writes at only one site. Do not add this count to the departure count or count visits to two adjacent blocks as two different traversals of their shared edge.

Finally keep $`q=\lfloor\beta/2\rfloor u`$ selected internal crossings per protected tile, in their common global order after ignoring all other moves. They occur by that tile's first sparse time if finite. Among the first $`K=\lfloor kq/4\rfloor`$ entries of this list, at least half the tiles have used less than half their quota. Fix those tiles. By the $K$-th post-marker move in **any** run only a prefix of those entries can have occurred. An earlier clearing, even in a pause, would have completed a tile's list. Hence these same tiles remain above $s$ throughout. This gives $`\Omega(B/(a\ell))`$ simultaneous differences through $`\Omega(BH)`$ moves and thus $`\Omega(B^2H/(a\ell))`$ differences summed over move times. Neither a delay until the first edit nor an extra time factor follows from that sum.
