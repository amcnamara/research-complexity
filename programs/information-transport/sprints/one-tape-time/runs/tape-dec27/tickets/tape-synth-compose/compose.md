# Two linear scans whose composition costs quadratic time

**Candidate for the [scale obligation](../../../../../../OBLIGATIONS.md).** There is a fixed deterministic transducer $F$ and a fixed deterministic decider $D$, each taking linear time with one pausable one-way binary input, one initially blank work tape and no supplied length, for which deciding $`D(F(x))`$ on that model costs quadratic time.

* On **every** input $F$ emits one bit per input bit, in order, with no other output. It is a length-preserving involution changing at most one bit. The output channel gives no feedback. Each stage can advance its input every step until the permanent marker. Only the consumer returns a decision, one bit at the end.
* At each sufficiently large length $N$ there is a single distribution on YES words, independent of the deciding machine. For every exact one-work-tape decider, all but a $`2^{-\Omega(N)}`$ fraction require $`\Omega(N^2)`$ work-head moves through halt, including any work at the marker. Constants can depend on the machine. The same bound holds for the existence of a fast accepting path in a sound nondeterministic recognizer, in the sense that the fraction *having* such a path is exponentially small.
* The very same function $F$ can hold **all** output until the marker and still take linear time. A literal copy followed by one flag also gives the obstruction. There are versions with an output of half the input length.

Here a work step reads and can change the current cell and moves by at most one, with a fixed finite alphabet. The work tape may be a line or a ray with a detectable left wall. A line machine can represent that ray with a marked origin. The upper bounds use just a ray. Pauses, initialization, scans, storage, returning heads, output and final work all count. The consumer sees the stream and its end, without timing information or access to the producer. We lower-bound **any** decider for the composed language.

## Two independent tests

Each nine-bit token contains three ports of three bits apiece. A data port is `000` for idle, `010` or `011` to push the last bit, and `100` or `101` to pop and require the last bit. Nine ones is a separator, denoted by $`\#`$. Other tokens are invalid. Read aligned tokens from the start through the third separator, if present. The prefix $y$ so delimited has valid syntax if it consists of three nonempty data rows, each followed by a separator.

* $A(y)$ checks valid syntax and that the row sequence is $`U,\mathrm{rev}(U),U`$, where reversal is by whole tokens.
* $B(y)$ checks valid syntax. On row $i$ use only port $i$. On the second row exchange push and pop. Start each row with an empty stack, prohibit underflow and wrong popped bits, and require an empty stack at each separator. Reversing and exchanging operations reverses every legal stack history. Thus on rows satisfying $A$, the test checks all three port sequences on $U$ in their original direction.

For the transducer, copy all bits except the single bit $b$ immediately after the third separator. If present emit $`b\oplus A(y)`$ there, taking $A=0$ on invalid syntax. The decision to toggle uses only the prefix. Applying this transformation twice restores the input. The consumer accepts exactly $`y\,1\,0^*`$ with $B(y)=1$. Thus the composition accepts exactly

```math
y\,b\,0^* \quad\text{with}\quad B(y)=1,\qquad b\oplus A(y)=1 .
\qquad (1)
```

Missing separators, invalid tokens, empty rows, a missing flag and nonzero trailing padding fail. The legal extension at $b=1$ is intentional. On $b=0$ both tests must pass. The lower bound will keep that bit fixed even on mixed inputs.

### Unit rate, including malformed inputs

The producer writes the first row, one token per work cell. On the first input bit write a left sentinel and step right. Buffer each token in finite control. On its last bit store the token and step right, or, at the first separator, write a right sentinel and step left. Compare row two while moving left and row three while moving right. At the end of row two require the left sentinel and turn back. At the end of row three require the right sentinel. A data comparison against a sentinel fails. Thus equal lengths are checked, with no free rewind. A permanent failure of $A$ allows copying the remaining input unchanged. After the toggle position copy everything. The output at each step depends only on state and current input, independently of the later marker.

The consumer keeps its head on the next free stack cell. For a push write the bit and the previous empty flag, advance right and set the flag to nonempty. For a pop check nonemptiness and step left on the last bit of its token. Check the stored bit, restore the saved empty flag and clear the cell on the **first bit of the next token**, while buffering that input bit. There is time before the next token ends. A marker instead of a required next token means invalid format. A balanced row leaves the head at the starting position and the stack empty, ready for reuse. After a failure drain the input. At the marker check the completed format and answer once. Both finite controls can do all operations in the given bit steps plus constant marker work.

## An ordered graph inside the first row

A page is a matching of pairs of positions in a linear order with no interleaving pairs $`a\lt c\lt b\lt d`$ for edges $`(a,b),(c,d)`$. Nested pairs are allowed. Each page can therefore be checked as one stack. Push the edge bit at its earlier endpoint and pop the same bit at the later endpoint. The order of commands alone determines the pairs.

