# How much extra degree makes a grid easy on one-hot inputs?

**GRID · formal · conditional lower bound, unconditional construction.** The threshold for polynomial size on the slice is linear extra degree. The lower bound also applies to the full cube. The construction fails there, even with only one extra active entry. The lower bound assumes the varying-cut lemma below. This is a working proof for independent review.

## Family and claim

Let $G$ be the square grid of side $r\ge 2$ with $d=r^2$ vertices. Use $Q=q+2$ labels per edge, with $`d\le(\log_2 q)^{1/3}`$. One concrete sequence takes $`q=2^{r^6}`$. Work over $`\mathbb F_2`$. A slot at vertex $v$ is the table of independent variables indexed by tuples of labels on its incident edges $E(v)$. The target is

```math
Z_{G,Q}(X)=\sum_{a\in[Q]^{E(G)}}\prod_{v\in V(G)} X_{v,a|_{E(v)}} .
```

Write $N$ for the number of variables, so $Q\le N\le dQ^4$. Exact one-hot means one entry set to one per slot and all others zero. On this promise the answer tests agreement of the chosen tuples on every edge. Allowing each slot to be empty gives the at-most-one domain. On the full cube the answer is the parity of the number of compatible choices.

Count $s$ binary addition, subtraction or multiplication gates in a division-free DAG. Reuse, field constants and affine input forms are free for the lower bound. The cap is the total degree of the **output polynomial after cancellation**, with no cap at intermediate gates.

* Suppose the circuit agrees on every exact one-hot input and has degree at most $d+h$, for integers $0\le h\le d/512$. For sufficiently large $q$ the conditional bound is

```math
\log_q(s+1)\ \ge\ \Omega\!\left(\min\left\{\sqrt r,(d/h)^{1/3}\right\}\right).
\qquad (1)
```

Use only the first entry at $h=0$. In particular for $r\to\infty$ and $h=o(d)$ the size is superpolynomial in $N$. Agreement on either larger domain suffices.

* For every integer $L\ge 1$ there is an unconditional circuit of degree at most $d+d/L$ and size $`d^{O(1)}Q^{O(L)}`$ agreeing on the at-most-one domain. This upper bound counts even the work to form linear inputs.

Thus for growing sides and nonnegative excess budgets $h$, a polynomial-size family on either slice exists exactly when $h=\Omega(d)$, conditional on the cited lemma. If the ratio has liminf zero, use (1) along a subsequence. For the converse take $L$ a sufficiently large constant. There is no matching assertion of easiness for the full cube.

## External input and comparison

**EXT-CUT · EXTERNAL-PREPRINT.** Use OpenAI, *Paths, trees and grids separate Valiant's hierarchy*, 24 November 2026, revision `25d68c071b4859f800ddbe07a3d51f37830104d2`, [one cut per summand](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/cuts.tex#L113-L151). The array $A$ indexed by one tuple per slot has entry one for mutually consistent labels and zero otherwise, with $q$ labels per edge. For a graph with $`2\le d\le(\log_2 q)^{1/3}`$ vertices and $1\le m\le 2d$ edges, suppose $A$ is a sum of at most $2^d$ tensors. Each tensor has matrix rank at most $R$ on its own cut of the slots crossing at least $b$ graph edges, $1\le b\le m$. Then for sufficiently large $q$,

```math
\log_q R\ \ge\ \tfrac12\sqrt b.
\qquad (2)
```

The [source model](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/models.tex) also permits a Zariski closure over the algebraic closure. We only need an actual sum over the base field. Rank is unchanged on extension. Here $m=2r(r-1)$. We assume (2) as stated, without independently auditing the Euclidean price theorem. The [published Lean scope](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/379.md) distinguishes its qualitative grid result from the explicit exponent. A qualitative class separation alone does not supply (2).

