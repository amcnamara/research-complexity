# Checking the local requirement and its adverse control

Author verification for [the repeated-label projection](local.md) at `4d579fd7cc2a31a412c7aaa531abd344ad4290df` and [the single curve lift](curve.md) at `adef9532f19f851fa312fa021ded5e21196b47c4`. The local theorem depends on [the pure-cell argument](cells-checks.md), [the pivot estimate](fiber-checks.md) and [the projection argument](segments-checks.md). The curve proof is separate. Independent review and priority remain open.

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/local.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Local.lean")
node graph/github_math.cjs "$d"/*.md
```

## Arithmetic checks

[local.py](local.py) contains two tests.

* On 33 labels use three banks of two bits, an extra bit, unequal sign counts and both constants. The word test classifies every triple using all 128 assignments and all 64 choices of bank orientations. All 349,184 classifications agree with the claimed criterion. The 78,352 occurrences on the exposed faces also give the prescribed signed projections. Distinct powers of two on the 1,042 tight atoms make every physical edge frequency positive and distinct. A segment of readings compares two different bit pairs in the first two banks with opposite coefficients. The script checks its equality on the anchor and a two-triple midpoint, its opposite signs there, and its tie on a positive mixture retaining all strict orders. This tests the geometric implications separately from any small-cost hypothesis.
* On six labels the curve test uses 20 pure prices and 31 doublings. It checks the endpoint and fractional identities and the period representatives. On each of the 190 segments the first two periods and the next switch give 5,890 exact crossings in total. The tests verify opposite strict signs, the order and ties by neighboring differences, and full span by recovering the constant, then the main array and the coordinate increments. Only these positions in each long segment are tested.

## Formal scope

[Local.lean](Local.lean) passed with warnings fatal and trust zero. The eight `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The lemmas `signs` and `kink` check the positive-average and slope arguments. The lemmas `reverse` and `segment` check the parabola reflection identities, `decreasing` and `endpoints` the strict slope comparisons, and `period` and `telescope` the first two eliminations in the annihilator of the direction span. The exposed price face, whole projection, common edge selection, pivot application, periodic coordinate indexing and genericity remain hand proofs.

## Source check

See [the lift](curve.md#1-one-parabola-with-additional-coordinates) for the proof and primary locators. For the earlier general construction see also the [conference record](https://doi.org/10.1007/978-3-642-20807-2_23). The application here keeps the extra coordinates unchanged at each reflection and counts physical changes along all pure price segments. No assertion concerning those changes is imported from either paper.

The public semantic search on reflection relations matched `arxiv:1011.3597`, and the title index matched both editions of the cyclic polytope paper. Under both the preprint and DOI identifiers, the [same snapshots](checks.md#comparisons) supplied eight S2AG citations to the reflection paper and two to the cyclic paper, without S2AG reference rows. The OpenAlex citation update of 2026-12-30 supplied twelve records for the latter. The local Crossref subset was incomplete. The later chapter version of the reflection paper was not compared line by line.
