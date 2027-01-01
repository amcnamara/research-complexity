# Scope of the two contact tests

DENSE · [faces](../../../../../../OBLIGATIONS.md). Author checks of [the matching order](order.md) at `37f4a0afedd2190029484b7002cc9466ee719371` and [the group projection](groups.md) at `22d76a9a84a697c5fa821adff80bc3fd82df013d`. Independent review pending. Both examples have a cubic contact count without their anchor conditions.

## Replay

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, use

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cover.lean")
node graph/github_math.cjs "$d"/*.md
```

### Finite evidence

[check.py](check.py) uses integer masses and exact fractions.

* The labeling test takes the sorted multisets of six to eight labels on all signs of three bits and the two constants with every bit represented, plus three ordered examples. Among 5,046 cases, 3,638 had a nonempty tight list. At the uniform laws every best selection passed the gap test and grouped exactly as claimed. There were 1,860,800 word and triple tests. Using successive integer masses on the displayed copies, 19,536 projected patterns gave exactly the predicted signed bit pairs. Backgrounds included single tight triples with integer mass $`10^{90}`$ against a first moving atom of mass one.
* The two adverse examples used three to seven free bits. All 280 signed patterns in each family passed, including both weak orders on the raw and projected readings. Each displacement changed four atom weights and four edge frequencies with no single frequency change. In the heavy-pair test the relative weight of the outside law is $`1/(100N+1)`$, a slightly smaller version of the proof's choice.
* All 3,412 selector maps on two through five inputs gave permutation keys satisfying the rank constraints. On four, six and eight inputs binary stars with high indegrees were mixed with self choices and an odd cycle at two rational scales. The 60 selectors passed the key energy and adjacent data checks including 41,160 coordinate comparisons. The small networks used insertion. These convex mixtures test feasible fractional points. The uniform exclusion of wrong fractional winners uses the proof of [section 3](groups.md#3-a-margin-for-every-fractional-preimage).

### Formal evidence

[Cover.lean](Cover.lean) passed with warnings fatal and trust zero. The eleven `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`.

* `fixed_term`, `flip` and `swap` justify using one signed order from a decomposition for all contacts. `nested` proves the support inclusion under this order even with zeros. `lift_inclusion` checks passage to a common image of the index sets.
* `cancel` checks the contribution of opposite signs. `signed_average` and `odd_walk` bound the error of the signed projection given its path bounds.
* `query_error`, `adjacency` and `repair_gain` control the key estimate, the row error from the sorted interval and the strict gain after the two-sided repair.

The existence of the network, the composition of the lift, the induction over its wires, the component argument, the assignment of the bit pairs and the asymptotic bounds remain hand arguments or the cited external results.

## Comparisons

The run baseline is `3f3376a4f86bde944fa91a25a657cf7ba607685d`. [CHECK](../om-check-edges/review.md) confirmed the edge reduction and the two subdivision tests. Its verdict did not cover [the matrix projection](../om-dense-triples/projection.md). That model used independent intervals for pair responses. Here every signed order matters, and the group projection allows arbitrarily many copies to cite the same source vector. [KERNEL](../om-kernel/triples.md) at `9d84989ccc4c1601f8964398bae3daea0d3bc1ea` charges four patterns per triple by positive rectangles when the common point exists. [GLUE](../om-glue/simplex.md) at `0b7b03bba379b7e3130f2d892a0ab4c81aab90ad` allows new vertices of the price cells. The present test directly counts contacts at the same actual point, even when the supporting laws are unrelated.

The external size input is the [Ajtai–Komlós–Szemerédi network bound](https://doi.org/10.1007/BF02579338) as applied by [Goemans, Theorem 3 and the following paragraph](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), [journal](https://doi.org/10.1007/s10107-014-0757-1). The permutation formulation supplies the level hull. The additional selector and flag constraints and their error bounds are given above. The program semantic search on opposite matching faces and pair frequencies led to the earlier projection. Searches on sorting, permutation lifts, triangle cones and matching relaxations included the historical index, which reported staleness, and the academic graph. The S2AG CS v2 snapshot of 2026-11-10 reported five and 35 citations respectively but no reference rows for the two network papers. The July 2026 Crossref subset supplied two references for Goemans, and the arXiv 316 updates were through 2026-12-29. See [the earlier comparison](../om-dense-triples/projection-checks.md#provenance-and-limit) at `e600d06310748187831d1aab01fa86769a39f6b5` for title and version gaps. Priority remains open.
