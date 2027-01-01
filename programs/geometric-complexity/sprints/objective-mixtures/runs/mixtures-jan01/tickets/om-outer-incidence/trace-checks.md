# Checks on the open-list sign projection

These author checks concern [traces.md](traces.md) at `d23cb8f9c501692789c7677398cc15581e0e7f9c`. The [earlier comparisons](incidence-checks.md) cover the directions and literature. The use of [GLUE](../om-glue/blocks.md) is at the comparison revision `3f3376a4f86bde944fa91a25a657cf7ba607685d`, proposition (1). It concerns the supplied joints of the dilated open list, without charging any unproved bound for its hull.

* [Exact arithmetic](traces.py) tested $`r=8,9,12,19`$, each with three labelings. Among 96 positive laws, 12 fixtures required the third alternative. They use one anchor mixed with the bank law balanced between one and two hits. Uniform perturbation alone left exact ties on the upper comparison at $`u=4`$. Perturbing toward a fixed mixture of uniform and uniform off one label made every sign strict, as required at a generic point in an open region.
* The same script checked 310,716 signs of the new segments for compatibility between the anchors and neighboring directions. It checked 72 exclusions at positive tilts including $`2^{-90}`$. For the forbidden faces it gives **both** bits value one on comparisons that can be left unspecified. This upper bounds every fractional assignment to those coordinates because the upper bounds are monotone. The fractional cap in (3) was exactly $`(k-u)/(k-u+1)`$.
* [Lean 4.19.0](Traces.lean) checks the local sum bound, strict word contradiction after double counting and the threshold on fractional disqualifications. All three axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The transfer to arbitrary lifts, face counts and simultaneous geometry are hand proofs. Independent review remains open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/traces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Traces.lean")
```
