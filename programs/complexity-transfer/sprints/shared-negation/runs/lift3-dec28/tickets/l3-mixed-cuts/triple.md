# Two possible symbols per center, sharply

**Candidate theorem for arbitrary shared circuits.** There is a single collection of $162v$ positive summaries of existing mixed signals. In the stable contexts of [REDESIGN](../l3-redesign/feedback.md) at `e041592aed158357c386462a4df39c8b26a7cb50`, the summaries at one center and its four neighbors leave **at most two** possibilities for its four-bit symbol. In particular a common value on $m$ independent centers and their neighbors occurs on at most $2^m$ of the $16^m$ matches. The [construction](stars.md) attains this ambiguity even when every mixed signal is read.

This improves the [first bound](mixed.md) of $6^m$ for a different collection of summaries. The new proof needs neither a distance-three condition nor a finite rank table. The key change is to vary the **query** as well as the center when making a negative test. Binary fan-in then lets two agreeing inputs out of three suffice locally.

## What is observed

Use [the sprint](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Freeze the ordered split family, all labels and choices and the singleton charge before the budget. At each of $v$ vertices a row gives membership in a subset of the sixteen incident address tuples. Accept all supersets of coherent edge assignments and reject all subsets of words covered by one set of shared two-entry edge tables satisfying the local charge equations modulo two. Gap answers are free. Require zero error. Count all $s$ physical gates, including all binary AND and OR gates and all $k$ unary NOT gates and their producers, once each. Inputs, constants, wires, fan-out and depth are free. The argument applies to nonuniform circuits and uses only connectivity, simplicity, degree four and odd total charge.

A pure signal at vertex $i$ has variable ancestors from that row alone and at least one such ancestor. A mixed signal has ancestors from two or more rows. Classify in the physical DAG before restrictions. Observe the outputs of mixed binary gates having a pure input. This means the first point of mixing **for that input wire**. A different input can already be mixed. This does not impose a bound on depth. There is no observation of raw ports, pure gates, selector flags specifically, or hypothetical gate values on a second execution.

For each row $i$ and each of the $3^4=81$ nonempty subcubes $Q$ (each bit fixed to either value or free), record two bits.

- $`L_{i,Q}`$ is the OR of outputs of mixed AND gates having a pure input at $i$ whose local function is zero on row $Q$.
- $`R_{i,Q}`$ is the AND of outputs of mixed OR gates having a pure input at $i$ whose local function is one on row $Q$.

Empty aggregates are the appropriate constants. These lists are determined by the original circuit description. They are fixed before any pins, choice of centers or match. The local evaluations specifying the wiring require no input advice. Each mixed gate occurs at most twice per subcube index, even if it participates in arbitrarily many candidate cuts. The entire bank uses at most $162s$ **additional** binary gates and no new NOTs. Existing outputs observed directly need no extra gates. If appended at a saturated $P^8$ budget, the estimate $163P^8$ would exceed the cap. We make no assumption of free postprocessing for a physical implementation.

## One common transcript

Fix a positive integer $r$. Let $T$ read the actual NOT inputs as a binary integer in topological order. Its first differing bit is monotone with all preceding NOT outputs fixed. Thus $T$ is nondecreasing. Starting with all ports enabled, pin both ends of every incident edge at up to $r$ vertices whenever such a consistent extension strictly lowers $T$. Keep earlier pins. Each step decreases a nonnegative integer. The terminal saturated word $W$ has transcript $a$, and at most $`5r(2^k-1)`$ vertices have incident pins. The proof only needs such a terminal word with this count and the stopping property.

At up to $r$ clean centers (no incident pins) further pin both ends of the incident edges consistently. All resulting saturated words are called matches. Their rows are subcubes and their transcripts all equal $a$. In the circuit cut at the complemented values of $a$, every signal on every match equals its original value. For any input below $W$, requiring the cut answer and every producer for a guessed one gives $[T=a]\land C$ for original answer $C$. Indeed a first discrepancy can only be a guessed one whose correctly read input is zero. This costs at most $s-k+k=s$ gates if implemented. It is only a proof test.

## Splicing three matches

Suppose three such matches contain center $i$ and have the same summaries at $i$ and all four neighbors, but three distinct symbols there. They can use different other centers. Form the bitwise majority $y$ of those three symbols. Choose two symbols different from $y$, which is possible even if $y$ itself occurs. Starting from $W$, change just the following five rows.

1. At $i$ keep exactly the chosen pair.
2. At each neighbor restrict only the edge toward $i$ to its bit of $y$ in addition to the old pins.

The resulting word is negative. The affine line formed by the two symbols excludes $y$. Choose a binary linear functional constant on that line and taking the opposite value on $y$, by extending a basis of the difference direction. Use its four coefficients as slopes on the star edges, zero elsewhere. The slope sums are constant at each row and have odd total. Adding the vertex charges yields even offset demands. Assign edge offsets on a spanning tree from the leaves inward. The resulting two-entry tables cover every enabled tuple.

Every changed row contains its local rows from at least two matches. Every unchanged row contains all three. In the cut circuit a pure signal is monotone in its row. Hence when its final value on this negative test is zero it was zero on at least two matches. This also holds for constants. We prove by induction that **each mixed gate on the test dominates all three of its matched values**. Cut NOT outputs are constant. Consider a mixed binary gate with value zero on the test.

- At an AND, some input is zero. If already mixed, it is zero on all three by induction. A constant or pure input from an unchanged row that ends at zero is also zero on all three. Otherwise a pure input is zero on some matched subcube $Q$ at a changed row $j$. At that match $L_{j,Q}=0$ because every qualifying gate has a zero input. By agreement the same holds on all three, including for this gate.
- At an OR both inputs are zero. Each was zero on at least two matches, so the output was zero on at least one common match. If the output was ever one, the responsible input must be pure at a changed row $j$, since mixed predecessors obey induction. At that match with row $Q$, every gate in $R_{j,Q}$ is one. Agreement makes this very OR one on all three, a contradiction.

Every required producer and the output were one on all matches. Pure ones remain one by row containment on at least two matches, and mixed ones by induction. Thus the comparison accepts a negative, impossible. This proves the two-symbol claim. It does not have the external-helper loophole in a single-point argument. The argument treats a gate taking inputs from two different chosen stars just once.

## Quantitative consequences

For an independent set of $m\le r$ clean centers all $16^m$ choices occur. The summaries on their union of neighborhoods have fibers of size at most $2^m$, so their min-entropy on uniform matches is at least $3m$ bits. The same holds for the underlying mixed outputs. At least $3m$ distinct such physical sources occur. This is one joint charge. The number of sources cannot be summed again over overlapping selections.

Only the matched subcubes need be read for a fixed set. There are 16 per center and $2^j$ at a neighbor touched by $j$ centers. Since $2^j\le4j$ for $1\le j\le4$ and there are $4m$ incidences, at most $64m$ summaries suffice. For a given $W$ one can also assign to each local pattern of the $810$ summary bits the list of all possible symbols at its center over every allowed match containing it. The theorem limits that list to two. This is an information statement, without charging a lookup as if it were an original gate.

Let $a_i$ count pure input incidences to mixed binary gates at row $i$. Then $`\sum_i a_i\le2s`$. For the sum of $a_j$ over each closed neighborhood, the aggregate over all centers is at most $10s$. Thus at most $v/4$ centers cost more than $40s/v$ incidences each. Under $2^k=o(P)$ take $`r=\lfloor v/(20\cdot2^k)\rfloor`$. At least $v/2$ centers are both clean and cheap. Greedy selection discards at most five per step, giving $r$ independent centers for large orders. Any $m\le r$ of them use at most $3240ms/v$ added binary gates for their summaries, with duplicate incidences removed. In particular there is a growing choice $m=o(v)$ admitting $o(s)$ observation overhead. This needs slack for physical addition. The comparison does not force a contradiction at $P^8$.

[Triple.lean](Triple.lean) checks the two-out-of-three intersection and the gate implications given the summary consequences. [triple.py](triple.py) checks all 560 distinct triples and their local separating normals. The physical DAG induction, simultaneous wiring, offset assignment and cardinality argument are hand proofs.
