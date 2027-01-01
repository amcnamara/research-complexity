# Verification of the translation example

[Proof](translations.md) at `6e22519d220f3f429fb53f52c92c24739fd489a9`. Author checks at the [same comparison pin](incidence.md#scope-and-comparison).

* [Exact arithmetic](translations.py) checks 16,675 normals at $`r=3`$, including zero, pure prices, their negatives, two-mask sums and differences, and both signs of fixed coordinate perturbations around each pure ray. Only zero and the 84 pure samples have zero defect. The margin checks include 3,486 cases with a change in the rounded count and 3,571 nonpositive masses. The word coefficient bound and all 172,032 word and pure price pairings at this size passed.
* [Lean 4.19.0](Translations.lean) checks the pair defect, the two-absolute-value identity, singleton defect, combined estimate from the two parts of (2), and the passage from distance to a support bound. All five axiom reports have only `propext`, `Classical.choice` and `Quot.sound`. The segment realization, rounding count, incident sums, rank, duality and lower bounds are by hand. The robust estimate uses the external layer bound identified in [section 3](translations.md#3-lift-cost-and-robustness).
* Prior comparison used the semantic indexes for contact cones and Pontryagin differences and the primary statements linked in [section 4](translations.md#4-what-is-being-charged). I checked the reference and citation indexes under `arXiv:1512.02794`, `10.48550/arXiv.1512.02794`, `arXiv:2403.13730` and `10.1016/j.automatica.2025.112211`. Same [snapshot limits](incidence-checks.md) with selected later links. The first preprint lacked local reference edges and the last identifier did not resolve locally. I did not establish a separate journal identifier for the first preprint. Edition differences, priority and independent review remain open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/translations.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Translations.lean")
```
