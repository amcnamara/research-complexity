# Moves while reading the designated chunks

**Pointwise, with no work layout hypothesis.** Use the [literal experiment](literals.md). For any fixed exact deterministic decider, on every genuine NO there, the head must make $`\Omega(D)`$ work moves **during the reads of the designated chunks themselves**. In fact $`\Omega(S)`$ disjoint blocks of $`\Theta(L)`$ input positions there each require $`\Omega(L)`$ work span. One can designate just the changed chunks. This includes all [actual paired negatives](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md) with their original seed quantifiers.

Use the [sprint model](../../../../SPRINT.md) at $`S=\lfloor N^\mu\rfloor`$ with fixed rational $`0\lt\mu\lt1/8`$. Fixed finite alphabet and control, one initially blank two-way tape, one local work head. Input in increasing binary order, a separate forward head that can pause, and a permanent marker. Only the scanned symbols are seen. A step writes at most the scanned work cell, moves each head at most one and has no access to the clock, absolute positions, reset, supplied length, advice or feedback. There is one final answer and every transition through halt counts. Drain early verdicts with frozen work head and retained verdict. All lower bounds hold for sufficiently large $n$, with machine-dependent constants.

## Inspections on an actual run

There is a direct implication of the certificate alone. At each designated input position take the full state, work head and work tape just after advancing onto it and before observing its symbol. Consider the two possible outgoing triples on advancing off it, including all pauses. Both exist by totality on words with the actual preceding prefix. Positions where the triples differ must number at least $c(z)$. Indeed pin those actual literals and induct down the stream. On every other designated position either value leaves the actual outgoing triple unchanged. The unmodified positions elsewhere and the complete marker computation replay. Elapsed times may change. Thus these pins force rejection on the compatible slice. In fact they also force it on the larger set with the designated weights forgotten.

This argument alone gives no work displacement per such position. Repeated updates to a state at a stationary head can distinguish the two values at many consecutive advances.

## A circuit estimate for block replacements

Use a new width $`w=2^{\lceil\log_2(1024 L)\rceil}`$ dividing $Q$ for large $n$. In each designated row break the cyclic list of $Q$ low coordinates into blocks of length $w$ at a **common** shift. Consider a table that equals $P$ elsewhere. Throughout the designated rows describe either its raw bits or its mask bits. Suppose all but $H$ blocks in that description are words drawn from a **common set** of at most $`2^{L/2}`$ length-$w$ words, and $`H\le S/2^{16}`$. The resulting table is YES.

1. The [affine prediction and lookup](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/recovery.md#a-family-of-possible-descriptions) cost at most $`S/4096+o(S)`$. Use binary AND and OR, unary NOT, free inputs, fan-out and output selection. Two paid constants suffice if they are charged.
2. Subtract the common shift modulo $Q$ from the low input coordinate by a ripple subtraction costing $O(n)$ gates. Decode the low $`\log w`$ bits into $w$ column indicators. Materialize all common words as ORs of indicators with $`O(w2^{L/2})=o(S)`$ gates. Also split the $w$ columns into aligned subintervals of length the largest power of two at most $L/2$, thus greater than $L/4$. Make every OR of any subset of each subinterval, zero elsewhere, costing another $`O(w2^{L/2})`$. Even an arbitrary exceptional block can now be selected by combining at most $8192$ such wires with OR.
3. Decode the designated chunk names including the suffix bit, and separately the possible shifted high block indices, by $`O((k+Q)n)=o(S)`$ gates. Select a word wire by fixed circuit wiring for each block. AND the two address tests, AND with the word wire and OR into the result. Off these rows use $P$, by XOR with the resulting mask or raw override using the union of the row tests. The per-block price above preparation, including exceptional words, is at most

```math
3M/w+8192 H\le (102/1024+1/8)S
```

since $`M\le34D`$. This leaves room for the preparation and either constant convention. No efficiency of *finding* the shared words is required.

## Substitute short-span reads

Use shift zero. For each designated block take the actual interval of steps from arrival before its first inspection until the advance just off it, including the landing work position. Call it small if the visited range has at most $`\delta L`$ cells, where $`\delta\gt0`$ is a sufficiently small fixed machine-dependent constant. Record

* the width of the range and offsets of the initial and final work heads relative to its left end,
* the two control states and the initial and final strings on that range.

For $g$ fixed bits per work symbol the count of descriptions has log at most $`2g\delta L+O(\log L)\le L/2`$. For each description realized choose one representative **raw input block** yielding it. In particular this does not require any prior guess of the mask. Starting with the indicated work substring, state and offset, the replacement executes within the translated range, consumes the whole block and leaves the prescribed state, displacement and final substring. There is no inspection of the next letter at the outgoing cut. Everything outside the range remains unchanged. By induction, replacing all small blocks simultaneously leaves the full final verdict unchanged, even with overlapping work ranges, pauses and arbitrary intervening work.

Keep each other block literally. If at most $`S/2^{16}`$ were kept, the circuit estimate would give a YES rejected by this run. Here we use **full-domain** correctness because the changed raw bits can alter the mask weights. In particular this proof supplies no free input-dependent weights to the machine. So more than $`S/2^{16}`$ disjoint blocks have span greater than $`\delta L`$. Each requires at least its span minus one moves. The time intervals are disjoint, proving the claim.

The order in this particular charge is sharp. A single pass copying every letter while moving one cell right uses at most $M$ moves on these positions. Unlimited subsequent exact decision is allowed. This lower bound concerns the locations of motion. It gives no extra edits, retained cells or steps above the obligatory stream length. The [marker comparison](motion.md) uses different intervals of transitions and a further hypothesis on the representation.

## Method and checks

[Thistlethwaite, tile records and product splicing](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L87-L119) and [Khanukov, adaptive splicing](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex) use local records in bounds on accepting computations. [The earlier chunk analysis](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/clusters.md) addresses typical planted positives. Here one rejecting computation provides the records. Its replacement words are synthesizable by a small circuit because each short description selects a shared column wire. The argument needs neither a likely arrangement nor a second negative with matching boundaries.

[motion.py](motion.py) exercised a pausing work transducer on 32,768 streams of three blocks with 7,962 individual substitutions. All boundary records and the entire final work configuration matched. The gate estimate, simulation and asymptotic lower bound are hand arguments.
