# One sparse host for all lengths and polynomial budgets

**Candidate for `host`, by hand with [checked finite interfaces](build.md).** There is a fixed infinite bipartite graph $H$ of maximum degree three on two copies of the nonnegative integers. It contains the diagonal. Its adjacency and slot table on the first $r$ vertices per side can be generated in space $`O(\log(r+2))`$. At length $N$ take $`r=\lfloor N/3\rfloor`$, use three slots per left vertex for this induced prefix, and ignore leftover bits. Take one output, either

* **PM**, the selected subgraph has a perfect matching, or
* **EVEN**, every connected component of the selected subgraph has even order, counting isolated vertices.

These are two separate total monotone languages on the same host. PM is in P. EVEN is in deterministic logspace and, for $`N\ge3`$, has a logspace-uniform binary monotone span program with at most $N$ vectors. For **each** language and all sufficiently large $N$ the following apply to the randomized Boolean DAGs of the [audit](audit.md). Every coin outcome respects both budgets, and success is at least two thirds on each input.

1. Zero NOTs require $`2^{\Omega(N)}`$ gates.
2. For every fixed $A$ there is $`D_A`$ such that size at most $`N^A`$ requires, with $`L=\lfloor\log_2 N\rfloor`$,

```math
q\ \ge\ L-\lfloor\log_2 L\rfloor-D_A.
```

The onset in 2 can depend on $A$. The host, slot order and language do not. The construction keeps one large hard block and many smaller ones of different sizes. Only the restriction used in the proof selects a size. There are no selector inputs or copies of an edge variable.

## The block and its specified matching

Use [CF at the audit pin](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean), upstream of the existential host theorem. [`common_blueprint`](Blocks.lean) exposes a single finite description and one area threshold $`m_0`$. On the square torus of side $`z=2^h`$ take the split graph on $`Kz^2`$ vertices per shore, where $K$ is the fixed number of kinds. For $`z^2\ge m_0`$ no monotone gate graph of size at most $`2^{2z^2}`$ separates its perfect matchings from its surplus subgraphs. The degree bound is three. The stronger separation premise is useful for EVEN. PM alone needs only decision hardness.

Here are the labels. Before splitting there are permutations $`\sigma_0,\ldots,\sigma_\Delta`$ of torus points paired with a finite state. Each acts by a fixed word in affine moves modulo $z$ and a fixed permutation of the state. Each old label $v$ has ports $`0,\ldots,\Delta`$ and links $`0,\ldots,\Delta-1`$ on each shore. Port $c$ connects externally to port $c$ at $`\sigma_c(v)`$. Link $j$ connects to the two ports $j,j+1$ at $v$ on the opposite shore. This is precisely [`split` with all external edges enabled](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L43-L53).

Pair port zero externally using $`\sigma_0`$. Pair each link $j$ with port $j+1$ in both directions. This bijection is [`pairing`](Blocks.lean). Renumber the right side so these pairs are diagonal. A renumbering simply permutes input labels, preserving the separation lower bound and the two graph predicates. Arbitrary numbering could leave even a one-row prefix unmatched.

Round $K$ up to a power of two $`P=2^p`$. At each point give the extra $P-K$ kinds only their own diagonal edges. Call this a block of side size $`B=P4^h`$. The block has $3B$ input bits. Place the diagonal in slot zero and any other neighbors in increasing order. Missing slots are ignored. Both predicates accept the full diagonal and factor as AND on disjoint unions.

**Block cost.** For either predicate a test of size $s$ on the block forces

```math
2^{2B/P}\lt 3B+s,\qquad B/P\ge m_0.
```

Indeed, on the unpadded graph label input nodes by the corresponding old edges and give the padding diagonal constant one. Unused inputs can also be constants. Empty AND and OR give constants in the gate graph, so one node per slot suffices. On a perfect matching every component has size two. In a surplus subgraph, a union of components with one more right than left vertex has odd order, forcing an odd component and ruling out a perfect matching. Appending isolated matched pairs preserves these tests. Thus the gate graph with $3B+s$ nodes separates. This is the argument of [`slot_cost`](Slots.lean) with fixed padding nodes and, for EVEN, the surplus test in place of PM. Those adaptations are by hand.

## An infinite layout

Row zero gets only its diagonal. For $`j\ge0`$ use the interval $`[2^j,2^{j+1})`$ on both sides. Place no edges between intervals or blocks. Give every unallocated row only its diagonal. The interval for $j=0$ is unallocated.

* For $`j\ge1`$ take the largest block $`B=P4^h`$ that fits in the first half, if any. Place one such block at the beginning.
* In the second half take successive intervals of sizes $`2^{j-2-i}`$ for $`0\le i\le j-2`$. This leaves one row. In interval $i$ use the **least** size $`B=P4^h\ge2^i(j+1)`$. Fill with identical disjoint blocks of this size when it fits. Divisibility holds because all sizes are powers of two. If it does not fit, leave that interval unallocated.

Freeze all slot numbers on this infinite graph. In a prefix, ignore any slot pointing outside the prefix. In particular every prefix contains a matching. At complete-row lengths PM on a shorter prefix is a restriction of PM on every longer one. Set all added rows to diagonal only. They must occupy their own columns, so previously ignored edges to those columns cannot participate. This last extension argument is specific to PM. The lower bounds for both predicates use **complete** blocks with every other row fixed to diagonal only.

