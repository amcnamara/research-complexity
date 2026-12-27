# Evidence and limits

[Result](result.md) · [Caps](caps.md) · [Decoding](arms.md) · [Growing girth](growing.md)

The [symmetry obligation](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/OBLIGATIONS.md) asks for a comparison for arbitrary inspectors. The candidate change from [the specified cubic result](https://github.com/amcnamara/research-complexity/blob/6bccf8a91ff0ad0fd379e548d16a485af53ca1d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-regular/result.md) is the ability to prescribe **any fixed lower girth bound** and still obtain both translations, with the same positive inclusive convention. The new step is to use recoverable heights and opposite size bounds on voting and nonvoting branches. In particular no rule has to count the vertices inside a branch. For growing girth a rank cutoff suffices. Neither conclusion settles whether the full inspector exists. No independent verdict on these arguments is claimed.

## Attribution and comparison

* [Dawar and Kopczyński, LMCS 13(4:6), Definition 2.3 and Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) give a linear spectrum transfer from partial injective functions to graphs of maximum degree three. Their graph formulas allow colors and general first-order syntax. Here the graph is cubic, arbitrarily large fixed girth is permitted, there are two variable names and the only predicate besides adjacency is the varying singleton. The half test ranges over the starts on one unchanged graph.
* [Alon, Ganguly and Srivastava, Lemma 2.1](https://arxiv.org/pdf/1908.03694#page=5) pair leaves of two trees, using the Erdős–Sachs switching method. In [the completion here](caps.md#a-largest-cap-at-a-fixed-height) the leaves of one tree receive two new edges each and the root retains one deficit. The argument proves existence at the entire branching upper bound with one external attachment.
* [Berkholz, Krebs and Verbitsky, v4, section 2.2](https://arxiv.org/pdf/1212.2747v4#page=3) discuss the finite-variable pebble game and restrictions on alternation. For the actual unrestricted rank comparison here see the [one-root deduction](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/locality.md#a-useful-one-root-consequence). The earlier induced subgraph construction can lower degrees. The growing result uses comparison of full graphs with all degrees three.
* [Kopczyński and Tan, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) give semilinearity of two-variable counting spectra. Ordinary satisfaction in one interpretation of the unary relation does not impose the external half test. Even the compiled positive spectra here are ultimately periodic as numerical sets. If nonempty with least element $b$, each occurring residue modulo $b$ contains its first occurrence and all subsequent values in that residue by adjoining another summand of cost $b$. This argument supplies no uniform way to find the first element or decide emptiness.
* [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) supply the model-checking endpoint. The [timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions), [square rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md), [cost comparison](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#forward-sizes-and-cost) and [reverse comparison](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#reverse-sizes-and-uniformity) are reused at the linked revisions. Their earlier verification status does not transfer to the new geometry.

I compared published program records and historical matches, semantic results, academic title matches and references and citations. Search terms covered cubic graphs, girth, graph spectra, two-variable logic, pebble comparisons and pairing trees. The historical vectors were stale, leaving lexical matching there. The partial academic sources reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and July 2026 Crossref links. Both preprint and published identifiers for the first four comparisons were checked. Indexed outgoing lists were empty, citing matches incomplete and some linked records concerned other titles. The primary texts control the comparisons above. **Priority is unresolved.**

## Formal coverage

Lean 4.19.0 checked the three new files with `import Std`. Printed axiom lists are contained in `propext`, `Classical.choice` and `Quot.sound`.

* [Budget.lean](Budget.lean) checks room for the arm codes, calibration and the saturation argument conditional on the incidence inequalities. Only `saturate` among its printed theorems uses choice.
* [Sides.lean](Sides.lean) checks survival from two arms with distinct sites and disjoint edges, survival by two edge-disjoint routes to live endpoints, and reduction of a shared cap to a shared site. Its small-side predicate excludes an injection of $V$ distinct points. It allows sides with no exits too, which also satisfy the arguments. All four printed statements use the three axioms.
* [Cutoff.lean](Cutoff.lean) checks the walk bound recurrence against the threshold, the girth inequality and restriction to finite search given agreement under those conditions. Its printed statements use only `propext` and `Quot.sound`.

I also replayed [nearest hubs](https://github.com/amcnamara/research-complexity/blob/6bccf8a91ff0ad0fd379e548d16a485af53ca1d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-regular/Geometry.lean), [comparison from ball and reserve data](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/TwoNames.lean), [coverage](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Cells.lean), [row totals](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ClosedRows.lean), [strict increase and sums](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Inclusive.lean) and [reverse ranks](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/Ranks.lean) with the same axiom ceiling. The nearest-hub argument uses residual edges and degree-three hubs, with two distances $`i,2k+1-i`$ for each site. Coverage at equality and the inclusive cost use $`C/2`$ for the half-cell parameter. The finite cardinality comparison uses [Mathlib at the tested revision](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Fintype/Card.lean#L226). Only the rank comparison in the last file is used in reverse.

The cap switches, formula expansions, correctness of the unary procedures, derivation of the path, ball and incidence hypotheses from the graphs, rule and tape interpretations, and both compilers with their resource analysis remain hand arguments.

## Finite controls

The Python checks use graph data and unary sets with memoization. They exercise the specified tests directly. They do not parse a compiled sentence or exhaust arbitrary malformed graphs.

* [Cap construction](caps.py) built both prescribed heights for every $`3\le g\le10`$, up to 16,383 vertices. It checked every final cap and girth after every step for $`g\le5`$. Some switches have two deficits at the same leaf. The small exhaustive minimum searches gave cap orders $`5,7,11`$ at girths $`3,4,5`$, respectively.
* [Arm decoder](arms.py) tested every start in nine shuffled graphs, 106,416 starts in total. The one-cell examples with returning joins and longest label used girths $`3,4,5,6`$ and heights $`3,3,4,5`$, respectively. Their sizes were $`3422,4562,13754,36770`$ with exactly half true. Five further graphs exercised label agreement, commuting and noncommuting permutations, and a defective component alongside a correct one. The predicted start-to-hub maps agreed.
* [General-height boundary](boundary.py) used $`g=4`$, $`h=7`$, and $749$ letters, the first count raising $m$ from three to four. Arms had $1055$ sites. On $98258$ vertices the recovered cell and eligible set agreed with the construction. Of $191$ sampled starts, $124$ passed as predicted, including checks at every depth of selected long caps and at both ends of the withheld range. The sample is separate from the exhaustive totals.
* [Damaged graphs](adverse.py) tested all $39918$ starts across nine inputs. An eleven-vertex long cap in place of fifteen and two seven-vertex short caps in place of five preserve every height and total order $3422$. The cell still checks, but only $1707$ starts vote. The deficit $`n-2z=8`$ persists beside an intact component. The tests also shift a label, damage just one end of its long interval, cross permutation types, join different caps illicitly and adjoin an extra cubic component.
* [Square integration](histories_girth.py) tested every start of twelve graphs, $41262$ starts at girth five for side one and $200728$ at girth four for side two. It checks digests of the [two-tape fixtures](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/integration.py) and dependencies. A correct square and two squares joined across their cuts work. Wrong initial data, absence of one or both families of cuts, a carry error or a wrong join defeat balance. One initial error in the joined pair drops $18248$ votes to $15967$. Alphabets are restricted to these fixtures and mutations. Replaying the underlying controls also exercised $4094$ single-field history changes, $32$ timers and $79872$ unary comparisons.
* [Tree comparison](growing.py) checks the positive twelve-point instance. At ranks $`2,3,4`$ it checks increasing orders $`266,1092,4102`$ with respective required girths $`9,11,13`$. Edges between fibers use fixed cyclic shifts. Translating all indices in one component by one is an automorphism, so one representative per fiber suffices. All $`14,28,14`$ representatives give the same pointed type within each example, including the two components of orders $`518,574`$ in the middle one. The type calculation records sets of colors for neighbors and distinct nonneighbors. It uses frequencies only to check presence outside the closed neighborhood. I checked this optimization against [direct refinement](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/local.py) on the small example and first large example and replayed the underlying comparison controls.

For the smaller heights in the decoder the same argument applies because a short minimum and a full long cap were exhibited. At girth six the short example subdivides one edge of the incidence graph on points and translates of $`\{0,1,3\}`$ modulo seven. The six nonzero differences are all distinct, precluding a four-cycle, and subdivision preserves the girth lower bound. The test verifies height at most four. To see minimality in any such cap, take a point at distance two from its root and step along an edge other than its predecessor edge. The second endpoint is also at distance at least two, since another route back through a root neighbor gives a short cycle. From this edge grow two levels on each side, excluding the edge. All first-level vertices have full degree since none can be the root. There are at least $`2(1+2+4)=14`$ different vertices, since any collision would give a cycle of length at most five. A cap has odd order by its degree sum. Thus fifteen is minimal.

## Replay

Use the repository root, Python 3.14 and the checked-in Lean toolchain with the sibling Mathlib package cache.

```sh
set -eo pipefail
x=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t="$x/logic-symmetry-girth"
reg="$x/logic-symmetry-regular"
deg="$x/logic-symmetry-degree"
git diff --exit-code 6bccf8a91ff0ad0fd379e548d16a485af53ca1d9 -- "$reg"
git diff --exit-code 65c92b2356fd6c203e4bb7815879cd642ee42c06 -- "$deg"
git diff --exit-code 19d696ed377e8dfcbc99e6f085cee1feb6da1e44 -- "$x/logic-synth-degree"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$x/logic-synth-orders/trace.md"
git diff --exit-code 651ce79259ccf27811277e491d95b28a2e394075 -- "$x/logic-check-balance/review.md" "$x/logic-check-balance/Ranks.lean"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in "$t/Budget" "$t/Sides" "$t/Cutoff" "$reg/Geometry" "$x/logic-synth-degree/TwoNames" "$deg/Cells" "$deg/ClosedRows" "$deg/Inclusive" "$x/logic-check-balance/Ranks"
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$f.lean"
  done
)
for f in caps arms boundary adverse histories_girth growing
do
  python3 -B "$t/$f.py"
done
python3 -B "$x/logic-synth-degree/local.py"
for f in squares histories paths
do
  python3 -B "$deg/$f.py"
done
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

## Next decision

Independently test the translation lemma on malformed graphs, particularly a shared site on a connection whose far hub is only weak, a return to the same hub, and an apparent cap sharing vertices with another cell. Reopen the encoding if disjointness fails, if an intended eligible start cannot find its cell, or if an equal-size change defeats the four nonnegative bounds.

A separate successor is to require **bipartite** cubic graphs with fixed girth and the same uncolored start test. A cap with exactly one exit would have internal degree sums $`3u-1`$ and $3v$ on the two parts, for part sizes $`u,v`$. These cannot be equal. Thus the present branch construction fails at its first attachment. Can two attachments on opposite parts recover the direction and still certify disjointness? No claim for this variant is made.
