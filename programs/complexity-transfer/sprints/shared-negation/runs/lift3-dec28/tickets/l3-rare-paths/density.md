# Small nullity on a selected family of negatives

Use [the rank test and lifted source](splitting.md) with $n$ vertices, $M$ edges, maximum degree $D$, expansion $\chi$ and fixed even alphabet $q$. A **balanced** table has $`q/2`$ ones. Measure density among independent uniformly balanced edge tables, counting descriptions even if two descriptions give the same enabled word. All these are legal negatives. No such probability law is imposed on a height witness.

Suppose all coherent rows have feasible images in one affine switch system with $N$ positions. Let $`\mathcal Y`$ be any selected subfamily of balanced tables on which images are infeasible and have nullity at most $d$. There is no requirement on other negatives for this test. The map, its internal sharing, and the selection of the subfamily may all be nonuniform.

For a disabled switch at a selected negative, suppose there is a set of vertices $T$ such that every row enabling this switch violates that negative at some vertex of $T$. Allow a menu of such sets, taking one set for each disabled coordinate and negative as needed. For example use the vertex support of an arbitrary increasing function. If it is zero on a negative and a row only uses ports of that negative in its support, it cannot rise. For an AND of arbitrarily many local increasing functions, use the support of one failed factor. Repeated labels and arbitrary sharing are allowed. This applies also to a circuit computing more outputs than switches if each relevant disabled coordinate has such a certificate. Form the graph of pairs lying together in any menu set. Let $B$ be the number of **missing** unordered vertex pairs.

## Quantitative test

Put $`b=q/2-1\ge2`$ and choose an integer $`1\le h\le M`$. If the density of $`\mathcal Y`$ is greater than

```math
 \binom Mh \big((b+1)2^{-b}\big)^h ,
 \qquad (2)
```

then there is a set of at least $`M-h+1`$ flexible edges. On these edges we can prescribe simultaneously how two selected addresses are evaluated, with every such prescription realized by some member of $`\mathcal Y`$. On the other edges we have two known constant-value addresses giving zero and one respectively, fixed for the whole retained subfamily.

**Proof.** At each edge take a random ordering of the addresses. Set the first two values to zero and one. Pair the remaining positions consecutively. Independently orient each pair as zero-one or one-zero. The marginal table is uniformly balanced by permutation symmetry. Fix all orderings so the family of orientation strings sending the tables into $`\mathcal Y`$ has density at least the original density in $`\{0,1\}^{bM}`$.

By [Pajor's inequality](https://web.math.princeton.edu/~nalon/PDFS/shatter4.pdf#page=1), a Boolean family shatters at least as many coordinate subsets as its size. Indeed on deleting the last coordinate, every set shattered by the union of the two sections is still shattered, and any set shattered by their intersection also gives a shattered set containing the last coordinate. Induct and use the union-intersection cardinality identity. A uniform coordinate subset has fewer than two entries in a given edge block with probability $`(b+1)2^{-b}`$, independently across edges. Union over $h$ blocks. Under the strict inequality some shattered set thus has fewer than $h$ deficient blocks. At each flexible edge take addresses at the first positions of two selected pairs. Their values can be prescribed independently across all flexible edges. This proves the assertion. The other table entries may be correlated in an arbitrary fashion.

## Moving the ends of a test

Take edge-disjoint positive-length simple paths in the flexible graph with both endpoints in one common connected component. Require that the two endpoints of **each** path form a missing pair. For $k$ paths the splitting lemma forces

```math
 k\le d+\log_2(N+1).
 \qquad (3)
```

Indeed use one independent row bit per path, writing the same bit by the selected address at every edge of that path. Fix a baseline parity vector on all edges with a sole defect at one fixed vertex of the component. At inflexible edges the chosen constant-value addresses give this vector. To test one path, move the baseline defect to the first endpoint along any flexible path, by complementing its edge values. On every flexible edge set both selected addresses to this new constant, except on the tested path where the second address has the opposite value. One common member of $`\mathcal Y`$ realizes the prescription. Every row then has just one violation, at the first or last endpoint according to its tested bit. This uses cancellation at internal vertices, also for paths sharing vertices. Since no menu set covers both endpoints, a disabled coordinate cannot be used by both classes. Now apply the rank test. A different path may use a different table, with the same positive family and the same witness choices. The [adaptive version](adaptive.md) needs the two ends to be usable just for that table.

### Consequences, with the alphabet condition explicit

Assume $`h\le\chi n/64`$. After deletion of at most $`l\le\chi n/32`$ edges from the original expander it still contains a connected subgraph missing at most $`4l/(3\chi)`$ vertices, of diameter at most $`C\log_2(2n)`$ for a fixed $`C=C(D,\chi)`$. To check this, repeatedly remove any subset of at most half the current vertices with current boundary less than $`\chi/4`$ times its size. The union of removals has original boundary at most $l$ plus $`\chi/4`$ times its size. If it first exceeds half it has size at most three quarters, contradicting expansion because $`l\le\chi n/32`$. The smaller-side bound now gives the stated number of lost vertices. In the remaining graph balls grow by a factor at least $`1+\chi/(4D)`$ up to half the order, proving the diameter bound.

For **single-vertex** certificates, take every edge of a spanning tree of the remaining component as a path of length one. This gives $`k\ge n-4h/(3\chi)-1`$. If this exceeds the right side of (3), the density is at most (2). Taking $`h=\lfloor\chi n/64\rfloor`$ and requiring

```math
 \frac{e M}{h}\,(b+1)2^{-b}\le \frac12
```

gives density at most $`2^{-h}`$, even for $`d\le n/2`$ and $`\log_2(N+1)=o(n)`$. This uses only fixed constants, with the numerical inequality stated rather than inferred from positivity of expansion. It holds for the indicated large Index alphabet on any bounded-degree source whose fixed expansion meets that inequality.

For **arbitrary** supports put $`k=1+\lfloor d+\log_2(N+1)\rfloor`$ and $`l=h+\lceil C k\log_2(2n)\rceil`$. If $`l\le\chi n/32`$ and
```math
 B\gt 4ln/(3\chi),
```
the same contradiction applies. Greedily delete the edges of each chosen path. At every stage the surviving large component contains a missing pair since excluded vertices touch at most $`4ln/(3\chi)`$ pairs. Join it along a shortest path there. All these large components belong to the same initial flexible component since each has more than half the vertices. This constructs $k$ paths as required. Thus for a fixed positive fraction of missing pairs take a sufficiently small fixed $`h/n`$ and then the stated alphabet inequality. One obtains exponential density loss already for $`d=o(n/\log n)`$ and polynomial $N$ in $n$.

In particular $`\sum_T\binom{|T|}2=o(n^2)`$ leaves almost every pair missing. For linearly many arbitrary gate supports this includes maximum size $`o(\sqrt n)`$. Bounded-radius supports also qualify when the total number of nearby pairs is small, regardless of how many times they occur. All of these conclusions are about attempts to **transfer** the source. They do not give a lower bound against a circuit once the source has been replaced by a different hard matrix.

With **all** negatives required, no density or alphabet condition is needed for the path argument. Use the entire graph as flexible and prescribe the two address values directly, including for the binary comparison. With $`h=0`$ in the routing count the number of missing pairs must then be $`O_{D,\chi}(n(1+d+\log_2(N+1))\log_2(2n))`$ whenever the stipulated deletion bound holds. The [all-edge argument](splitting.md#one-bit-of-a-row-per-edge) is stronger for wire substitutions and needs only connectivity.
