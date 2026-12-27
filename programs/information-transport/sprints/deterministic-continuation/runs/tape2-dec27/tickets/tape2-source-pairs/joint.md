# The same nearby NO for a growing list of machines

**SOURCE · [source obligation](../../../../../../OBLIGATIONS.md) · candidate.** Keep the planted marginal of [MOTION](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md). One law of genuine pairs works simultaneously for all fixed uniform deciders with an arbitrarily slowly diverging loss in the post-marker bound. For any **fixed finite** list there is no asymptotic loss. The infinite-list conclusion here is weaker than a constant-factor result for every fixed machine.

## Quantifiers

Use $`N=2^n`$, $B=N/2$, $F=0^B$, fixed rational $`0\lt\mu\lt1/8`$ and

```math
S=\lfloor N^\mu\rfloor,\quad L=\lceil\log_2 S\rceil,\quad Z=SL,\quad
Q=2^{\lfloor(\log_2 Z)/2\rfloor-8},\qquad d=\lceil 4/\mu\rceil .
```

Here $Z$ denotes the scale. We use $8Z$ as a generous bound on the log catalogue size. All claims are for sufficiently large $n$. Take **any** integer $`r=r(n)\le n`$ tending to infinity. There is one distribution of $`(Fy,Fz)`$ per length chosen before a particular machine. The first member is YES, the second NO, and their distance is at most $33Z$. The YES seed is uniform, with no deletions. One may toss a fair coin after the draw to choose a verdict.

Use the [sprint model](../../../../SPRINT.md) with no additional observations. A fixed finite deterministic control and fixed finite alphabet operate on an initially blank two-way tape with one local head and a separate pausable forward input. One step reads the scanned symbols, can write only the current work cell, moves that head by at most one and advances the input by zero or one. There is one final verdict on the full domain. No supplied length, advice, reset, clock, marker signal or position observation. Drain any early verdict without work moves or edits, retaining the answer in the state. The endmarker is permanent.

For each machine write $P_0$ for work moves through the advance off $F$, $`P^+,P^-`$ for moves from that cut to first arrival at the marker and $`T^+,T^-`$ for moves from there through halt. Include all holds in the relevant phases. The common prefix, including all preparation, really runs from blank. The cut is before the next inspection, so state, tape, head, and history are shared within a pair. A run costs $`P_0+P^\pm+T^\pm`$ moves. All steps count in time, which bounds this quantity and the input length from above. There is no upper bound on $P_0$ and no credit for edits or retained symbols.

In a fixed enumeration take the first $r$ descriptions, keeping exact deciders with at most $`2^r`$ states and work symbols each after normalization. Outside **one** set of seed mass $`2^{-\Omega(Z/r^{11})}`$, simultaneously for each such machine, at least one of these holds.

```math
\begin{aligned}
& P^+\ge rB,\qquad P^-\ge rB, \\[0pt]
& P^+=P^- \lt rB,\qquad
\min\{T^+,T^-\}\ge \left\lfloor BW/r^{12}\right\rfloor
=\Omega(BZ/r^{20}),\qquad W=\lfloor Q^2/r^8\rfloor .
\end{aligned} \qquad (1)
```

Every fixed machine is included eventually. For every fixed $`A\gt0`$, if $`P^+\le AB`$, the second line holds on the same good event for all large $n$. The guarantee is joint, before conditioning on a cheap read. The post-marker bound divided by $B$ tends to infinity. In fact for any prescribed loss $`f(n)\to\infty`$ choose $`r=\min(n,\lfloor f(n)^{1/20}\rfloor)`$ eventually. This gives at least order $`BZ/f(n)`$ with one law for that choice of loss. For a fixed finite list and fixed $A$, take $r$ a sufficiently large **constant** exceeding $A$ and covering the list. Then the second line gives $`\Omega(BZ)`$ and the tail is $`2^{-\Omega(Z)}`$. The constants for that version can depend on the whole list.

The enumeration selects the law. No decision procedure for recognizing exact deciders, efficient sampler or common constant over the infinite list is claimed.

## Source and sizes

