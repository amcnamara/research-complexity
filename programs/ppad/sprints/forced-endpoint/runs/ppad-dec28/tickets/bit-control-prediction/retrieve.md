# A bounded stack of observations for arbitrary target width

[Small faces](faces.md) · [Register checks](check_retrieve.py) · [Formal steps](Retrieve.lean)

The transfer calculation will use a sequence of elementary changes of state. It is important that a state can be specified by the whole map and a **short** additional observation, even in the middle of the sequence. The total number of probes used across the sequence may be large. The sequence serves to compare laws, without any claim of an efficient procedure for finding endpoints.

## Statement

Use the good maps of [the degree estimate](faces.md#statement) at `5875af0a5467a00b381cfdca19eb735e3930f1f5`. The hidden cube has $m\le48k$ bits, $k$ tends to infinity, and the target locality $K'$ is fixed. Pair outputs are concatenated for all comparisons. Width need only be finite. Fix an integer $r\ge1$.

There are fixed finite state spaces, independent random tapes, a sequence of ideal states and a sequence of updates with these properties.

1. There are $`L=O_{K'}((1+\log k)^{K'})`$ updates, scheduled independently of the word. Each update on a fixed tape is a permutation of the state space for each word. Its matrix entries are polynomials in the hidden word of degree at most $`\ell r s`$, where $`\ell=2^{K'+1}-1`$ and $s$ is the clipped evaluation depth.
2. For every good word $x$, the ideal initial state is all zero. The ideal final state specifies $`F_x`$ in full, with temporary registers cleared. For each fixed tape and time, the ideal state throughout is a function of $`F_x`$ and a transcript computable by reading at most $`(K'+1)\ell r s`$ actual sites of $x$.
3. For each fixed good word the probability over tapes that any update fails to take its ideal state to the next is at most
```math
L\left(8^{-r}+\exp(-k)\right).\qquad (1)
```
We allow arbitrarily large data-independent tables. All the words, histories and spaces in the statement are finite at each size.

## A fresh random label forces a small set of pins

At a recursive node some target label positions, called pins, can already be fixed. The node considers pairs restricted to the remaining pins. Its candidates are the restricted $`F_y`$ for **all good** hidden words $y$ in a subcube specified by previous raw observations along its ancestry. Let the degree parameter $j$ mean that each output coordinate of each pairwise difference has binary multilinear degree at most $j$, in the remaining label bits. The root starts at $`j=K'`$ since each coordinate uses at most $K'$ pins. The difference at a given coordinate always involves at most $2K'$ pins. It is the **differences** that must drop in degree.

For $j\ge1$, draw a fresh uniform label on the remaining pins, retaining the fixed ones. With probability at least $`1-\exp(-k)`$ the following holds for **all** further subcubes of hidden words simultaneously.

> If all remaining candidates agree at that label, the monomials of degree $j$ in their coordinate differences have a hitting set of $`O_{K'}(k)`$ pins.

To prove this, fix one further subcube. If its union of monomials of size $j$ has a disjoint family of size $u$, choose one witnessing difference polynomial per family member. Put a directed conflict toward every other chosen monomial whose pins the polynomial uses. The outdegree is at most $2K'$ by disjointness. Any induced subgraph has a vertex with total degree at most $4K'$ by summation. Retaining that vertex and discarding it and its neighbours in succession gives at least $`u/(4K'+1)`$ members with no conflicts.

Condition on all label bits outside the retained monomials. Each corresponding polynomial still contains its full monomial of size $j$ with coefficient one. No larger monomial can interfere. This polynomial is nonzero on at least one assignment to its own $j$ bits, by uniqueness of the multilinear representation on the binary cube. Equivalently the XOR of its values there is one. These events are independent over the retained members, since there are no conflicts. Agreement therefore has probability at most
```math
\exp\left(-\frac{u}{(4K'+1)2^j}\right).
```
Take $`u=\lceil(4K'+1)2^{K'}(48\ln 3+2)k\rceil`$. Union bound over at most $`3^{48k}`$ subcubes. On the stated event any agreeing family has a maximal disjoint collection of fewer than $u$ monomials. Their union hits every one and uses at most $ju$ pins. The family may be selected **after** observing the label. This subcube count has no dependence on the number of target coordinates.

## The recursive comparison

At a node the chosen label is as above, or any fixed label respecting the ancestor restrictions when $j=0$. Use $r$ independent trials of the affine recipe at this full label. For each trial evaluate the $\ell$ other labels with the clipped trees. The directions range over the full target space, including positions fixed for the current restriction. Record the complete trials in a register. This is a deterministic observation of depth at most $`\ell rs`$ given the tape and the ancestor registers. It fixes a subcube of hidden words.

On a good word, each trial succeeds with probability at least $`1-\ell\theta=7/8`$. Success means all its evaluated labels are light. One success ensures that all good words consistent with these observations give the same full reply at the chosen label. Each such word follows the very same paths, and the affine identity applies to its full completed map.

* If $j=0$, the differences are constant. Agreement at one label identifies the whole restricted map.
* Otherwise use a fixed choice of the small hitting set $H$ above on the remaining family. Fixing **any** assignment to $H$ reduces the degree of every difference to at most $j-1$. Lower-degree terms cannot increase in degree. Each top term loses a variable or vanishes.
* Take $`O_{K'}(1+\log k)`$ assignments to $H$ covering every pattern on at most $2K'$ positions in $H$. For $b$ independent fair assignments an upper bound on the expected number of missed patterns is
```math
\sum_{i=0}^{\min(2K',|H|)}\binom{|H|}{i}2^i(1-2^{-i})^b.
```
This is below one for a sufficiently large constant in the assignment count. Choose one successful list in fixed order. Use one child per assignment to obtain the entire further restricted map. Together these maps distinguish the current candidates. Indeed if two differ at one coordinate and label, keep the free bits outside $H$ there and use a listed assignment agreeing on the at most $2K'$ pins in $H$ relevant to either coordinate. That child still sees the disagreement.

Each child starts with the hidden subcube specified by its ancestors' raw transcripts, including the current node's. It need not use the answers of completed siblings. Thus every current set of label pins, assignment and remaining candidate subcube is determined by the tape and only the raw observations on the active ancestry. If a trial set fails, a degree condition fails, or a size cap is violated, use arbitrary bounded defaults, for example an empty hitting set and repeated empty assignments. Complete every choice including empty candidate classes. Pad each list to a common $`b=O_{K'}(1+\log k)`$ by repetitions. These conventions specify an input-independent schedule and legal restrictions even on an unsuccessful tape.

## Keeping few raw observations

Each node is given a destination register. Its forward action is to XOR a proposed restricted map into the destination. A fixed full truth table with deterministic repeats on the fixed pins suffices to store any restricted map. No uniform efficiency is needed for this proof. Allocate distinct work registers to all nodes, initially zero. Implement each node in the following order.

1. XOR the local raw transcript into a clean register controlled by its ancestors.
2. Invoke each child to put its restricted map in a separate register. Omit this step at depth parameter zero.
3. XOR the map identified by the transcript, candidates and child answers into the destination. Use a deterministic default if necessary. This update depends on the fixed data and register contents alone.
4. Undo the child operations in reverse order using the identical tapes. Then undo the local raw transcript operation.

Each individual update is an XOR into one register using a quantity independent of that register. This makes a permutation on **all** states including those unreachable from zero, after consistently parsing malformed register contents by defaults. In a raw update, at a fixed old state the only dependence on $x$ is through at most $`\ell rs`$ probes. Every matrix entry is therefore an indicator of a depth-bounded tree event, proving the stated degree by leaf expansion. The other updates have degree zero. With $n_j$ the number of updates for a node, $`n_0=3`$ and $`n_j\le 2b n_{j-1}+3`$, so $`n_{K'}=O_{K'}((1+\log k)^{K'})`$.

Define the **ideal** states on good words by the same local transcript updates even on failure, but XOR the true restricted $`F_x`$ at every step 3 regardless of identification. This also defines the inverse on the way back. The entry and exit actions leave all other registers unchanged because the child calculations do not use the destination, and the transcript argument remains unchanged. At any time only the active ancestry has raw transcripts on record. It has at most $K'+1$ nodes. All other nonempty registers in the ideal state hold restricted maps determined by the full $`F_x`$ and restrictions from the active ancestry. For example when undoing a child, its destination still contains that child's restricted map until the middle XOR. The child restriction is specified by its parent. Thus for fixed time and tape one can reconstruct all required transcript registers by simulating at most $K'+1$ local observations along the active ancestry, with no need to run the completed siblings. This proves the second assertion, even on failed tapes.

Finally fix a good word. Inspect nodes in an order with ancestors first, charging the first failure of a trial set or of the fresh-label conclusion. At every node reached without an earlier failure the incoming degree condition holds. Its fresh random label and directions are independent of its ancestors, so the conditional failure probability is at most $`8^{-r}+\exp(-k)`$. The backwards computations reuse the same tapes and introduce no new tests. If no failure occurs, all ideal middle XORs are the determined ones. The number of distinct nodes is at most $L$, proving (1).

## Verification

[Retrieve.lean](Retrieve.lean) proves the bounded incidence choice in an induced graph, the decrease for a hit monomial, a pointwise replacement criterion for recovering a coordinate, cancellation of an involution and the operation-count bound. Five reports at trust zero on pinned Lean with warnings fatal use only `propext`, `Classical.choice` and `Quot.sound` at most. The graph construction, simultaneous assertion over subcubes, covering family, interpretation of the registers, probability of an error and polynomial degree of the permutations are hand proofs.

[check_retrieve.py](check_retrieve.py) checks 616 top-monomial restrictions on three bits and 100 directed conflict graphs. For a toy three-local family on six pins and five hidden bits it uses all assignments on the selected pins, a direct masked read instead of an affine recipe and the reverse register schedule. Across 128 trials it visits 7,555 nodes, of which 7,310 leave several hidden words possible. It checks 124,224 updates including undo operations, a peak of four transcript registers, recovery of the exact map and a clean inverse.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_retrieve.py
```
