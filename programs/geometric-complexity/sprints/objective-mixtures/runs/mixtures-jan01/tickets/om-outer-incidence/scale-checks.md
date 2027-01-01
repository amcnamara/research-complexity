# Checking the growing-class estimate

For [scales](scales.md) at `779de1302e42b4849c8bf8c3233c50c5621898d0` the [exact checks](scales.py) use 144 choices of counts, group sizes and label order, each mixed into uniform at weight $`2^{-100}`$. They test every triangle, predecessor counts, class numbers at both candidate scales, and termination within the stated number of levels. The deepest of these second-method examples used two levels. The supplied approximate differences vary within class pairs and test the implications of (2) in [symmetry](symmetry.md), without assuming exact constancy of these approximations. They do not instantiate the generic linear projections.

[Lean 4.19.0](Scales.lean) proves the unit and halving inequalities, the symmetric quadratic identity in (2) of [scales](scales.md) for every finite number of slots, and subtracting the same charge on every wrong slot. At trust zero all four reports have only `propext`, `Classical.choice` and `Quot.sound`. The assembly, forest count, size estimates and matching to actual readings remain hand arguments. The [earlier scope, comparison and priority limits](symmetry-checks.md) apply.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/scales.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Scales.lean")
```
