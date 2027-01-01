# Verification of the square counterexamples

[The proof](proof.md) is an author result under the transfer obligation. The relevant increase is the price of carrying a homology class on a supplied lift, measured in marked rows per cover member. It remains possible to realize every local flag at much shorter length. The same square admits bounded lifts within four negative rows with no gap. Reopening the proposed transfer would require a hypothesis that forces a cost across changes of presentation.

## Replay

Run from the repository root with the pinned Lean 4.19.0 and the sibling Mathlib build.

```sh
s=programs/geometric-complexity/sprints/cost-of-convolution
d="$s/runs/convolution-dec31/tickets/cv-flag-degree"
python3 -B "$d/check.py"
python3 -B "$s/controls.py"
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$d/Layers.lean"
node graph/github_math.cjs "$d/proof.md" "$d/checks.md"
```

**Finite evidence.** [The square checks](check.py) use the ten supplied vertices of the pyramid times an interval in quarter units. The zero set of simultaneous nonnegative affine slacks is the convex hull of the vertices where they vanish. Its nonempty image lies in the boundary precisely when the projected vertices lie on one side. This justifies the vertex test, including intersections projecting onto a vertex.

* Both layer choices were checked for $`L\in\{3,6\}`$ and $`m\in\{1,2,3,4\}`$, giving 16 controls, with the row counts and strict slack witnesses of the proof.
* The script groups all physical sublists by the blocks they complete. An incomplete block of size $n$ contributes $`2^n-1`$ choices. Across 81,920 patterns the test checks this partition count and, for every pattern attainable below $`(L+1)m`$, checks the classification on each nonempty projected face. It also checks the center coordinates in the unmarked cases, the prescribed lifted segments and the four full inverse sides at the claimed degree width.
* All 128 directed flags have the specified certificates. For the lower test the script checks 227,120 ordered pairs from the complete list of eligible members strictly below the predicted local width. None has a singleton image of its intersection. At zero spare rows two identical lists are also allowed in that test.
* The separate [sprint controls](../../../../controls.py) passed 2,166 planar comparisons and 1,125 interval and hidden cube comparisons, as well as the direction count assertions. Those tests concern incidence and row controls in the brief. They give no homology assertion here.

**Lean coverage.** [Layers.lean](Layers.lean) proves the existence of nonnegative parts respecting a list precisely under the complete-block equations (`forget_parts`). In the resulting face description, `short_center` proves the center alternative given base and upper block sizes and disjointness, and `forced_edge` proves the layer, edge and height equalities for a completed mark. Given two lists sharing a block of size $`2m`$ that jointly contain a further disjoint block of size at least $m$, `shared_price` proves the lower bound $`2m+\lceil m/2\rceil`$. All four declarations report only `propext`, `Classical.choice` and `Quot.sound`. No part of the homology calculation is inferred from the finite counts or from Lean. The interpretation of the rows, facet and topological arguments, flag witnesses, relifting comparison and general threshold bounds are hand proofs.

## Source comparison and limits

The [sprint literature](../../../../LITERATURE.md), [search record](../../../../SEARCH.md) and [section D](../../../../TRANSFER.md#d-separate-proposal-on-the-full-cohomology) discuss the removed set of a closed section at a parameter. Here the family consists of boundary-mapping faces in the negative lift itself. The comparison with selected exterior windows is in [the published flag proof](../cv-cohomology/flags.md) at `9cf0960e80673312176e19eb4d8f5050a5e858ec`. No sheaf inversion is required to verify either square.

* [Bauer et al., v6, Theorem 3.1](https://arxiv.org/pdf/2203.03571v6#page=18) concerns the actual interpolated map for finite closed convex covers. [Theorem 3.9](https://arxiv.org/pdf/2203.03571v6#page=23) instead supplies two natural equivalences via the blowup. Neither turns separate preimages of target simplices into a cycle.
* [Bahri, Bendersky, Cohen and Gitler, v5, Definition 2.1 and Construction 2.2](https://arxiv.org/pdf/1011.0094v5#page=5) give the combinatorics of expanding minimal nonfaces by blocks. [Ayzenberg, v1, Lemma 7.5](https://arxiv.org/pdf/1301.4459v1#page=17) treats induced subcomplexes under composition. The split operation is established. The proof here tracks the projected faces and the completion of an additional block across **two** eligible lists. A nerve without its projection does not capture these tests.
* [Fiorini et al., v2, p. 2](https://arxiv.org/pdf/1111.0444v2#page=2) justify using bounded representatives for the row budget. This statement concerns possible representations of the same body. It makes no assertion of invariance of the flag width.

I checked the primary arXiv texts and version histories. I searched the published semantic index for nested projection flags and nerves, the historical index for wedge and flag arguments, and the academic views for functorial nerves, simplicial wedges and projected polytopes. I queried both citation directions for arXiv 2203.03571, 1011.0094, 1301.4459 and 1111.0444 and the journal identifiers [10.1016/j.exmath.2023.04.005](https://doi.org/10.1016/j.exmath.2023.04.005), [10.4310/HHA.2015.v17.n2.a8](https://doi.org/10.4310/HHA.2015.v17.n2.a8), [10.1090/S0077-1554-2014-00224-7](https://doi.org/10.1090/S0077-1554-2014-00224-7) and [10.1016/j.disc.2012.09.015](https://doi.org/10.1016/j.disc.2012.09.015). The arXiv metadata runs through 29 December 2026, S2AG CS through 10 November and Crossref links through July. Several seeds have no S2AG match and the historical graph reported a stale snapshot. Live searches for projection flags, wedges, boundary degree and nerve corrections were selective. I have not reconciled every journal edition or ruled out corrections or prior examples. No priority or independent verification is claimed.
