# Pricing the replies and the local messages

MERGE · [Pre-answer result and notation](feedback.md) · [One-way and adaptive comparisons](resources.md). Use the same exact threshold $`s=n^2`$, paid De Morgan gates, fixed prefix block of size $B$, and $`m=N-B`$ outside positions. Charge simultaneous physical gates in one DAG, with fan-out free.

There are three different costs. A particular trace can hide every sparse row with a single reply. Generating the reply in our example costs $`(1+o(1))N`$ binary gates. Across a cover of the table, short local messages with little return communication can still force the conditional $`(3-o(1))N`$ bound below. These statements concern different observations of the same decision.

## The mixed trace with one return bit

Use [the cylinder construction](feedback.md#one-reply-at-the-upper-threshold). The outside sends $`F(z)=[z\in J\ \text{or}\ z=0]`$. When $`F=1`$, replace a specified set $U$ of sparse rows incompatible with $J$ by a representative in $U$. The outside decides using the resulting row and its own input. Include no answer in the transcript.

| Implementation of the protocol for one block | Outside bits sent | Local bits sent | Gate count for the entire decision |
| --- | ---: | ---: | --- |
| Ordinary, two rows or the entire sparse ball, given an exact decider of size $S$ | 1 | $B$ | $`S+N+O(B+q)`$ |
| Ordinary, projection index by enumeration | 1 | $w$ | $`O(N\lvert Y\rvert)`$ |
| Boolean oracle, projection index | 1 | $w$ | $`O(N/s)`$ oracle gates and at most two ordinary constants |

Here $`w=\lceil\log(|Y|+1)\rceil=\Theta(L)`$ includes a failure symbol. The two values of $F$ are both attainable. The special branch includes both decisions. The other branch keeps the full row or its projection index, as required for exactness. For the whole sparse ball choose zero as the representative.

**Outside charge.** Every single flip at zero changes $F$. Indeed a unit outside together with any row of $U$ is positive by the [shared chunk calculation](answer.md#the-two-transcript-tests) with $`t+1`$ points. It cannot belong to $J$. Thus all $m$ outside inputs are essential to $F$. A fan-in-two circuit for this one bit needs at least $`m-1`$ binary gates. The connected ancestor graph joins $m$ sources into one output, and a gate of arity $a$ joins at most $`a-1`$ components for $`a\ge1`$. One zero test costs $m$ gates, the $q$-bit cylinder test costs at most $`2q-1`$ with charged literal inversions, and one OR finishes. The upper cost is $`m+2q`$. This is a cost of the reply's ancestors. Part of that cost could already be in the original circuit.

**Local charge.** For two rows, compare with the nonrepresentative in at most $`2B-1`$ gates. Conjoin the result with $F$, make its negation and use at most one OR or AND per changed coordinate to set the representative. For the full ball use a balanced popcount. Level $k$ has $`B/2^k`$ additions of two $k$-bit counts. XOR by $`(x\lor y)\land\neg(x\land y)`$ leaves the carry AND available, so the low bit costs four gates and each later bit at most nine including the carry OR. The total is
```math
\sum_{k=1}^d \frac{B}{2^k}(9k-5)=13B-9d-13 .
```
Comparing with $t$ from low to high needs at most $`2(d+1)+1`$ more gates, starting at true and updating by AND with the inverted next bit for a zero threshold bit, OR for a one. Conjoin the sparse flag with $F$, invert and use $B$ masks. The ordinary overhead is at most $`m+2q+14B+O(d)=N+o(N)`$. This prices both the two-row and all-row examples. Choosing an arbitrary intermediate $U$ by counting supplies no comparably cheap ordinary test for that $U$.

The projection protocol can use one equality test per distinct positive projection with ORs for index bits. Outside, a disjunction over positive words tests each outside word together with its corresponding index. With enumeration for any local recoding this gives the second row of the table. The raw-row price of the first row does not by itself buy a small projection index.

### One external oracle with all operations charged

Use the [MERGE projection tree](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md#smaller-oracle-interface). The following count is for the explicit reply $F$ above and requires no folded guard or collision gadget. Set $a$ to the largest power of two at most $s$ and $b$ to the lesser of $B$ and the largest power of two at most $`aw`$. In both regimes $`b=\Theta(sw)`$. The oracle is external to the unchanged inner problem. A call returns one bit. Headers designate the length, operation, block, level and output bit in $`O(n+\log w)`$ pins. Fix one choice of $J$ and $U$ per parameter and block, for instance by first occurrence in a fixed ordering. The oracle can incorporate these choices. There is no efficiency claim for its language.

1. On the outside, combine up to $b$ raw bits or earlier bits per OR call. Test the $q$ pins of $J$ by one call and complete $F$ by one further call using the activity bit. This costs $`O(m/b)`$ calls, $`O(m)`$ pins including the headers and $`O(n/\log s)`$ query depth. Since $F$ uses every outside input and each gate has arity $`O(b)`$, its cone needs $`\Omega(m/b)`$ gates even with this oracle.
2. Inside each block of size $B$, compute projection labels on groups of size $b$ and combine at most $a$ contiguous labels at a time. A short final group can be used at each block root. For the selected block, use **another** $w$ queries of $`w+1`$ data pins each to recode its completed index using $F$. Failure remains failure, since every member of $U$ has a positive completion. Send only that recoded index.
3. The outside combines the block labels by the same branching rule, asking only the decision at the root. With $`O(N/b)`$ total tree nodes, the count including the first two steps is $`O(N/s)`$ calls of arity $`O(s^2\log s)`$, total pins $`O(Ns\log s)`$ and $`O(n/\log s)`$ calls on a path. Computing $F$ before recoding can add depth of that same order. Charge two shared header constants.

This realizes a small **one-block** interface. The count makes no assertion about a simultaneous family of identical feedback protocols on every cut. In particular, evaluating all the outside zero tests separately and summing their sizes would double count shared gates.

### What any reply that hides zero must cost

Consider any deterministic physical protocol in which the empty row and some other row share a pre-answer transcript with outside zero. Hold the local messages on this trace fixed, and include every outside signal needed to reproduce the replies and stopping choices. Suppose there are $c$ such output bits whose jointly evaluated cones involve $v$ outside sources. Fixing all $v$ sources to zero reproduces the entire transcript on the empty row by induction over exchanges. This gives a cylinder through zero in its outside cell. Thus [equation (9)](feedback.md#any-cylinder-through-zero) implies
```math
v\ge (1/32-o(1))N,\qquad
\sum_{g\ \text{in the union}}\max(0,\mathrm{arity}(g)-1)\ge v-c . \qquad (10)
```
For the second inequality count connected components backward from the $c$ outputs, including raw outputs. If a protocol selects adaptive paths for free, the assumption that all necessary choices are backed by these signals needs verification. For one binary output the order is tight by $F$. More generally, even a raw-query decision tree implementing such replies must inspect linearly many distinct outside positions on this trace, since the queried zeros themselves give a cylinder through zero. An arbitrary cylinder elsewhere in the cell says nothing about that path.

## Across many blocks, replies may depend on earlier messages

An **isolating outside word** for $x$ is a word $z$ such that $`(x,z)\in Y`$ and $`(x',z)\notin Y`$ for every $`x'\ne x`$. The [unused-variable construction](feedback.md#an-exact-size-witness-with-one-unused-input) gives one for every row of weight at most $t$, at every prefix. In fact one may choose it inside any compatible cylinder covered by (8). At $`B=\Theta(n^4\log n)`$ and with no pins, the same proof works for all rows of weight at most
```math
T=\lfloor n^2/12\rfloor.
```
Indeed $`d=4\log n+\log\log n+O(1)`$. Split the suffix into at most six chunks of width at most $`\lfloor\log n\rfloor`$. The shared indicators and minterms for the local row cost at most $`24n+6T`$ gates. Repeat the row off one free prefix slice, set the starting variable there and retain the ignored bit as before. This leaves ample slack for the selector. At half depth use $`T=t`$.

Take all $`P=N/B`$ blocks. For each block $i$ allow an exact interactive protocol on that cut, with private outside output and a fixed schedule. Pad shorter exchanges including any stopping choices. Its $`D_i`$ outgoing messages are fixed physical signals of the same decision DAG. Its $`c_i`$ incoming reply bits are designated physical ports. Trace backward from the outgoing list, stopping at its own incoming ports. Every other raw source in this cone belongs to the block. Require causal evaluation of the outgoing messages from the block and the earlier replies, even when the replies are supplied as parameters. The outside computes replies from its own input and the previous messages. A family with arbitrary choices of unpriced wire names per path need not meet these assumptions.

Let $`M_i(x,\rho)`$ be the outgoing list when the supplied replies are $`\rho`$. For each row $x$ and any isolating $z$ let $`\rho`$ be the replies on that actual evaluation. Then
```math
M_i(x',\rho)=M_i(x,\rho)\quad\Longrightarrow\quad x'=x . \qquad (11)
```
With $z$ fixed the two conversations agree inductively, so (6) and isolation prove (11). In particular the replies can be functions of earlier messages **from this same block**. The argument requires no cylinder in the resulting transcript. Even on the mixed trace above, a different attainable dialogue must isolate each sparse row.

### Price per physical gate

Adapt the [ORACLE port comparison](https://github.com/amcnamara/research-complexity/blob/d977e7202cd80dcd9e6368906aab699fa7a29d84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-selector/ports.md#tolerance-of-several-ports) and its [ownership proof](https://github.com/amcnamara/research-complexity/blob/d977e7202cd80dcd9e6368906aab699fa7a29d84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-selector/selector.md#count-shared-gates-and-boundary-bits-once). Set $`C=\sum_i c_i`$, $`D=\sum_i D_i`$. Let $Z$ be the union of all incoming port vertices. In each stopped cone mark vertices reachable from a local raw input without touching $Z$, counting paths of length zero. Write $`S_i`$ for the number of marked gates. Record as $`F_i`$ the first vertices in $Z$ reached from such local inputs, except the block's own ports. A path may first meet $Z$ at its starting vertex. Put $`k_i=|F_i|`$.

A marked vertex in a second stopped cone would bring a foreign raw input into it by the marking path. The same backward argument excludes a vertex in two different $`F_i`$, since that vertex is neither cone's own stop and only the last vertex of the witnessing path is in $Z$. Thus
```math
\sum_i S_i\le S,\qquad \sum_i k_i\le |Z|\le C ,
```
where $S$ is the whole ordinary circuit size. With $`\rho`$ and the $`k_i`$ first values fixed, unmarked predecessors of marked gates and unmarked outputs are fixed. Any path from raw local data to one of them must have met a recorded vertex or a stop. Keep every marked gate in place. This gives a fixed binary topology with parameter-dependent constant pins.

The following price uses [Zhang v1, Theorem 4.6, p. 12](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=12) with the common-face consequence of its proof noted by ORACLE. In detail, the private-input assignments to vertices in the compressed graph, choices of overfull edge sets, selection of private inputs and padding depend solely on topology. Unmarked predecessors can be treated as separate fixed pins throughout. Changing their values changes no path in the cut, so the resulting image bound holds on the **same** face. This last uniformity is a reading of the proof, beyond the fixed-circuit statement. The external preprint has not been formally verified here.

For fixed $`0\lt\delta\le1`$, if $`S_i\le(3-\delta)B`$ and $`\delta B\ge100(D_i+T+1)`$, there is a face with $T$ free coordinates, zero elsewhere, with at most $`2^{T-J}`$ outgoing values per parameter setting, where
```math
J=\left\lfloor \frac{T}{12\lceil64d/\delta\rceil}\right\rfloor .
```
For a fixed $`\rho`$ take all data rows of this face for which **some** isolating word gives those replies. Their outgoing lists are distinct by (11). Taking the union over $`F_i`$ gives
```math
\left|\{x\text{ on the face admitting }\rho\text{ at isolation}\}\right|
 \le 2^{T-J+k_i} . \qquad (12)
```
Consequently under the uniform row on that face **any** selection of isolating completions has reply min-entropy at least $`J-k_i`$. Each atom has probability at most $`2^{k_i-J}`$. This is stronger than counting all formal reply strings. It targets actual attainable conversations on positive inputs. It does not require that the isolating words chosen for different blocks be one common table.

All $`2^T`$ rows admit at least one such conversation, so $`J\le c_i+k_i`$. If $`S_i\lt 3B`$, set $`\delta=\min(1,3-S_i/B)`$. The failed width condition would give $`3B-S_i\le 300(D_i+T+1)`$. Otherwise $`\lceil64d/\delta\rceil\le65d/\delta`$ and $`T/(12\lceil64d/\delta\rceil)\lt c_i+k_i+1`$. Using $`3B-S_i\le3\delta B`$ and summing gives
```math
S\ge3N-300\bigl(D+P(T+1)\bigr)
 -2340(2C+P)\frac{Bd}{T} . \qquad (13)
```
In particular $`D=o(N)`$ and mean reply count $`C/P=o(T/d)`$ force $`(3-o(1))N`$ ordinary gates. The permitted mean is $`o(\log n)`$ at half depth and $`o(n^2/\log n)`$ for the smaller blocks. This extends the port calculation to genuine interaction with replay. A fixed-basis gate-count argument is needed for the face bound. The counting of attainable conversations still works for oracle gates, whose number of incoming edges can exceed two. No claim that an arbitrary decider exposes these ports is made.

**Disjoint local modules from the printed theorem alone.** If local gate sets are disjoint and all outside inputs to each module enter via its $`c_i`$ reply bits, one can bypass the common-topology reading. For $`c_i\lt T`$ fix $`c_i`$ local inputs to zero and reuse those input slots for independent reply bits. Apply the stated theorem once on $B$ inputs. Its face contains at least $`T-c_i`$ local coordinates, and the image on this smaller data face for any fixed reply list is bounded by $`2^{T-J}`$. That list may fix both face and nonface coordinates. Replay on isolating completions gives $`2^{T-c_i}\le2^{c_i+T-J}`$, or $`J\le2c_i`$, also trivial for $`c_i\ge T`$. Summing gives the same (13).

## Check coverage

[Replies.lean](Replies.lean) proves the fixed-reply count with a supplied list of possible first values and a bound per list. It assumes replay, isolation, and the image bounds. All three axiom reports give `propext` and `Quot.sound` in Lean 4.19.0. The actual protocol, shared graph, preprint transfer and arithmetic beyond the list bound are hand arguments.

[prices.py](prices.py) checks 4,792 counter and mask cases, 208 size parameters and all 65,536 small two-round tables for equality. Of 9,216 exact protocols, 8,640 have a reply depending on the first message. All 18,432 exact protocol and reply pairs pass the fixed-reply test. In 5,632 of them the outgoing list at the supplied reply still merges some other rows. These controls use equality as a relation with an isolating column for each row.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback
python3 -B "$P/prices.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Replies.lean")
```