**Uniformity.** Choose finite numberings of the blueprint and its kinds once. Within a block use the low $p$ address bits for the kind and interleave the remaining $2h$ bits as two coordinates. From a row number, powers of two, counters and comparisons locate its interval and block. Apply the constant tables and the fixed [unit shears and translations](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L95-L102) or their inverses. To find a right label apply the inverse pairing, which uses $`\sigma_0^{-1}`$ or a local link exchange. Sort at most three neighbors, then suppress addresses at least $r$. For rows below $r$ even the end of the enclosing interval is at most $2r$. These operations use a constant number of logarithmic registers. This proves existence of one machine, with potentially enormous fixed tables and no length advice. It does not extract executable tables from Lean's classical choice of `host`.

The matching decision now uses an ordinary polynomial-time algorithm. For EVEN, assign the vector $`e_u+e_v`$ over the binary field to the slot of each edge $uv$ on the two shores. Take the all-ones target. Each available column has even parity on its component. Conversely pair vertices in an even component and sum path vectors within each pair to obtain the target there. This also proves monotonicity. For the logspace decision use [Reingold's undirected connectivity theorem](https://doi.org/10.1145/1391289.1391291) to count the parity of the component of each vertex by scanning all vertices. Adjacency can be recomputed in logarithmic space. The empty graph on no vertices gives constant one at the initial lengths. Use that constant separately at those lengths.

## Restrict a complete interval

For $`r\ge2`$ let $j$ be the last complete interval index. Then $`2^{j+1}\le r\lt 2^{j+2}`$ and $`N\lt12\cdot2^j`$. Restricting to any $b$ identical complete blocks gives an AND of $b$ copies of their predicate $g$, by setting all other rows to diagonal only. This is precisely `PacksAnd`. The restriction works on every assignment of the $3Bb$ block bits. It is independent of the coins.

For a pointwise successful circuit of size $s$ with at most $q$ NOTs, [`bound_of_and`](AndTransfer.lean) and the block cost give

```math
B/P\ge m_0,\quad 3B+V(N,s,q)\le 2^{2B/P}
\quad\Longrightarrow\quad b\le6(2^q-1).
```

Here $V$ is the [vote cost](audit.md#what-randomization-changes). Gate duality swaps AND with OR, complements constants and keeps NOT. It computes $1-F(1-x)$ without adding input NOTs, preserving both counts and pointwise success under the same distribution. Duality changes the AND to an OR of copies of the dual seed, which rejects zero since $g$ accepts all ones. Applying duality twice preserves exact test hardness. This explains why the OR theorem applies.

For zero NOTs take just the large block. Eventually it has $`B\gt2^{j-3}\gt N/96`$. The conclusion $`1\le0`$ is impossible, so $`3B+V(N,s,0)\gt2^{2B/P}`$. Since $`V(N,s,0)=O(Ns+N^3)`$, this proves 1.

For polynomial size suppose $`q\le L`$, as otherwise 2 already holds. The audit gives $`V(N,N^A,q)=O(N^{A+2}+N^6)`$. Fix $i$ large enough that $`2^{i+1}/P\gt\max(A+2,6)`$. For every large $j$ its interval fits blocks with

```math
2^i(j+1)\le B\lt4\cdot2^i(j+1),\qquad
b=\frac{2^{j-2-i}}B\gt\frac{N}{192\cdot4^i(j+1)}.
```

Now $`2B/P\ge (2^{i+1}/P)(j+1)`$ and $`\log_2 N\lt j+4`$. Hence both premises of the finite implication hold eventually. Combining the two bounds on $b$ and using $`j+1\le L`$ proves 2, absorbing rounding and the fixed factor depending on $i$ into $`D_A`$. The same proof covers a literal interface with one bit per available host edge along these prefixes. Its length lies between $r$ and $3r$, and a slot circuit can simulate that interface by wire selection.

## A narrower finite-state variant

For exponential zero-NOT hardness alone, there is also a **binary automatic** host. Use only intervals with $j=p+2h$, filling each with a single block, and make all remaining rows diagonal only. Consecutive active intervals start a factor four apart, so the last completed block has size greater than $r/8$ eventually.

To recognize adjacency on synchronized binary row and column addresses, remove common leading zeros. Block edges have equal-length addresses starting with one, then the same number of interleaved coordinate pairs and finally $p$ kind bits. Read in reverse, guessing the final leading one as the end marker and verifying it. Kind, port and link conditions are finite tables. Each fixed word and inverse induces an integer affine map reduced modulo $`2^h`$. For each output coordinate, start a signed carry at the translation, add the two input bits times their fixed coefficients, check the low bit and divide the remainder by two. The carry is bounded independently of $h$ by the sum of the absolute coefficients and absolute translation plus two. Drop the final carry. This verifies the two coordinates with finite state, including the right renumbering. Diagonals are always accepted. Reversal preserves regularity. A prefix cutoff adds binary comparisons, and ranking up to three neighbors uses only comparisons and existential projection over equally long addresses. This gives synchronous regular slot relations. This variant makes no claim of logarithmic block density.

## Evidence boundary

Run `python3 check_layout.py`. The controls cover 21,698 nonempty size cases, including maximum input lengths for each last complete interval, and 680 induced prefixes of toy split graphs. Port zero moves the first vertex away from itself before renumbering, giving an explicit failure without alignment. These are wiring and arithmetic checks. The hard blueprint comes from CF. [Build coverage](build.md) identifies exactly what Lean checks. The layout and its asymptotics are hand deductions. No residual for overlapping blocks, arbitrary supplied hosts or unrestricted NOT budgets follows.
