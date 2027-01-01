# Formal boundary of the two-sided step

[Maps.lean](Maps.lean) supplements the [hand comparison](comparison.md#the-reverse-comparison-for-the-remaining-thresholds). It proves the finite construction of the two nonnegative maps for one specified increment, given the availability of the added rows. It does not require strict positivity of the input table.

In `ShiftMaps.step` use $`K(x,y)=x\cdot y`$, $`w(x)=v\cdot x`$, $`q=\lVert v\rVert^2`$ and $`\beta=\max_i v_i`$. For $`c\ge2`$, $`a\gt0`$, $`h=2ca+a^2q`$ with $`\beta(2+h)\le1`$, the output is two nonnegative matrices $U,V$ such that

```math
 \sum_j V_{yj}\sum_i U_{xi}(c+K(i,j))=c+h+K(x,y).
```

`Available` assumes that for $`b\gt0`$ and $`\beta b\le d\le b`$, a nonnegative row of mass $d$ exists with moments against every $`K(\cdot,y)`$ and against $w$ equal to $`bw(y)`$ and $bq$, respectively. The hand proof gives a measure with vector moment $bv$, which implies both tests by taking dot products. Lean checks the two requests for such rows, the addition of the unit atoms, nonnegativity and the full double sum. The geometric case split, construction of the initial laws, choice of step size, finite composition and rank interpretation remain hand arguments.

Use the same pinned environment as the [block replay](verification.md#replay). The axiom lists for `massBounds` and `step` contain only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "../$d/Maps.lean")
```
