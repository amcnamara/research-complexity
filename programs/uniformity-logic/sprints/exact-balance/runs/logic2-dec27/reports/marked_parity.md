# How many named vertices distinguish the two parity classes?

Supervisor · 28 December 2026 UTC · [Realization](../../../../../OBLIGATIONS.md) · [Reproducible checks](marked_parity.py)

**Scope.** This is a counting control on two external populations. [PRIOR's comparison](https://github.com/amcnamara/research-complexity/blob/1a840ae281f16669a93fc90a1e8ea507fc4decb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count/marks.md) gives the components, the parity split, the fixed triangle vote and an involution below $`m`$ names. Here the same involution gives an exact bound for every number of names. An ordinary formula of rank three attains the bound even against tests using counting quantifiers of arbitrary rank. The formula may depend on the number of names. No order or extra predicates identifying the remaining labels are available.

## Statement

Fix an even $`m\ge 2`$. On $`[8m]`$ take all labelled disjoint unions of $`m`$ components of the following two kinds.

* $`A`$ is the cycle of length eight with opposite vertices joined.
* $`B`$ consists of two diamonds, each a four-clique missing one edge, with the two pairs of degree-two tips joined by a matching.

Let $`P_+`$ and $`P_-`$ be the uniform distributions over graphs with an even or odd number of copies of $`B`$, respectively. All vertices of $`B`$ and none of $`A`$ are on triangles. Hence the fixed triangle vote reaches exact half precisely at $`m/2`$ copies of $`B`$. Only the parity class of $`m/2`$ has a balanced graph.

Fix $`k`$ distinct labels as unary singleton predicates, $`0\le k\le 8m`$. For each sentence $`\psi`$ in two-variable logic with counting and these names, measure the absolute difference of its probabilities under the two distributions. Then

```math
\max_{\psi}\big|P_+(\psi)-P_-(\psi)\big|
  =D_m(k)
  =\frac{[x^k]\big((1+x)^8-1\big)^m}{\binom{8m}{k}}. \qquad (1)
```

In particular the first positive value is $`D_m(m)=8^m/\binom{8m}{m}`$. The gap equals one precisely when $`k\gt 8m-8`$. Repeated names count only once. These statements compare one common tuple on each graph. The bijection used for cancellation may vary with that tuple.

## Proof

Each component kind has $`8!/16`$ labelled versions per prescribed block. In $`A`$ the rim is distinguished by its edges lying in one square each, versus two for a chord. In $`B`$ the two edges outside triangles distinguish the matching. The symmetry groups have sizes $`16`$ and $`2\cdot 2^2\cdot 2=16`$, respectively. Consequently under either parity the partition into eight-sets is uniform. For each partition the choices of kinds are uniform subject to the given parity, with independent uniform labelling within each chosen kind.

If the tuple misses any component, take the missed block with least minimum label. Exchange the two kinds on it by a fixed bijection of labelled copies and its inverse. This pairs the populations at that partition. For completeness, keep all assignments outside the block identical. Inside the block match the equality and adjacency pattern of the two variables. When one variable is retained inside, the three cells for replacing the other have sizes $`1,3,4`$ on both sides. When the retained variable is outside, every inside choice is a nonneighbour with no name. Thus a bijection preserves the comparison of assignments at each quantifier, including all counting thresholds. Boolean operations preserve agreement. Every sentence has zero signed contribution from the missed partitions.

On the remaining partitions all blocks are hit. Their probability is the right side of (1), by placing the fixed names uniformly in the $`8m`$ positions and requiring a nonempty choice in every eight-set. This bounds the gap above. To attain it, the sentence may use the indices of its predicates in its syntax. Write $`L_i^a(x)`$ for distance at most $`a`$ to name $`i`$, using the name predicate at depth zero and successive neighbour steps with two alternating variables. The test

```math
\exists x\,(L_i^1(x)\wedge L_j^2(x))
```

has rank three and detects two names in the same component. Indeed both kinds have diameter at most three. For each index retain its name exactly if it shares no component with any earlier name. At each retained name test whether it lies in a triangle. This has rank three by asking for two adjacent neighbours of that name with the other variable reused to read the name. Take the Boolean test for even parity of the retained triangle answers. All choices over indices are finite Boolean combinations, so the rank remains at most three. On every fully hit partition this test succeeds exactly under $`P_+`$. Cancellation still holds on all other partitions. This proves (1).

At the first distinguishing order $`k=m`$, a sharper **integer** check is available. For a fixed ordered tuple of distinct names and any prescribed triangle-bit pattern with $`j`$ ones, the excess of even over odd graph counts is

```math
(-1)^j\,\frac{(7m)!}{2^m}. \qquad (2)
```

After cancellation there is one name per block. Assign the unnamed labels in $`(7m)!/(7!)^m`$ ways and take $`(8!/16)^m`$ choices of the prescribed kinds. The parity is forced. This also gives the excess for the conjunction of all triangle votes by setting $`j=m`$.

## How much information the first positive gap provides

Write $`q=8m-k`$. Along even $`m`$ tending to infinity, if $`q/(8m^{7/8})`$ tends to a finite $`c\ge 0`$, the maximum gap tends to $`\exp(-c^8)`$. If that ratio tends to infinity the gap tends to zero. Thus a nonzero exact distinction can coexist with vanishing probability difference over a large range of tuple lengths.

Indeed if $`Z`$ counts missed blocks and $`(a)_b`$ denotes a falling factorial, then for fixed positive $`j`$,

```math
\mathbb E\binom Zj=\binom mj\frac{(q)_{8j}}{(8m)_{8j}}
\longrightarrow \frac{c^{8j}}{j!}.
```

For positive $`c`$ this follows by taking the leading terms. For zero use $`(q)_{8j}\le q^{8j}`$, including the case $`q\lt 8j`$. The even and odd partial inclusion-exclusion sums bound $`\Pr(Z=0)`$ on both sides. Taking the limit at each fixed truncation and then increasing it yields the claimed exponential. When the ratio diverges, compare with each fixed positive $`c`$ by monotonicity in the number of unnamed positions, then let $`c`$ grow.

**Status.** Hand proof and finite checks. Run `python3 -B marked_parity.py` from this directory. The checks enumerate both component orbits, the two-block placements and the exact coverage counts for all positive even $`m\le 32`$. Independent review and priority remain open. The comparison puts no time bound on the full-class existence question and imposes no limitation on methods exploiting a description of the external families.
