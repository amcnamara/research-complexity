# The same changed cells on one fixed law of opposite decisions

**MOTION · candidate · [update](../../../../../../OBLIGATIONS.md).** Yes. On one pairing fixed before the individual machine, after a linear read of the planted suffix there are $`\Omega(B)`$ common changed sites with $`\Omega(H)`$ later departures each, on **both** executions. Without a read cap each execution still costs $`\Omega(B\sqrt S)`$ moves after the prefix. The proof also locates the large return cost on the old span when the read is more expensive.

## Law and costs

Keep the [planted marginal and maximal schedule](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md). Use binary logs, fixed rational $`0\lt\mu\lt1/8`$, and sufficiently large lengths. Set

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad
L=\lceil\log S\rceil,\quad Z=SL,\\[0pt]
Q&=2^{\lfloor(\log Z)/2\rfloor-8},\quad d=\lceil4/\mu\rceil,\quad
t=\lfloor Q/\sqrt n\rfloor,\quad H=Q\lfloor Q/t\rfloor .
\end{aligned}
```

Use increasing binary address order. For each chunk of $Q$ suffix positions, the high suffix address bits give the padded coefficients of a distinct polynomial $p$ over the fixed field of order $Q$, exactly as in [SOURCE](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes). Its degree is at most $d$ eventually. At the low argument $x$ the bit of $y$ is $`U_{x,p(x)}`$, for $`Q^2`$ independent fair bits $U$. One chunk uses distinct coordinates. Two chunks share at most $d$ by the root bound.

All $Fy$ are YES for exact MCSP with binary AND and OR and unary NOT at one gate each, free primary inputs, fan-out and output selection. Indeed Horner evaluation using binary convolution and fixed linear reduction costs $`O_\mu(n^2)`$. With $l$ the largest power of two at most $`L/2`$, shared row and column indicators and all column subset ORs for the seed lookup cost, including masking and combining rows, at most $`4Q^2/l+2l+2^l+O(L)\le S/4096+o(S)`$. Add one high-bit AND. Either free or unit-cost constants work by propagation for nonconstant outputs and the ample budget for constant ones. With $`b=n+S+2`$, padding by unused gates gives at most $`b(3b^2)^S\le 2^{8Z}`$ full YES tables even with free constants.

We choose $Fz$ a genuine NO at distance at most $`33Z`$ in the suffix on **every** draw, without deleting a seed. This is a new simultaneous choice of negatives with the original YES marginal. No claim about an already selected tie-breaking choice of $z$ is needed.

Use the [sprint model](../../../../SPRINT.md#target-and-failure-tests). A fixed deterministic finite control and alphabet start from blank on one two-way work tape, with a separate pausable forward input and permanent marker. Each step inspects the two scanned letters, writes at most the current work cell and moves each head by at most one. There is one exact decision on the full domain, without length, advice, clock, feedback or reset. Drain an early verdict with stationary work head and no writes, remembering the verdict. Count the real preparation $`P_0`$ through the advance off $F$, the read $`P^\pm`$ from there through the advance onto the endmarker, and the return $`T^\pm`$ from arrival through halt, all in **unit work moves**. Every step, including each hold, counts in time. Each execution pays its own $`P_0+P^\pm+T^\pm`$. The configuration after $F$ is the actual common one for that machine, before any suffix inspection. It can be arbitrarily expensive and its tape can be nonblank.

For every fixed such decider, except on original seed mass $`2^{-\Omega_\mu(H)}`$, both executions require $`\Omega_{\mathcal M,\mu}(B\sqrt S)`$ moves from that cut. On the **same event**, for each fixed positive $A$, if $`P^+\le AB`$ then $`P^-=P^+`$ and there are $`\Omega_{\mathcal M,A,\mu}(B)`$ work cells with all of the following properties.

* At marker arrival they have the same symbol on both runs at each site, different from the symbol there just after $F$.
* On each run the two incident edges of every such site are crossed at least $`\Omega_{\mathcal M,A,\mu}(H)`$ times each **after** arrival. The local departure sequences witnessing this can be kept identical, including direction and state.
* Each such cell supplies at least that many departures. Indeed if both incident counts are at least $u$, the number of entrances plus departures is at least $`2u`$ and entrances exceed departures by at most one. Summing departures across these sites counts distinct moves within each run.

Thus $`H=\Theta_\mu(n\sqrt S)`$ gives $`\Omega_{\mathcal M,A,\mu}(Bn\sqrt S)`$ post-marker moves on this set alone. The probability assertion is before conditioning on a cheap read. Marker symbols can subsequently turn over. Common cells here mean common **between the two runs of the same machine**.

## One width per observed read

Keep SOURCE's enumeration padded so the normalized description at index $i$ has at most $`2^i`$ states and work letters each. At length $N$ take all exact deciders with $`1\le i\le n`$ and $`j^{13}\le t`$ for $`j=Ci`$. Choose the integer $C$ sufficiently large depending only on the fixed exponent and coding conventions. Every fixed decider is eventually included. The semantic selection and the law are for existence only.

Fix a reference seed. In an included machine set

```math
R=\lfloor Bt/j^{12}\rfloor,\qquad D=\lfloor BH/j^{10}\rfloor .
```

Observe the read through $R$ moves, giving this stop priority on a tie at marker arrival. If there are fewer, observe through arrival. Let $`p=\min(P^+,R)`$ be the observed read moves. Use

```math
\begin{aligned}
a&=1+\lfloor p/B\rfloor,\qquad \ell=\lceil\log(2a)\rceil,\qquad
W=j^4aH,\qquad V=j^3W,\\[0pt]
r&=\left\lceil B/(j^{14}a\ell)\right\rceil,\qquad
u=\lceil H/j^4\rceil .
\end{aligned}
\qquad (1)
```

Here $W$ is a work tile width and $V$ is an advance threshold. Neither is given to the machine. The dependence on the observed read cost is crucial. For a fixed linear cap $`V/H`$ is bounded for each fixed index. On every reference

```math
1\le a\le 1+t/j^{12}\le 2t/j^{12},\quad
V/H=j^7a\le 2t/j^5,\quad
V\le 2Q^2/j^5,\quad
p/W\le B/(j^4 H).
\qquad (2)
```

The last bound keeps few intervals split even on costly reads. We use $`Q^2/2\le tH\le Q^2`$, $`nt^2\le Q^2`$ and $`H\ge Q\sqrt n/2`$. All fixed powers of $n$ are negligible against $H$. Also $`Zt^2\mathrm{poly}(n)=o(B)`$.

### Two targets for reads below the stop

If $`P^+\lt R`$, let $I$ be the interval reached by the work head from the cut through arrival, including both endpoints in time. Starting at arrival, watch until **both** targets have been attained or the machine halts.

1. At least $`2r`$ sites different at arrival from their values after $F$ have both incident edges crossed at least $u$ times since arrival. Call these sites paid.
2. For post-marker crossings $`c_e`$ through the observation endpoint,
```math
X=\sum_{e\text{ internal to } I}\min(W,c_e)\ \ge\ 2D .
```

If both are reached, choose the target reached last, breaking ties in fixed order. At a halt short of either target choose a missed one. In the site case **at most** $`2r+1`$ sites are paid, since a crossing affects at most two. In the span case $`X\le2D`$. The rule does not bound actual time, distance outside $I$ or motion on a single edge. Include the transition triggering any stop, with a zero-action terminal landing if needed. Distinguish an artificial stop from a genuine halt.

The simultaneous conclusion on good seeds will be as follows. For each included index either both reads reach $R$, or the read counts and spans agree, at least $r$ paid sites survive on both executions and they share at least $D$ old-edge crossings counted with the cap $W$ on each edge. The latter means the selected local movement lists occur on both, with no equality of global time stamps. These two post-marker charges can overlap. Since $`D\ge R`$, $`t=\Theta_\mu(\sqrt S)`$ and $`a\le1+A`$ under the fixed cap, this implies the claimed bounds.

## Local records and replay

All descriptions use positions relative to this machine's head just after $F$. Tile the work line periodically with width $W$. There is a shift with at most $`2p/W`$ boundary crossings during the observed read. In the span case require also a sum of clipped crossing counts at boundary edges internal to $I$ of at most $`2X/W`$. Average the sum of the two ratios to the mean over shifts, omitting a zero mean. Each edge occurs at one shift. The site case needs only the reading bound.

Use one whole-tile record for each tile with observed advances. Include **every** reading visit there, even ones without advances. Give the shift, tile identifier, phase and endpoint flags, $p$, read endpoint data and enough counts for decoding. For each visit give entry and exit positions, states, sides, input cursors and held letters, number of work moves and both extrema. Include crossings with the departure tile. Include landings and interior start or stop positions. All these headers and reading visits cost $`O(n)`$ bits each. In particular $`p\le N^2`$, and the arbitrary earlier distance from blank does not enter. Matching preserves the exact reading span as well as the move count. For a read stop preserve the newly exposed letter if present and end the record here.

For the two later rules a visit list on a specified work interval through the endpoint records states, sides and flags at $`O(i)`$ bits per visit. Only the permanent marker is read. The two possible interior endpoint offsets and counts take $`O(n)`$ bits per listed interval. We give no unbounded endpoint location or time. In each rule all **listed** visit counts are bounded, even when the actual motion is unbounded.

**Span case.** On the at most two tiles containing extrema of $I$, send the entire marker contents, costing at most $`iW`$ bits per tile. Do the same on each remaining used tile with a bounding edge crossed at least $W$ times after arrival through the endpoint. Both its bounding edges are internal to $I$. For every other used tile send its ordered post-marker visits. Each such tile has at most $`1+2W`$ visits. The sum of costs beyond headers is

```math
O\big(iW+i(1+p/W)+iX/W\big).
\qquad (3)
```

Indeed each heavily crossed boundary contributes $W$ even after clipping and pays for at most two snapshots. Each remaining listed entry is an actual crossing of a low boundary or a start.

**Site case.** In each used tile examine all its edges, including the two bounding edges. Take as interior the cells between the first and last edges having fewer than $u$ post-marker crossings. With fewer than two such edges use the empty interior. Give the interior bounds and its ordered visits. At most $`1+2u`$ visits are possible. Outside the interior, send the exact marker differences from the common tape after $F$. Except for at most two fringe cells, every such difference is already paid. In fact an exterior cell incident to a low edge must be immediately outside an extreme low edge. This also covers a single low edge and no low edges.

Give the fringe data separately in the header. For $b$ other exterior differences give their number, a subset rank among $`\binom Wb`$ choices and the $b$ symbols. The total over all used tiles beyond headers and visit lists is at most

```math
O\big(r(i+\log(eaB/r))\big)=O\big(r(i+\log(2j)+\ell)\big).
\qquad (4)
```

The used tiles together occupy at most $`p+1+2W=O(aB)`$ cells. The product of the binomial counts is bounded by the binomial count on the union for the total number, at most $`2r+1`$. Use $`\binom{m}{b}\le(em/b)^b`$ for positive $b$ and monotonicity of the resulting log bound up to the ambient length. Rounding costs a header bit per tile. The reference initialization is fixed across donors for this machine and length.

### Why the records suffice

Replace selected tiles by visits from witnesses with identical records for that machine. Use the reference order of tiles, with each donor tile using its own visits in local order. All start from the common configuration. Writes occur at departure, so the contents of a tile when entered are determined by its own earlier visits. Matching ports supply the entry state and head position on each visit. During the read the concatenated consumed strings form the new stream, with the recorded cursors fixing their positions. Held but unadvanced letters agree across every join, including a sequence of visits with no advance. A stop inside a hold has its current letter protected. At a read stop take the separately chosen unconsumed tail.

On reaching the marker split the visits even if the head stays in the same tile. For a substituted tile with a snapshot the marker contents agree and all later work there can stay on the reference. For a listed whole tile use its donor's later visits on its own marker contents. For a cropped tile every exterior symbol agrees, so substitute only the listed interior after arrival. Induct over the reference order of visits to these disjoint interiors and the remaining reference pieces. The crossing out of one piece writes there and lands in the next with matching state, side and position, even for abutting interiors. A landing that ends the observation has its own flag. Starts or stops inside a piece use the matching local offset and control. Excursions of any length on the complement stay on the reference. Thus the sequence is a legal deterministic execution fragment. The mixture need not trigger the observer's rule in the same order. A true terminal verdict is retained. A read stop or artificial return stop witnesses real moves which cannot be undone by the subsequent continuation.

## Surviving intervals

We verify that the [joint exchange](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#common-intervals-and-local-information) still has sufficiently many choices when widths and observation endpoints depend on the reference.

### Repeated use of a small work region

Let $v$ count the observed suffix advances of a tile. Discard tiles with $`v\ge V`$ and those having more than $`V/Q`$ read visits. To bound the discard, divide the read history of each tile with $`v\ge V`$ into full portions of $V$ advances and a remainder. Split just after each indicated advance and include both join snapshots of the whole tile. A full portion with at most $`V/(16Q)`$ visits has description length at most

```math
2iW+O(n+nV/Q)\le V/16.
```

Use (1), $`i/j^3\le C^{-3}`$, $`V\ge H`$ and $`n/Q=o(1)`$. The header fixes the adaptive width, grid and portion, and interior cuts have held letters, states, head positions and cursors. The consumed positions are fixed. Each visit loses at most two incomplete chunks, leaving at least $`7V/8`$ positions in full chunks. By (2) they expose at least $`7V/8-d(V/Q)^2/2\ge3V/4`$ distinct seed bits.

For any fixed description with fewer than $`2^{V/2}`$ patterns of consumed bits among its occurrences, the unconditional probability of occurrence is at most $`2^{-V/4}`$. Sum over fewer than $`2^{1+V/16}`$ descriptions at that size and over possible sizes. Even summing all integers $`V\ge H`$ in this geometric tail costs $`2^{-\Omega(H)}`$. No conditioning on the chosen width or machine is required.

On every remaining seed all these full portions **of one machine** can be varied independently. At each join the tape is restored by the snapshot. The reading replay leaves the entire endpoint configuration, exposed letter and unread suffix available for the original accepting continuation, even at a read stop. Positions of the portions are disjoint. The YES catalogue thus limits their total to $`16Z`$ advances. Across the machine there are $`O(1+p/W+B/V)`$ read visits after splitting. Full portions with more visits cost at most $`16Q`$ advances per visit on average. The remainders at most double the full-portion bound on tiles with $`v\ge V`$. Other discarded tiles consume at most $Q$ advances per visit on average. The discarded length summed over indices is at most

```math
O\left(\sum_i [Z+Q(1+p/W+B/V)]\right)
=O(nZ+nQ+B Q/H)=o(B).
```

Here and below parameters in sums belong to their own index. In particular $`Q/H=O(1/\sqrt n)`$, and the sums of $`j^{-4}`$ and $`j^{-7}`$ are bounded. We use $`\sum_i j^{-b}\le2/C^b`$ for $`b\ge2`$.

Partition the suffix in input order into intervals of $H$ complete-chunk positions and a remainder. Remove the remainder and any interval containing a read stop's exposed unconsumed letter. Each interval now lies wholly before the stop or is completely unread. Remove any consumed interval whose advances use more than one tile of any machine. Each split requires a crossing between that interval's advances. These discards cost at most

```math
(n+1)H+\sum_i 2Hp/W\le (n+1)H+2B\sum_i j^{-4}.
```

Finally remove consumed intervals using discarded tiles. The preceding advance bound now applies to their **entire** length.

### Cost after repeating the records

For each remaining input interval $J$ give its index and for each machine either an unread flag or the whole record of its one tile. Include the read visits outside $J$. For a read stop the flag protects changes beyond the current letter. The tile records determine all other consumed positions. Use explicit counts and fixed-width fields. At each index a tile record occurs at most $`V/H=j^7a`$ times. In the site case the short **interior visit list** can be priced directly once per interval.

The total number of bits over all interval descriptions is at most

```math
O\left(\frac{n^2 B}{H}+
 \sum_i\left[
 \frac VH\left(n(1+p/W)+iW+iD/W+r(i+\log(2j)+\ell)\right)
 +\frac BH i(1+u)\right]\right).
