# Verification with repeated signs

Author checks for [the graph controls](exceptions.md) at `ea025bfb0573814475c1da538aca352f319fc6c2`. See [the split comparison](split-checks.md#comparison) for the baseline, neighboring literature and coverage limits. These extensions require only the displayed direct inequalities, the sign cases and counting. Priority and independent review are open.

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/exceptions.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exceptions.lean")
node graph/github_math.cjs "$d"/*.md
```

[exceptions.py](exceptions.py) imports two incidence routines from [split.py](split.py). All comparisons are exact.

* A star with 80 copies on one sign and one on the other, two further bits, a constant pair and one surplus graph edge used 91 labels in total. There were 89 opposite pairs and 4,753 tight triples. All four sign patterns got the promised reading on every representative, and the script checked every triple constraint including those at the repeated bit.
* In the second control the three bits independently have either one or two copies per sign with either orientation, or only one sign with a copy on either or both sides. A repeated constant and an unused label are also present. Every placement has actual opposite pairs inside and outside the prescribed graph. The diagonal pairing by copy index stays outside. The 1,331 placements gave 4,811 patterns and 14,457 laws testing the aggregate estimate, including 24 with exact cancellation between opposite contributions on different copies of the same paired bit. All 3,268,812 physical triangle tests passed. This checks specific feasible competitors and the estimates on their moving laws. The uniform bound on every fractional winner remains a proof.

[Exceptions.lean](Exceptions.lean) passed with warnings fatal and trust zero. Its six `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The lemmas `paid` and `charge` check a large entry and the positive budget bound for bounded weights. The lemmas `cancellation`, `minority` and `extras` check the aggregate-to-individual estimate, the mixed pair bound and the extra edge allowance. The lemma `saturation` proves the incidence count from its two multiplicity hypotheses. The sign cases, geometric comparisons, relabeling step, full count and counterexamples are hand proofs.
