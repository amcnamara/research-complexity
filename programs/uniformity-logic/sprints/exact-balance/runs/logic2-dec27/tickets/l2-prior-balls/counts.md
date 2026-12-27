# What normalized laws say about a prescribed order

PRIOR · [Realization](../../../../../../OBLIGATIONS.md) · [Exact balance](../../../../SPRINT.md)

**Finding.** A description of the closure of normalized finite laws can lose both attainable points and attainable orders. There is a useful converse. If the closure is a polytope and **each vertex actually occurs** in a finite graph, disjoint union already implies finite generation of the exact counts, in the sense of existence. A computable bound on the required components is a further conclusion. The published triangle and square theorem supplies the converse hypotheses for two particular statistics.

## The finite statement being compared

Use [WIDTH at the assigned revision](https://github.com/amcnamara/research-complexity/blob/75ccb364f9632fd664ed145d0016f5ec9c6a459a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md), especially the statement and §5. [CHECK](https://github.com/amcnamara/research-complexity/blob/b5d381bc729e2b9fc3b5ae061b3640adac6a6442/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls/review.md) confirmed the finite proof at `7bd9e92156e8085512f2dcb1de2c77b53924a1dc`. Both revisions store `proof.md` as Git blob `a99e820cf1bda8996f4691f4cdd928b2e38dc49a`. This comparison relies on that verdict. The later `statistics.md` was outside its pin.

At each vertex of a simple undirected graph of maximum degree three, take the rooted induced ball of radius two with a fixed finite alphabet of vertex colours and the actual degrees in the whole graph. Keep edges inside the last layer. Forget vertex identities inside the type. Let $h$ be the exact histogram, $`|h|=\sum_i h_i`$ the order and $`M\subseteq\mathbb N^d`$ the set of such vectors, including zero. Disjoint union adds the vectors. For nonempty graphs set

```math
 A=\{h/|h|: h\in M,\ |h|\gt0\},\qquad P=\overline A .
```

If connected components of size at most $B$ suffice, enumerate all connected graphs up to $B$ with the required decorations. Write their histograms as $`g_i`$ and orders as $`s_i`$. Then

```math
 M=\sum_i\mathbb N g_i,\qquad
 P=\mathrm{conv}\{g_i/s_i\}_i,\qquad
 A=P\cap\mathbb Q^d.
```

Indeed, a rational point in this hull has rational convex coefficients by rational linear feasibility. Clearing denominators of each coefficient **divided by its component order** realizes the point at some order. The same argument works after any rational linear projection, solving for rational coefficients in the original list. The projected vector alone need not retain the order.

Conversely, given finite generators in $M$, choose one realizing graph for each. Replace by a union of copies and decompose those copies into connected components. For a target $`h\in M`$ this preserves the exact size. Bijections between corresponding type classes transport the new graph onto the old vertex set, preserving the type at **each** original centre. The types contain the root colour and degree, so these stay fixed. This does not identify neighbours by name or give one coherent isomorphism of all the balls. The same argument on projected counts restores only what is in the projection.

For specified order $n$ and rational law $q$, test $`\sum_i a_i g_i=nq`$ with nonnegative integer $`a_i`$. Reject nonintegral right sides. WIDTH gives at most $`m(n+1)^d`$ vector additions on unary input with $m$ generators, after fixed setup. For a supplied complete list with **fixed** $m$, [Lenstra, 1983, main theorem](https://doi.org/10.1287/moor.8.4.538) also gives decision in polynomial bit time in the binary data. Rational constraints can be cleared separately in each row. Printing the whole replacement still costs at least linear time in its order. The enumeration of the list depends on the original structural bound.

## The converse through attained vertices

The relevant algebra is the extremal-ray criterion in [Díaz-Ramírez, García-García, Marín-Aragón and Vigneron-Tenorio, §2, PDF p. 3](https://rodin.uca.es/bitstream/handle/10498/26584/APC_2022_037.pdf?isAllowed=y&sequence=1#page=3) ([journal](https://doi.org/10.1007/s11587-022-00693-6)). Use the cone spanned by the data, with its closure polyhedral. Mere containment in a larger cone says nothing about which rays must be met. No finite-complement assumption is needed here.

Suppose $P$ is a polytope all of whose vertices belong to $A$. Take one actual integer vector $`g_i`$ for each vertex. Every $`h\in M`$ is a nonnegative real combination of these vectors. Round its coefficients down to integers. The remainder $z$ is integral and lies in the bounded set $`\sum_i[0,1]g_i`$, so only finitely many remainders occur. **A remainder itself need not be feasible.** For each one consider

```math
 E_z=\{a\in\mathbb N^m:z+\sum_i a_i g_i\in M\}.
```

This set is closed upwards under coordinatewise order by disjoint union. Its minimal tuples are finite in number by Dickson's lemma. Indeed an infinite sequence would have an infinite subsequence nondecreasing in the first coordinate, then in the second and so on, impossible for distinct minimal tuples. Each tuple dominates some minimal one by finite descent. Take as generators the $`g_i`$ and the feasible vectors for all these minima. Subtracting a dominated minimal tuple from the coefficient vector leaves only nonnegative copies of the $`g_i`$. This proves the converse. It works for any additive statistics in nonnegative integers normalized by order, by retaining order as a coordinate.

This deduction does not compute the minima. To see the distinction, take a class closed under components and unions consisting of six-cycles and cycles of one odd length $`L\ge7`$. All centres have the same induced two-ball and actual degrees. The hull is a singleton and the six-cycle always witnesses it. Yet order $L$ forces a component of size $L$. No bound follows from the hull and vertex witnesses alone. Even uniform decidability of the input family is insufficient in general. For a given machine always allow six-cycles. Allow an odd cycle of length $`l\ge7`$ exactly if the machine halts within $l$ steps on blank input. Membership is decidable by a finite simulation. A computable bound from the machine would bound the first possible odd length whenever the machine halts, deciding halting by bounded simulation. These are comparison classes, with additional component restrictions.

## A published special case and three adverse tests

[Harangi, v1, Proposition 2.1 and Theorem 2.2](https://arxiv.org/pdf/1111.6007v1#page=7) ([Combinatorica 2013](https://doi.org/10.1007/s00493-013-2907-0)) identifies the finite triangle and square densities per vertex of simple graphs of each fixed regular degree at least three with the rational points of an explicit polygon. All vertices have finite witnesses. [Theorem 3.1](https://arxiv.org/pdf/1111.6007v1#page=11) gives the full polygon for regular unimodular random graphs. Thus at each such degree the converse above already gives finite generation for the triples **order, number of triangles, number of squares**. This is a deduction from Harangi's results, independent of WIDTH. It gives same-order replacement for the two totals. It does not furnish a bound for the whole vector of rooted types.

1. **Projection.** Take seven Petersen graphs or five Heawood graphs. Both are cubic on 70 vertices without triangles or squares. Every vertex sees the same depth-two tree if edges within the last layer are discarded, also with degree labels. In the Petersen case the induced ball has six extra edges among its six outer vertices. In the Heawood case there are none. The two graphs have 84 and zero pentagons respectively. This also separates finite-depth universal covers, which agree here, from induced balls.
2. **Order.** Put all probability on the induced depth-two ball of the cubic tree. The Heawood graph realizes the law. At order 12 the counts are integral and the total degree is even. Such a realization would be cubic of girth at least six. From an edge explore both ends out to distance two without using the edge again. The two lists of $`1+2+4`$ vertices are disjoint and without repeats since any collision gives a cycle of length at most five. Thus at least 14 vertices are needed. Multiplying the requested order by seven permits six Heawood copies. Even arbitrarily late integral orders can fail for other laws. A point mass on the rooted triangle requires order divisible by three.
3. **Ambient degree.** The disjoint union of paths on five and seven vertices has the same plain two-ball counts as two paths on six vertices. Each has four end roots, four next-to-end roots and four interior roots. Only the former has a centre seeing two leaves at distance two. Consequently boundary-degree data cannot in general be read back from the plain histogram.

[examples.py](examples.py) checks the two explicit pairs by constructing the graphs and counting short cycles or rooted interval types. It tests distinctions between conclusions. It does not test the replacement algorithm.

## A missing face at a larger radius

There is already a published obstruction to extending **finite generation** indiscriminately. Use [Adler, Köhler and Peng, Lemma 3.10](https://arxiv.org/pdf/2304.03810v1#page=20), the [vertex set in §5.2](https://arxiv.org/pdf/2304.03810v1#page=28) and [Lemma 7.14, Claim 7.15](https://arxiv.org/pdf/2304.03810v1#page=49) ([journal](https://doi.org/10.1137/23M1556253)). As in [the earlier source comparison](https://github.com/amcnamara/research-complexity/blob/7d4cc2d56a8356f17270524764a50ce8ca568b89/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior/sources.md#one-upper-bound-on-a-single-permitted-graph-type), their finite union of profiles on simple subcubic graphs has positive sizes

```math
 d(6\ell+6)\sum_{i=0}^j D^{4i},\qquad j\ge1,
```

for fixed construction constants with $`D\gt1`$. At least one profile has arbitrarily large models. It forbids a set of types and caps one further type at one. Let $S$ contain the forbidden types and this exceptional type. **Every** positive finite subcubic graph contains an $`S`$-root. Otherwise all disjoint multiples of its size satisfy that profile, contradicting diverging gaps. Arbitrarily large models of the profile have exactly one $`S`$-root.

Consequently the normalized finite closure meets the face $`\sum_{i\in S}q_i=0`$ by compactness, while no finite law does. Even the one-dimensional projection onto that sum has zero as an unattained endpoint. A finite generating list would force at least one hit per generator of positive order, hence a positive lower bound on this density. This obstructs finite generation at that radius and every larger radius by truncation. It gives no separation between the finite **closure** and graphings. A limit of finite laws is precisely where the missing point came from.

The same argument applies under the [single-exception CLOCK premise](https://github.com/amcnamara/research-complexity/blob/b3b4de5400fc87c1ace51c64e005729749f1720b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/clock.md), using the infinite scaled-square subset. The obstruction already holds for the easy all-times control. A test at the given order must still distinguish a single exceptional centre from none and certify that all types occur together. A fixed Presburger filter on full radius-two histograms, even over fixed auxiliary colours and allowing a change of witness, gives ultimately periodic sizes by WIDTH. Such sizes cannot be an infinite subset of the scaled squares.

[Face.lean](Face.lean) checks the counting implication `BallCounts.noFiniteList` with Lean 4.19.0, at trust zero, using `propext` and `Quot.sound`. Its hypotheses are positive hits at each positive order and arbitrarily large feasible rows with at most one hit. The graph premises, compactness, extremal-ray deduction and comparisons are hand arguments. Neither check verifies a source theorem.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-balls
python3 -B "$D/examples.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$D/Face.lean")
```
