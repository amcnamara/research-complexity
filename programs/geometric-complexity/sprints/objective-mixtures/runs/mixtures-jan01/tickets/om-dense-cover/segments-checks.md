# Testing the conditional vertex count

Author checks for [the two-triple restriction](segments.md) at `2d5844617ab103772958b5ee995bc55b44f7550b`. Its size implication is conditional on [the pure-cell theorem](cells.md), with [the same comparison and coverage limits](cells-checks.md#prior-work-and-limits). No independent review or priority claim.

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/segments.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Segments.lean")
node graph/github_math.cjs "$d"/*.md
```

[segments.py](segments.py) tested the sharpness family for one through twelve blocks, including all 45,129 physical triangles across those sizes. It checks the positive tying weights and the winners at the midpoint for every subset of retained block equations. On the nongeneric example there were 220 physical triples with five distinct two-dimensional images. For every three distinct images the signed area coordinates exclude the origin from the strict interior of any nondegenerate triangle. This checks the planar input to the probability simplex proof.

[Segments.lean](Segments.lean) passed with warnings fatal and trust zero. All five `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The lemmas `normalize` and `expose` verify the mass-weighted projection and preservation of a maximum in a positive term of a decomposition. The lemmas `compare`, `indispensable` and `no_extra` verify cancellation of common contributions, the necessity of a nonzero block mass upon strict improvement, and exhaustion of a two-atom budget. The face identifications, the projection to a vertex, existence of witnesses and asymptotic count are hand arguments.
