# Verification at one pure facet

The [local argument](anchor.md) at `1b881683f9229a96b6bdc781444cfdd894fb5d16` uses the [same published comparison and coverage](incidence-checks.md). These are author checks.

* [Exact checks](anchor.py) give span dimension $`d-1`$ at $`3\le r\le15`$ by integer operations after removing the off-anchor units. For $`8\le r\le13`$ the single-matching restriction was checked on 527,616 entries over every smaller pure mask and every smaller word in the four modes, with the pin, padding and pair counts checked separately.
* [Lean 4.19.0](Anchor.lean) proves the singleton identity from the finite incident sums, restriction to live indices, the shifted loss formula, ordering on a tie face and invariance of a tight sign under adding the anchor. At trust zero the five axiom reports give only `propext`, `Classical.choice` and `Quot.sound`. The spanning argument from these identities, duality, extension costs, combinatorial restriction, conic neighborhoods and the adaptation of [GLUE](../om-glue/blocks.md) remain hand arguments.
* [The earlier flags](../om-outer/flags.md) also use a pure anchor but work with active dependencies along successive faces. [KERNEL](../om-kernel/corrections.md) localizes selected coefficient changes near a pure price. Equation (2) here uses just one marked incidence table on a face. The comparison does not count changes of winners as additional inequalities. The rate question, priority and independent review remain open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/anchor.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Anchor.lean")
```
