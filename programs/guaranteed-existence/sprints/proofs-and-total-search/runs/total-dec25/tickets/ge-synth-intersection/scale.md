# A logarithmic acyclic protocol with a near-linear endpoint lower bound

There are nonuniform families of total communication relations on $L$ bits in the [GKRS convention](intersection.md) with the following costs.

* On the first family, SoML costs $`O(\log L)`$ and PPA costs $`\Omega(L/\log L)`$.
* On the second, SoML **and** PPA cost $`O(\log L)`$ while PPAD costs $`\Omega(L/\log L)`$.

These are different relations. The second includes one extra block of inputs and answers. This strengthens the scale of the [grid test](transfer.md) by using three bounded-degree graphs. The first family gives the separation example in [de Rezende, Göös and Robere, v1, Q4](https://arxiv.org/pdf/2202.08909v1#page=15). Neither family preserves the [eventual fixed-field ease](matching.md) of prefix matching.

## Common input and output

Fix the graphs publicly, before any inputs arrive. The logical input is an arbitrary bit string on the disjoint blocks below. The first family uses blocks one and two, the second uses all three. Return **any** pair of block name and legal local answer. There is no promise, transcript, incidence witness or refinement of a label. Every block has a linear number of bits in the parameter $h$. Write $N$ for their total.

Use the same equality gadget on each bit. Alice and Bob each receive one symbol in $[M]$ per bit. The bit is one exactly when the symbols agree. Take
```math
M=2^{\lceil 2\log_2\log_2 N\rceil},\qquad
L=2N\log_2 M=\Theta(N\log\log N).
```
All protocols use deterministic worst-case communication. A local report in any of the three graphs below uses constantly many decoded bits, each costing $`1+\log_2 M`$ bits. The vertex and level sets are polynomial in $N$. Thus PLS from the first block and PPADS from the second each cost $`O(\log L)`$ including the vertex charge. [Contraction](intersection.md#construction) gives the stated all-sink acyclic bound on the same relation. The third block gives PPA at this cost when present.

We track the least multiplier degree $t$ of a pointwise identity $`1=\sum_z p_z f_z`$ for the original validity predicates $`f_z`$, as in the [direct rank inequality](transfer.md#why-the-original-labels-are-hard-for-ppad).

## Three blocks

**1. A pebbling clause.** Use the constant-degree DAG family on $h$ vertices of [de Rezende et al., v1, Lemma 4.2 and Theorem 4.6](https://arxiv.org/pdf/2001.02144v1#page=13), using the graph lower bound of Paul, Tarjan and Celoni. Use one bit per vertex, an implication from its predecessors to it at every vertex and a negative unit at the designated sink. Output one falsified clause. The [all-sink PLS construction](matching.md#pebbling) uses topological ranks. By the cited results the Nullstellensatz degree is $`\Omega(h/\log h)`$ over every field. A multiplier identity on these labels gives a refutation of degree at most $t+O(1)$ since clause width is bounded. Multilinear reduction uses Boolean axioms without increasing degree. This proves the same asymptotic lower bound for $t$ on this block.

**2. An unmatched pigeon.** Give $h$ pigeons and $h-1$ holes a simple bipartite graph of maximum degree six on both sides. Require that every set of $`j\le s=\lfloor 2^{-24}h\rfloor`$ pigeons has at least $j$ neighbors incident to exactly one of those pigeons.

To see existence, adapt the [permutation construction](../ge-lift-alphabet/sparse.md). Take six independent uniform bijections to $h$ holes, delete one common hole and merge repeats. In a failure with $r$ surviving neighbors we have $`2r-j\lt6j`$. All images lie among some $4j$ surviving holes and the deleted one. The union bound at $j$ is at most
```math
\binom hj\binom{h-1}{4j}\left(\frac{4j+1}{h}\right)^{6j}
\le \left[e^5 5^6(j/h)\right]^j .
```
Each summand tends to zero and is bounded by $`2^{-j}`$ in range, so failure probability tends to zero.

Each edge has a mark bit. Each vertex chooses its first marked neighbor in a fixed order, if any. Output a **pigeon** with no mutual choice. In the PPADS graph, label pigeons from zero to $h-1$ and holes from one to $h-1$. Each hole points to the pigeon of the same index, which accepts this predecessor. Pigeons propose their choices as successors and holes propose theirs as predecessors. Missing proposals name the same vertex except the predecessor at pigeon zero, which names hole one. That hole always points to pigeon one, so the root has no predecessor. Every sink, including an isolated root, is a legal pigeon answer. Two-cycles are permitted.

A label verifier reads at most twelve bits, first the pigeon's neighborhood, then that of its chosen hole if present. Every accepting transcript either gives an empty pigeon or fixes two marked edges into that hole. Each transcript term therefore factors through an axiom violation of graph functional PHP, even though the answer omits the witness. A multiplier identity gives a polynomial calculus refutation of degree at most $t+12$ by splitting the accepting leaves, multiplying the indicated axioms by the remaining literals and monomials, then summing and reducing Boolean powers. The unused functionality axioms are allowed. There is no onto axiom. Complement variables if using zero for selected. By [Mikša and Nordström, JACM 2024, (3.7a–c) and Theorem 5.8](https://doi.org/10.1145/3675668), this degree exceeds $s/12$ over every field. Thus $`t=\Omega(h)`$ here.

**3. A parity violation.** Use a connected simple graph on $h$ vertices of degree at most 18 with no cut of size at most $`D=\lfloor h/1024\rfloor`$ having both shores of size at least $h/3$. Take eight independent uniform permutations, include the undirected edges from each vertex to its images, erase loops and duplicates, and include a spanning cycle. For a fixed shore of size $`h/3\le j\le2h/3`$, a small cut requires each permutation to send at most $D$ shore vertices outside. These crossings within one direction of one permutation give distinct edges. For one permutation the probability is at most
```math
\frac{\sum_{i=0}^D\binom ji\binom{h-j}i}{\binom hj}
\le (D+1)(eh/D)^{2D}2^{-h/3}\le 2^{-h/4}
```
for large $h$. Taking the eighth power and summing over at most $`2^h`$ shores suffices.

Give one vertex charge one and all others zero. Each edge has one input bit. Return any vertex where the selected degree modulo two differs from its charge. Use the [port protocol and character functional](transfer.md#directed-and-parity-upper-bounds), including the extra path on unselected edges. In every characteristic other than two, give a character on at most $D$ edges value zero off cuts and otherwise the sign determined by the charge sum on the unique shore of size below $h/3$. Connectivity gives uniqueness up to complementation. The empty support has value one. Toggling a star on a support of size at most $D-18$ preserves cut membership and keeps the previously small shore, with that vertex toggled, below half. Thus the value is multiplied by the charge sign at the vertex, annihilating all products of the corresponding violation with multipliers through degree $D-18$. This gives $`t=\Omega(h)`$. In characteristic two the sum of violation indicators is one, so $t=0$ there.

## Quantitative transfer

Tensor the normalized separating functionals on the blocks. A mixed monomial of low degree times a validity predicate vanishes under the product functional by its own block. This gives $`t=\Omega(N/\log N)`$ over every field on the first family and over every field of characteristic different from two on the second.

Use the **first** rank bound of [the transfer](transfer.md#why-the-original-labels-are-hard-for-ppad), whose proof only needs rank $M$ of the gadget. Divide the numerator and denominator by $`M^N`$. The numerator is at least $`\exp(-2N/M)`$. The denominator is
```math
\sum_{j=t}^N\binom Nj M^{-j}\le 2\left(\frac{eN}{Mt}\right)^t
```
since the successive ratios are at most $`N/(M(t+1))\le1/2`$ eventually. Hence
```math
\log\chi_K\ge t\log(Mt/(eN))-2N/M-\log 2
=\Omega(N\log\log N/\log N)=\Omega(L/\log L)
```
with natural logarithms. Use the [undirected count](intersection.md#a-published-communication-question) over the two-element field for the first conclusion and the [directed count](transfer.md#why-the-original-labels-are-hard-for-ppad) over the three-element field for the second. In the second family the undirected protocol also gives polynomial partition size in characteristic two.

**Alternative premise.** Assuming [the sparse prefix bound (D)](../ge-lift-alphabet/sparse.md) and [its protocols](../ge-lift-alphabet/protocols.md), one can replace blocks two and three together with that whole prefix system on an independent set of size $h$. Its width lower bound gives multiplier degree at least that width minus three by expanding monomials against violated clauses. The same equality lift then gives the second conclusion over the three-element field. The direct argument above is independent of this premise. Neither argument gives this acyclic conclusion for the original sparse graph alone or at fixed alphabet.

**Checks.** Run `python3 -B factors.py`. [The script](factors.py) checks all 4,096 inputs on four pigeons and three holes, all 1,024 inputs on a small pyramid and four exact binomial comparisons at illustrative parameters. The existence estimates, degree implications and asymptotic bounds are hand arguments with the two cited external degree premises.
