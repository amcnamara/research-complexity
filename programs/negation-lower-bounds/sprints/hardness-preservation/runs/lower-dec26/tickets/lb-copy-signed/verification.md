# Replaying the checks

The self-restriction, signed implication, comparison and size counts are hand arguments. The following tests passed on 26 December 2026. [Related results](comparison.md) separates the prior positive review from these checks.

## Partial formal coverage

From the repository's `lean/` directory, use the pinned Lean 4.19.0 with the three files here. Each imports only `Std`.

```sh
ticket=../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed
for file in "$ticket"/*.lean; do
  LEAN_PATH='' "$`HOME/.elan/bin/lean" -t0 --trust=0 -DwarningAsError=true "`$file" || exit 1
done
```

| File | Checked step | Printed axioms |
|---|---|---|
| [Paths.lean](Paths.lean) | `reverseStep` checks the two directed matrices are inverses. `translation` proves the integer identity (2) on both coordinates for every exponent. `wire` checks existence of the twin and forward choices iff the endpoint choices agree, for arbitrary length. | `propext`, `Quot.sound`, also `Classical.choice` for the latter two |
| [Descending.lean](Descending.lean) | `odd` proves the frozen fold with no restrictions on later signals after the first decrease. `budget` and `stop` check the expected rank budget for integer masses after clearing denominators. | `propext`, also `Quot.sound` for the two budget statements |
| [Interval.lean](Interval.lean) | `rise` and `select` bound a sequence of full-width rises. `evenCut` and `oddCut` prove the two selection tests at variable width, including the last endpoint and arbitrary winning overflow. | `propext`, `Quot.sound`, also `Classical.choice` for the two cuts |

The rank budget proof in the text uses real expectations and works for arbitrary finite laws. The formal mass lemma covers rational weights. No end-to-end probabilistic or circuit theorem is asserted in Lean.

## Finite controls

From this ticket directory run the following commands.

```sh
python3 -B incidence.py
python3 -B segments.py
python3 -B readers.py
```

* [Incidence](incidence.py) checks 8,194 signed axis translations, 262,143 local choice patterns for private paths and split ports, and 51,600 ordered endpoint pairs for nonloop moves, including 25,800 with logical wrap. The fine sides are 6, 7, 10, 11, 13 and 17. It checks the fixed-prefix injection in (4) with the integer displacement and all visits before cycle erasure. These are tests of the counting identity at small cell widths, independent of the asymptotic constant $K$.
* [Segments](segments.py) checks the extra cases in (8). On six fine sides it covers 31,118 ordered same-cell pairs, including 2,978 coincident placements. The reproducible sample of 3,072 length-seventeen words includes 99 with the same physical endpoint at both ends, and 3,070 that repeat a logical cell. It checks endpoints and every surviving move after loop erasure.
* [Readers](readers.py) checks 52,000 interval choices, including rank overshoots and large baselines, then all 7,750 increasing ranks into one through three available values on a four-bit cube. In the latter test the ambient bit is an OR of two two-bit conjunctions. It also checks 11,286 positive group outputs over all increasing Boolean functions on one through four bits at all group sizes through the input length. Finally 30,240 cases test the charge after pinning and merging weights, including zeros.

The finite controls do not instantiate the large host parameters. In particular no test replaces the joint probability and dependency bounds, the conversion from a label placement to a simultaneous restriction, or the proof that all gates and NOTs are charged.

## Most useful independent challenges

1. In (4) try to violate the joint endpoint count near a wrap with a repeated logical cell. Keep the step index fixed when inverting the permutation. In (5) check independence only for requests with disjoint **label sets**, including every private waypoint. Logical cells alone are too coarse for that test.
2. In (8) give several labels the same physical location, let a path run through another label, and allow several flags per row. Verify the disjoint old indices, exact placement of the bit, one external port at each end, and absence of a free twin at any logical label.
3. In (10) allow the circuit's later NOT inputs to depend on every earlier NOT. The transcript at the baseline can vary with the draw. The baseline input itself and the sequence of fixed winning words must be common to all draws. In (12) use a winning replacement far beyond the last candidate rank and a losing one at that last rank.
