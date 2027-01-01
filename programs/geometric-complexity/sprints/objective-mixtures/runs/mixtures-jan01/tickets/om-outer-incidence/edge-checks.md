# Checking the common slack at tight edges

The [argument](edges.md) at `36a2ea2b55bf4b732413a7c7c09fec6a880c3dcd` uses the [same comparison pin and external coverage](incidence-checks.md). These are author checks.

* [Exact arithmetic](edges.py) checks 442 center types at $`r=24,36,60,101`$, one per size and kind up to label permutations. It checks singleton identities, the strict thresholds, both readings and the active terminal on a displacement by $`2^{-100}`$ times the difference from uniform. At $r=24$ it also checks 50,221 pairs of inside and outside counts for mode $01$ and the exact zeros at each center. A separate grid checks 9,261 triples including fractional clip ties.
* [Lean 4.19.0](Edges.lean) verifies two scalar inequalities, their finite sum given the averaged word inequality, the shared slack identity (5) for finite alternatives with the balance equations, and the scalar strict contribution. All five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The averaging, all-size moment and threshold calculations, lifts, confinement, edge and compactness arguments are by hand. The common width uses a sufficiently small radius at each fixed size. No rate for that radius is inferred.
* [DUAL's span calculation](../om-dual-losers/columns.md#every-nonzero-profile-in-the-list-is-a-facet) includes the complementary bank of size exactly $r$, where a two-hit mask can miss both prescribed outside labels. [SWITCH's direction test](../om-switch-outer/menu.md#a-marked-ray-close-to-each-tight-average) uses a diameter estimate on a supplied body. Here only patches of cones are narrowed and the summand itself pays for them. The triangular balances are from [DESCENT](../om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests). The proof uses no global comparison-graph hypothesis. Priority and independent verification are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/edges.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Edges.lean")
```
