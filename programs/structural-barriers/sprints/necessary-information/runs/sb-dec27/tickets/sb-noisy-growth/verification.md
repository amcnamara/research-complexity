# Verification status

**Written candidate.** The [chain proof](proof.md), [forecast construction](forecast.md) and [joint testing lemma](reports.md) form one argument. The [controls](controls.md) include a second route to the actual-column test at $3/10$. The [comparison](comparison.md) distinguishes publication history, external sources and open priority. All checks in this directory were made by the author of this ticket. No independent verdict on this conversion is claimed.

## Replay from the checkout root

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-growth
python3 -B "$d/replay.py"
sh "$d/verify.sh"
node graph/github_math.cjs "$d"/*.md
```

The Python replay uses exact arithmetic. It checks the two sign examples, all 28 question pairs in the second, 8,192 profile choices, 90,624 reader cases and the error and margin inequalities. Counts and the domains of enumeration are in [controls.md](controls.md#exact-replay). The two rows with opposite flip events and the eight-question task both admit exact redesigned chains. The adverse conclusions concern specific report choices only.

The Lean script reads `lean/lean-toolchain`, requires mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` and uses the built packages at `$MATH_PACKAGES` or the checkout convention in the script. It compiles in an isolated temporary directory. Lean 4.19.0 with `--trust=0` and warnings as errors passed twice on the final five modules. All eleven `#print axioms` outputs contained only `propext`, `Classical.choice` and `Quot.sound`.

| Module | Checked implication |
|---|---|
| [Small.lean](Small.lean) | `drop` proves strict distance decrease on the clipped update. `small` constructs a simultaneous vector at additive loss $1/10$ from arbitrary 100-test feasibility, with offsets and bounded coordinate slopes under a finite law. |
| [Packing.lean](Packing.lean) | `lowInBlock` and `packOrDefault` give a low occurrence for every vector on an obstruction, and a recursive packing of $t$ obstructions on disjoint row sets or a level $1/20$ default outside fewer than $100t$ rows. |
| [Scores.lean](Scores.lean) | `loser` assumes a marginal bad-estimate probability of at most $`10^{-5}`$ per occurrence and bounds the probability a minimum estimate selects a true row. `oneStep` and `survival` give the conditional drift and final loss estimate for arbitrary finite histories with the stated transition properties. |
| [Capital.lean](Capital.lean) | `paid` and `cap` bound the number of individual edge updates by $4099n$ when each updated row is live and each edge has at most 100 distinct rows. |
| [Selection.lean](Selection.lean) | `selected` proves that the old-forecast disagreement list detects a wrong actual profile under sign agreement and stability on its tests. `coverage` checks simultaneous overlap votes and every permitted reader choice, with accurate votes required only on a designated surviving true row. |

The finite expectation and history recursion follow [the pair score formalization](https://github.com/amcnamara/research-complexity/blob/0380bd2ecca484ca9454b06c61788e05461c4e34/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-second/Scores.lean). The new checks permit several occurrences in one row, arbitrary dependence within a sampled block, a different penalty and a deterministic bound on updates.

## First remaining verification

The first new interface to review is the choice of the short list at the actual observer **before** each designated extension. In the uniform gap argument, it is selected from $`g(V)`$ for that old law. The stopped projection test uses the same list with a perturbed step-one forecast, without rebuilding the list. For the assigned $3/10$ case, [the fixed-list argument](controls.md#why-the-observer-compares-against-its-forecast) bypasses this dependence. Both routes need simultaneous returns for all selected true constraints in one column. The second interface is that the original second decoder, with its actual constant columns, supplies the level $7/20$ constraints before the two uses of the geometric estimate.

The Lean files do not formalize the separate protocols, the profile count, the spectral stopping and return construction, the concentration bound for actual independent trials, or a combined protocol state machine. Passing from a matching to sequential payments uses disjointness. The selection lemma assumes the forecast and margin premises and the report guarantees on the appropriate rows. The proofs of fresh choice, simulation of all reply strings, minimax, dyadic approximation, fractional sampling and the imported sharpness bounds remain mathematical arguments. The checks establish neither priority nor computational efficiency.