Use the following graph input from [Dvir and Wigderson, Definition 5.2 and Corollary 5.4, pp. 302–303](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=12). For fixed $d$ and $\alpha\gt0$ there are ordered graphs $G$ on $m$ vertices, for all sufficiently large $m$, formed by $d$ pages, such that every set of at most $m/2$ vertices has at least $\alpha$ times its size in outside neighbors. See [their definition of expansion](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=6). Only existence is needed. Neither stage is given a graph as advice. The commands are part of the binary input and the tests apply to arbitrary rows.

To use just **three** ports even for large $d$, form a graph $H$ on $dm$ vertices. Concatenate $d$ layers of the vertex order of $G$, reversing every even layer.

1. Page one contains in layer $j$ exactly the edges of page $j$ of $G$.
2. Page two joins corresponding vertices from layer $j$ to layer $j+1$ for odd $j\lt d$.
3. Page three does the same for even $j\lt d$.

The first page consists of separate noncrossing matchings. Each other page has disjoint layer pairs, with nested links in each pair because the orders are opposite. For each original edge on page $j$ route from its first endpoint in layer one along the links to layer $j$, across its copy, then back to layer one at the other endpoint. Each link is used by at most $d$ routes since it belongs to one original vertex of degree at most $d$. Each horizontal edge is used once. This explicit routing is all we need of the conversion.

Give each edge of $H$ an independent fair bit. Write the three pages as the three ports of $U$, one token per vertex, idling at unused ports. Make the other rows by reversal and copying, take $b=0$, and pad with zeros to length $N$. Use

```math
m=\left\lfloor\frac{N-28}{27d}\right\rfloor,\qquad
N=27dm+28+z,\qquad 0\le z\lt27d .
```

The three separators take 27 bits and the flag takes one. The resulting distribution is supported on members of (1). Choose a graph and page layout at each size once for all machines. The payload bits are distinct free coordinates, one per edge in the seed. All operation types, separators, flag and padding are fixed.

## A cost on one computation

First consider an arbitrary labelling of the $N$ input positions with at most $`h=\lfloor m/2\rfloor`$ positions per label. Let $R$ count changes between consecutive bit positions **inside** tokens of the first row. Let $J$ count edges of $H$ with differently labelled payload positions at their two endpoints in that row. We claim

```math
J+3R\ \ge\ \frac{\alpha m}{2d} . \qquad (2)
```

Color every vertex of $H$ by the label of the first bit of its token. On layer one each color class has at most $h$ members. Sum the outside-neighbor bound of $G$ over those classes. Each differently colored original edge is counted at most twice, so at least $\alpha m/2$ original edges have different endpoint colors. Each of their routes changes color on some edge of $H$. By congestion at least $`\alpha m/(2d)`$ edges of $H$ change color. Such an edge either contributes to $J$ or has an endpoint with a nonconstant token label. At most $R$ tokens are nonconstant and each has at most three incident edges. This gives (2).

### The record and its soundness

