# Verification record

**Author checks only.** The [main result](result.md) is a candidate. The following commands ran from the checkout root with Lean 4.19.0 and the existing local Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-unsound-joins
for name in controls recovery outside profiles prefix
do
  python3 -B "$d/$name.py"
done
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  for name in Counting Slope Split
  do
    "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$name.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal coverage

Each of the ten `#print axioms` reports used exactly `propext`, `Classical.choice` and `Quot.sound`.

* [Counting.lean](Counting.lean) checks the expansion in [the multiplicity argument](intersections.md). `MovingCuts.expansion` assumes control of signed sums for products up through the degree. It bounds the full product of linear factors with coefficients of magnitude at most one. `root`, `twice` and `tail` check the roots, square and rejected-count estimate including a possible positive tail. The statements use rational numbers in unnormalized units. The uniform test law is finite. For a real correlation bound one can use the maximum of the finitely many absolute sums in the formal step, then bound that maximum by hand.
* [Slope.lean](Slope.lean) verifies `LocalSlope.direct_exists`, `sound` and `supply` in the [group construction](recovery.md#guess-parities-of-missing-values). In an additive commutative group, a valid true assignment with its correct sum forbids false recovery, and at most one ambiguity supplies every location for any guess. Interpret a shorter word by padding and trimming. At a true downstream demand unavailable direct flags can be omitted. Completeness uses the chosen available demands. The circuit induction is separate.
* [Split.lean](Split.lean) checks `SplitMass.child` by bounding the mass squared by the weight of all close ordered pairs, `total` by summing weighted incidences with bounded overlap, and `slack` by the width inequalities. These cover the counting steps of [refinement](adaptive.md) for rational measures and integer counts. The hand proofs apply also to real laws.

## Finite controls

* [controls.py](controls.py) finds 860 six-permission masks containing a double, 56 further masks with an incorrect edge parity and eight agreeing masks in the triangle. On 3,072 balanced partitions of the twelve individual ports, it compares 75,456 ordered crosses with equal side counts. All 39,456 crosses forced by a differing designated endpoint are positive. Across six pairs of alternatives the counts of useful exposures out of eight are $`4,2,2,2,2,4`$. The parity calculation including lower terms passed 4,432 boxes. Among 16,384 partial chain masks it tests the 675 without doubles against direct evaluation, with 128 complete and 96 rejected complete masks. It checks upward monotonicity and the prefix conjunction on all masks.
* [recovery.py](recovery.py) enumerates all 50,625 nonempty binary list configurations on a four-edge diamond and compares to compatible affine choices. There are 35,049 feasible cases. All 42,525 configurations meeting the group condition give the exact answer. No case outside it passes here. On 9,648 actual failures exactly one of the two prescribed-bit checks rejects.
* [outside.py](outside.py) uses a path plus one exterior edge on a triangle. All 3,375 configurations with nonempty binary lists give no false acceptance and exact answers on the 1,215 with full projections. There are 2,553 compatible configurations, 720 with exactly one permission carrying a nonzero exterior bit and 78 false acceptances if the exterior slope one is omitted. Each check passes the single-addition test for monotonicity. For a three-edge star, deleting one of eight assignments still realizes all 99 attainable vectors across 29 sets of at most two distinct nonzero forms, including a form touching all three coordinates. Three independent forms can detect the missing assignment.
* [profiles.py](profiles.py) verifies 968 bounds on toggle point probabilities and 62,208 rounded count identities with monotonicity. On 1,716 words of weights five and six it tests a law supported on successes with an additional heavy atom. One center covers 663 words within the chosen radius. The other checks give exact coverage of 1,541 words with overlap. There are four splits, maximum depth two, 133 leaves and 18 leaves of probability zero. It checks the two kinds of coverage jointly, the conditional pair bound and child multiplicity. The toy thresholds and maps only exercise the argument.
* [prefix.py](prefix.py) checks the prefix conjunction on three optional pairs with arbitrary omissions and doubles. For 512 complete two-site masks the four prefix lengths split the 384 failures evenly across one, two, four and eight checks. The maximum successful crossing entropies were 5, 3, 1.561278 and 0.793564 bits to six decimal places. This exercises the [tradeoff](tradeoff.md) without testing an asymptotic lower estimate.

The physical placements, expansion, private pair selection, differencing, entropy bounds, existence of the nonuniform lists, complete gate counts and transfer are hand deductions. The scripts omit physical routing. The formal checks assume their stated inputs and do not verify the circuit families as a whole. No prior review verdict covers this combination.
