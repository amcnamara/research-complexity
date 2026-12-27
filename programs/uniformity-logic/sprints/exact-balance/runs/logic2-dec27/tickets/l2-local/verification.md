# Checking the radius and the two cutoffs

These are owner checks of the [local rule](radius.md). They give no independent verdict or priority claim.

## Reproduce from the repository root

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local
python3 -B "$here/checks.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$here/Radius.lean"
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

[The script](checks.py) checks the SHA-256 of [the earlier review's assignment matrices](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/assignments.py) before reuse. Each entry begins with equality, adjacency and the two flag bits. Refine each entry by the set of entries in its row and the set in its column as well as the old entry, interning across graphs. This gives all choices of either name by actual assignment. Equality at the marked diagonal after $q$ rounds implies agreement of sentences through that rank by induction. This comparison is independent of the radius argument as a method.

* I checked every labelled simple graph of maximum degree three on one through six vertices. There were 12,911 graphs and 229,599 choices of graph, mark and rank in $`\{2,3,4\}`$. I grouped them by the projected data, dropping **all** edges between boundary vertices and using just the outward-or-same-layer bit in the large case. In the small case I retained exact live degrees as a multiset and true boundary degrees. Every one of 228,892 comparisons with a previous occurrence of its key agreed, with 707 distinct keys. The small-reserve condition of at most four live points beyond radius $`q-3`$ occurred 97,212 times at ranks at least three.
* At ranks two through five I compared graphs with $`K,K+1,K+2`$ live vertices and zero through four isolates to the prescribed representatives. All 108 comparisons agreed. The end roots of paths on 14 and 19 vertices in one graph agreed through rank four. A marked isolate with a remote star on four vertices differed at rank three from the same mark with a remote four-vertex path. The sentence saying some live point touches every other live point separates them. The marked-isolate comparison on two, three and four isolates with twelve disjoint edges distinguished two from three and identified three with four.
* For the [threshold subtraction](sources.md) I checked 16,480 entries around saturation. Dropping one unit from the general additional volume failed at all 40 tested threshold and radius pairs in the arithmetic identity. This is a worst case over the numerical parameters.
* The path comparison used every rank from two to 50 with the explicit histogram by distances to the two ends, up to reflection. The smaller histograms agreed, the larger ones differed and the scores differed by one. Adding balanced copies gave 441 successful comparisons of capped histograms at three radii and three caps. For ranks through eight the script also evaluated (4) directly by distances on each graph and mark. These checks took about 12 CPU seconds together on this checkout.

## An exact switch for dropping all information about the live counts

The large case of [the proof](radius.md) reads just the rooted ball and capped isolates. For this rule, with no other size information, one cannot start the large case even one vertex earlier **uniformly over all sentences of the given rank**.

For $`q\ge3`$, $`K-1=V_{q-1}`$. Grow a tree with three children at the root and two at each later nonleaf through depth $`q-1`$. Mark its root and compare to the same tree plus one detached edge. The ball at the root is unchanged at every radius. The rank-$`q`$ test

```math
\exists x\bigl((\exists y\,E(x,y))\land\neg D_{q-1}(x)\bigr)
```

detects the extra live points, where $`D_j`$ denotes the distance test in (4). One could even equalize total sizes with five versus three isolates. For $`q=2`$, $`K-1=5`$. Join a new marked leaf to one leaf of the four-vertex star. A nonmarked vertex is adjacent to every other nonmarked vertex, witnessed by the centre. After adding a detached edge there is no such vertex. This uses one existential and one universal quantifier. The script checks both examples at the four indicated ranks. This optimality concerns when all live census information can be dropped. The separate degree caps in the small case are sufficient bounds.

## Formal boundary

[Radius.lean](Radius.lean) passed the pinned Lean 4.19.0 command above. It uses `Std` and the conventions of the earlier [two-name comparison](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/TwoNames.lean) and [first move](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/Lift.lean). Names below are in `LocalRadius`.

* `View.move` proves the reply with one retained name. `Form.atRoot` proves agreement for all formulas of rank at most $`k+2`$ with both names initially at their respective roots. The syntax uses a flag on the left, equality, adjacency, negation, conjunction, name exchange and binding on the right. These express the usual two-name tests, with self-adjacency false and self-equality true.
* The hypotheses are a partial correspondence covering the radius-$`k+1`$ balls and isolates after isolate truncation. It preserves the indicated layers, live status, and incidences touching radius $k$ or an isolate. For $`j\lt k`$ a live distinct nonneighbour outside radius $j$ is available for every retained point. `View.covers` in each direction requires a first reply by the correspondence or an exterior live match preserving the two existence tests in (3) and just before (3). The proof uses them only at this first stage.
* `removeCenters` proves capped subtraction and `threeDegrees` proves uniqueness of the three unknown edge indicators given the three residual degrees. The printed axiom sets were subsets of `propext`, `Quot.sound` and `Classical.choice`.

Realizing the comparison hypotheses from ball data and cardinalities, truncating isolates, the four-vertex classification, ordinary syntax translation, the counting formula, sharpness proofs and runtime bounds remain hand arguments. There is no formal proof of joint realization.
