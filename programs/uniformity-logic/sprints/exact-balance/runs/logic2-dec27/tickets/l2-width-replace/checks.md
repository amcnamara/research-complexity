# Scope, prior constructions and checks

WIDTH · [finite proof](proof.md) · [separate statistics consequence](statistics.md) · [sprint](../../../../SPRINT.md)

## Pentagons first

The initial prediction was that pairing patches in a cubic girth-five graph with every edge in a pentagon and the **same two-pentagon view at every vertex** would allow replacement at bounded width. The proposed test class is empty. At a vertex with exactly two pentagons the edge multiplicities are $`1,1,2`$, since each incident edge must be used. Each of those two cycles passes through one single and one double edge there. A pentagon consisting only of such vertices would have alternating multiplicities around an odd cycle. In fact, if $`n_j`$ counts vertices on $j$ pentagons, each pentagon contains at most four vertices counted by $`n_2`$ and at least one counted by some $`n_j`$ for $`j\ge3`$. Therefore $`n_2\le 2\sum_{j\ge3}j n_j`$.

For a nonvacuous test consider the [MathOverflow question](https://mathoverflow.net/questions/487299/cubic-graphs-of-girth-5-with-every-edge-in-a-5-cycle), specifically [Florian Lehner's first gadget](https://mathoverflow.net/a/487526) and [Joseph Malkevitch's plane construction](https://mathoverflow.net/a/487751). Here is the common incidence pattern, taking a finite simple cubic source on $m$ vertices. Make a hub and three corners per vertex, one corner for each pair of incident source edges. Join the hub to its corners. Make two middle vertices joined to each other per source edge. At either endpoint attach its two corners containing this edge bijectively to these two middle vertices. Twists are allowed. In the plane construction the corners come from the face incidences and the matched middle vertices split the hexagon along the source edge.

This gives a simple cubic graph of order $`7m`$. Exactly $`3m`$ pentagons occur and there are no shorter cycles.

* A cycle of length at most five using a hub traverses two of its corners. It cannot use a second hub, as the two pairs of corners would already give six vertices with the hubs. To join its two corners within three more steps requires the matched middle vertices of their unique common edge.
* Without a hub, consecutive corners along a cycle are separated by one or two middle vertices. Three corners require length at least six. A lone corner would have to attach twice to one source edge. Two corners would have to share two distinct source edges, impossible at a common hub and also at distinct hubs by simplicity of the source.

A hub lies on three pentagons, each corner on two sharing its spoke, and each middle vertex on two sharing the middle pair. Every edge is covered. In particular the plane example has three pentagons at a hub. Having two through a vertex cannot mean exactly two everywhere.

The cubic girth-five ball has three binary branches and the only further edges are on the frontier, one per pentagon through the centre. At a hub these are disjoint with one joining each pair of branches. Elsewhere they are disjoint and both meet one common branch, with the other ends in the other two branches. Each description gives a single isomorphism type. The counts are $`m,6m`$ for every source and twist. Since every even $`m\ge4`$ is a sum of fours and sixes, replace the source by copies of $`K_4`$ and $`K_{3,3}`$. This alone gives a component bound of 42 for this family. The posts supply constructions. The two-type calculation and identical-size substitution are the tests here.

## Where direct gluing can fail

For mixed cycles one can make every edge of an arbitrarily long shortest path double if one counts **all** short cycles. Use vertices $`x_i,y_i`$ for $`0\le i\le3k`$, with edges along the $x$ path, all rungs $`x_i y_i`$ and the second path in successive segments

```math
y_{3j},y_{3j+2},y_{3j+1},y_{3j+3}
\qquad (0\le j\lt k).
```

Position along each path is a function changing by at most one per edge. Hence the first path is shortest. In one segment, dropping the offset $`3j`$, the square on the two interior rungs and the following four pentagons cover every edge at least twice.

```math
\begin{aligned}
&x_0 x_1 x_2 y_2 y_0,\qquad x_0 x_1 y_1 y_2 y_0,\\[0pt]
&x_3 x_2 x_1 y_1 y_3,\qquad x_3 x_2 y_2 y_1 y_3 .
\end{aligned}
```

The first two pentagons share the path $`y_2 y_0 x_0 x_1`$. Keeping the square and one of those pentagons accounts for the other by path cancellation. This is why the selection step in Section 2 matters.

The separate gluing test is a pair of frozen disjoint triangles. A new bridge between them lies on no simple cycle, yet going round one triangle, crossing, going round the other and returning gives a cyclically reduced closed walk of length eight containing the bridge. This defeats an argument that only bounded simple cycles matter on the **contracted** graph, where an original five-step walk can have a much longer trace. The temporary clique in Section 3 forbids the bridge and its short subdivisions. This is a test of the intermediate invariant. It makes no assertion that those triangles must arise as the blocks of a counterexample to the theorem.

## Executable scope

Run from the repository root with Python 3.12 or later and the pinned Lean toolchain. Only the Lean distribution is needed for this file.

```sh
p=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace
python3 -B "$p/rail.py"
python3 -B "$p/replay.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$p/Path.lean")
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

[Path.lean](Path.lean) checks `DoublePath.contradiction`. Its $`y(i)`$ denotes the proof's $`y_{i+1}`$, and `A i` is $`A_{i+2}`$. The explicit premises `Data` give off-path symmetry, distance exclusions, the two available off-path incidences, uniqueness of a path attachment when both are used, and the cycle constraints at an absent span. In `Return`, equality allows a triangle. Otherwise one leaves the centre's side neighbour along an edge avoiding the forbidden third common edge, reaching the target side neighbour within at most one more step. The Lean proof derives the four forced edges, propagation and the three spans giving a shortcut. The last premise excludes precisely that shortcut. Lean 4.19.0 with warnings as errors reports `[propext, Classical.choice, Quot.sound]` from `#print axioms`. Translation from the graph, selection, projection, matching, closure, and the statistics consequence are hand arguments.

[rail.py](rail.py) enumerates prefixes of the side neighbours, permitting coincidences and fresh intermediate vertices. As each four successive attachments become known it tries pairs of covering cycles through the middle edge, testing common paths of length three only **within** that pair. Two fresh intermediates for two single-edge bypasses need no trial, since they necessarily share the forbidden three-edge path. Forgetting earlier cycle choices relaxes the constraints. Numbers of surviving states for prefix lengths one through nine were $`1,2,5,27,55,35,14,4,0`$. The hand proof uses ten internal vertices and seven tested edges and needs no enumeration.

[replay.py](replay.py) selects and peels to stability, contracts the remaining components, checks reverse instructions and reduces all original short cycles as words of actual directed edges. From three disjoint copies it then re-pairs base edges by shifts on three sheets and separately by two noncommuting transpositions chosen according to edge endpoints. It restores projected edges in traversal order. For every centre it checks that projection from the resulting graph onto the original graph is bijective on the two-ball, with all induced edges and ambient degrees preserved. Extra labels can be taken to be the projected vertex names.

| Input | Graphs | Short cycles | Omitted | Balls across both re-pairings | Larger maximum component, shift / transpositions |
|---|---:|---:|---:|---:|---:|
| All labelled simple subcubic graphs of orders one through six | 12,911 | 23,429 | 4,080 | 459,198 | 27 / 36 |
| Crossed strips, $`k=1,2,5,20,80`$ | 5 | 540 | 216 | 3,948 | 0 / 0 |
| Twisted pentagon constructions | 581 | 10,104 | 0 | 141,456 | 561 / 581 |

The last row covers all twists on $`K_4,K_{3,3}`$ and five choices on the cube. Enumerating the 48 branch symmetries gives just two frontier masks, 40 and 1104 in the code's encoding. In cases where the lift increased maximum component size, returning to the three disjoint copies strictly decreases it while preserving the histogram. These tests exercise the projection and restoration on covers. They do not implement arbitrary atom matching or check the enormous uniform bound.

## Comparison and limits

* [REALIZE, assembly at fda63f108](https://github.com/amcnamara/research-complexity/blob/fda63f108146d58972ecd70d0e871322379d5183/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/assembly.md) gives the distance switch and an effective result conditional on bounded width of the edges on short cycles at general radius. Here the radius-two reduction changes edges on the short cycles themselves. The [LOCAL rule at ffd4e12cc](https://github.com/amcnamara/research-complexity/blob/ffd4e12cc5978e57a0695355a13ec0215f432408/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local/radius.md) only needs outer degrees and the inner incidences for rank three, together with the capped global counts. The [earlier whole-witness lower bound](https://github.com/amcnamara/research-complexity/blob/21b77c3a5362ad35f802899a0f1146e198ebd0e8/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width/rows.md) uses a different, specific sentence. Here we preserve every radius-two statistic, with no assertion that it determines the score of that sentence.
* [Fichtenberger, Peng and Sohler, Lemma 8](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.786) already preserve every disc at its centre while reducing a cut or bounding that cut, under a girth hypothesis and comparison of the two sides' frequencies. Their small-graph objective is approximation. The new candidate handles short cycles, exact multiplicities and identical size. [Rozantsev, Theorem 1.2.4](https://arxiv.org/pdf/2012.03938#page=7) treats the support question with degree and radius as inputs.
* [Bordenave and Coste, Theorem 3](https://arxiv.org/pdf/1712.03520#page=4), [journal record](https://doi.org/10.1016/j.jctb.2019.02.001), characterize prescribed universal-cover neighbourhoods. The view used here has that flavour. It requires the separate walk comparison to recover identifications and frontier edges. [Esselstein and Winkler, Section 3, Lemma 3.4 and following construction](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r161/pdf/#page=13) use a shift construction with a prime number of copies. Such multiplication would lose the target size.
* [Bordenave and Caputo, preprint v2, Theorem 4.5](https://arxiv.org/pdf/1308.5725v2#page=21) concerns a configuration model with bounded incidence matrices and a limiting empirical law. Weak convergence alone would not justify repairing every small class here. In one colour, three vertices of degree two and the rest isolated have limiting degree law concentrated at zero. Every simple realization contains a triangle. The proof preserves small classes verbatim and keeps new short paths away from pairs of their endpoints. It uses no probabilistic assertion or verdict on the [journal version](https://doi.org/10.1007/s00440-014-0590-8).
* [The local-statistics comparison](statistics.md) gives the fixed-parameter implication for [Lyons, Terlov and Vidnyánszky](https://arxiv.org/pdf/2505.06215v3#page=8) and compares [Harangi's triangle and square result](https://doi.org/10.1007/s00493-013-2907-0). That implication uses mass transport beyond the finite theorem and merits a separate review.

On 27 December 2026 I searched the shared program and semantic paper indices, the offline title and citation graph and the web for cubic pentagons, short-cycle coverage, neighbourhood realization, disc frequencies, bounded-degree local structure and graphing statistics. I checked both citation directions under the above graph-realization and local-statistics DOIs and corresponding arXiv identifiers where found, including `1111.6007`, `1308.5725`, `1712.03520`, `2012.03938` and `2505.06215`. The shared snapshots cover S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv batch 316 with updates through 25 December, Crossref links from July and selected OpenAlex updates. Many references or citations are missing, including no resolved S2AG corpus ID for the regularity paper. Preprint theorem numbering and corrections in other editions have not all been reconciled. Priority is open. The experimental and formal checks are by the owner.
