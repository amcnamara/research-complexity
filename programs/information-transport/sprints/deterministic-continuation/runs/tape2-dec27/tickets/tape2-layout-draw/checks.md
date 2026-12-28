# What was checked

## Dependencies

The proof takes the [simultaneous surviving set](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/law.md#remove-words-by-absolute-counts) before its deterministic last step. It uses the [parent synthesis bound](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md) for arbitrary nonempty block sets, an essential point because a local visit can depend on all the bits of its physical block. The [density review](https://github.com/amcnamara/research-complexity/blob/a0259ba59ffe8203729249173c44ef17bbaebc62/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-density/review.md) covers the earlier two-run statements. The retuning and the present sparse selection have no independent verdict here.

I reran the parent checks for 262,938 prefix cases, 2,268 local replays including 972 new mixtures and 6,561 interval families. Omitting tag matching in the earlier replay changes 240 tests. I verified the eight parent Lean lemmas and the separate [projection and assembly lemmas](https://github.com/amcnamara/research-complexity/blob/46519fb13419f5ab9ae49c0b35bc353bf615cdfa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-intervals/Visits.lean). These checks protect parts of the dependencies. They do not independently establish their machine-level hypotheses.

## New coverage

| File | Verified claim | Remaining hand argument |
|---|---|---|
| [Sampling.lean](Sampling.lean) | Specified-column hit count, tail and simultaneous choice of one representative per column | Sizes and number of the tape tests |
| [Projection.lean](Projection.lean) | More than a prescribed multiplicity on every pattern of one projection and the square bound for a splice with saved boundary cells | Distribution of matchings, half determination on the chosen cube and logarithmic estimates |
| [Collision.lean](Collision.lean) | Many disjoint bounded-occurrence tests, deletion of their forced bits and the final incidence inequality | Literal interpretation on each overlap, correction of exceptional sites and passage to actual menu groups |
| [pairs.py](pairs.py), [overlap.py](overlap.py), [prices.py](prices.py) | [Paired boxes](pairs.md#checks), [disagreements and windows](menus.md#charge-each-failure-once), [weighted laws and schedules](prices.md#finite-controls) | Finite tests of abstract labels only |

[formal.py](formal.py) verifies the pinned dependencies, including Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, with the same setup as the parent. All eight new results passed in Lean 4.19.0 at trust zero, warnings as errors. Each reports `propext`, `Classical.choice` and `Quot.sound`. The proof of the projection guarantee uses [Mathlib's shattering lemma](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Combinatorics/SetFamily/Shatter.lean#L109-L111).

```sh
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$r/tickets/tape2-layout-draw
for name in pairs overlap prices formal; do
  python3 -B "$d/$name.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs

rev=89772603867c01d1f7b72777ef8f41945cdb37b4
b=$r/tickets/tape2-layout-pool
git diff --exit-code "$rev" -- "$b" && python3 -B "$b/formal.py"
for name in pieces menus seams; do
  git show "$rev:$b/$name.py" | python3 -B - || exit 1
done
git show "46519fb13419f5ab9ae49c0b35bc353bf615cdfa:$r/tickets/tape2-check-intervals/Visits.lean" |
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true --stdin)
```

## Closest comparisons and priority

[Hennie, Theorem 1](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf#page=6) gives the local crossing-sequence replacement principle. [Thistlethwaite's simultaneous windows](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L143) and [Khanukov's splicing lemma](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L87-L109) count mixtures accepted from local records. Here each record obtained from a qualifying failure forces a **rejecting** product. The new counting step shares one description of strip symbols across many such records, even with unboundedly much earlier work and no bound on the location of a late cut.

[Lipton and Young, Theorem 2 and Section 5](https://arxiv.org/pdf/cs/0205035#page=3) sample a multiset to approximate finite game payoffs and study small hard input sets. [Dvir and Lovett, introduction](https://arxiv.org/pdf/1110.5696#page=1) describe the bounded intersections of a random set with affine subspaces. Controlling intersections by a union bound is classical. Here the unknown opponent specifies an entire input-dependent rule. The proof must first exhibit a finite family of sufficiently small sets for which **one** set covers many hits of that rule. The sample uses disjoint columns of negatives that have already retained the earlier costs.

[Sauer's projection bound](https://doi.org/10.1016/0097-3165%2872%2990019-2) and [Pajor's cardinality formulation](https://www.cs.ubc.ca/~will/516/notes/lec20.pdf#page=2) yield the projection step after deleting one thin fiber per prospective label set. Multiplicity is an established variant. [Ordentlich and Shayevitz, Section 2.2, Lemma 2](https://arxiv.org/pdf/1412.8415#page=5) and [their adder-channel paper, Lemma 2](https://arxiv.org/pdf/1412.8670#page=2) study shattering in which every pattern must occur at least a prescribed number of times. Their bounds use compression and counts on the individual levels. The coarser elementary deletion bound suffices for the present parameters. The application requires the projected labels to coexist with small intersections against the tape tests. No claim of a new general shattering or sampling theorem is made.

I searched the program, historical and paper indexes for sparse support, strategies, late cut representations, sampling and evasive sets, then checked primary sources and citation links. The local history had stale vectors, with lexical results available. The historical [sparse-sample check](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/STATE.md#L7097) prices a finite family of exterior words on a different problem. It does not give a family of tests for these cut rules.

The S2AG CS v2 snapshot of 2026-11-10 has citing years from 2020, with July 2026 Crossref mapping and arXiv data through December 25. The index showed 34 citing records for Lipton and Young, 297 for Sauer, 31 for Hennie, 3 for the multiset paper and 7 for the adder-channel paper. It returned no outgoing references for these records. Preprint and DOI queries identified the same records where paired. Neither [the Dvir–Lovett proceedings identifier](https://doi.org/10.1145/2213977.2214010) nor the preprint yielded a local corpus ID. A mined DOI pointing to an unrelated work was excluded. The local citation coverage is partial. Priority of the tape result remains open.