[Goldman, 2 December 2026 draft](https://zenodo.org/records/24754647), Definition 2.1, Theorems 4.2 and 5.1, Corollary 7.1 and Theorem 8.1, gives the transfer from the at-most-one domain for excess through a small constant times $\sqrt r$, and a linear-size circuit there for excess $m$. Section 10 asks about the gap. We reuse his coefficient observation. The new step proposed here bounds the rank contribution from repetitions in just **one part of each tree**. It avoids paying an input-length factor per extra degree across the entire polynomial. The construction varies the strip width. Priority beyond these comparisons is open.

## Lower bound

### Select the correct coefficients

Reserve two labels. On the black vertices of the checkerboard use the constant tuple of the first reserved label as a dummy. On the white vertices use the second. Retain only tuples in $[q]^{E(v)}$ as variables, set the dummy entry to $`1-\sum_\alpha X_{v,\alpha}`$ over retained tuples, and set other entries to zero. Each at-most-one input on the smaller alphabet becomes exact one-hot. Every dummy causes a disagreeing edge, since all vertices have neighbors, and a neighbor uses ordinary labels or the other dummy. Thus the resulting polynomial $P$ agrees with $Z_{G,q}$ on the at-most-one domain. These affine substitutions do not increase degree or the number of gates with affine leaves. The two-label observation was also supplied through the SYNTH comparison.

Fix an index tuple $\alpha=(\alpha_v)_v$ for $A$. Put $x_v=X_{v,\alpha_v}$. For $U\subseteq V(G)$ set just the $x_v$ with $v\in U$ to one. Sum the values of $P$ over all $U$ in characteristic two. Only the full set can give a nonzero value, and it gives $A(\alpha)$. A monomial with some other variable always vanishes. A monomial missing a selected slot contributes an even number of times. Hence

```math
 A(\alpha)=
 \sum_{\substack{j_v\ge 1\ \text{for all }v\\[0pt]\sum_v j_v\le d+h}}
 \left[\prod_v x_v^{j_v}\right]P .
 \qquad (3)
```

In particular only the degree on monomials of this support matters after substitution. Merely knowing the degree of the target would not bound the sum for an arbitrary representative.

### Keep the shared gates inside each tree

Index the reachable gate and input nodes by $1,\ldots,B$ in topological order, so $B\le 3s+1$. Write the polynomial at node $i$ as $c_i+F_i$ where $c_i$ is its constant term. Eliminate linear dependencies in order to write

```math
 F_i=\ell_i+\sum_{j,k\lt i} M_{ijk} F_j F_k ,
 \qquad (4)
```

with linear homogeneous $\ell_i$ and field scalars $M_{ijk}$. Indeed a product of nodes $j,k$ has positive part $c_jF_k+c_kF_j+F_jF_k$. Substitute the already obtained expressions into just the linear terms. Sums and differences use the same substitution, and leaves start with their linear part. This identity includes squares. The coefficient table in (4) is used for rank accounting only.

Expand (4) from the output. A term of degree $t$ comes from a rooted ordered full binary tree with $t$ leaves. Its root has the output index. Each edge carries the node index of the child, with at most $B$ choices. At an internal vertex with indices $i,j,k$ in parent, left and right order, use weight $M_{ijk}$, zero for inadmissible indices. At a leaf with index $i$ use $\ell_i$. Multiply all weights and sum over edge indices. This recursion follows (4) exactly. Ordered child positions are distinct even when both references are equal.

For (3), also fix a surjection $\sigma$ from leaves to slots. At a leaf sent to $v$ replace $\ell_i$ by its coefficient of $x_v$. The resulting array $T$ depends on $\alpha$. Summing over these shapes and surjections for $d\le t\le d+h$ gives exactly (3), by distributivity in the commutative polynomial ring. Equal monomials collect with their actual multiplicities, including cancellation. Trees above the cap can be omitted because their aggregate coefficients vanish. No separate bound on the syntactic degree was used.

There are fewer than $`M=(4d)^{2d+1}`$ choices of shape and leaf map in total, since there are at most $4^{t-1}$ ordered shapes and at most $d^t$ maps for degree $t\le 2d$. Crucially, the internal node indices are **summed within** $T$. For any region of the tree, fixing the $p$ edge indices on its boundary splits the weight sum into a product of a function inside and a function outside. This uses at most $B^p$ index assignments regardless of DAG reuse.

### Find a region with few repeated leaves

For an integer $1\le k\le d/4$, mark all leaves belonging to a slot with at least two occurrences. There are at most $2(t-d)\le 2h$ marks, since a multiplicity $a\ge 2$ costs $a-1$ excess and $a\le 2(a-1)$.

Process the tree from the leaves up, cutting off a connected component whenever its still attached part has at least $k$ original leaves. Such a completed component has from $k$ to $2k$ original leaves, because both children return fewer than $k$. Keep any residual root part separately, even if it contains no original leaves. If there are $u$ completed components then

```math
 d\le t\le 2ku+k,\qquad
 u\ge d/(4k).
```

There are at most $u$ cut edges, so the sum of boundary edge counts of the completed components is at most $2u$. The sum of their marks is at most $2h$. Fewer than half have more than four boundary edges. Fewer than half have more than $16kh/d$ marks, by the bound on $u$ (and none if $h=0$). Choose one with both bounds.

Let $C$ consist of the slots at its unmarked leaves. Each occurs exactly once globally, so $`k/2\le |C|\le 2k\le d/2`$ since $h\le d/512$. The tree cut can be used for the slot cut $C$ versus its complement. In addition to fixing the at most four edge indices, specify the tuples of all distinct marked slots occurring inside. There are at most $`q^{4\cdot16kh/d}`$ such choices. Put the indicator for each specification on the outside, where all those slot arguments belong. The inside now depends only on $C$ and the outside only on the complement. This proves

```math
 \mathrm{rank}_{C\mid V\setminus C}(T)
 \le B^4 q^{64kh/d}.
 \qquad (5)
```

Every such $C$ cuts at least $b=\lceil\sqrt k/2\rceil$ grid edges. With no full row or column, each occupied row and each occupied column contributes a crossing, so there are at least $`2\sqrt{|C|}`$. With a full row and an empty row, every column contributes. With a full row and no empty row, at least half the rows are mixed since $`|C|\le d/2`$. A full column is handled by transposition.

[Region.lean](Region.lean) proves the tree selection used in (5). For any marked binary tree with at least $d$ leaves and at most $2h$ marks, `GridExcess.lightRegion` supplies a two-coloring with $k$ to $2k$ selected leaves, at most $`\lfloor16kh/d\rfloor`$ selected marks and at most four crossing tree edges, even counting an edge to an unselected parent above the root. Connectivity of the chosen side is unnecessary in (5). Run `~/.elan/bin/lean` from the repository's `lean` directory on the path to this file's Lean companion. Lean 4.19.0 reports only `propext` and `Quot.sound`. The circuit expansion, rank argument, grid bound, external lemma and strip construction remain hand arguments.

### Apply the common bound

Group the arrays $T$ by their chosen $C$. There are at most $2^d$ groups and subadditivity bounds each group's rank on that cut by $`M B^4 q^{64kh/d}`$. Apply (2) to their sum. As $\log_q M=O(d\log d/\log q)=o(1)$ uniformly in the stated range,

```math
 4\log_q B + 64kh/d + o(1)
 \ \ge\ \frac{k^{1/4}}{2\sqrt 2}.
```

Take $`k=\lfloor\min\{d/4,(d/(512h))^{4/3}\}\rfloor`$, omitting the second entry if $h=0$. This is at least one and $64kh/d\le k^{1/4}/8$. Absorbing the uniform error and the constant in $B\le 3s+1$ gives (1).

## Matching the polynomial-size threshold on the slice

Partition the $r-1$ vertical steps into consecutive nonempty intervals of length at most $L$, using $a=\lceil(r-1)/L\rceil$ intervals. Each strip includes both end rows. Assign vertical edges to their interval and horizontal edges to just one incident strip. For each vertex of a strip, replace its table by the marginal over incident edges omitted by the strip, summing all entries extending each retained tuple. Take the product of the resulting strip state sums.

On the at-most-one domain an empty slot kills the product. Otherwise every marginal is still one-hot. Each strip checks exactly its assigned edges and all edges are checked. The product degree is at most

```math
 d+r(a-1)\ \le\ d+r(r-1)/L\ \le\ d+d/L .
```

For each strip sweep columns from left to right. A boundary assignment gives labels to at most $L+1$ horizontal edges. For each pair of successive assignments sum over at most $L$ vertical labels in the column, multiplying the corresponding marginal table entries and the preceding value. Missing edges need no label. Start and finish with empty boundaries. This uses at most $`O(dQ^4+dQ^{3L+2})`$ arithmetic gates, including marginalization and the final product, since the number of vertex occurrences is less than $2d$. This is an arithmetic construction even with individual variable inputs.

If there is a shared row, activate the all-first-label tuple everywhere. At one vertex of that row also activate a tuple differing only on the upward edge. The original grid sum is one, since the additional tuple is inconsistent with its upper neighbor. In the lower strip the two tuples project to the same tuple and cancel, so the product is zero. In particular the upper bound cannot be used for unrestricted cube evaluation.
