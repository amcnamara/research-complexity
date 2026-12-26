# Which graph comparisons preserve coefficient mass?

Take the [full-cube literal convention](decision.md#the-common-witness) throughout. A source beats all required neighbors. A refinement can specify any other inputs. All costs below are for static signed identities. The [reviewed lower estimate](../ge-check-thirteen/review.md) at `3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f` and [reviewed upper](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` concern the complete tournament only.

| Instance on graph $G$ | Inputs | What a column must contain |
| --- | --- | --- |
| All pairs, one bit per pair, $`T(G)`$ | Even nonedges are compared | A neighbor source or any cyclic triangle |
| All ordered pairs, $`D(G)`$ | Both directions are independent, including on nonedges | A vertex with no smaller neighbor, a transitivity violation, or two equal comparison bits on a reversed pair |
| Edge orientation, $`E(G)`$ | Only edges are compared | A source or a directed induced cycle |

In $D$ the source column at $v$ fixes $`X_{uv}=0`$ for every neighbor $u$. On a path, $E$ has no cycle axiom at all, while $T$ still tests triangles through nonedges. Even on a complete graph $D$ has twice as many input bits as $T$.

## Earlier graph ordering formulas

Galesi and Lauria’s [ECCC TR07-041](https://eccc.weizmann.ac.il/eccc-reports/2007/TR07-041/index.html) advertises high degree and short PCR refutations in the April 2007 record and November revision. I could check the historical abstracts, with intermittent failures on the archived downloads. For the exact statements use [their author text, §3, equations (2)–(4), Lemma 1 and Theorem 1, pp. 7–8](https://www.massimolauria.net/documents/sizedegree.pdf#page=7), corresponding to the [2010 TOCL paper](https://doi.org/10.1145/1838552.1838556). This is $T$. They give PC and PCR degree $`O(n)`$ and polynomial PCR size for constant graph degree. For an $`(r,c)`$ vertex expander they give PC degree above $`cr/4`$. The constant-degree size hypothesis fails on complete graphs.

Mikša and Nordström use $D$ in [v1, (4.1a–d), Theorem 4.4](https://arxiv.org/pdf/1505.01358v1#page=16) and [JACM, (5.1a–d), Theorem 5.3, p. 35](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=35). They give degree above $`\delta s/4`$ on nonbipartite $`(s,\delta)`$ boundary expanders, and distinguish this hypothesis from vertex expansion. These conclusions can obstruct low-degree derivations. Linear degree on quadratically many variables alone gives no superpolynomial coefficient lower bound. A dynamic derivation can reuse a line many times. Expanding all dependencies into literal multiples of the original axioms would need a new cost estimate.

### Converting the two all-pairs formulas

[The proof and exact small controls](pairs.md) at `d199314f5aefab0ce528d6f5e2037c80ca050392` give the following candidates, with mass minima taken over the same reals or integers on both sides. For $`n\ge3`$,

```math
 M_T\le M_D\le (2n-1)M_T,\qquad d_T\le d_D\le d_T+1.
```

Restricting to complementary orientations kills the pair violations and takes transitivity to triangles. Conversely each change from one coordinate to the complement of the reverse coordinate costs the two possible pair violations. Only the designated source needs repair. This also transports support with at most the indicated factor. On the complete graph the static degrees are $`d_T=n`$ and $`d_D=n+1`$ from five labels, with $`d_D=n`$ at three and four. This change of one would be invisible in a linear degree estimate. The reviewed list of $C$ signed units lifts to exactly $`n^2+2(C-n)`$ distinct units at degree at most $`n+1`$ on the complete graph.

[Equation (50)](../ge-order-local/cycles.md#partial-sources-on-the-graph-ordering-principle) at `a9f569f7f83eeba01539fb01ba79940da86c8333` treats a different parameter. With at most $`D_0`$ nonneighbors per vertex, excluding itself, use a full ordering list on the center and its nonneighbors inside each $T$ source term. Its triangles pay immediately. If $u$ wins that subset, either $u$ wins globally or the first loss to a neighbor $w$ exposes $`u\to v\to w\to u`$ with center $v$. A loss by $v$ is inconsistent. Thus replacing each term costs at most $`(n+1)\max_{1\le j\le D_0+1} C(j)`$, interpreting $`C(1)=1,C(2)=2`$. Conversely the complete list already works with partial stars. For $`D_0\le n^\beta`$ with fixed $`0\le\beta\lt1`$, this gives for either all-pairs model

```math
 \log_2 M\ \ge\ \tfrac12\big(L^2-\log_2^2(D_0+1)\big)-O(L\log L),\qquad L=\log_2 n.
```

No expander assumption is used. The same argument gives only a weak comparison when almost every other vertex is a nonneighbor. Replacing a partial star can raise degree.

## Projecting the edge-only problem

The [orientation projection (49)](../ge-order-local/cycles.md#a-source-or-an-induced-cycle) uses $r$ disjoint connected classes, each with a distinguished vertex adjacent to some vertex of **every** other class, and a path from every leftover vertex to their union. Orient within each class in increasing distance from its distinguished vertex, breaking ties by a fixed order. Orient the cut to leftovers outwards and order the leftovers by distance from the union, with fixed tie breaks. Orient between classes by a tournament on $r$ labels.

All nondistinguished sources vanish and surviving ones become complete tournament stars. A surviving cycle cannot enter the remainder and return. It projects to a directed closed walk containing a simple cycle, since within-class edges alone are acyclic. A clash on one tournament bit makes the whole term zero.

**A reduction using just the reviewed numerical inequality.** Keep the rest of every projected column. On a simple directed cycle of length $t$ split on any chord. The two settings force smaller cycles of lengths $u,v$ with $`u+v=t+2`$. Stop at triangles and drop inconsistent branches. Induction costs at most $`(u-2)+(v-2)=t-2`$ triangle columns, with the same coefficient in each surviving branch. Thus for $`r\ge3`$,

```math
 M_{T(K_r)}\le (r-2) M_{E(G)}.
```

The same inequality holds for minimum support, by replacement before merging. This recovers log mass at least $`(\log_2 r)^2/2-O(\log r\log\log r)`$. The loss is polynomial and degree may increase. The argument at (49) instead pushes the signed functional through all cycles to avoid that factor. Its own square example already includes the one-chord split. These are related deductions from the tournament theorem.

### Independent cells

For $`K_{a,b}`$ the classes can be matched pairs with $`r=\min(a,b)`$ and distinguished left endpoints. Left-to-right is one. Sources are all-one rows and all-zero columns. Induced directed cycles are alternating rectangles. On the square the matching substitution sets diagonal cells to one and opposite off-diagonal cells to complementary bits. This restriction yields a lower bound on the independent problem. A proof on the restricted inputs need not work on all matrices. At $`a=1`$ splitting by first zero gives just $`b+1`$ terms.

The underlying matrix pattern is classical. See [Kim, Krotov and Lee, Theorem 2.1 attributing the characterization to Ryser](https://arxiv.org/pdf/1103.4884v1#page=4) and [Knuth, August 2024 revision, sections 7 and 10](https://cs.stanford.edu/~knuth/papers/poly-Bernoulli.pdf#page=9). Counting such orientations does not bound signed representations of one.

* [The earlier rectangle upper bound](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) costs $`O(a^2b^2 2^{\min(a,b)})`$. For the independent square a [separate candidate](../ge-order-rectangles/verification.md) at `5a2aeca486130796e2b1f137203e01d8fac027d5` gives real and integer mass and support $`2^{\Theta(n)}`$ using [a matching argument](../ge-order-rectangles/matching.md) at `1eaa5b794a8f94825e351deb886681a83ccc937e`. Its [separate degree calculation](../ge-order-rectangles/degree.md) at `72d60e643b30a47e719a36622f4df64427c180ee` gives $`3n-2`$. The projection alone gives neither conclusion.
* [The complete multipartite comparison](../../reports/2026-12-26-085058-alignment.md) at `4f9571b403acd0f8ac00f386604c9600f133c7d2` uses two different restrictions, one vertex per part and a square retained in two parts. Its proposed criterion for quasipolynomial cost involves the second largest part. This requires the other estimates in that report. No claim of independent review for these extensions is made here.
