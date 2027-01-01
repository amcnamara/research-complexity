# Checking the cubic price subdivision result

Author evidence for [the pure-cell dichotomy](cells.md) at `b7b337514f2f8791a749fa90eebc3f0a92d84481`. The result is subject to independent review.

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/cells.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cells.lean")
node graph/github_math.cjs "$d"/*.md
```

## Direct checks

[cells.py](cells.py) uses exact integer identities.

1. Three boxes with irregular integral heights gave total positive discrepancy 381. All 24,576 orders with corner choices entered the exact expectation check, including the initial connector. On a separate three-level grid for the seven corners touching fresh labels, only the three predicted parity lists met all fresh edge readings.
2. Take the distinguished tuple with coordinates zero and another tuple with coordinates one. Set height one at the latter and at one tuple in each of 65,536 disjoint boxes, zero elsewhere. The positive tuples are disjoint. Any box contains at most two, and if two occur they are opposite corners. Hence the largest absolute discrepancy is one at every step including the residual banks. Use a different even input from the height-one tuple, with its opposite as output. Every connector has zero discrepancy. The streamed test checks the equal pair frequencies and changing residuals through all 131,072 steps. It checks the chain locally, without storing all prices in this large example.
3. In a second test use three boxes and quadruple these heights. In each of three banks there are ten labels, including two free labels and two fixed labels in the remaining bank. For every coloring start with the bank reading minus twelve on monochromatic triples and zero on all other bank triples. This is a pair reading. At a step set all fixed background corners and all but the chosen output of the odd corners to their upper bounds. Pass the residual to that output. The program extends the reading using only the new edges and checks the last corner by direct evaluation. Assign a sufficiently negative value to every unused edge. All 259,840 triangle inequalities, including outside the banks, passed over the 64 colorings. Each of 512 lists from section 5 gives equality on every listed atom along with equality on the whole fixed background. Thus the corresponding upper bounds are attained at actual points. This checks a short chain with exact mixed readings. The large constant in (3) is used for arbitrary heights.
4. Uniform counts of forest disagreements through 256 edges satisfy the stated exponential bound by direct sums of binomial coefficients.

## Lean coverage

[Cells.lean](Cells.lean) passed with warnings fatal and trust zero. The twelve `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`.

* `parity` proves the alternating identity for arbitrary pair tables. `seven` and `residual` check the forced corner masses and the resulting price identity from the given fresh pair sums.
* `connector` checks the expectation correction given the mixed means. `skew_zero` checks cancellation for an antisymmetric table and `gain` the final arithmetic in (3).
* `abs_mean` controls mean absolute readings given their upper bound and signed mean. `route` checks the normalized error for a comparison to the distinguished triple, and `error` the numerical tolerance.
* `small_bad` bounds the mass of a weighted exceptional set. `union_mass` compares an arbitrary union to the target using one total error budget. `area` verifies the final area estimate.

The structure of the cell subdivision, the induction attaching the boxes, the corner distributions, the geometry of the attained supporting points, linear programming duality, the comparison lists, the construction of a forest and the application to all terms of the nonnegative rank decomposition remain hand arguments.

## Prior work and limits

At the [assigned baseline](checks.md#comparisons), [GLUE](../om-glue/simplex.md) uses simplex faces, [KERNEL](../om-kernel/triples.md#four-columns-per-triple) uses positive rectangles for exact patterns, and [the earlier wall test](../om-dense-triples/walls.md#1-keep-the-anchor-and-the-moving-triples-separate) uses one parity equality. Here all the comparisons are on the edge problem. The induction uses a chain in which adding three physical labels forces an exact restriction on **all** possible representations. The nonnegative rank estimate uses mean error and bounds the entire union of the concentrating rectangles.

The support-only comparison is [Fiorini, Kaibel, Pashkovich and Theis, section 2.4](https://arxiv.org/pdf/1111.0444#page=9), [published version](https://doi.org/10.1016/j.disc.2012.09.015). For the approximation comparison see [Kol, Moran, Shpilka and Yehudayoff, section 1.3](https://eccc.weizmann.ac.il/report/2014/046/download/), [journal](https://doi.org/10.1007/s00037-018-0176-4). Their approximation uses the maximum entrywise error. Section 6 here has only uniform mean absolute error, including when errors are arbitrarily large on some entries. Neither estimate is a premise of the hand proof.

The [earlier snapshot and citation limits](checks.md#comparisons) apply. The academic semantic searches included regular triangulations of products of simplices and approximate nonnegative rank with absolute error. The title index supplied the latter journal identifier with seven S2AG citation edges, no S2AG reference edges, no local arXiv link and incomplete Crossref coverage. The ECCC preprint was checked separately. The [former citation check](../om-dense-triples/checks.md) covered the support-only paper under both identifiers. These searches and version checks are incomplete. Priority remains open.
