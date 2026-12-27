# What one reader can do, and the exact position information needed for a list

**Positive comparison.** Keep the [parameters, input law, model and accounting](balance.md#setup). Two results separate the cost of describing a read from the cost of requiring common changes.

* One law fixed before a particular decider pairs every planted YES with a genuine NO within $33Z$ suffix bits. For each fixed decider both runs take $`\Omega_{\mathcal M}(BQ)`$ actual moves from the cut, outside probability $`2^{-\Omega(Q)}`$, **unless many input advances on the stopped YES lie on tiles whose input positions have high conditional information**, defined below. For readers with a fixed input schedule the exception for high information never arises, even with arbitrary algorithms after the marker.
* For a single reader the same cost and probability hold **without** the information condition if the NOs can be selected for that reader. For a growing list, simultaneously on the same good references, each reader individually has exponentially many such NOs with matched stopped ports. They can use different edit sets. The proof bounds the distance by exactly the requested $33Z$ allowance.

Here $`Q=\Theta(\sqrt Z)`$. Neither case places a cap on actual reading or on preparation. The cost in each case is a lower bound on **one** run through halt on each label. Time bounds the number of work moves. Updates and retained cells are not substituted for moves.

## Observations

Pad the list of finite descriptions so every fixed decider occurs at some index $i$ with at most $`2^i`$ states and work symbols each. Drain any early decision to the marker without work moves or edits, retaining its verdict, and make the last decision stationary. Use these sizes after normalization. Include exact deciders at indices through $n$. This semantic selection is for existence only. Put $j=Ci$ at index $i$, with a sufficiently large integer $C$ fixed from $\mu$ and the encoding, and use

```math
W_i=\lfloor Q^2/j^8\rfloor,\qquad V_i=j^3 W_i,\qquad
P_i=\lfloor BQ/j^{12}\rfloor . \qquad (3)
```

From the common cut at the end of $F$ stop on the transition reaching $`P_i`$ work moves or at an earlier halt. A tie at marker arrival counts as a read stop. This stop is invisible to the machine. If the cut is reached while still on a suffix letter, protect that exposed letter. Choose width-$`W_i`$ tiles relative to the starting head. By averaging there is a shift with at most $`2P_i/W_i`$ boundary crossings, counting the two phases together. Use the first such shift. Including landings, endpoints and splitting at marker arrival, the number of visits is at most

```math
X_i=4+2P_i/W_i\le 4+4B/(Qj^4).
```

For each tile with at least one observed suffix advance make two records.

1. The **port record** stores index, shift, tile, counts, initial and final flags, positions for interior endpoints, terminal state or stop, and the tile's total work moves in each phase. For each visit store its phase, entry and exit states, sides and flags, whether any advances occur, and exposed input symbols at the ports. At a crossing its side determines the local boundary location. Include any terminal landing even if it takes no step. No input cursor is stored in this part. With $b$ visits this costs at most $`c(n+ib)`$ bits with an absolute constant $c$, since all positions relative to the cut and move counts are bounded by $`2N^2`$ eventually.
2. The **input intervals** are the ordered list of the suffix positions advanced on each visit with advances, recorded as start and length. They have a literal code using $`O(n)`$ bits per such visit. We allow another code below.

These records suffice for replacing a tile by its visits in another planted run with the same records. Follow the chronological order between tiles on the reference. A tile is entered in the right state at the designated position. Its tape is the one left by its own previous visits because writes occur at departure. Each visit with advances uses its recorded input interval. A visit with no advance need only see the held symbol, which is fixed at entry. It does **not** require the donor to have the same absolute cursor. At a boundary the reported symbols agree through any further holds until the responsible visit advances. An unread exposed letter at a stop is separately fixed. After the marker the symbol is permanent. The two sets of move totals give the right overall fragment and a true halt keeps its verdict. Stationary work can change the step count. This is the [whole-tile exchange](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#exchange-rule) with the empty-visit cursors dropped. No switch in ownership of a tape position is needed.

## Input information

For a **fixed** port record $u$, consider the original uniform seed law conditional on occurrence of $u$ at its specified tile and shift in the chosen observation. Write $`p_u(I)`$ for the probability of an interval list $I$ there. Every occurring record has positive mass. The information of this list is $`-\log_2 p_u(I)`$. This definition includes adaptive record selection and arbitrary correlations with the port states. The high-information alternative for reader $i$ is

```math
\text{more than } B/j^2\ \text{observed suffix advances on tiles with }
-\log_2 p_u(I)\gt\lfloor Q/j^2\rfloor . \qquad (4)
```

The measure counts every advance on such a tile, including those outside any later selected interval. For each $u$ the lists of information at most the threshold have at most $`2^{\lfloor Q/j^2\rfloor}`$ possibilities by summing probabilities. Encode their rank in a fixed order using exactly $`\lfloor Q/j^2\rfloor`$ bits. This uses conditional probabilities only to design a dictionary. The projection estimate below will not assume typical seed behavior after conditioning on the port record.

If work positions and advancement times through the read are fixed across planted draws, including the truncation at $`P_i`$ if applicable, each choice of shift and tile gives deterministic intervals. The marker algorithm may depend arbitrarily on the contents and can affect the shift. It does not change the read intervals once that shift is specified. Thus (4) is impossible. More generally, subexponential support of size $`2^{o(Q)}`$ per port record uniformly at a fixed index is enough. In this result the timing of stationary steps need not be predetermined if the read visits and their input intervals are fixed.

## Discarding overloaded tiles

Here and below, inclusion through $n$ is harmless because $Q$ dominates every polynomial in $n$. We spell out the boundary case where terms proportional to $B$ need small coefficients. Write $v$ for the number of observed suffix advances on a tile and $b$ for its total visits.

For a tile with $`v\ge V_i`$, split its local reading history after groups of $`V_i`$ advances. Use full groups and ignore any tail. A full group with at most $`V_i/(16Q)`$ reading visits including cuts has a literal description with input cursors, flags, moves, identities and two snapshots of the tile at its joins costing at most

```math
2iW_i+O(n+nV_i/Q)\le V_i/16 .
```

This uses $`i/j^3\le C^{-3}`$. At most two incomplete chunks per visit leave at least $`7V_i/8`$ positions in complete chunks. Distinct chunks share at most $d$ coordinates per pair. The fixed positions for this descriptor expose at least

```math
7V_i/8-d(V_i/Q)^2/2\ \ge\ 3V_i/4
```

distinct seed coordinates since $`V_i/Q^2\le j^{-5}`$. For one descriptor with fewer than $`2^{V_i/2}`$ occurring consumed strings, its occurrence has unconditional probability at most $`2^{-V_i/4}`$. Union over all strings of description length at most $`V_i/16`$ costs $`2^{-\Omega(V_i)}`$. This is simultaneous over indices off probability $`2^{-\Omega(Q)}`$.

On every remaining reference these groups for **one machine** supply independent exchanges. Snapshots restore the original tile contents at the local joins. The unchanged parts of the history can then run on their original symbols, including all later marker work. At a truncated read the rest of the input and the configuration at the stop are those of the accepting reference. Therefore every mixture accepts. There are at most $`2^{8Z}`$ YES words by the [padded circuit count](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes), so the full groups with short records have at most $16Z$ advances altogether. Full groups with too many visits have fewer than $16Q$ advances per visit on average. There are $`O(X_i+B/V_i)`$ visits after the splits, and the ignored tails at most double the count of advances on full groups.

Discard these overloaded tiles and also tiles with $`v\lt V_i`$ but $`b\gt V_i/Q`$. The latter cost at most $`Q X_i`$ advances. Over all indices the loss is at most

```math
O\left(\sum_i [Z+Q(X_i+B/V_i)]\right)=o(B)+O(B/C^4).
```

Indeed $`\sum_i QX_i\le4nQ+4B\sum_i j^{-4}`$ and $`\sum_i QB/V_i\le (2B/Q)\sum_{i\le n}j^5=o(B)`$. This is the [earlier overload calculation](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md#many-intervals-survive-together) with a small constant loss allowed.
## One common choice

Mark the indices satisfying (4) on this reference as omitted. At the retained indices discard also the advances on tiles above the information threshold. Their total is at most $`B\sum_i j^{-2}`$. Work with whole chunks of length $Q$. Remove chunks containing an exposed suffix letter at a stop, at most $n$ chunks. At each retained index, a remaining chunk is either completely unread or entirely observed. Remove any observed chunk using more than one tile of that reader. Such a split needs a crossing between two advances within the chunk. These cost at most $`Q\sum_i X_i`$ positions in all. Finally remove chunks consumed on discarded tiles, charged at their full lengths. For sufficiently large $C$ and then $n$ at least $`B/(2Q)`$ chunks remain.

For a remaining chunk $A$ give one joint description. Include its index and flags for each reader indicating omission, unread or consumed. For each consumed case include its tile's entire port record and the conditional rank of its interval list. This identifies **all** the positions taken on that tile. With fixed field widths and counts before lists, the description uses at most

```math
O(n^2)+\sum_{i=1}^n \left(c i Q/j^5+Q/j^2\right)\le Q/16
```

bits since $`b\le V_i/Q\le Q/j^5`$. The bound includes all choices of the description made adaptively on the reference.

Fix a description $`u_*`$ and let $E$ be the union of the specified input positions outside $A$. For each reader they are covered by at most $`v/Q+2b\le 3V_i/Q`$ other chunks, by rounding each interval out to chunk boundaries and excluding $A$. The $Q$ positions in $A$ therefore sample at least

```math
Q-3d\sum_i V_i/Q\ge 3Q/4
```

distinct seed coordinates absent from $E$. Condition **only** on the values $s$ of the coordinates for $E$. Let $`\mathcal A(u_*,s)`$ be the set of patterns on $A$ realized by planted seeds with the given side value that realize this description. Under the indicated conditioning, any particular pattern has probability at most $`2^{-3Q/4}`$. The probability that this description occurs and that $`|\mathcal A(u_*,s)|\lt 2^{Q/2}`$ is thus at most $`2^{-Q/4}`$. Average over $s$, then sum over fewer than $`2^{Q/16+1}`$ descriptions. Except on mass $`2^{-\Omega(Q)}`$ all remaining chunks simultaneously have at least $`2^{Q/2}`$ choices each, including the reference. The dictionary did not require uniformity after conditioning on any record.

Pick chunks greedily, deleting all others consumed by a tile of any retained reader consuming a pick. One pick removes at most $`1+\sum_i V_i/Q=O(Q)`$ chunks. Since $`B/Q^2\gg Q`$, we can take

```math
m_*=\lceil 32Z/Q\rceil .
```

For each selected chunk independently choose a pattern from its set, and use a seed witnessing it across all the specified readers. Only the chunk itself changes. All its tile inputs outside it agree with the reference, and other chosen chunks are absent on those tiles. Each reader replays by the observation rule above. Positions beyond its exposed letter can be changed freely. Thus the same suffix works on all retained readers. Keeping the reference on every other chunk is allowed.

The product contains at least $`2^{16Z}`$ distinct inputs, and $`m_* Q\le 33Z`$. If any retained reader had halted with fewer than $`P_i`$ moves, all these inputs would be YES by exactness. This contradicts the catalogue. Consequently **each** input in the product, including the reference, costs at least $`P_i`$ actual moves from the cut on every retained reader. A mixed trajectory could pass that threshold earlier than the reference does. It is the total on the replayed fragment that matters. There are at least $`2^{16Z}-2^{8Z}`$ genuine NOs among the inputs.

Choose the first such NO in lexicographic order, fixing the greedy choices in advance as well. For exceptional seeds choose the first NO obtained by varying the first $33Z$ suffix positions, which exists by the same catalogue bound. Push forward the original uniform seed. There is no conditioning away of exceptions. For sufficiently large $n$, off a **single** set of mass $`2^{-\Omega(Q)}`$, for all indices through $n$,

```math
\min\{\text{actual moves on YES from cut},\text{actual moves on NO from cut}\}
\ \ge P_i \qquad\text{or (4) holds on YES}.
```

The law and exception are chosen before singling out any reader. In particular the full order follows for any fixed reader on which the probability of (4) is at most $`2^{-\Omega_i(Q)}`$. The law is existential and can depend on the enumeration. No uniform sampler is asserted.
## A separate choice for each reader

The common-law qualifier is essential to the obstruction in [balance.md](balance.md). On the same observations one can **always** attain the full order for any single reader if allowed to select its own partners. There is no need to assume (4) fails.

Suppose first that at least $33Z$ suffix positions are still unread beyond the exposed letter. The read must have reached its movement threshold. Vary $33Z$ of these positions freely. The common observation remains valid on all these inputs.

Otherwise at least $`B-33Z-1`$ advances were observed. Discard overloaded tiles and tiles with too many visits as before. Discard also every tile with $`v\lt16Qb`$, at cost at most $`16Q X_i`$ advances. More than $B/2$ advances remain, for large enough $C,n$. Use whole tiles, with **literal** interval lists. For every remaining tile,

```math
16Qb\le v\lt V_i,\qquad
c'(n+nb)\le v/16,\qquad
v-2Qb-d(v/Q)^2/2\ge 3v/4 .
```

The second quantity on the left bounds its complete description length, the last one bounds from below the number of distinct seed coordinates used by its advances. This time we charge the entire description only **once** for each tile. There are no other readers' side positions to protect.

For each $`v\ge Q`$, a description admitting fewer than $`2^{v/2}`$ consumed strings has occurrence probability at most $`2^{-v/4}`$ by projection onto its specified positions. Sum over descriptions of length at most $v/16$, then geometrically over $v$, and over the indices. This loses at most another $`2^{-\Omega(Q)}`$ in the simultaneous good event. Choose whole remaining tiles until their total advances first reach $32Z$. The overshoot is at most $`V_i\le Z`$. The records permit independent choices of all their consumed strings. Held letters between tiles are fixed by the port symbols. If the final stop exposes a letter, keep it unchanged. Each trajectory replays through a common total of observed moves.

In either case this gives at least $`2^{16Z}`$ inputs within the allowed distance, again ruling out an early halt. At least $`2^{16Z}-2^{8Z}`$ are NO. Make the same exceptional convention as above. All fixed readers eventually have this conclusion on the same good seeds with reader-dependent choices. This proves a claim about simultaneously large sets, without asserting that they intersect.
