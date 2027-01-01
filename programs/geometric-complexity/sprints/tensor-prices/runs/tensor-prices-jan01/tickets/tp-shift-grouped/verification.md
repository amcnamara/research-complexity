# Verification of the grouped square tests

**Author checks only.** The [prior comparison](comparison.md) distinguishes the earlier independent review from the present results. The new counting, asymptotic and application claims remain mathematical arguments awaiting review.

## Lean scope

The replay used Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and trust zero. All eleven `#print axioms` lists contained exactly `propext`, `Classical.choice` and `Quot.sound`.

| File | Checked implication |
|---|---|
| [Slice.lean](Slice.lean) | `Slice.separate` proves the two orientations of the span test (5) under the indicated same-word inequalities and negative diagonal. |
| [Probe.lean](Probe.lean) | `Probe.grouped` distributes the signed contraction over arbitrary grouped labels and extracts absolute-value factors when every product has the required sign. `Probe.zero_diagonal` preserves the other list's zero diagonal. `Probe.fiber` verifies the sign given the two parity coefficients. |
| [Projection.lean](Projection.lean) | `Projected.tangent` proves the maximal-rank image inclusion. `Projected.common` gives one family of test columns and the common image subspace, including the bound on its dimension. |
| [Repair.lean](Repair.lean) | `Repair.propagate` extends an equality of old and replacement dot products to the paired row span. `Repair.groups` checks membership for genuine rows and the strict contradiction for the sum over arbitrary finite groups. `Repair.diagonal` checks the scalar sign in the projected test (17). |
| [Perturbation.lean](Perturbation.lean) | `TwoSided.leading` checks persistence of a common image vector for a continuous path of maps attaining maximal rank at zero. `TwoSided.intersection` proves the containment in (36) by changing both tests together, assuming maximum image dimension and a proper image. |

The cost of recording tests, Gram determinant and minor counts, bounds for exceptional labelings, Fourier identities, cone separation, lifting and deletion arguments, and application of the two-sided lemma to the three flattenings are outside these formal checks. The common-shift transport, inequality (45) and growth estimates here are hand proofs. The [six-list Lean proof](../tp-check-threshold/Six.lean) belongs to the earlier result. Its presence does not certify the new applications.

## Exact controls

* [checks.py](checks.py) checks the digest of [stress.py](../tp-check-threshold/stress.py) at `678715040a851cfff7cc8f6796e3372d3c14a29f`. Its first test reuses that implementation of the six lists. All 254 nonconstant cuts on three bits passed 51,968 ordered entries of the grouped square at $`e=1/32`$. The 49 ordered pairs of nonempty mismatch patterns include every combination of coincident and distinct last addresses, with both orders. The factors on the shifted side of the mixed identity use $`2e=1/16`$ in each order.
* The parity controls on eight bits passed 11,776 oriented tests and 64 entries of the contracted target. Both sides varying on opposite fibers of the same mask give the predicted negative product $`-1/4`$ for a singleton probe. Thus support disjointness by itself cannot justify the sign in (11). Five cases of the hidden image, three projections of different ranks in the Gram test and 268 replacement identities also passed.
* [line.py](line.py) checked the bijections, both differences and the complementary price on all 87,380 ordered pairs through eight bits, including 510 equal pairs. It checked 15,476 transfers in both directions on combinations of positive distance values through five bits at two shift scales, including one.
* [integer.py](integer.py) constructs the six lists with unequal alphabets, checks nonnegativity, and uses the indexing in `line.py`. On one balanced cut for each length from three through nine it checked 87,376 entries and 340,072 ordered pairs of attained squared-distance values with all denominators cleared. These checks concern identities, with no numerical estimate of nonnegative rank.
* The separate earlier `stress.py` replay passed 90,846 bit entries over 276 predicates, 210 and 245 word pairs for six and seven blocks, 49 square combinations at each and three unit-shift cuts. The sprint controls passed the wire, tagged-sum and five-cycle tests, 2,976 shifted entries, 17,810 threshold rectangle tests, 43,008 pure-mask and cube pairs and 87,360 mixture entries.

## Replay from the checkout root

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-grouped
set -e
python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py
python3 -B "$d"/../tp-check-threshold/stress.py
for file in checks line integer
do
    python3 -B "$d/$file.py"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --version
  for f in Slice Probe Projection Repair Perturbation
  do
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