\qquad (5)
```

It is safe to include both rules' costs here even though only one is used per index. The terms can be controlled uniformly as follows.

* Per-interval headers, unit terms and extreme tiles cost $`o(B)`$ in total, since $H$ dominates every polynomial in $n$, $`V/H\le2t`$, $`W\le 2Q^2`$ and $`tZ\,\mathrm{poly}(n)=o(B)`$.
* For read visits and the clipped lists,
```math
\frac VH\frac{np}{W}=\frac{j^3np}{H}
 \le\frac{Bnt}{j^9 H}\le\frac{2B}{j^9},
\qquad
\frac VH\frac{iD}{W}\le\frac{iB}{j^7}.
```
* The sparse exterior of (4) costs, after duplication,
```math
O\left(\frac{B(i+\log(2j)+\ell)}{j^7\ell}\right).
```
Indeed $`r\le2B/(j^{14}a\ell)`$ uniformly. This is the saving from using a width proportional to **actual** read load. For a bounded load there is no factor $t$ to pay.
* Each interval gets at most one cropped interior visit list per machine. The price summed over intervals is $`O(iB/j^4)`$ per index from $`u\le2H/j^4`$. Bounding this term by multiplying the maximum possible number of intervals per tile by the number of all reached tiles would introduce a spurious factor $a$.

Take $C$ large and then $n$ large. The total (5) is below $`B/128`$ and all preceding discards cost less than $`B/4`$. Thus at least $`B/(2H)`$ intervals survive with descriptions of length at most $`H/16`$.

## One choice of edits works for all the readings

Fix such a description as a binary string. For its indicated $J$ take $E$ to be the union of the other consumed positions on the specified tiles, across all machines. At one index they meet at most $`V/Q+2V/Q=3V/Q`$ chunks. These chunks are disjoint from the whole chunks of $J$. The number of positions of $J$ whose seed coordinates occur only once there and nowhere on $E$ is at least

```math
H-d(H/Q)^2-\sum_i 3dHV/Q^2
\ \ge\ H\left(1-d/t-6d\sum_i j^{-5}\right)\ \ge\ 3H/4.
```

Count both ends for collisions internal to $J$. Condition only on the values of the seed coordinates used on $E$. Even if the adaptive choice of grid reveals information, **do not condition on the record occurring**. For any fixed side value at which fewer than $`2^{H/2}`$ patterns occur on $J$ with this record, the conditional probability of seeing the record is at most $`2^{-H/4}`$, by union over those patterns. Average over the side values. Union over all binary descriptions of length at most $`H/16`$. Except on another $`2^{-\Omega(H)}`$ mass, every surviving interval on every remaining reference has at least $`2^{H/2}`$ patterns witnessed with the same joint record and all the reference side bits.

Two intervals conflict if any machine consumes them on one tile. Including itself, each excludes at most $`1+\sum_i V/H\le1+2t\sum_i j^{-5}`$ choices. Greedy selection therefore supplies $`m=\lceil32Z/H\rceil`$ nonconflicting intervals since $`B/(Zt)\to\infty`$. For each chosen pattern use one witness seed supplying its tile in **every** index that consumed the interval. The side values preserve all other letters there. No substituted tile supplies a second selected interval. Unread changes are legal beyond the protected exposed letters. Although the machines have different grids, they now see exactly the same input word.

The product gives at least $`2^{mH/2}\ge2^{16Z}`$ distinct words on at most $`mH\le33Z`$ mutable positions. If any reference terminated before its targets the replay would accept them all, impossible by the catalogue. Thus each index either made the required read stop or reached both return targets on the reference. At most $`2^{8Z}`$ of the words are YES.

### Protecting the original sites

In each machine there are at most $m$ substituted tiles. Ignore these tiles and the site just outside each end when retaining the first $`2r`$ paid sites. Ignore all edges incident to substituted tiles when retaining the first $`2D`$ old crossings, ordered by reference time with at most $W$ selected per edge. The respective losses are bounded by $`m(W+2)`$ sites and $`m(W+1)W`$ moves. Both ratios to the desired amounts vanish uniformly. Indeed

```math
\frac{m(W+2)}r=O\left(\frac{Zj^{18}a^2\ell}{B}\right)=o(1),
\qquad
\frac{m(W+1)W}D=O\left(\frac{Zj^{18}a^2}{B}\right)=o(1)
```

by (2) and $`Zt^2\,\mathrm{poly}(n)=o(B)`$. Every other selected site has its original marker symbol and the same later visits up through the paid crossings on all mixtures. Both endpoints of every kept edge are untouched. The full reading span and move count agree. Thus at least $r$ sites and $D$ clipped crossings are common to **all** those runs. No bound on their later work elsewhere is assumed.

Choose the lexicographically first genuine NO among these mixtures for each good seed, resolving all choices by fixed orders. On each exceptional seed vary the first $`33Z`$ suffix positions instead and take the first genuine NO there, possible by the same count. This preserves the exact marginal and the distance bound. The common exceptional probability is $`2^{-\Omega(H)}`$. There is no machine-specific mixing weight. Determinism makes the replayed fragments compulsory on the chosen NO. With local guesses, a machine could offer an immediate rejecting branch as well as a long replayed one. The conclusion concerns actual deterministic executions with a single final answer.
