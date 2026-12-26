# Checks and scope of verification

From the repository root, with Python 3.12 or later and the Lean 4.19.0 toolchain available through elan, run

```sh
set -e
export PATH="$HOME/.elan/bin:$PATH"
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-separator
for f in Interval.lean Pins.lean Arrows.lean Range.lean
do
  (cd lean && lean --trust=0 -DwarningAsError=true "../$d/$f")
done
for f in replay.py counts.py images.py
do
  python3 -B "$d/$f"
done
node graph/github_math.cjs "$d"/*.md
```

## Lean

* [Interval.lean](Interval.lean) checks the gate identities under both masks on positive expressions, full selection, the pair agreement on an active interval, interpolation through each projected gate given the two possible cases, reversal for the dual, propagation to the output and the Boolean identity in the copied-coordinate repair. It unfolds expressions only to check evaluation.
* [Pins.lean](Pins.lean) checks the changed-position argument for the XOR code on actual pinned rails, including the two possibilities in complemented mode. The validity hypothesis includes the pairwise check for each pair of distinct indices, using the same physical field for the two orders.
* [Arrows.lean](Arrows.lean) proves `AddressArrows.color` for a map on a list without duplicates. The finite set of indices uses equality testing. Missing arrows are represented by self-loops. The proof removes a vertex of indegree at most one, recurses, and avoids the at most two incident colors. Repeated destinations are allowed.
* [Range.lean](Range.lean) checks the code for an intact vector under the active-index alternative and the positive DNF identity on the represented vectors with extra unrestricted inputs.

All four files pass at trust zero with warnings as errors. The printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. In particular `SeparatorInterval.projected` needs none. These checks leave the extraction of the hypotheses from the DAGs, probability laws, concentration, gate counts, growth estimates and the literature dependencies to the hand arguments.

## Circuit identities

[replay.py](replay.py) constructs binary gate lists with a single shared NOT, evaluates batches of independent words by bit-parallel truth tables and compares the positive redesign, frozen functions, consumer split and the masked values at **each** gate of a shared four-input example. The example uses the first pair's OR twice, once with each remaining bit, and ORs the products. It uses the leftmost four-port guard $W$, two columns per row and two selectors. The small tests use reduced address and table dimensions, independent of the asymptotic parameter choices.

| Presentation | Raw inputs | OR | AND | NOT | Ordered test endpoints |
|---|---:|---:|---:|---:|---:|
| Direct masks, column addresses and all check pairs | 1,024 | 1,731 | 1,488 | 1 | 4,096 |
| Four-entry address book on two encoded bits | 256 | 379 | 236 | 1 | 128 |

The first case runs all 16,777,216 combinations of a valid encoded address, four guard bits and eight table bits with the outer controls fixed active. This includes arbitrary mask orderings and guard values. It also runs 234 single-pair errors from the zero address. The second runs all 65,536 combinations of four independent address rails, four guard bits and eight table bits with outer controls fixed. Both check the corresponding repairs on those words and the full alternating guard. Additional pairs expose every physical coordinate of the output and show both consumers decisive. These are not full enumerations of the padded cubes.

## Substitution and counting

[images.py](images.py) checks the interpolation formulas in [the projection argument](projections.md) on the four-entry book. It includes copied inputs, complemented mode, new address rails supplied by data bits, constants, and altered row and guard inputs. Out of 4,160 choices of mode, index and prescription, 715 violate property 2 somewhere on the 16 data words and are excluded. The 3,445 remaining choices include 410 with an active change of index, including 15 with multiple active new indices as the data vary. All 55,120 resulting gate interpolants obey the order bounds and are monotone on the whole four-bit cube. The test verifies the formula identity, without imposing the large-parameter sparsity estimates on these tiny examples.

[counts.py](counts.py) checks the following finite counts.

* For the four-port guard there are 20,736 combinations of a projection of its four coordinates, mode and endpoint draw. The two maximum bad-event counts are two and four out of eight. For two levels there are 256 possible lower and 256 possible upper endpoints. The 18,432 conditional tests against all high minterms and low maxterms have maxima $1/4$ in both directions.
* With four address bits plus six XOR fields, there are $`3^{10}`$ prescriptions per mode when a touched field is allowed an arbitrary fixed valid value. This relaxes the pinning constraints. Ordinary changed addresses and complemented valid addresses respectively have maximum list sizes one and two. The proof needs only $`2r`$ and two.
* The 256 maps on four elements yield 152 color classes with repeated destinations. Every color class of origins is disjoint from its own destination set after self-loop removal.
* The layered generation circuit agrees with least closure on all 65,536 legal triple assignments for height two with two elements per position and all 2,048 for height four with one element per position. These check the interpretation, outside the lower-bound parameter range.

The examples do not construct the good asymptotic address functions or test whether a small circuit can be discovered. Their existence follows by counting in [the address lemma](addresses.md).
