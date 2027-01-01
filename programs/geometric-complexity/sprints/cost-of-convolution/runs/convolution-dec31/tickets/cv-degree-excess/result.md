# Excess two defeats a bound from separate flags

**Decision on transfer.** The ratio of degree width to local flag width is unbounded already at **two** extra inequalities, with every marked row a genuine facet. Thus even $`O(1+t)`$ is false for a supplied lift with $`a\le\mathrm{xc}(Q)+t`$. For additions to the specific minimum lift below the transition at two is sharp. The universal question at **zero** excess remains open.

For each $`k\ge2`$ take $`q=3k+4`$. The [two-row example](two.md) has a visible description at $`2q`$ rows and a signed switch lower certificate for that budget. Keep the same negative body $Q$, take $`C=Q`$, $`R=2Q`$ and charge $`2q`$ rows for the positive side. Work with exact real affine descriptions, free equations, all signed real objectives and all ties. The threshold tests are on bounded representatives with **all** eligible intersections over one fixed field. The ordinary row lower certificates allow unbounded fibers. No randomness or error is used.

* [At the direct budget](one.md) the identity has all widths one. A second lift at the same budget has all widths $`k+1`$.
* Intersect that second lift with any single additional halfspace preserving the image. The ratio is still one. A short cover would force its new row tight over the relative interior of one special facet. This either demands an impossible affine selection of a table entry or exposes the entire inverse facet at the coverage width.
* Add the two specified inequalities instead. At total cost $`4q+2`$, coverage and all local flags occur at width two, while degree first appears at $`k+1`$. The two lifts of parts of the special facet cannot carry its class. This argument tests the actual union by a deformation off a point.
* The [ridge example](excess.md) gives widths $`2,3,k+1`$ for coverage, flags and degree by separating the two sides of a ridge. Its excess lies between four and eight.
* The [cube, polar and chain comparisons](controls.md) show where the same test instead gives ratio one at a tight budget. The polar calculation covers **every** bounded minimum lift of the ordinary cross-polytope, despite its inexpensive simplex facets.

These are author arguments. The counterexample rules out passing from local flags to a degree witness at bounded multiplicative loss under even a fixed small additive allowance. On the same control there are cheaper descriptions and full redesign even permits a negative point with the positive body $C$. A lower bound for the unrestricted problem would still have to force a high joint price after both lifts and both bodies can change. In particular the one-cut theorem concerns a fixed system of equations and rows and does not quantify over arbitrary relifts at that budget. No all-large-size improvement over the [reviewed floor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) of order $`D\log D`$ at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` or reviewed transfer toward excluding every polynomial follows.

## Verification

From the repository root use the sibling Mathlib build and the pinned Lean 4.19.0 toolchain.

```sh
s=programs/geometric-complexity/sprints/cost-of-convolution
d="$s/runs/convolution-dec31/tickets/cv-degree-excess"
python3 -B "$d/switch.py"
python3 -B "$d/replay.py"
python3 -B "$s/controls.py"
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Switch.lean Excess.lean
do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$d/$file"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

**Finite tests.** [switch.py](switch.py) checks feasibility, the designated positives and 21,074 pairs of cross entries for $`k=2,3,5,10,30`$. It checks the table endpoints and 14,924 perturbations at selected points for the first four sizes. [replay.py](replay.py) checks 128 single-row facet witnesses and 18,127 patch perturbations in the ridge control for $`k=3,4,6,10`$. It checks the polar sign identities and 15,440 shorter lists for $`2\le q\le7`$ and all pairing counts up to relabeling. The [sprint controls](../../../../controls.py) passed the 2,166 planar and 1,125 interval and hidden cube comparisons and the direction counts. Those address the sprint background only.

**Formal coverage.** [Switch.lean](Switch.lean) proves the price for a nonnegative factorization satisfying the signed cross-zero rules and diagonal positivity. It also proves feasibility on the two halves and the affine-selection contradiction. [Excess.lean](Excess.lean) proves a cell inequality, the missing-cell count, two perturbation lemmas, the sign of the chart displacement and the affine decomposition with its absolute-value bound for a two-sign table. All nine declarations report `propext`, `Classical.choice` and `Quot.sound` only. Feasibility for the general switch family, the application of affine duality, the link from these lemmas to the full lists, the covering and topological arguments, the general one-row proof and the equality classifications use hand reasoning. No independent review is implied.

## Attribution and search scope

The [prior square test](../cv-flag-degree/proof.md) at `679ccd9ee5112a660f5ec088d2748419fdf56eff` had a growing excess. The [forward flag test](../cv-cohomology/flags.md) at `9cf0960e80673312176e19eb4d8f5050a5e858ec` uses [Bauer et al., v6, Theorem 3.1](https://arxiv.org/pdf/2203.03571v6#page=18) for a finite cover by closed convex faces. The natural comparison via the blowup is [Theorem 3.9](https://arxiv.org/pdf/2203.03571v6#page=23). These support the forward implication. Here a section and an explicit map missing a point suffice for the degree calculations. Neither the [cohomology proposal](../../../../TRANSFER.md#d-separate-proposal-on-the-full-cohomology) nor an inversion theorem is required.

The [published optimal lifts](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/optimal.md) and [rigidity calculation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/rigidity.md) at `f4d450b968727d3f48567df007f1b3cee700d2ac` price joint directions. Their methods of switching signs and saturating rectangles are prior inputs. [Fiorini et al., v2, Proposition 5.9](https://arxiv.org/pdf/1111.0444v2#page=19) gives the combinatorial cube budget, with the [second proof](https://arxiv.org/pdf/1111.0444v2#page=21) giving the literal capacity. The two-row price is proved by the particular switch table here. It does not rely on product additivity.

I used the [sprint review](../../../../LITERATURE.md) and [search record](../../../../SEARCH.md), searched the published semantic index for coupled minimum lifts and the historical index for polar projections, and checked the primary arXiv editions above. I queried the academic index on minimum and simple extensions and polytopes, and both directions of the citation links for arXiv 1111.0444 and 2203.03571 and DOIs [10.1016/j.disc.2012.09.015](https://doi.org/10.1016/j.disc.2012.09.015) and [10.1016/j.exmath.2023.04.005](https://doi.org/10.1016/j.exmath.2023.04.005). The arXiv metadata extends to 29 December 2026, CS S2AG to 10 November, Crossref links to July and the cached OpenAlex nerve references to 30 December. The historical index reported a stale snapshot. One broad academic full-text query failed and was retried as a title query. The CS index lacks a nerve match. Live checks for minimum extensions, polar rigidity and corrections were selective. Journal versions and possible errata are not exhaustively reconciled. Priority is open.
