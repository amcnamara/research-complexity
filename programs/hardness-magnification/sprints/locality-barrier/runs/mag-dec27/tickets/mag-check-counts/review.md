# Disjoint changes preserving two sets of exact counts

**CHECK · [locality](../../../../../../OBLIGATIONS.md) · confirmed by hand.** For each admissible pair of partitions and all sufficiently large $n$, one positive table $x$ admits $`\Omega(N/(n\log_2 n))`$ disjoint nonempty flips. Every subcollection preserves **every integer count**. Only the common starting table has to be positive.

Take $`N=2^n`$, $`s=n^2`$, integral $`B=\Theta(n^4\log_2 n)`$ and $`L=N/B`$. Each fixed partition has at most $`CL`$ nonempty parts, each of size at most $B$, with $C$ fixed. The positions are raw addresses and overlaps are arbitrary. A positive is computed on the address by at most $s$ unit-cost binary AND and OR, unary NOT and constant gates, with free inputs, fanout and output choice. The circuit and the directions may depend on the partitions.

**Source.** I reviewed (8) for the two fixed partitions in [cycles.md](https://github.com/amcnamara/research-complexity/blob/ccec1445f87b2a549af43513b32a58ef7c1762ff/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/cycles.md) at the [authorized](https://github.com/amcnamara/research-complexity/blob/723efe5d396f9eea54ccd34b8026e0693660f09b/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-120944-states.md#L95) default pin of `mag-oracle-isolation`, `ccec1445f87b2a549af43513b32a58ef7c1762ff`. The bytes from that commit match the SHA-256 in the [record](../../results/mag-check-counts.json). Other files included automatically in the pin carry no verdict here.

**Frozen test, 12:21:49 UTC on 2026-12-27**

> Orient the bipartite multigraph of positions by the starting word. Check directly whether disjoint exact-count flips coincide with packing directed cycles, including parallel pairs. Stress high-girth graphs, a layered nearly balanced acyclic orientation and a long directed cycle of dense layers, where small local imbalance or many undirected cycles could mislead. Test whether one paid cheap word can force short directed cycles even after deleting previously packed cycles, or whether a family of adverse orderings blocks all such words. Audit any randomness requirement against circuit size and the log loss in the number of disjoint directions. Compare small exact fibers with cycle packings independently.

**Prior exposure at freeze**

> I reviewed earlier claims in this run including simultaneous four and five readers and most recently binary point isolation for two residue partitions or one arbitrary side with bounded-order group sums. I know the incidence graph picture, cheap affine masks and lookup tables, and the difference between degree and a packing of disjoint changes. I tested small complete bipartite examples for residues and have seen references to a high-girth control. Exact integer counts are stronger than those residues. I have not seen a proof of the present packing estimate.

Before the 12:23:17 UTC pin I recorded the lookup, signed trace and ordering approach at 12:22:51 and a ball growth argument at 12:23:08. The trace and separator ideas overlap substantially with the parent. I give a different paid circuit below, check the original one, and include a second ordering calculation developed after reading the proof.

## What the flips must do

Put one vertex at each part, keeping the two sides separate even for identical parts. Each address is a labelled edge. A one directs the edge left to right and a zero reverses it. Thus $`2L\le v\le2CL`$ vertices suffice, with maximum degree at most $B$ counting multiplicities.

A change preserves counts precisely when it selects as many incoming as outgoing edges at each vertex. Each nonempty such edge set contains a directed simple cycle. Follow outgoing edges until a vertex repeats, extract the cycle and delete it. The balance survives, so the entire set decomposes into cycles. Parallel edges directed oppositely can give a cycle of length two. Thus the largest possible number of disjoint changes equals the largest number of edge-disjoint directed cycles. Shared vertices are harmless.

Local balance alone cannot give the claimed packing. Take an even ring of $h$ vertices with $t$ parallel edges per step, all pointing forward. Imbalance is zero but every cycle uses all $h$ steps, so exactly $t$ cycles fit. Opening the ring into a path leaves only two imbalanced vertices and no cycle. With $`h=2\lceil L\rceil`$ and $`t=\lfloor N/h\rfloor`$, the ring has degree at most $B$. Even the leftover $`N-ht\lt h`$ positions can be put on separate one-edge components if the part-count constant is enlarged. These are adverse **orientations**. The claim allows choosing a different positive.

## A cheap source of signs

Write $`\ell=\log_2 n`$ and $`k=\lceil2n/\ell\rceil`$. We need absolute parity bias at most $`2^{-40n}`$ for each nonempty set of at most $`2k`$ distinct addresses. No simultaneous injectivity event is needed.

**Independent lookup construction.** For each trial choose a uniform binary linear map on the address to $`w=\lceil\ell\rceil`$ bits and an independent uniform Boolean lookup on the $`2^w`$ labels. Fix a nonempty tested set and distinguish one of its elements. If its label is unique in that set, its fair lookup bit cancels the parity expectation conditional on the map. Any particular other element collides with it with probability $`2^{-w}`$, because the difference of the two addresses is nonzero. Thus the absolute bias is at most $`(2k-1)2^{-w}\le\ell^{-1/2}`$ eventually. XOR the results of $`a=\lceil80n/\log_2\ell\rceil`$ independent trials. Expectations multiply, giving $`\ell^{-a/2}\le2^{-40n}`$.

Every fixing of all choices gives a small circuit. Batch the $`aw`$ linear outputs across trials. Split the address into blocks of $`\lfloor\ell\rfloor`$ bits, allowing a shorter last block. Tabulate all subset parities of each block by adjoining one bit per subset, then combine one result per block for each output. This costs $`O(n^2/\ell+awn/\ell)`$ gates. XOR costs four via the AND of the OR with the negated AND. For each lookup build all prefix indicators in a binary tree, extending each prefix with the next bit or its complement. OR the leaves selected by the fixed table. This takes $`O(2^w)=O(n)`$ gates per trial including negations. The two constant gates are shared and paid. Combining the trials gives total cost

```math
O(n^2/\ell+an)=o(n^2).
```

**Audit of (9) and (10) in the pin.** There the label length is $`u=\lceil6\ell\rceil`$. The probability of any collision among the tested addresses is at most $`\binom{2k}{2}2^{-u}\le n^{-3}`$ eventually. At distinct labels the evaluation map on polynomials of degree below $`2k`$ is onto by interpolation. Uniform coefficients therefore give independent uniform values and a fixed coordinate gives independent fair bits. With $`\lceil16n/\ell\rceil`$ independent trials the absolute bias is at most $`2^{-48n}`$.

For the pinned circuit, grouping the inputs of each fixed linear map into chunks of $`\lfloor\log_2 u\rfloor`$ bits prices both the hash and reduction modulo the fixed irreducible polynomial. Binary polynomial multiplication before reduction uses three half-size products by adding the two diagonal products to the product of the half-sums. Padding to a power of two costs a bounded factor. The resulting $`O(u^{\log_2 3})`$ gates fit inside $`O(u^2/\log_2 u)`$ including reduction. Adding fixed coefficients costs $`O(u)`$ per step. Hence the total for the hashes, Horner steps and output XOR is

```math
O\left(\frac{n}{\ell}\left(\frac{nu}{\log_2 u}+\frac{k u^2}{\log_2 u}\right)\right)
=O(n^2/\log_2\ell)=o(s).
```

Neither construction uses randomness when evaluating the final fixed circuit.

## One orientation defeats all orders

Let $M$ be the real symmetric adjacency matrix summing the signs $`2x_e-1`$ of incident edges between each pair of vertices. Expand $`\mathrm{tr}(M^{2k})`$ over closed walks specifying individual edges. Any walk with at least one odd multiplicity has expected sign product of absolute value at most $`2^{-40n}`$, by applying the parity bound to the nonempty odd support. There are at most $`v B^{2k}`$ walks altogether. In an even walk pair equal occurrences. There are at most $`(2k)^k`$ pairings, at most $v$ starting vertices, at most $B$ choices on opening each pair and at most one choice on closing it. This overcounts even walks, which is safe. Some realized positive thus satisfies

```math
\|M\|_2^{2k}\le\mathrm{tr}(M^{2k})
\le v(2kB)^k+v B^{2k}2^{-40n}.
```

The first comparison uses real symmetry. Since $`v\le N`$ eventually and $`\log_2 B=(4+o(1))\ell`$, the last term is at most $`2^{(-23+o(1))n}`$. Also $`v^{1/(2k)}\le n^{1/4}`$ and $`\sqrt{2kB}=O(n^{5/2})`$. Consequently $`\|M\|_2=O(n^{11/4})=o(B/n)`$.

Fix this table once. Multiplying rows of $M$ on the right partition by minus one gives the skew matrix $F$ counting outgoing minus reverse arcs entrywise, with unchanged operator norm. For two disjoint vertex sets of sizes $u$ and $w$ the imbalance across them is at most $`\|M\|_2\sqrt{uw}`$ by their indicator vectors. In a given order halve successive intervals recursively. Each edge is counted at one split and at each depth the sum of these square roots is at most $`v/2`$. This proves the pinned bound $`(v/2)\lceil\log_2 v\rceil\|M\|_2=o(N)`$ on the absolute difference between forward and backward counts, uniformly over orders.

**Independent check of uniformity.** Index vertices by their ranks in any order. On the cyclic group of size $`2v`$ set $f$ equal to one on $`1,\ldots,v-1`$, minus one on their negatives and zero at the two remaining entries. Twice the same signed difference is $`\sum_{i,j}F_{ij} f(j-i)`$. The normalized Fourier coefficients have zero mean term and, by differencing once, satisfy

```math
\left|1-e^{2\pi\mathrm{i}t/(2v)}\right|\,|\widehat f(t)|
\le \frac{4}{2v}.
```

Indeed the cyclic variation is four. The chord bound for sine gives a sum of absolute coefficients $`O(\log v)`$ by the harmonic series. Each frequency contributes a quadratic form in a vector of squared length $v$, hence magnitude at most $`v\|M\|_2`$ before weighting. This recovers $`o(N)`$ with no union bound over permutations.

Every order therefore has at least $`N/3`$ backward edges eventually.

## Removing short cycles

Nonempty instances require $`C\ge1`$. Put $`\delta=1/(24C)`$, $`\alpha=\delta/\ln v`$ and $`r=\lceil(4/\delta)(\ln v)\ln(8\ln v)\rceil`$. Take a maximal edge-disjoint packing of directed cycles of length at most $`2r`$. Keep all vertices in the remainder, including isolates. There is no such cycle left.

Consider an induced piece on $`p\ge2`$ vertices in the remainder. The inward and outward balls of radius $r$ at a vertex intersect only there, since a second common vertex gives a positive closed walk of length at most $`2r`$ and thus a short cycle. In the smaller direction let $`b_i`$ count vertices within distance $i$. Through radius $r$ they satisfy $`1\le b_i\le(p+1)/2\le3p/4`$. Some $`i\lt r`$ satisfies

```math
b_{i+1}-b_i\le\alpha b_i\ln(p/b_i).
```

Otherwise $`h_i=\ln(p/b_i)`$ decreases by at least $`\ln(1+\alpha h_i)\ge\alpha h_i/2`$ per step since $`0\le\alpha h_i\le\delta\le1`$. This would give $`h_r\le e^{-r\alpha/2}\ln v\lt\ln(4/3)`$.

Put the ball last for an outward search and first for an inward search. Every backward crossing edge then touches the next layer. Even with parallel edges their number is at most $`B(b_{i+1}-b_i)`$. Recurse on both sides. For a split of size $`b=b_i`$, the drop in the potential $`p\ln p`$ equals $`b\ln(p/b)+(p-b)\ln(p/(p-b))`$. The second term is nonnegative. The resulting order on the remainder therefore has at most $`B\alpha v\ln v=\delta Bv\le N/12`$ backward edges.

Use this very order on the original graph. Its backward edges include at least $`N/3-N/12=N/4`$ deleted edges. No spectral guarantee for the remainder was assumed. With $m$ cycles we have $`2rm\ge N/4`$, so

```math
m\ge \frac{N}{8r}=\Omega\left(\frac{N}{n\log_2 n}\right).
```

The cycle indicators have nonempty disjoint supports and are linearly independent over $`\mathbb F_2`$. Their sums give all the desired flips through the fixed positive.

## Independent checks and formal scope

[The finite test](probe.py) groups all words by exact counts, forms every difference from each base and records the maximum number of disjoint differences realizing each union. Separately it lists directed simple cycles and computes the same maxima using those cycles alone. The two maps agree at every base.

| Auxiliary graph | Orientations | Count fibers | Largest packing |
| --- | ---: | ---: | ---: |
| Six parallel edges | 64 | 7 | 3 |
| Doubled $`K_{2,2}`$ | 256 | 65 | 4 |
| $`K_{3,3}`$ | 512 | 328 | 1 |
| Ten-cycle | 1024 | 1023 | 1 |

On the ten-cycle just two orientations admit any nonempty change. With six doubled forward steps the open path has a singleton fiber. Closing it gives 64 directed simple cycles but only two fit disjointly. The code also enumerates linear maps from three bits to two and all four-entry lookups. The maximum absolute bias through four positions is $`5/8`$. XOR of two independent samples squares each bias. On the doubled square the mean fourth trace is $128$ for uniform independent bits, $266$ for one lookup and $`3065/16`$ for two. These examples test the mechanisms only.

[Lean](Growth.lean) proves `Counts.thin` from the ball size bounds and a depth inequality, `Counts.deep_enough` for a sufficient radius, `Counts.budget` for a recursive split certificate with the stated crossing charge, and `Counts.packed` for the final deletion arithmetic. All four axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The construction of the certificate from directed balls, graph correspondence, randomness, circuit size, spectral estimate and asymptotics remain hand proofs.

Replay from the checkout root with Lean 4.19.0 and the sibling mathlib build.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-counts
python3 -B "$dir/probe.py"
file="$PWD/$dir/Growth.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
```

## Prior work and boundary

* [Naor and Naor, Lemmas 4.1–4.2](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf) treat bias on small sets and the randomness needed. The paid Boolean circuit per address needs its own accounting. [Mohanty, O'Donnell and Paredes, v3, Proposition 3.3 and Fact 3.4](https://arxiv.org/pdf/1909.06988v3#page=13) use parity of edge traversals in a signed trace with limited randomness. Their Theorem 3.1 uses regularity and a local restriction on cycles. The ordinary walk count here works for arbitrary labelled multigraphs of bounded maximum degree at the weaker norm scale needed here.
* The cycle extraction also follows from [Seymour's fractional packing bound](https://doi.org/10.1007/BF01200760) or [Even, Naor, Schieber and Sudan, conference Theorem 3](https://people.csail.mit.edu/madhu/papers/1995/fes-conf.pdf#page=6). Use the directed line graph of the remainder, one vertex per surviving labelled edge. A circuit there yields a closed directed walk in the remainder and contains a directed cycle in the original edge sequence. Thus fractional vertex packing with unit capacities has total value at most $`N/(2r)`$, by summing the loads. Deleting a vertex feedback set there deletes the corresponding edges here. The classical estimate gives $`O((N/r)\log N\log\log N)`$ deletions for this scale of $r$, enough with a sufficiently large constant in the radius. The [journal treatment, Theorem 5](https://people.csail.mit.edu/madhu/papers/1995/fes-journ.pdf) uses a modified girth for a subset problem. The direct ball proof above checks the constants in the pin. [Fox, Keevash and Sudakov, Theorem 1.1](https://arxiv.org/pdf/0809.4690#page=2) instead use the number of missing pairs in a simple digraph. That quantity may be quadratic in the vertex count here.

Program and public searches used directed girth, feedback sets, disjoint cycles, signed adjacency and trace moments. The program index found the parent. Historical local vectors and some public vectors were stale. Academic coverage included S2AG CS dated 2026-11-10 (citing years from 2020), Crossref to arXiv from 2026-07 and arXiv metadata through 2026-12-25. Both-direction checks included the feedback papers, the two arXiv works and their publication identifiers. The [Naor–Naor conference record](https://doi.org/10.1145/100216.100244) and [signing conference record](https://doi.org/10.1145/3357713.3384231) resolved while the corresponding [bias](https://doi.org/10.1137/0222053) and [signing](https://doi.org/10.1137/20M1342112) journal identifiers did not resolve in the local citation index. Older reference coverage is incomplete. Priority is unresolved.

**Scope.** This confirms the exact-count cube only. An arbitrary function of ordered bits can distinguish exchanging a one and a zero in a part. Controlling that change on the same positive is the first missing step for such a transfer. No verdict on other observations, decision, physical gate lower bounds or later variants.
