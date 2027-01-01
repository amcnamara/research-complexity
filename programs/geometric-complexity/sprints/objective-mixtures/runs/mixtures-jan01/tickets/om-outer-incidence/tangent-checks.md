# Verification of the contact sets

[Proof](tangents.md) at `53f97d1f5ae97b1bf73a50d77834855dcd16b2b4`. Author checks only.

* [Exact arithmetic](tangents.py) uses four unnormalized mixtures at $`r=4`$, two with a determinant-two code basis and two with four masks of rank three. One mass is $`2^{-70}`$. On these particular bases and projections, 384 discrepancies, 48 comparisons with nonbinary readings at positive weight and 36,864 ordered pair bounds passed. The checks include the trace, total moment mass and vanishing count variance, twelve minimum disagreement identities and 1,024 pairings using a separate four-step flag. These are fixed basis fixtures for (4). See also [the GLUE tests](../om-glue/patterns.md#coverage-and-limit) for the preliminary selection argument.
* [Lean 4.19.0](Tangents.lean) checks payment from the pointwise denominator estimate, the fixed weight conclusion for every positive column from the two moments, the simplex bound and its attaining choice, and the open support difference. All five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The projection list, binary representation, lifted polar, triangular body, contact and tangent identities, error bound, asymptotics and duality are hand arguments.
* The exponential flag bound uses just the [elementary counting proof](translations.md#3-lift-cost-and-robustness). The [same index and attribution limits](translation-checks.md) apply. The exact cone change in (2) uses positive semidefinite moment images and finite faces, with no external comparison premise. No independent verification or priority determination.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/tangents.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tangents.lean")
```
