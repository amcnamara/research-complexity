# Evidence and review scope for cubic edits

**Decision.** The [conditional lower bound](bound.md) applies with both allowances at two on every sufficiently large simple cubic expander. The [projection](projection.md) is unconditional given the indicated minor. It is a monotone wiring from the full deletion cube, with one certificate of the required kind on each input. The earlier degree-four proof supplied no spare edge at a cubic sum. The change here is to use a single parity tree whose entire dual mask can stay active. The projection does not make arbitrary ternary sums independently switchable.

## A failed cubic test on four vertices

Use $`K_4`$ with vertices $0,1,2,3$, charge one at vertex $1$ and coordinates ordered by neighbor. Consider the following covered word.

| Vertex | Enabled tuples |
|---|---|
| $0$ | $000,110,101$ |
| $1$ | $010,110,001$ |
| $2$ and $3$ | $000,100,011$ |

At the last three vertices the unique nonzero equation has mask $011$ with right sides $1,0,0$. The equations on the triangle contradict each other. The all-zero raw Alice word has just one forward disagreement, at vertex $1$. Zero offsets and slope one just on the triangle give a raw Bob word containing the displayed word.

In any cover, a nonzero mask at vertex $0$ would have to be $111$, requiring the edge to vertex $1$ to have mask one at that endpoint too. The row at vertex $1$ only permits masks $000,011$. Thus vertex $0$ is necessarily idle and its raw row has size eight. Five deletions there are necessary and sufficient. This word is in the downward closure **outside** $`B_2`$. It rules out budgeting a three-tuple sum whose certificate can go idle by the same padding used at a degree-two vertex. The [new construction](projection.md#the-guest-and-its-rows) uses two different kinds of triangles.

## Finite checks

Run from the repository root with Python 3.12 or later, Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the checkout's existing build.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-cubic-edits
python3 -B "$d/replay.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Cubic.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[The replay](replay.py) tries all $`2^{12}`$ sets of two-bit Bob tables on the four-vertex obstruction. Its other tests build a fixed cubic host per source, subdividing every guest edge with one to four internal vertices. They add an unused chord and a cycle of unused vertices. Degree, simplicity, the size budget, fixed incidence lists and the two input uses per source edge are checked. The code separately enumerates odd sets and odd factors and computes the components on each source word. On positives it checks the tuple of a full address assignment at every vertex. On negatives it constructs actual Bob tables for four charge patterns, testing a single charge at the pin, on a path or on the unused cycle, then all three charges together.

| Graph before deleting edges | Host vertices | Positive words | Negative words |
|---|---:|---:|---:|
| Two isolated vertices | 36 | 1 | 0 |
| Four-vertex path | 184 | 6 | 2 |
| Four-vertex star | 194 | 7 | 1 |
| $`K_4`$ | 364 | 23 | 41 |
| $`K_{3,3}`$ | 560 | 256 | 256 |
| $`K_{2,2}`$ | 238 | 9 | 7 |
| Two disjoint copies of $`K_{2,2}`$ | 498 | 207 | 49 |

All 865 inputs passed. The runs include 596 equality triangles with zero exterior mask and 23,576 internal path vertices carrying zero on their used edges. On positives 247 rises and 1,074 falls occurred. All 739,656 tested raw Bob rows had four ports and retained the required two or three. The last row also checks the OR counts. The star is a negative even with all edges present and no perfect matching. These small constructed hosts are tests of the map. They are not evidence of expansion or of hardness.

## Formal coverage

[The Lean file](Cubic.lean) uses the retained edge set as its edge type. `boundary_at` identifies the incidence map pointwise. `odd_cut_iff` proves that an odd-weight coloring constant across all those edges exists precisely when the all-ones boundary is unattainable. It specializes the dual separation argument of [the earlier formal cover](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/AffineCover.lean). This gives another proof of the source alternative, without constructing a spanning forest.

The ten finite lemmas check both triangle relations and masks, both ordered switch cases, the required nonzero masks on spare incidences, row sizes, the size of each nontrivial raw half and the charge correction identity. `table_cover` uses those counts to obtain one actual pair of table entries per edge, retaining all prescribed rows with one or two deletions. It assumes a shared slope nonzero at every vertex, row containment and sizes, and offsets with the requested boundary. It does not assume four-port raw rows.

With trust zero and warnings treated as errors, the two linear statements print `propext`, `Classical.choice` and `Quot.sound`. The finite checks print no axioms. `table_cover` prints `Quot.sound`. Constructing the routed graph, assembling compatible witnesses, finding offsets on the connected host, circuit accounting and the asymptotics are hand arguments. No upstream formal project was rebuilt. This is author verification only.

## Attribution and next test

* [Babai, Gál and Wigderson, Section 2.1.2](https://people.cs.uchicago.edu/~laci/papers/span1.pdf#page=6) compare perfect matchings to odd two-colorings. [Cavalar et al., v2, Section 3.3](https://arxiv.org/pdf/2507.16105v2#page=8) transfer a matching bound to odd factor on their distribution. Here the closed set of surplus one in the [pinned sparse separation](bound.md#the-two-external-inputs) is enough. The [earlier project examination](https://github.com/amcnamara/research-complexity/blob/105e3af99623beb955df7b8247f792a968541a40/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#where-the-comparison-starts) already noted that exact surplus condition.
* [Cruz, TR26-361, Theorem 2 and Corollary 6](https://eccc.weizmann.ac.il/report/2026/361/download/) already studies disjunctions of odd-factor tests on independent matrices. Here **deletions** encode the dual of odd factor. A disjoint union now gives the required OR on the same kind of graph. The distinction matters because odd factor itself combines by AND under disjoint union. The elimination is reproduced in [the proof](bound.md#using-all-input-words-to-remove-the-nots).
* On 27 December 2026 I checked the shared index and history at starting revision `105e3af99623beb955df7b8247f792a968541a40`, including cubic port edits, limited negations, monotone span programs, odd factors, even components and surplus. I used semantic and lexical search, direct formal source inspection, public primary texts and the offline academic graph. The latter covered S2AG CS v2 from 10 November 2026 with CS citing records from 2020, July 2026 Crossref links and arXiv updates through 25 December. Citation probes included arXiv 2507.16105, its conference DOI 10.1145/3798129.3800824, 1901.09349, 2612.00464 and DOI 10.1007/s004930050058. Some local vectors were stale, the ECCC title had no exact local academic match, and citation links were incomplete. The ECCC PDF was accessible in an indexed copy. Priority remains open.
* Independent review should try to break the projection with a degree-three color copy whose two remaining edge indicators are zero, adjacent to a deleted edge with a long subdivision. Check also the two directions of the edge switch and the use of full-cube correctness in the second case of NOT elimination. The [two premises](bound.md#the-two-external-inputs) remain external. No class-level claim is made.
