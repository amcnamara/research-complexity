# Exact accepting times on a matching with one undirected cycle

**Yes, as a candidate for independent review.** From a fixed blank-input nondeterministic machine $M$ we construct one ordinary first-order sentence $`\psi_M`$ using equality, the three names $`x,y,z`$, an arbitrary binary graph $E$ and only the undirected adjacency $S$ of a **single spanning cycle**. The carrier has at least three vertices. No label, order, orientation, distinguished vertex or counting quantifier is available. The cycle edges are independent of the graph edges.

* For every legal $S$, truth implies that $E$ is a simple undirected perfect matching.
* The sizes admitting two answers on the **same matching** are exactly

```math
\{N_M(t): M\text{ has an accepting history of exactly }t\text{ transitions}\},
\qquad N_M(t)=2K_M(t+1)(t+2).
```

* At each qualifying size every perfect matching works. Each true cycle determines one canonical linear reading. Exchange ranks two and three of that reading to obtain a false cycle with $E$ unchanged. Rotations and reversals change only the presentation of $S$.
* The sentence does not depend on the bound. The [inspection comparison](inspection.md) gives both directions for inclusive bounds and, separately, for exact sizes. A deterministic inspector polynomial per fixed sentence through a unary bound exists iff TAUT has a p-optimal proof system. For exact unary size its existence is equivalent to $`\mathrm E=\mathrm{NE}`$. With two variables the inclusive test is unconditional, even with counting. These statements cover all input graphs and, separately, inspection restricted to matchings.

## Removing the endpoints

The [matching interpretation](https://github.com/amcnamara/research-complexity/blob/911a1e1ff0c9640f8239acb429b5418b8a3f4843/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-matching/matching.md) uses the direction of the successor both to read the letter permutation and to separate the two text orders. The [unoriented interpretation](https://github.com/amcnamara/research-complexity/blob/1c6bdc8ce3f6e7885cf339db27b5120d11b6f641/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-unoriented/blocks.md) recovers directions by internal block edges, then uses the fact that one auxiliary path spans. Direct reuse would require a graph path and an auxiliary path. A matching has no long graph path, and a circle still needs a cut after its direction is settled.

The [new interpretation](circle.md) uses the matching itself. Give each text point one first block containing a matched adjacent pair followed by data, and one second block of data. Match the data across the two blocks by a permutation fixing offset zero and moving the last offset. Only the forward side of each adjacent pair sees a first data partner at an endpoint of the corresponding run. From the backward side the first partner is interior, even at the closing boundary where it comes from the inverse permutation. Exact, bounded cycle distances can make these tests with three names.

Orient all internal runs, complete the missing joins, verify a permutation orienting $S$, and require one arrow from a second-block tail to a first-block marker. Delete that arrow. Since $S$ spans, the result is one linear successor. Apply the full matching guard and text tests under this substitution. Soundness uses the checked arrow conditions even before the linear guard establishes that every block is legitimate. Conversely the distance test recovers the intended list on every encoding.

For $q$ event letters the constants are

```math
r=\min\{j\ge2:j!-(j-1)!\ge q\},\qquad K_M=2r+4 .
```

This pays at most two extra vertices per text point relative to the directed matching code. The cost is independent of the run length. On $`N=K_M n=2e`$ fixed matched vertices, if $`a_n`$ counts satisfying texts normalized in first order, there are exactly $`a_n2^e e!`$ true unoriented cycles and $2N$ times as many true lists. The canonical reading prevents any further multiplicity. The rejecting exchange destroys one of the necessary $n$ common matching and cycle edges. No alternative reading repairs that loss.

## Which event letters, and why the time is exact

Use the [two-stream construction](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/streams.md) with the [history scan](https://github.com/amcnamara/research-complexity/blob/891693dccf1ae0b6718f33834b45dce0b98a9944/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads/review.md). The model has finitely many initially blank two-sided tapes with heads at zero and a finite transition table. Each joint transition reads the marked symbols, writes, changes state and moves each head by at most one. Enforce the machine's halting convention and accept only when ending in a designated state, including immediately if allowed. We count transitions of this source machine.

**Finite control.** A symbol is a whole cell or delimiter. Row $i$ represents positions $`-i,\ldots,i`$. Each cell records every tape symbol and head flag, the row state and the same chosen joint action or accepting stop. The front stream reads the initial cell and delimiter. The control checks blanks, head flags, initial state and uniform legal row annotations. To compare rows, first read the extra left cell of the new row at the front. Next read a front cell paired with each rear symbol of the old row through its delimiter. At that delimiter the front supplies the extra right cell. Require a front delimiter next. Thus a row grows by exactly two cells. The control checks the state update and reads and writes of the chosen action. A delay of one cell suffices for each new head flag, which depends on old neighboring marks and the displacement. Use unmarked blank exterior cells and check the two boundary cases. Each row has one head per tape. This needs only fixed finite registers.

Serialize each paired read as front then rear, remembering the front symbol. After a legal stop permit only a rear drain. Equality of the two projections forces the rear to finish precisely the front word, so successful stop really ends the history. In particular reading old delimiters, validating state and accepting stop, and validating the two equal words are all required. There is no external distance filter.

**Three-name test on texts.** Use the full alphabet of annotated events, each naming side, symbol and a finite automaton transition on that event. Take a deterministic table if desired. Include a forbidden dummy letter if necessary to make the alphabet nonempty. Check initial, consecutive and terminal automaton states in the first text traversal $P$. Require the second traversal $Q$ to start in front, end in rear, alternate sides, and match equal symbols on front-to-rear steps. Rear-to-front steps may change the symbol. Require

```math
Q^2\subseteq P\cup P^2\cup P^3\cup P^4.
```

In $Q$ the events of each side are exhaustive and strictly increasing in $P$ rank, so they occur in their projection order. The paired events therefore assert equality of the projections. Conversely the event schedule of a valid history has side word

```math
FF\ \prod_{i=0}^{t-1}\bigl(F(FR)^{2i+2}F\bigr)\ R^{2t+2}.
```

Here the product concatenates in increasing index. The largest gap between consecutive occurrences on one side is at most four, including the three intervening front events at a rear comparison boundary. Pairing events by their indices within their sides gives the required second traversal. Thus the text size is twice the common projection length $`\sum_{i=0}^t(2i+2)=(t+1)(t+2)`$. Time zero produces four events. The cycle interpretation multiplies by $`K_M`$ exactly. No padding with other components is possible under the spanning promise.

[Evidence and replay](evidence.md) give formal coverage, finite controls, pinned dependencies and the remaining review questions. The implementation takes the serialized transition table as input. The general machine-to-table step is the finite-control argument above.
