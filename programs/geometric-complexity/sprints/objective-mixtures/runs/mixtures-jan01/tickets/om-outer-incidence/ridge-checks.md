# Checking the successive ridges and simultaneous sections

[Ridges](ridges.md) at `b5091ac225b487cde2a2b449eec30dda5060786c` and [sections](sections.md) at `daf23cee8c32f2d7d0abddbd76df855d17142f8d`. Author checks.

* [Integer row operations](ridges.py) at $`r=5,6,7`$ cover every possible overlap of two distinct masks, one pure example at each size and private-label examples through length $r$. The checks include 13,323 tight counts, 33 common tight ranks, 30 child ranks and 36 switch ranks for unequal and equal blends. For convenience the child test uses the whole spanning list in place of a basis.
* At $`r=2`$ take $`[-1,0]^{15}`$ and $`[-1/2,0]^{15}`$, restricting to the first pure facet. Every other pure coordinate exposes a shared facet in the restriction. Each nonnegative upper slack on each side is split in two independent ways as a sum of two slacks. This gives a square unit section and two distinct minimal certificates. Additional nonnegative free coordinates would be irrelevant to the forced entries. For every mode $01$ word tight at the anchor the step $`1/64`$ works on all remaining coordinates. The same file checks 163,296 pairs of unit-section samples and scales on the other coordinates, and all 10,752 zero-trace tests, including the full four-coordinate set. This is a test of the section hypotheses directly. The two boxes share facet interiors without the refinement in [ridges](ridges.md).
* [Lean 4.19.0](Ridges.lean) checks the singleton, removal and shared-pair identities, capped support, class collapse, two-reference test, section scale and independence of the two terms of a vanishing relation. All eight axiom reports have only `propext`, `Classical.choice` and `Quot.sound`. Face geometry, realizability of all perturbations, relative interiors, general unit sections, circuits and asymptotics are hand arguments.
* The comparison with [private labels](../om-descent/private-labels.md), [tight-mask spans](../om-dual-losers/columns.md#2-a-list-of-actual-facet-profiles-suffices) and [earlier flags](../om-outer/flags.md) uses the [same run pin](incidence.md#scope-and-comparison). The private-label result used here concerns the span of simultaneous zero words. There is no grid, external comparison body or independent verdict in the implication. The [index limitations](incidence-checks.md) apply. Priority is open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/ridges.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Ridges.lean")
```
