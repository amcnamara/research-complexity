# Two opposite decisions paying at the same retained cells

**MOTION · second test of [update](../../../../../../OBLIGATIONS.md).** There is a way to charge a NO run too. It uses a longer suffix than the [six fixed endings](access.md). The starting configuration is common and free. After a linear copy of the suffix, a typical planted YES and exponentially many nearby NO words must each make $`\Omega(BS\log S)`$ work moves after the marker, at a **common** set of linearly many changed cells. Here $B$ is the length of this suffix. The NO words are selected after seeing the machine. Their labels follow by counting on unrestricted inputs.

## A conditional theorem with a uniform alternative

Use the machine, alphabet, exact full-domain decision and gate conventions of [access.md](https://github.com/amcnamara/research-complexity/blob/f81b2e9aa778c0aaf1a389262361f95bb6c2efb2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/access.md#statement), with no support signal. Keep $`N=2^n`$, $`L=\lceil\log_2 S\rceil`$, $`256n\lceil\log_2 n\rceil\le S`$, $`SL=o(N)`$. Use $`k,t,K,h`$ and the log catalogue bound $Z$ from [source.md](https://github.com/amcnamara/research-complexity/blob/c216646319f3b6fdeccea1786e9c13e46acf5b53/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/source.md). In particular $`h=Kt/2=\Theta(SL)`$, $`Z=\Theta(SL)`$ and $`k=\lfloor(SL/(2^{20}n))^{1/3}\rfloor`$. Here $B$ denotes a number of **bits**, independent of the earlier notation for a number of chunks.

1. Before choosing a machine take any power of two $`2^{14}Z\le B\le N/2`$ and any prefix $F$ of length $`N-B`$ whose zero extension costs at most $`S/4`$ gates. Zero works. Use the same projection construction $`y=D_U`$ on $`\log_2 B`$ variables instead of $`n-8`$, with the same parameters and independent fair seed coordinates. Its gate bound uses at most $n$ address bits. There are $`B/t`$ complete chunks, and every $K$ see at least $h$ distinct coordinates. The high address test for the last $B$ entries and combining the two functions cost $`O(n)`$ gates. Thus **every** $Fy$ is YES. There are at most $`2^Z`$ YES completions of $F$ altogether.
2. Fix a deterministic machine correct on all completions. Start just after $F$, before seeing the next bit, with **any** common full configuration, including arbitrary tape, state, head and knowledge of the length encoded there. Charge none of its preparation. For a decider from blank this is exactly the shared configuration reached by reading $F$. In particular it cannot encode a prediction specific to the next completion.
3. Draw $U$ uniformly. Take $P$ to be the work moves from this cut through the advance onto the endmarker, including pauses. Set $`A=1+\lfloor P/B\rfloor`$. Measure retained differences at the marker against the common tape at the cut. Normalize any early decision by draining without further work moves or writes. The sole verdict is a stationary terminal action.

There exists $`c\gt0`$ depending only on the finite machine. For all sufficiently large $n$, except for seed probability $`2^{-\Omega(SL)}`$, there is a set of at least $`2^{2Z}`$ different **NO** completions $z$ with Hamming distance $`O(SL)`$ from $y$, satisfying one of the following joint conclusions.

* If $`P\ge\lceil cBk\rceil`$, every $Fz$ also makes at least $`\lceil cBk\rceil`$ work moves by arrival at the marker.
* Otherwise **every** $Fz$ has the same $P$ and there is one set of $`\Omega_M(B/\log_2(2A))`$ work cells. In all these executions including $Fy$, the cells have the same altered symbols at marker arrival. Both edges of every such cell are then crossed $`\Omega_M(h/A)`$ times on **each** execution. In fact the local histories at these cells agree through the paid visits.

In the latter case each cell supplies $`\Omega_M(h/A)`$ actual departures since entrances and departures alternate there. Charging by departure cell on any one of the runs gives disjoint moves and hence

```math
\Omega_M\left(\frac{Bh}{A\log_2(2A)}\right)
```

post-input motion. For $`P=O(B)`$ the retained cells number $`\Omega(B)`$ and the motion is $`\Omega(BSL)`$. A single deferred sweep, even supplemented by unlimited computation away from these locations, cannot suffice. At the largest allowed $A$ in the second case, $`h=\Theta(nk^3)`$ still makes this charge at least of order $`Bk`$. So **both** labels can require $`\Omega(Bk)`$ work moves from the common cut unconditionally. All counts are per execution. The variants can all use one set of $`O(SL)`$ input positions.

## Stop the observer first

On each YES reference, watch until the first of these events, testing the first event through the transition that consumes the last bit.

* **Read stop.** The work head makes its $`\lceil cBk\rceil`$-th move before or at marker arrival. If fewer than $`B/2`$ advances have occurred, varying the last $`3Z`$ bits leaves this whole observed prefix intact, including the letter now exposed. Among the $`2^{3Z}`$ variants at most $`2^Z`$ are YES. This resolves this case immediately.
* **Return stop.** If the marker arrives below that budget, set $`r=\lceil\delta B/\log_2(2A)\rceil,\qquad u=\lceil\eta h/A\rceil`$. After marker arrival call an edge high once it has been crossed at least $u$ times since then. Stop when at least $r$ retained differences have **both** edges high. Call these sites paid. The count at the stop is at most $`r+1`$, since one crossing affects at most two sites.
* **Halt.** The reference accepts without either stop. We will exclude this case on all good seeds.

Here $`c,\eta,\delta`$ are sufficiently small fixed positive constants chosen below. The observer never supplies the machine with a clock, a counter or a signal. At either artificial stop include a dummy stationary endpoint at the landing position. It performs no test or write. A true accepting halt has a distinct endpoint tag.

## Short local records

Use relative work coordinates. Let $g$ bits encode a symbol, $`W=\lfloor h/(128g)\rfloor`$ and partition into tiles of width $W$. The **reading phase** ends at the read stop if present, otherwise at marker arrival. Write $p$ for its number of work moves, so $`p\le\lceil cBk\rceil`$ and $`p=P`$ in the latter case. There is a shift with at most $`C\le p/W`$ tile crossings in this phase by averaging. At least $`\lfloor B/(2t)\rfloor`$ chunks were fully consumed in the remaining cases. At most $C$ complete chunks have their advances on more than one tile, because each needs a crossing in its own disjoint time interval. Choose $c$ small so $`C\le B/(32t)`$ using $`Kt=2h`$ and $`K=\Theta(k)`$.

Sort the intact chunks by tile and within tile by input order. Form $G$ full groups of $K$ and a possible remainder, so

```math
B/(8h)\le G\le B/(2h).
```

The floor loss fits these inequalities since $`B\ge 2^{14} Z`$ and $`Z\ge h`$. In each tile shared by successive groups mark the instant just after the earlier group's last counted advance there, including the boundary with a remainder. Divide this tile's reading history at each mark. Each full group takes its corresponding portions in the tiles it meets, including **all** their visits. Unused tiles and portions stay with the reference. Use the [visit exchange](access.md#what-can-be-exchanged) with the whole tile selected. The next details specify the changes needed at the observer's stops.

* A record names the stop type, shift, $p$, phase endpoint position, state, cursor and exposed letter, and the owned tile portions with first and last flags. Send each mark's full tile snapshot to both adjacent portions when owned. Record visits in each portion cut at crossings, marks and the phase endpoint. Send positions, controls, input cursors, exposed letters, endpoint types and **the number of work moves** in each visit. Include each actual crossing transition with its departing visit. The number of stationary steps may be arbitrary. All such fields apart from the snapshots take $`O_M(n)`$ bits per group, portion or visit. Indeed $`p\le N^2`$ eventually, and the work head moves by at most one.
* At a read stop send no additional tape description. There is no further legal behavior to certify for the observed fragment. Give the unconsumed tail of every mixture the reference bits. The last exposed letter is part of the reading record, even on a hold.
* If a post-marker phase is observed, each owned **last** tile portion must support the corresponding visits up to the observed endpoint. The next rule does this without requiring a bound on post-marker time or distance.

### Only encode changes outside two low edges

In each such tile look for edges crossed fewer than $u$ times in the observed post-marker fragment, including the two bounding edges. If any exist, use the first and last in spatial order as boundaries of an interior of cells between them. With fewer than two such edges the interior is empty. Describe the boundaries and all visits to the nonempty interior, in order, up to the endpoint. Each visit specifies side and entering control, exit side and leaving control or terminal tag. Include the initial local head offset in the case of a start inside and a local endpoint for a final stop inside. A crossing into the interior at the last step may give just the stationary endpoint there. These offsets and indices cost $`O_M(n)`$ per tile. There are at most $`1+2u`$ visits with $`O_M(1)`$ further bits each because only the permanent marker remains. No global position of a post-marker stop outside these interiors is required.

On the rest of the tile send the **exact differences from the common starting tape** at marker arrival. With the exception of at most two fringe cells per tile, every such difference is paid. Indeed every low edge is one of the two extremes or lies between them. Outside the interior only the exterior cell incident to each extreme can have a low edge. This also covers a single low edge or no low edges.

### Total price

Counted lists, fixed-width integers where bounded and explicit flags make each record a prefix-free code on its own. There are $`O(C+G+1)`$ reading visits and listed portions overall, since a mark splits at most one visit. The number of tiles meeting the read span is at most $`(p+1)/W+2`$. At a return stop or halt this is $`O_M(AB/h)`$, and those tiles occupy at most $`p+1+2W=O(AB)`$ cells.

Fringe differences cost $`O_M(n)`$ per listed tile. For $j$ further differences in a tile give their count in the header, a rank among the $`\binom Wj`$ subsets, and the $j$ symbols. The ordinary header absorbs rounding. The product of these binomial coefficients is at most the binomial coefficient for the combined length and combined count, by taking the union of disjoint subsets. The count is at most $`r+1`$. Hence all these further differences cost in total

```math
O_M\left(r\log_2(eAB/r)\right)
=O_M\left(\delta(1+\log_2(1/\delta))B\right).
```

This uses $`r=\Theta(\delta B/\log_2(2A))`$ and the elementary bound $`\binom mj\le (em/j)^j`$. The estimate is uniform over $`1\le A\le 1+k`$. The visit lists in the interiors cost at most $`O_M((1+u)AB/h)=O_M(\eta B)+o(B)`$ apart from the ordinary headers. At a read stop both additional prices are zero.

Write $`l_i`$ for the group record lengths. Since $`n(C+G+1)=O_M(nkB/h)=o(B)`$, and at most $G$ snapshots are each sent twice,

```math
\sum_{i=1}^G l_i
\le 2gWG+o(B)+O_M\big((\eta+\delta(1+\log_2(1/\delta)))B\big)
\le Gh/8.
```

Choose $`\eta,\delta`$ sufficiently small after fixing $c$, then take $n$ large. The snapshot term is at most $`Gh/64`$. There is no term proportional to unbounded motion outside the interiors.

## Preserve a long observed computation on many words

For each record $a$ let $`\mathcal P_a`$ consist of all patterns consumed by its reading visits over all occurrences among the reference runs. Fix $F$, the machine, length, threshold and common configuration throughout. The cursors specify these positions, which include the advances of $K$ intact chunks. For each fixed pattern the probability of seeing it there is at most $`2^{-h}`$. This bound is unconditional, even when the event of producing the record discloses other information. Summing $`|\mathcal P_a|2^{-h}`$ over records with

```math
\log_2|\mathcal P_a| \lt h-l_a-\lfloor h/8\rfloor
```

gives at most $`2^{-\lfloor h/8\rfloor}`$ by the prefix-code inequality. Exclude those seeds.

In any remaining reference, take arbitrary patterns for any subset of full groups and choose a witness per pattern with the same record. Substitute the witnesses' reading visits. Each tile starts in the common configuration or at an agreed mark snapshot and ends each nonfinal portion with the agreed tile. At a crossing only the departing cell is written. The ports preserve the cursor and currently exposed letter, even across several visits that consume nothing. Thus one obtains a legal deterministic reading fragment, with unchanged phase endpoint and **exactly** the same number of work moves by the visit counts. Arbitrary differences in waiting time are harmless.

If the marker was reached below budget, the exterior cells of every substituted final tile portion agree with the reference by the exact differences. Within its interior take the witness's post-marker visits in order. Each visit starts with the correct contents because only the previous visits there could write them. The state and direction match at both boundary edges, including a crossing from one substituted interior to another. The common marker needs no further input choices. Outside substituted interiors take the reference history up to the endpoint. This realizes either an actual halt with the same verdict or a legal prefix ending at an artificial stop. The latter need not be the observer's **first** stop on a mixture. Only the exhibited movements are needed, and the machine itself sees no stop.

### Keep most of the charge fixed

Discard groups with $`l_i\gt h/2`$ or more than $`8B/G`$ consumed positions. In the return case also discard any group responsible for more than $`8(r+1)/G`$ paid sites. Assign a site's responsibility to the owner of the **last** portion of its tile if there is one. For all other tiles the marker contents and subsequent history always stay with the reference. The discarded fractions are at most $`1/4,1/8,1/8`$ respectively. Every remaining group supplies at least $`2^{3h/8}`$ distinct patterns.

Take any $`m=\lceil 8Z/h\rceil`$ remaining groups. We have $`m/G\le 72Z/B\lt1/64`$. The union of their input positions has size at most $`8Bm/G=O(Z)`$. Vary only those groups. The patterns occupy disjoint positions, so there are at least $`2^{3Z}`$ words. In the return case all but at most $`8m(r+1)/G`$ of the paid sites lie in tiles whose last portions were kept. At every remaining site, the marker symbol agrees with the reference and the **same local post-marker visits** still take place on all mixtures. In particular both incident crossing counts are preserved there, even if the neighboring cell belongs to a substituted tile. This leaves at least half the paid sites in common. At a read stop every mixture has already made the threshold number of moves.

At a true accepting halt all mixtures would be accepted, contradicting the catalogue bound. In either stop case at most $`2^Z`$ of the $`2^{3Z}`$ or more words can be YES. All others are genuine NO words and their exhibited prefixes extend to the rejecting halts of the exact decider. This proves the assertion.

## Interpretation

For example $`B=N/2`$ permits a common first half and $`O(SL)=o(N)`$ changes anywhere in the remaining half. Taking instead the smallest permitted power gives a common prefix of length $`N-O(SL)`$. The motion bill then scales with that **shorter** $B$. The freely prepared prefix can be very expensive, including a trie. After the cut the observer counts all work head motion. No statement is made about movement on cells prepared by $F$ alone. The common retained values charged here are created while reading the suffix. Other cells can differ at the marker. The [bounded endings](access.md) give a different guarantee with the whole stored configuration identical just before the last 126 bits on three accepting paths.

There are two uses of determinism to distinguish. It gives the common starting configuration for every completion of $F$. It also makes a legal long fragment on a NO input **inescapable**. If the machine can guess locally, the exchange from accepting witnesses can still exhibit a long rejecting branch. A sound machine may also have an immediate rejecting branch on every word. For instance, guess whether to reject now or execute a correct deterministic decider. This costs constant overhead, is complete on YES, and defeats an inference about the shortest rejecting computation. A worst-branch charge could survive. Neither this argument nor the common locations on three accepting paths yields the required deterministic exponent advantage. The post-marker conclusion is conditional on cheap reading. Establishing the same cost independent of that hypothesis, or for a specified NO column of the fixed six, remains open.
