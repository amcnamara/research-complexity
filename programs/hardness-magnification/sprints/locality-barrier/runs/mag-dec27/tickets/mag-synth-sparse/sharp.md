# Sharp pin and path bounds for a common positive identifier

**Attribution.** After the [upper bound at ec67df955](https://github.com/amcnamara/research-complexity/blob/ec67df9554aec0a443ba4244e83cde6ae84cb0be/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/transfer.md), the **supervisor** proposed both sharpness arguments below. These are the small excess of direct readers followed by the zero kernel, and the shared identifier bit on a long path. SYNTH checked them, gives explicit finite inequalities, and adds the scope tests for attainable pairs and nonlinear answers. These are restrictions on an architecture for **decision**. No block projection outputs are required.

Use $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$, and the exact paid De Morgan yes set $Y$ of [the transfer](transfer.md#model-and-return). Write $H$ for an integer upper bound of order $`O(n^2\log n)`$ on $`\log |Y|`$. Logs are binary. Ordinary inner gates include paid NOT and constants. The outer network has fixed wiring and one Boolean answer per gate. Each incoming pin counts, including repetitions. A raw pin comes directly from a table input. The power of the outer gate functions is unrestricted.

## An initial stage identifying positives

Use an initial acyclic network of $`q=o(N)`$ gates and allow $`t=o(N)`$ distinct raw coordinates to be tapped for free. Its reported bits, drawn from those gates and taps, jointly distinguish every two positives. Let $`W_1`$ count raw pins entering its gates. Then for sufficiently large $n$,

```math
 W_1\ge 3(N-t-3(q+1)).
 \qquad (1)
```

**Positive cubes.** Every table supported on any given $`4n+6`$ positions lies in $Y$. Indeed split the address into $`k=\lceil n/\lfloor\log n\rfloor\rceil`$ chunks. In each chunk of width $u$, compute the negations and all equality tests along a common prefix tree in at most $`u+\sum_{j=2}^u2^j\le4n`$ gates. Conjoin $k$ tests per chosen address and disjoin these conjunctions. Including a possible empty-table constant, this costs at most $`4nk+(4n+6)k+1=o(n^2)`$. This uses the [sparse lookup from Zhang, §5.2](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=16) with the [paid gate accounting](https://github.com/amcnamara/research-complexity/blob/9561db577c33ede7dcb5e2eb922c16ba67c7a0c2/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md).

**Reader sets.** On untapped positions, let $`D_i`$ consist of the distinct initial gates that directly read position $i$. For every set $S$ of at most $`4n+6`$ untapped positions,

```math
 \left|\bigcup_{i\in S}D_i\right|\ge |S|.
 \qquad (2)
```

Vary just those bits on the zero table. If the answers at all these readers coincide on two such inputs, induction in topological order makes every answer coincide. Each other gate has unchanged raw inputs and unchanged earlier answers. All taps also coincide. Identification on this whole positive cube makes the reader transcript injective. This proves (2), even if several readers use earlier answers of other readers. The resulting set condition is precisely the small-subcollection Hall condition in [Paterson, Stinson and Wei, Theorem 1.4](https://cs.uwaterloo.ca/~dstinson/papers/batchcodes-revised.pdf#page=4) for combinatorial batch codes. Here it is forced by the circuit.

**Few coordinates have just one or two readers.** No $`D_i`$ is empty among the untapped positions. Give each singleton the same extra dummy vertex. Every set of size at most two now gives one edge between distinct vertices on at most $`q+1`$ vertices. Parallel edges are retained as distinct coordinates. If there are more than $`3(q+1)`$ edges, repeatedly removing vertices of degree at most three leaves a nonempty graph of minimum degree at least four. Each deletion costs at most three edges.

From one vertex form balls $`U_j`$ of radius $j$ in this remaining graph. Every edge incident to $`U_j`$ lies in the next ball, so that ball contains at least $`2|U_j|`$ edges, counting multiplicities. If each ball through radius $`n+1`$ has at most as many edges as vertices, its size therefore at least doubles at every step, impossible since $`q+1\le N`$. Choose a ball with more edges than vertices. A breadth-first tree on it leaves at least two edges unused. Take two such edges and the tree paths from their four endpoints to the root. The paths form a tree on their vertices. Adding the two unused edges gives exactly one more edge than vertices, using at most $`4(n+1)+2`$ edges in total. Their actual reader sets use at most those vertices, in violation of (2). This argument also covers two unused parallel edges.

All remaining untapped coordinates have at least three distinct readers, proving (1). Counting repeated pins cannot decrease this bound. No affinity or arity cap was used.

There is an independent published route to the order of this graph estimate. In [Bujtás and Tuza, Corollary 6](https://arxiv.org/pdf/1309.6506#page=11) take their excess parameter zero, $`k=4n+6`$, $`v=q+1`$ vertices and $`u=\lfloor k/3\rfloor`$. The multigraph form gives fewer than $`(2v)^{1/u}v+2v=O(v)`$ edges when $`v\ge k`$, since (2) excludes their forbidden subgraphs. When $`v\lt k`$, more than $v$ edges would already violate (2). Their Theorem 5 and Corollary 6 also use breadth-first trees. The elementary proof above tracks the finite constant for this cube.

## A suffix with arbitrary logic

Suppose every signal carried from the initial stage to the suffix is affine over $`\mathbb F_2`$ in the raw table. Include carried taps among these signals. Let $`\rho\le q+t`$ be the rank of their linear parts. A suffix of arbitrary gates may also directly read a set $R$ of raw positions. If it decides membership on **all** tables, then

```math
 |R|\ge N-\rho-H.
 \qquad (3)
```

Set the carried signals to their values at zero and the raw positions in $R$ to zero. This is a linear kernel of dimension at least $`N-\rho-|R|`$. Every table there produces the same suffix output as the positive zero table. Hence the kernel has at most $`2^H`$ elements. This proves (3) with no requirement on how the suffix uses the signals.

Raw pins into distinct stages count separately, even if their raw source is the same. Consequently (1) and (3) force $`W\ge(4-o(1))N`$ for total pins. This matches [transfer (1)](transfer.md#model-and-return) including headers and all internal pins. Its two parity stages have $`q=O(N/B)`$ and compute an affine identifier with no required raw bypass. With arity at most $B$ we also get $`Q\ge(4-o(1))N/B`$ counting all gates, matching that construction. If only an $`O(B)`$ arity bound is specified, divide by the actual arity.

**Boundary.** Only the interface accessible to the suffix needs to be affine. Requiring just a distinguished affine identifier while also handing the suffix unpriced nonlinear information gives no kernel argument. For example the initial stage could contain the entire decision circuit from the transfer as well as its positive identifier, passing the decision bit too. It would still have $`o(N)`$ gates and the suffix would need no raw pins. This defeats (3) under the changed premise. It does not exhibit a better total price.

## Literal parallel checks and path length

Now specialize the suffix to one literal [test (3) from the transfer](transfer.md#exact-block-checks) per chunk followed by a read-once AND tree. The chunks cover all positions and have at most $B$ positions each. The identifier $z$ has $`h=\mathrm{poly}(n)`$ bits and is injective on $Y$. Each check is a single gate receiving local raw pins and a fixed subset of the identifier bits. On every positive identifier and **every independently supplied** local word it must give the specified answer. Each gate throughout, including the AND tree, has arity at most $B$ and contributes one to path length $J$. Then

```math
 N^2\le h^2 B^J,\qquad
 J\ge 2\log_B(N/h)=(2-o(1))\frac n{\log B}.
 \qquad (4)
```

The initial answers can be arbitrary. With local word zero, the check for any chunk containing position $i$ must accept $`z(0)`$ and reject $`z(e_i)`$ where $`e_i`$ is the unit table. Both are positive identifiers. The second uniquely names a positive disagreeing in the chunk. Assign $i$ to one such check and one identifier bit read by that check which changes. There is a bit assigned $`a\ge N/h`$ positions. Its ancestors include every one of those raw positions and it is used by at least $`a/B`$ distinct checks.

Write $d$ for the maximum path length to this bit, including the bit's gate when present. Then $`a\le B^d`$. Each assigned check has at most $`J-d-1`$ AND levels above it, since the path through that bit and the check can be continued to the root. At most $`B^{J-d-1}`$ leaves of a tree of arity $B$ can lie within that depth from the root. Thus $`a\le B^{J-d}`$ and $`a^2\le B^J`$. This proves (4). The AND tree need not be balanced. If ordinary aggregating gates are free in the measured nesting, this counts total gate depth and cannot be applied to query nesting alone.

There is an additional pin check. Fix the identifier to $`z(0)`$. Now a local word passes exactly when it is zero. Every local raw position is essential in the literal predicate, so the checks alone read at least $N$ raw pins in total. In this literal model (1) therefore gives the fourth $N$ even for a nonlinear prefix of $`o(N)`$ gates and $`o(N)`$ free taps.

### If a check only has to work on attainable arguments

With an affine identifier the path conclusion survives this weakening for a **partition** into chunks. Let $`z(x)=Mx+b`$. Call a chunk exceptional if the columns outside it fail to span the full column space of $M$. Pick from each exceptional chunk a column outside the span of its complement. These columns are independent since the chunks are disjoint. Hence at most $`\mathrm{rank}(M)\le h`$ chunks are exceptional.

For every other chunk $C$, any desired word on $C$ is compatible with any attained identifier. After fixing that word, the remaining required contribution lies in the span of the outside columns. Thus the two tests at the zero local word in the proof of (4) are evaluations on attainable pairs. Assign only the positions of these nonexceptional chunks. This replaces $N$ on the left of the unsquared position count by at least $`N-hB`$ and gives

```math
 (N-hB)^2\le h^2 B^J
```

for large $n$, preserving the leading depth. The same reasoning gives $`N-hB`$ direct local raw pins. Here each check must still compute its own specified predicate on attainable pairs. Requiring only a correct final conjunction gives no such premise.

With arbitrary nonlinear identifiers the feasibility distinction is real. Append a decision bit to the identifier, using a distinguished failure label on negatives. Each literal predicate on attainable pairs then equals the decision bit, so it can ignore the identity of the positive on those pairs. The independent argument at $`z(e_i)`$ and local zeros can fail. This is a control on the inference, with no claimed improvement of the depth or pin bound for unrestricted decision.

**Scope.** The construction in the transfer meets the sharp pin and gate orders with their leading constants, and also the literal path bound. It uses an affine initial stage, literal bit checks and an all-query AND tree. These lower bounds do not require reconstruction of all block projections. Conversely an unrestricted decision circuit need not expose any initial positive identifier.

[Sharp.lean](Sharp.lean) proves the reader count with a topological dependency premise, the suffix count via a same-key difference, and the squared bound given both path capacities. [sharp.py](sharp.py) tests parallel edges, nonzero offsets, outside spans, zero fibers and checks that ignore some identifier bits. The physical reductions, graph extraction and asymptotic statements are hand proofs.
