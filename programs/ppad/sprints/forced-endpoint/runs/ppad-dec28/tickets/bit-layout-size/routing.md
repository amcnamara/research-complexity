# Parallel reads in constant depth with a fixed wiring diagram

GEOMETRY · Candidate lemma for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

**Claim.** For every fixed $`\delta\gt0`$ there is a polynomial-time uniform family of AND, OR, NOT circuits of constant depth with $`O_\delta(n^{1+\delta})`$ wires for $n$ simultaneous reads from $n$ bits. Both the data and all the binary addresses are inputs. Inputs at different ports can be identical. An out-of-range address returns zero. All wires count with multiplicity. There is no probability of error, advice about addresses, built-in routing operation or promise of injectivity.

Here and below the depth can depend on $`\delta`$. The result fits the original signed grid because it can replace a whole bank of separately wired selectors at once. The key step is to reserve space for the **requests** in a row, replicating the data of a popular row. Counting only the distinct requested addresses would not give all the return paths.

## Routing a sparse set into fewer positions

Use a global scale $N$ and fix $`0\lt\eta\lt1`$. There is an integer $`\lambda=O_\eta(N^\eta)`$ usable for every $`1\le k\le L\le N^2`$ as follows. On $L$ marked or unmarked positions, construct a partial matching from marked positions to $`\lambda k`$ outputs and a bit saying whether all marks were matched. If at most $k$ were marked, the bit is one. It may also be one above that threshold. Every output carries a presence bit. The circuit can transfer a $w$-bit record along each chosen edge, and transfer a later reply of at most $w$ bits back. It takes $`O_\eta(\lambda L(1+w))`$ wires and constant depth in each direction.