In $y$ use the exact field projection on $B$ entries of [field.md](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md#a-larger-read-allowance-at-fixed-exponents). Each consecutive chunk has $Q$ entries. Its high address bits give the padded polynomial coefficients, of degree at most $d$ eventually. At the low field argument $x$ output $`U_{x,p(x)}`$ from $`Q^2`$ independent uniform bits. Use the same field and address convention throughout. A chunk uses distinct coordinates. Different chunks share at most $d$ by the root bound.

Use binary AND and OR, unary NOT, free primary inputs, fan-out and output choice. The field evaluation costs $`O_\mu(n^2)`$ and the cited subset lookup costs at most $`4Q^2/l+2l+2^l+O(L)`$, with $l$ the largest power of two at most $L/2$. This is at most $`S/4096+o(S)`$. One AND with the high address bit gives the zero first half. Free constants or unit-cost constants give the same decisions at these thresholds by propagating constants on nonconstant outputs. Padding to $S$ gates and choosing an output gives at most $`(n+S+2)(3(n+S+2)^2)^S\le 2^{8Z}`$ YES tables.

Use further parameters

```math
V=r^3 W,\qquad H=Q\lfloor W/(r^3Q)\rfloor,\qquad D=\lfloor BW/r^{12}\rfloor .
```

Thus $`W=\Theta(Z/r^8)`$, $`H=\Theta(Z/r^{11})`$, and $`V/H\le 2r^6`$. The quantities $Q$, $`H/Q`$ and $`B/Z`$ dominate every fixed polynomial in $n$. Numerical inequalities below hold uniformly for $`r_0\le r\le n`$ with sufficiently large constant $`r_0`$ depending on the exponent. This includes the constant-list case.

## Stop each reference run

Fix $U$. Watch each included machine separately on $Fy$. Start after $F$. If the reading phase reaches $rB$ moves, stop there, including the transition just taken. Give this rule priority on a tie at marker arrival. Otherwise watch the complete reading phase and then stop at the earlier of $D$ further moves and a true halt. These are analytical stops with no machine-visible effect. At a truncated read keep the currently exposed letter fixed if there is one. The purpose of an observation ending early is to prove that a real trajectory includes that fragment. Its actual verdict must still be reached.

Tile each work line at width $W$ relative to its head at the cut. Each machine has its own shift. There is a shift with at most $`2rB/W`$ boundary crossings during the observed reading and at most $`2D/W`$ during the observed post-marker part. Average the sum of the two counts divided by their respective budget averages. Ties and all other choices can be resolved in fixed orders.

For a tile, list visits separately before and after marker arrival, in the tile's local order. Assign input advances and crossings to the departure cell. Split at the marker cut, a stop and the marks below. Include landings with a terminal flag even if a visit has no further action. During reading give entry and exit positions, states, input cursors, held letters, sides and flags. Include the move count. These take $O(n)$ bits per visit, since work positions **relative to the cut head** and observed counts have magnitude at most $`rB+D\le N^2`$ eventually, and $`r\le n`$. No absolute coordinate from the precomputation is required. For later visits give sides, states and flags at $O(r)$ bits per visit. Interior starts and endpoints have offsets. Include the total post-marker moves of this tile in $O(n)$ bits. Per-tile headers include identities, shift, machine index, counts and endpoint information with bounded fields first. The initial tape for this machine at the cut is common to all seeds. The finite lists can be decoded without time stamps. The constants in the field lengths are absolute.

### Exchange rule

In one run a complete tile with matching records can be replaced by the recorded visits of another run on the same machine. Use reference order across tiles. Each visit starts after the recorded incoming crossing or at the common start. Its tape comes from its own previous visits, since a crossing writes only at departure. The same states, sides and landing positions link it to the next tile. Before the marker, reference cursors fix the positions consumed, and the recorded held letters at ports agree even across successive visits with no advance. Consequently the assembled input is precisely the concatenation of the consumed strings in reference order with any unread tail supplied separately. An exposed but unconsumed letter at a read stop must agree. At the marker only that permanent symbol remains. The visits of a replaced tile can continue on its **own** marker contents. Move counts preserve each phase total. The artificial endpoint need not be the first trigger on a mixture. A true terminal verdict is preserved when the reference halts. No equality of durations or stationary step counts is required.

The same induction works for part of the reading visits of a tile if full snapshots match at both joins in its local history. For that version leave everything after the observed reading on the reference. It works also for an artificial read stop followed by the untouched tail. These rules are the stopped exchange of [opposite.md](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/opposite.md#short-local-records) with a bounded post-marker move horizon.

## A tile cannot account for too many advances on typical inputs

We need **whole** tiles with little other input, even for layouts that fold or repeatedly reuse the tape. Write $a$ for a tile's number of reading visits and $v$ for its number of observed suffix advances. Summed over tiles of one machine the former is $`O(1+rB/W)`$. We show that the positions on tiles with $`v\ge V`$ cost a negligible fraction of $B$.

For every such tile cut its ordered reading history after each group of $V$ advances. Keep the full portions and ignore the remainder. Give each full portion its reading records and two full tile snapshots, including the first and last if necessary. State, cursor, offset and exposed-letter fields cover interior cuts. There are at most $B/V$ full portions per machine and $`O(1+rB/W+B/V)`$ visits including the splits. Use only portions with at most $`V/(16Q)`$ visits. Each of their records costs at most

```math
2rW+O(n+nV/Q)\le V/16 .
```

Each visit consumes an interval. At most two endpoint chunks per interval are incomplete. The full chunks give at least $`7V/8`$ positions. They use at least $`7V/8-d(V/Q)^2/2\ge 3V/4`$ distinct seed coordinates since $`V/Q^2\le r^{-5}`$. The positions are fixed once the record is given.

For one record let its patterns be the consumed strings over its occurrences on the planted law. If there are fewer than $`2^{V/2}`$ such patterns, the probability of any occurrence of this record is at most $`2^{-V/4}`$. This uses the **unconditional** projection probability on the record's fixed positions. There are fewer than $`2^{V/16+1}`$ candidate binary descriptions, with identifiers included. Thus except on joint mass $`2^{-\Omega(V)}`$, each such portion on any reference admits at least $`2^{V/2}`$ patterns.

On a remaining reference all these portions of **one** machine can vary independently by snapshot exchange. At the end of the observed reading its configuration and any remaining input are the reference ones. Determinism and exactness make every mixed word YES. Disjointness of the consumed positions and the catalogue bound give at most $`16Z/V`$ such portions. Portions with more visits consume at most $`O(Q(1+rB/W+B/V))`$ positions altogether. The remainders on tiles with $`v\ge V`$ at most double the resulting bound on advances, since each has at least one full portion.

Also discard tiles with $`v\lt V`$ but $`a\gt V/Q`$. These cost $`O(Q(1+rB/W))`$ positions. Summing both discards over the list loses at most

```math
O\big(rZ+rQ(1+rB/W+B/V)\big)=o(B). \qquad (2)
```

The estimates hold for the observed portion of a read stopped anywhere, even when no marker has yet been reached.

## Common intervals and local information

Divide the suffix into intervals of $H$ consecutive input positions aligned to whole chunks, omitting a short final remainder. For each read stop discard the interval, if any, containing the first unconsumed letter. This also excludes any interval that straddles the stop. Discard any interval split across tiles by the reading of any included machine. Those two discards remove at most

```math
rH+2r^2 BH/W \le rH+2B/r
```

positions. Each split requires a crossing between advances of that interval, disjoint in time from those for other intervals on the same run. Now an interval in each machine is either entirely unread, beyond the exposed letter, or wholly consumed on one tile. Remove any of the latter intervals on a discarded tile of (2). Since the whole interval was consumed there, (2) covers this loss directly.

For each surviving interval $J$ form a **joint record** with its index, and for each machine either an unread flag or the complete record of this one tile through the observation endpoint. In the latter case include all reading visits, even the ones far away from $J$ in input order. Include the post-marker visits if there was a post-marker observation. A separate record is made for each interval. This does not align work-tape coordinates between machines.

Across all tiles and all machines, the total length of the whole-tile records, counting each only once, is

```math
O\big(nr(1+rB/W)+r^2(1+D/W)\big).
```

Indeed the numbers of visits are bounded by one plus the crossing counts in each phase. The machine can pass through a tile without consuming any input. Such visits are included. Each used tile record occurs in at most $V/H$ surviving interval records. Adding $O(nr)$ headers per interval, the sum of the joint lengths is at most

```math
O\left(\frac{nrB}{H}
+\frac VH\left(nr(1+rB/W)+r^2(1+D/W)\right)\right)
=o(B)+O(B/r^4).
```

The little-oh is uniform, also for fixed $r$. Take $`r_0`$ large. After discarding lengths above $H/16$ we have at least $`B/(2H)`$ intervals left.

### Side inputs of different machines

Fix a possible joint descriptor $u$ of length at most $H/16$. For its interval $J$ let $E$ be the union of **all other** input positions consumed by any of its recorded tiles. The visit cursors fix $J,E$. Each such tile has $`v\lt V`$ and $`a\le V/Q`$. Its consumed positions meet at most $`v/Q+2a\le 3V/Q`$ chunks. Because $J$ consists of entire chunks, the side positions are in other chunks. The number of seed coordinates of $J$ occurring only once there and absent from $E$ is at least

```math
H-d(H/Q)^2-3drHV/Q^2\ \ge\ 3H/4 . \qquad (3)
```

For repeated coordinates in $J$ count both endpoints of every collision pair. The last loss is at most $`3dH/r^4`$. This is where the growing list affects the scale.

For each value $s$ of the seed coordinates read on $E$, let $`\mathcal P(u,s)`$ be the set of input patterns on $J$ among planted seeds with that record and side value. Under the original uniform law conditioned **only on those side coordinates**, any given pattern on $J$ has probability at most $`2^{-3H/4}`$. We have fixed $u$ to specify the positions but have **not** conditioned the law on occurrence of $u$. Consequently

```math
\Pr\big[u\text{ occurs and }|\mathcal P(u,U|_{E}^{*})|\lt 2^{H/2}\big]
\le\sum_s\Pr[U|_{E}^{*}=s]\,2^{H/2-3H/4}=2^{-H/4}.
```

Here $`U|_{E}^{*}`$ denotes restriction to the seed coordinates indexing $E$. The potentially long side string is conditioned on inside this bound, never encoded at each interval. Union over fewer than $`2^{H/16+1}`$ descriptors excludes mass $`2^{-\Omega(H)}`$. In particular the choice of an interval, an offset or a stopping history after seeing the input costs no further union. Each remaining interval supplies $`2^{H/2}`$ or more possible changes **simultaneously**. A witness for one pattern can be taken from a single seed satisfying the joint record and every side value.

## Combine enough changes to force genuine NO

Two remaining intervals conflict if some machine consumes them on the same tile. Each interval rules out itself and at most $rV/H$ others. Greedy selection therefore gives at least

```math
\frac{B}{2(H+rV)}\ \ge\ m,\qquad m=\lceil32 Z/H\rceil
```

nonconflicting intervals. The last inequality holds since $`rV/H\le2r^7`$ and $B/Z$ dominates every polynomial in $n$.

Choose a supplied pattern independently on each selected interval. Use its witness's whole tile in each machine that has consumed it, keeping the other tiles of that machine unchanged. The side values ensure that every replacement consumes the original bits **outside its interval**. No other selected interval was consumed there. Unread intervals change no transitions through the stop. At held but unconsumed positions the port labels or the separately protected stop letter ensure the required equality. Thus these are the **same input words** for all machines, despite possibly unrelated tape layouts. The exchange rule realizes the recorded totals on every one.

The product has at least $`2^{mH/2}\ge2^{16Z}`$ distinct words changing at most $`mH\le33Z`$ suffix bits. If any cheap-reading reference halted before $D$ later moves then every such word would be accepted by that exact decider, contradicting the catalogue. Hence every cheap-reading reference and every mixture completes at least $D$ post-marker moves. For a read stop the entire stopped reading fragment is preserved, including its move count. Subtracting the entire YES catalogue leaves at least $`2^{16Z}-2^{8Z}`$ genuine NO choices with (1). These conclusions are about real executions. A guessed machine could additionally have an immediate rejecting branch. Replaying a long branch would not eliminate that alternative.

For each good seed choose the first qualifying NO in binary order, or for example choose uniformly among the certified choices. Fix this rule once. For definiteness use the first. On exceptional seeds take the first true NO within the first $33Z$ suffix bits allowed to vary. Existence follows by the same catalogue bound. This last fallback promises only the label and distance. Together the two discarded probabilities are $`2^{-\Omega(H)}`$. Thus a single distribution works, with the original YES marginal, without allocating small separate success probabilities to different machines.

## What this changes

The [earlier stopped exchange](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/opposite.md) supplies machine-dependent changes and a common set of physical witnesses. Here the changes are common to all included machines. No common edited cells or common visited interval across machines is asserted. The [joint pairing at the payload cut](https://github.com/amcnamara/research-complexity/blob/6bd4a3e1cee00c44ef095573358437ef8490460d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-162350-columns.md) used a joint partition for a single scan. Here a whole local history carries a read count and a post-marker count, and the side positions are essential to combining witnesses.

An expensive check during the common zero prefix cannot know the fresh draw. An expensive check **while reading the fresh bits** can take the first alternative. A literal linear copy followed by one deferred scan cannot satisfy the second on typical pairs. The conclusion for the growing list loses a factor depending on $r$, even for its first member. Taking $r$ fixed after selecting a decider would change the law. The proof so far does not grant that change of quantifiers. It gives no exponent gain beyond all fixed powers of $S$. Hand proof pending independent review.
