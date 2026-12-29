# Fourteen bits suffice with sublinear shared seed support

Candidate for [structure and alternative](../../../../../../OBLIGATIONS.md). Author verification only.

**The linear support lower bound fails when seeds choose orders.** With two-input linear involutions, one fourteen-bit placement admits a read-once membership scan of constant live width and shared support $`S=O(m^{2/3})`$. It uses no private randomness. It never rejects a true member and has false-positive probability at most $`5/16`$ on each eligible completion. In particular $`Sw=o(m)`$ for this construction. Preparation is deterministic and polynomial. The constants below serve to prove the asymptotic bound.

## Which observations are used

Use the [complete physical address and radius-nine convention](https://github.com/amcnamara/research-complexity/blob/952535557eedac818873cc0fcaa6e271fa0243a9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-order/checks.md#the-common-input-and-timing). The graph and change precede placement. Fix a single mask for both selectors and every real corner. Use no centre labels or duplicate coordinates. Place the truthful observations at

```math
\{9,12,33,37,39,63,70,74,80,104,106,111,131,137\}.
```

Use [the pinned affine test](https://github.com/amcnamara/research-complexity/blob/952535557eedac818873cc0fcaa6e271fa0243a9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/fingerprint.md#one-placement-and-the-real-address) including its range, residue, bottom and projected window tests. It handles the top type with its vertical carry directly. For the other three types the only long test needed is whether $`v=i\oplus j`$ vanishes for the two tile indices. More precisely form $m$ binary sums pairing **distinct** raw slots across the axes. On the horizontal axis take the low $`m-1`$ bits after shifting by four and the high half bit, and on the vertical axis take the low $m$ after shifting by four. In the required ranges these compute $v$. These slot pairs are fixed before seeing the type. Ignore the comparison on types where it is unnecessary. The bounded small case can use the parent's finite table.

The inverse supports of fourteen observations and at most 21 filter bits have union size at most 70. Save their physical values at the corresponding visits. Those positions can participate in the long test during the same visits. The proof below works on **every physical word** for the fixed vector of comparisons, hence in particular for every legal completion where the comparison is needed.

## Separate shared controls from private positions

Write each inverse output as an edge on physical positions plus a ground vertex. A singleton joins ground and a pair joins its arguments. If the physical length is $d$, the $d$ rows are independent, so no row is empty and no cycle is possible, since cycle rows sum to zero. The forest has $`d+1`$ vertices and $d$ edges, hence is a tree.

The path from ground to a physical name expresses that name as the sum of the raw bits on the path. The expression is unique by invertibility. The forward row cap two therefore gives depth at most two. Call depth-one vertices controls. Each raw slot uses one control and at most one depth-two position. Each depth-two position occurs in just one inverse row. Thus each comparison row uses **at most two controls** and its other names occur in no other comparison. This argument also works for distinct forward and inverse matrices of cap two. It uses that no raw comparison slot is repeated.

## Group comparisons before drawing the seed

Let $u$ be the least power of two with $`u^3\ge m`$. The total control incidence count after cancellations is at most $`2m`$. Mark controls occurring more than $`u^2`$ times as heavy. There are at most $`2u`$.

1. Place each remaining control into a currently least loaded one of $`2u`$ bins, counting incidences as load. Each bin ends with at most $`2u^2`$ incidences, since the load before its last addition is at most the final average $`m/u\le u^2`$ and each addition costs at most $`u^2`$.
2. Group rows by the set of their nonheavy control bins. There are at most two bins in a set. Split the empty set group into groups of at most $`u^2`$ rows and give each its own fresh dummy bin. This uses at most $u$ dummy bins. A group with two distinct bins has no heavy control.
3. Within each group do invertible binary row operations to eliminate the heavy columns. Keep pivot rows separately as global bits. At most $`2u`$ real one-bin groups and $u$ dummy groups can contribute any, at most $`2u`$ each. There are at most $`6u^2`$ pivot bits in total. The other transformed rows are independent of every heavy name. Their values and the pivots are all zero precisely when the original comparison vector is zero.
4. Only **after** this elimination split the remaining rows of each group into chunks of at most $u$ bits. Pad with zeros. Label each chunk by its group's bins. A private position may now occur in several chunks of the same group, which share a label. A remaining control has its own bin. Consequently disjoint bin sets imply disjoint physical supports among chunks. Pivot rows may overlap any of these supports.

The number of chunks is at most

```math
m/u + \binom{2u}{2}+2u+u\ \le\ 5u^2 .
```

A real bin is in at most $`2u`$ groups and touches at most $`2u^2`$ original rows. It occurs on at most $`2u^2/u+2u=4u`$ chunks. Each dummy bin occurs on at most $u$ chunks. Declare a conflict for any common bin. This gives at most $`8u`$ competitors per chunk.

## A single seed for sparse and dense inputs

Set $`q=2^{23}u`$. Use $`S=q^2`$ equally likely nonvertical lines of the field plane in [the disjoint test lemma](lines.md). Assign the chunks distinct points in any fixed way. Their lengths and conflict counts satisfy the lemma since $`u\le q/2^{16}`$ and $`8u\le q/16`$. For a fixed candidate let $t$ be the number of nonzero chunks. If $`t\ge16q`$, the scheduled tests detect it on at least $`11/16`$ of the seeds.

For smaller $t$ form an additional **linear** summary. Include every pivot bit. Put $`b=\lceil\log_2(5u^2)\rceil\le3u`$. Give each chunk $j$ a distinct element $`a_j`$ in the field of size $`2^b`$. Pad its $u$ bits to a multiple of $b$ and read the result as a vector $`z_j`$ of field symbols. Include the binary coordinates of

```math
\sum_j a_j^e z_j,\qquad 0\le e\lt16q .
```

For $`1\le t\le16q`$, the first $t$ moments on the support form an invertible Vandermonde system on each symbol, so they cannot all vanish. If $`t=0`$ and the comparison fails, some pivot is nonzero. Multiplication by fixed field elements is binary linear. The summary length $n$ satisfies

```math
n\le6u^2+16q(u+b)\le70qu,\qquad 2^{16}n\le q^2 .
```

Apply [the eight-bit list](lines.md#a-short-list-with-eight-output-bits-per-entry) to this summary with exactly $`q^2`$ entries. Index them bijectively by the **same** seeds. For any nonzero summary at least $`15/16`$ of these global tests detect it. The scan rejects the equality if either test detects an error. No independence is needed. A zero vector always passes. The two cases give worst error at most $`5/16\lt1/3`$.

## Preparation, order and actual charges

The pivots, chunks and moments describe maps for **preparation**. Compose the chosen global eight output bits down to coefficients of physical names. Do the same for each surviving local eight-bit map. No pivot, chunk vector or summary has to be retained while scanning.

* Draw exactly $`2\log_2 q=(2/3)\log_2 m+O(1)`$ shared bits after placement. No fresh coins are needed. On this line process the disjoint surviving supports consecutively, then all unvisited positions. This is one permutation of $`d=2(m+6)+1+14`$ names. The positions and all transitions are chosen independently of the word.
* Each of the $d$ probes advances the global accumulator and any current local accumulator and saves a filter value if needed. At a local boundary incorporate a nonzero local answer into one rejection bit and clear the local accumulator. Store at most $`70+8+8+1`$ bits plus finite control. The final lookup consults the equality answer only when required. The tape encodes step boundaries and coefficients. The live width excludes the external shared choice. If that index travels in memory, multiply the stated width bound by up to $S$.
* Charge the radius and 144-bit layout table, and $`O(m\log(m+1))`$ bits for the bounded-locality description, labelling circuit and changes as in [the address accounting](https://github.com/amcnamara/research-complexity/blob/952535557eedac818873cc0fcaa6e271fa0243a9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md#inputs-and-cost). Printing every permutation and explicit constant-width transition tape costs $`O(Sd\log(d+1))=O(m^{5/3}\log(m+1))`$ bits. The chosen tape consumes $`O(d\log(d+1))`$ instruction bits in one scan. Alternative seeds require no candidate reads.
* All field degrees are logarithmic or smaller. Trial division for the presentations, binary elimination, list preparation and composition are polynomial. For example, with the conditional-expectation implementation in the lemma, a loose bound is $`O(d^5)`$ operations on bits or logarithmic-length field elements. Store the elimination matrices, coefficient lists and scratch space in $`O(d^2)`$ bits besides printed output. One can evaluate the maps on the $d$ basis vectors for each of $S$ tapes, using at most cubic work per basis vector for the transformations and evaluations. Inner list preparation fixes $`O(\log^2 d)`$ bits per symbol list with at most linearly many symbols to score per choice and polynomial logarithmic work per symbol. No preparation reads the candidate.

## Scope, comparison and verification

I authored [the common-order result](https://github.com/amcnamara/research-complexity/blob/952535557eedac818873cc0fcaa6e271fa0243a9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/sharing.md) and [the random-order width result](https://github.com/amcnamara/research-complexity/blob/952535557eedac818873cc0fcaa6e271fa0243a9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-order/checks.md). Before comparison I predicted linear support might persist and proposed as a countertest that disjoint parity tests could reuse the state. The countertest succeeds. The common-order packing requires splicing at the same partition for all seeds. Here the seed moves both the partition and the local boundaries. The product obstruction with three-input rows remains outside the two-input upper bound. The earlier linear graph forcing the common-order bound has only blue endpoints. There is no unrestricted colour lower bound here.

[Ďuriš et al., ECCC TR01-066, Theorem 3, p. 7](https://eccc.weizmann.ac.il/report/2001/066/download/#page=7) use randomized parity combinations for linear-code membership in ordered diagrams, including a linear list in the proof for constant advantage. Compare [the journal version](https://doi.org/10.1016/j.ic.2004.05.002) and [Newman](https://doi.org/10.1016/0020-0190(91)90157-D). The guarantee here is sublinear public support for paired raw comparisons under two-way row bounds, with explicit preparation and order changes. The [affine family](https://people.seas.harvard.edu/~salil/pseudorandomness/basic.pdf#page=16) and Vandermonde interpolation are standard. The geometry and the signed correspondence are inherited from the linked records and [Kontogiannis et al., v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23).

Scoped and historical searches used seed support, randomized orders, linear checks and sampling, including semantic search with stale historical data and program vectors. Offline title and citation searches used S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and Crossref to arXiv July 2026. The conference and journal identifiers for the multipartition work had no references in that subset. The report theorem was read via indexed primary excerpts. Equivalence to the journal edition, later corrections, independent review and priority remain open.

[Lines.lean](Lines.lean) and [lines.py](lines.py) cover the dense calculation as detailed in [the lemma](lines.md). [Sparse.lean](Sparse.lean) checks the sparse moment implication and the shared-seed union step. All seven reported theorems use `propext`, `Classical.choice` and `Quot.sound` except `innerCost`, which uses only `propext`. [chunks.py](chunks.py) checks the depth restriction on 984 eligible four-dimensional matrices including 98 involutions. It checks grouping, high-control cancellation, overlapping names and selected zero tests for three families at each of 8, 64 and 512 comparisons. These are component checks. Wind-down stopped the planned end-to-end tape replay. No full-size list was generated. The geometry, scheduling reduction, resource costs and construction remain hand arguments beyond the indicated checks. No matching lower bound on the new support is claimed.

Replay with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-permuted-seeds
python3 -B "$d/lines.py"
python3 -B "$d/chunks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Lines Sparse; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
```
