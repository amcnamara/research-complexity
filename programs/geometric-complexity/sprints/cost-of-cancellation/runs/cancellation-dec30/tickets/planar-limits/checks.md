# Finite and formal checks

Run from the repository root with assertions enabled.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/planar-limits
python3 -B "$d/replay.py"
python3 -B "$d/cross.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Plane.lean")
```

[Exact fractions](replay.py) gave the following checks.

* In [the payment reduction](payments.md) take two payload labels per part, twelve selectors, and contrast $1/128$. The coefficient on the first centered weight reaches the allowed midpoint bound. There is one heavy selector. Blocks of sizes four, four and three passed 240 tests of the price maps and 14,080 checks of the single-selector word losses, including all payload subsets.
* In [the two-scale example](shadow.md) take $(d,b)=(2,2)$ and $(4,2)$, corresponding to two by two and two by three weights. Both fast endpoints and both signs of the residual were included. All 16 and 64 parabolic vertices respectively won at the prescribed prices at a common finite scale for each example. The first-bit test gave 8 and 32 distinct interior hyperplanes. The grids gave 25 and 625 different strict sign signatures. For the smaller instance all 300 pairs had a strict midpoint gap in the sum of absolute values.
* For [partial retention](retention.md) use $d=2$, $b=4$ and all 289 grid prices at each of $M=1,2,4,8,16$. Computing the extrema of each affine form on the closed optimizer cells gave at most 16, 9, 9, 5 and 3 omissions per coordinate respectively. Both the per-face capacity and the reciprocal sum (26) passed. A separate check at all 31 adjacent-site midpoints used both optimizers and their common cell.

[The cross-sector replay](cross.py) gives additional checks.

* For prices $(1,t)$ and a target with two losses zero and one, use nine parabolic labels with evaluations $`K(2st-s^2)`$, $s=0,\ldots,8$. On block $s$ two word-specific entries contain a common diverging deficit and differ by a bounded piecewise affine amount, zero on the winning patch. The common hat functions recover the ordinary loss minus that amount. The signed basis correction in [the centered construction](center.md) restores it at the cost of a common increase of the off-sector height. At $K=10$ and $`10^6`$ the original tables passed. The replay checked 1,170 centered entries, 658 entries with [the height switches](maximum.md) on alternating lists, and both choices at eight ties.
* For [the transport bound](transport.md) the check exhausts the 6,561 linear and mixed coefficient lists in $`\{-1,0,1\}^8`$ on two bits per side, shifting the constant to make the minimum zero. Respectively 81, 1,944 and 4,536 had maximum matching sizes zero, one and two. They passed the failed-pair count, the two conditional moment bounds and (22). All 528 pairs of sizes and list lengths in the spacing test through $h=128$ passed.

[Lean 4.19.0](Plane.lean) with trust zero checked ten lemmas. `capacity` and `pay` cover the bound in (7), payment feasibility and aggregate cancellation in (8). `vanish` gives the zero remainder at a product optimizer in [the joint multiplier proof](sharing.md). `square` and `exposed` cover the parabolic recursion and the strict gap for distinct last coordinates. `persists` and `separated` cover the grid perturbation and strict midpoint inequality even with an additional convex term. `freeFlips`, `moment` and `atom` verify the mixed flip identity at a zero, the pointwise arithmetic–geometric mean bound and its weighted summation in (22). All ten `#print axioms` commands returned only `propext`, `Classical.choice` and `Quot.sound`.

These checks do not constitute an independent review. The extraction and price transformations, Farkas and duality applications, construction of the joint lift, grid count and scope after redesign are written arguments.