**Established input.** Use Guruswami, Umans and Vadhan, [CCC 2007](https://doi.org/10.1109/CCC.2007.38), [Theorem 1.1](https://people.seas.harvard.edu/~salil/research/PVcondenser-ccc.pdf#page=2), also [JACM 2009](https://doi.org/10.1145/1538902.1538904). For any fixed $`\alpha\gt0`$ and error parameter $`\epsilon\gt0`$ the explicit bipartite graph on $L$ left vertices has left degree $D$, at most $M$ right vertices and the following bounds for every set $A$ of at most $k$ left vertices.

```math
D=O_\alpha\!\left((\log L\,\log k\,/\,\epsilon)^{1+1/\alpha}\right),
\qquad M\le D^2 k^{1+\alpha},\qquad
|\Gamma(A)|\ge(1-\epsilon)D|A|.
```

Use this with $k\ge2$. For $k=1$, one output choosing the first marked input and a completeness test suffice. For instance test all lower indices for emptiness by blocked prefix ORs of constant depth, or use the graph for $k=2$ with twice the padding when $L\ge2$. The singleton array is trivial. The explicit graph is used only at circuit generation. Its neighbours are computable in polynomial time. All communication over its edges is charged. This is an application of a published expansion theorem. Its proof has not been independently audited here.

Choose $`\alpha=\eta/16`$, $`\beta=\alpha^2/4`$, $`\epsilon=2^{-\lceil\beta\log_2 N\rceil}`$. Use rational exponents throughout by taking smaller rational target losses if needed. The stated bounds give $`D=O_\eta(N^\alpha)`$ since $`\beta(1+1/\alpha)\lt\alpha`$ absorbs the logarithms. Thus $`M=O_\eta(kN^{4\alpha})`$.

**One round.** Send a flag for every edge out of an unmatched marked input. At each right vertex recognize whether exactly one edge is active. For each bit position of a distinct incident-edge identifier, OR the incoming flags separately for bit zero and bit one. A collision is equivalent to seeing both values at some position. Require a nonempty bucket as well. This uses $`O(LD\log(2LD)+M)`$ wires in total, including notification along the edges. Each left vertex takes its first successful edge, testing all earlier success bits in parallel for $`O(LD^2)`$ wires. Send and receive records by AND with selected-edge flags and OR at destinations. This costs $`O(LDw)`$ wires per direction. No two marked inputs can take the same output.

If the residual set is $A$ with $`|A|\le k`$, the excess of edge count over occupied buckets is at most $`\epsilon D|A|`$. A bucket of load $`b\ge2`$ accounts for $b$ colliding edges and $b-1$ excess edges. Since $`b\le2(b-1)`$, at most $`2\epsilon D|A|`$ edges collide. Every survivor lost all $D$ chances. At most $`2\epsilon |A|`$ marks remain.

**Repeat** with the same graph and fresh output cells for each round. For large $N$ we have $`2\epsilon\le N^{-\beta/2}`$. After $`\lceil 6/\beta\rceil`$ rounds the survivor bound is below one, even starting at $`N^2`$. The remaining finite lengths admit fixed direct layouts. Success is exactly the absence of remaining marks. The edges selected in all the rounds form a partial matching regardless of the load. This last unconditional property allows speculative use above the chosen cap. With the constant number of rounds, allocated cells and wire costs fit the claimed $`\lambda`$. One may compute common padding by taking maxima over the polynomially many relevant graph sizes. Unused cells stay empty. All logarithms and the terms $`D^2`$ and $`N^{4\alpha}`$ fit into $`O_\eta(N^\eta)`$.

## From sparse routing to arbitrary reads

Fix an integer $`d\ge8`$. For the input size $n\ge2$ set

```math
R=2^{\lceil(\log_2 n)/d\rceil},\qquad
N=R^d,\qquad \eta=1/d^2.
```

Thus $`n\le N\lt 2^d n`$. Pad the data with zeros and the requests with inactive flags. Extend binary names to $`\log_2 N`$ bits. This also gives the required zero for unused binary names in the ordinary $`\lceil\log_2 n\rceil`$-bit input. A call on a table of $L$ bits has $L$ request ports with activity flags. It returns the selected data bit at every live port. At $L=1$ this is a single AND. Otherwise $L=RC$ and the data are $R$ rows of $C$ bits. Split an address into its high row digit and the remaining column bits.

**First packing.** For every row $r$ mark the live ports asking for that row. Independently try every target $`jC`$, $`1\le j\le R`$, on these same $L$ positions with the sparse circuit. Choose the least successful $`j_r`$ in parallel. There is always a successful trial since $RC=L$. Pack the column names, together with presence bits, into $`\lambda j_r`$ chunks of $C$ records. Keep the chosen edges to return answers.

If $`a_r`$ requests go to row $r$, then $`(j_r-1)C\le a_r`$. For $`j_r=1`$ this is immediate. For any larger choice the previous trial failed, so in fact $`(j_r-1)C\lt a_r`$. Consequently

```math
C\sum_r j_r\ \le\ \sum_r a_r + RC\ \le\ 2RC,\qquad
\sum_r j_r\ \le\ 2R.
```

This uses no exact count in the circuit and needs no monotonicity of trial success.

**Second packing.** Provide $`\lambda R`$ candidate chunk positions per row. Select the chosen trial's contents at each position by masking its records and ORing the trials. Mark just its allocated prefix of $`\lambda j_r`$ chunks, even if some contain no requests. Each chunk gets a copy of its row's $C$ data bits. A second sparse circuit packs the $`\lambda R^2`$ candidate positions with cap $`2\lambda R`$. It succeeds by the inequality above. Its $`2\lambda^2 R`$ output slots each feed a **fixed** recursive call of size $C$. Empty slots have no live requests.

**Return.** Send the $C$ answers of each child back over the second matching. Keep the offset within the chunk. Mask by the chosen trial and return over its first matching to the original request port. OR replies across rows and trials. For each live request exactly one row and trial are selected, then exactly one chunk and child slot, then exactly one offset within that slot. The child sees its row data and its requested column. By induction the bit is correct, and reversing both matchings takes it to the correct port. This proves the statement for any pattern of requests, even if every request asks for the same cell. Unmatched marks in unsuccessful trials are never used. No correctness property of a row of data or relation among its bits is assumed.

## Cost, including failed trials

For a call on $L$ bits the local wiring outside recursive children costs

```math
O_d\!\left(L R^2\lambda^2\log(2N)\right).
```

* Row name tests cost $`O(LR\log(2N))`$ wires. All $`R^2`$ first circuits use $`O_d(LR^2\lambda\log(2N))`$ wires including record transfer in both directions. Computing first-success indicators by testing earlier trials costs $`O(R^3)`$, with $R\le L$. The separate masking and combining of trial outputs and replies charges at most one constant per bit per trial port, including empty padding.
* Row replication costs $`O(\lambda R^2 C)`$. The second circuit has $`\lambda R^2`$ inputs of width $`O(C\log(2N))`$ including the data and the return bits. Its cost is $`O_d(\lambda^2 R L\log(2N))`$. Its input length is at most $`N^2`$ for all sufficiently large $N$ by the choice of $d$. The use of the sparse lemma depends only on the fixed global $N$, so there is no recursive change of its overhead.
* At level $i$ the total of the call lengths is $`N(2\lambda^2)^i`$. This includes every idle child. Summing for $`0\le i\le d`$ bounds all wire inputs, including the last return steps, by

```math
O_d\!\left(N(2\lambda^2)^d R^2\lambda^2\log(2N)\right)
=O_d\!\left(N^{1+4/d+2/d^2}\log(2N)\right)
=O_d\!\left(n^{1+5/d}\right).
```

Choose $`d\ge \max(8,5/\delta)`$. The depth is bounded in terms of $d$ alone because each of the $d$ levels on the way down and back has a constant number of sparse circuits in series. Arbitrary fan-out permits all trials and all repetitions of a row in parallel. No copying is free in the wire count. A deterministic compiler enumerates the graph edges, ports, gates and child instances using only the length and fixed parameters. This is polynomial-time uniformity. As $`\delta`$ decreases the constants in the size and depth bounds can grow very large. This quantifier does not give a single constant-depth circuit family of size $`n^{1+o(1)}`$.

## Formal and comparison status

[Packing.lean](Packing.lean) checks the collision deficit bound, the allocation inequality from the trial guarantee and minimality, and the pointwise composition of two matchings with correct child answers. In Lean 4.19.0, `#print axioms` reports `propext` and `Quot.sound` for `peeling` and `allocation` and no axioms for `roundTrip`. The edge-count hypotheses of `peeling` come from the expander and the fact that every unmatched input has only colliding neighbours. The graph instantiation, circuit realization and asymptotic accounting are hand arguments.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layout-size
(cd lean && ~/.elan/bin/lean "../$d/Packing.lean")
node graph/github_math.cjs "$d/routing.md"
```

Approximate compaction has a substantial parallel computing literature. Compare Hagerup, [MPI-I-91-121](https://pure.mpg.de/rest/items/item_1834978_3/component/file_2462997/content), introduction and compaction theorem, for moving sparse records on a PRAM. Here even a simultaneous read of a table by many processors needs to be implemented by gates. The required loss is a small power of the global scale per level. The two successive packings make the factor $R$ from partitioning the table cancel against the shrunk child length. The first succeeds independently for each row and the second controls the number of actual child circuits.

I developed the [previous layout](../bit-shallow-labels/layout.md) at `fc7fbee0eed0741af8fab4080cbd5aa20e458783`. Before comparing sources I predicted a growing-depth solution by sorting, and considered adding trace coordinates to get constant depth. My first approach on the original grid grouped requests and treated crowded rows separately. After locating the expander theorem I predicted the two-stage allocation above before testing it. It keeps the original placement. This is a candidate derivation with no claim of priority or independent review.