Use the [ordered visit argument](https://github.com/amcnamara/research-complexity/blob/fd2ab7fcd61db3a51ea4a453aee5a5fde271455a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-order/order.md#what-a-short-run-reveals) starting from the common blank configuration. Normalize early answers by draining the input without work-head motion. Let $q$ count states and $g\ge2$ bound the work alphabet. For each seed with some accepting path making at most $wc$ work-head moves, select one such path.

Tile the tape into intervals of $w$ cells. Fix for this path a shift with at most $c$ crossings, possible because each unit move crosses exactly once across the $w$ shifts. Assign each input advance to the departing work cell's tile. Mark after every $h$ advances **on that tile**, accumulating across returns. Label each advance by that tile and the number of previous marks there. Each label has capacity $h$. A crossing, mark or both ends a visit, with the event step included. There are at most $`s=\lfloor N/h\rfloor`$ marks and at most $r=c+s$ events.

Record the shift and, for each event, its type, new state, cumulative input advances and newly scanned input symbol including the marker. For a mark also save the updated contents of the departed tile and the head offset if still inside it. At crossings the new cell is determined. The number of records is at most

```math
V=w(r+1)\binom{N+r}{r}(15q)^r(wg^w)^s . \qquad (3)
```

Indeed there are five event types and three possible symbols. The cumulative cursors form a weakly increasing list, so the count includes repeated events on one paused input bit. The record fixes the ordered labels on all advances. Each visit, including the final visit through halt, contributes at most one constant piece. Deleting empty pieces gives $R\le r$.

For a common record, take the bits and visits for each label from any one of its donors. To see why this gives an accepting path, observe that a visit consuming positions $`[a,b)`$ reads only these and possibly the symbol at $b$, fixed by the event or the end marker. This covers an empty interval. The active tile starts with the contents its chosen donor saw there. Initially every tile is blank. During an excursion other tiles remain unchanged. A return to a continuing label uses the same donor, and changing a label at a mark is justified by the saved updated tile. The recorded state and heads allow the next visit to start. Thus the selected visits concatenate through the accepting halt, even with simultaneous events and unequal visit durations. One may pick donors for labels with no consumed bits as well. No time limit on the mixed path is needed.

All these splices retain the graph's instructions, separators, zero flag and padding. By (1) acceptance forces the three rows to agree up to reversal. It then forces both endpoints of every edge in the **first** row to agree, even for a page tested on a later copy. If an edge counted by $J$ varied within the record, take the donor giving zero for one endpoint's label and the donor giving one for the other. This contradicts acceptance. Each such edge therefore fixes a distinct seed bit throughout that record. The fast probability is at most

```math
V\,2^{3r-\alpha m/(2d)} . \qquad (4)
```

This argument needs sound accepting splices on the actual language. It allows a different accepting path per seed. It does not ask a nondeterministic machine to use the same guesses on unrelated inputs.

### Linear parameters and the matching upper bound

There is a constant $K$ with $N\le Km$ and $s\le3K$ for large $m$. Choose $`w=\lfloor\lambda m\rfloor`$ and $`c=\lfloor\eta m\rfloor`$. By the elementary binomial bound, with binary logarithms,

```math
\limsup_{m\to\infty}\frac{\log V+3r}{m}\,\le\,3K\lambda\log g+\eta\log\!\bigl(120qe(1+K/\eta)\bigr).
```

Choose a sufficiently small positive $\lambda$ and then a sufficiently small positive $\eta$ to put this below $`\alpha/(4d)`$. Thus (4) is exponentially small at a threshold $`wc=\Omega(N^2)`$. All moves refer to the selected computation of the **same** word. No movement is required at a particular time.

A single tape can always simulate these two linear stages in quadratic time. Use two initially blank tracks and mark their respective virtual heads. Keep the current channel bit in finite control until the consumer advances. Pause the external input when the producer is inactive. Move to the active head on each switch, updating marks and their relative order as heads pass. Each trip has length $O(N+1)$ and there are $O(N+1)$ steps. Marker processing and a possible drain are covered. Together with (4) this gives tight worst-case order.

## Channel controls

**One extra flag.** Alternatively the producer copies its input unchanged while checking $A$ and the exact syntax $`y\,0^*`$, then appends the indicator on the marker. Let the consumer check $B$ on $y$ and require the tail $`0^*1`$. It can check this tail with finite control. The length is always $N+1$. The resulting language requires the conjunction on $y$ and zero padding. Use the very same hard words with $b=0$, which now have at least one padding zero. Every accepted splice again satisfies both tests. If the desired length is exactly $N$ and the desired flag is compulsory, replace the reserved bit by $`(1-b)A(y)`$ in the first construction. This forces $b=0$ and drops the involution property.

**No output before the marker.** There is a linear implementation of either producer which delays everything. Its checking head makes a bounded number of monotone passes. Arrange that once a failure is permanent or there is only a suffix to copy, it moves right once per further bit. It then spends only a bounded number of steps per cell per pass, even on malformed inputs. Keep a separate extra track per pass storing, in order, the bounded string of bits that would have been emitted at each cell. Use a fresh track at a reversal, and mark the endpoints of the visited interval. This takes a fixed alphabet. On the marker scan that interval in each pass's direction, in pass order, emitting the saved strings and paying for every return. Include the optional final flag. A bounded number of scans, each of length at most $N+O(1)$, suffices. No read access to the emitted stream is used. Inserting an extra silent step after each emitted one also gives an uneven, data-dependent schedule within the same bound. The language and (4) are unchanged.

**Shorter streams.** Feed the first producer only every second physical bit, ignoring the others. It emits one bit per complete pair, with length $`M=\lfloor N/2\rfloor`$ on every input. At even lengths embed hard words in the even positions numbered from one, fixing the others to zero. A proposed fused decider could be run on the virtual stream by inserting a zero before each actual bit from finite control. Pauses on either virtual symbol are allowed and no work-head moves are added. The lower bound therefore holds here too, including when both lengths are powers of two. Any fixed positive integer grouping factor works in the same way.

**Scope for SCALE.** On the hard distribution the output has $`2^{\Omega(N)}`$ distinct YES values since the producer preserves all data bits. This is independent of [SCALE's small-image bound](https://github.com/amcnamara/research-complexity/blob/f8d6801feb03ac658231f08659784d708477d615/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-stream/scale.md). Linear stage times, fixed length, reversibility, a common clock or delayed emission alone give no general near-linear bound for the composite on one work tape. The counterexample is a binary control language. It makes no assertion about a specific circuit reduction or a complexity class.
