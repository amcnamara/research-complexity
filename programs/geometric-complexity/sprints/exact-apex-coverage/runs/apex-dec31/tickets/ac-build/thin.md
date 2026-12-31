# The two-bit defect can equal the vanishing margin

For the [same fixed graph](patches.md), at every simple apex contact $w$,

```math
 0\le\Delta(w)\le\min_{|z|\le1}H_z\cdot w.
```

At $`k=2`$ on the full-word wall the upper bound is exactly the base margin. It is attained along the small-margin sequence in the patch argument. Consequently the lower estimate of prescribed order at **arbitrarily small** normalized base margins requires $`k\ge3`$. There the other nearly tied words in the exhibited family also have weight at least two.

## Unit displacements from a single pair

For a singleton $z$ consider only the polygon from the pair of apex and corresponding single prices, adding its physical maximum polytopes once each. In the two slope coordinates write $`s`$ for their sum and $p$ for the apex coordinate. Both extreme fibers in $s$ have length at least one in $p$. Indeed the two exposing prices are $`(1,1)`$ and $`(-1,-1)`$. At either one the two initial magnitudes agree. In the first block, the updates at powers $`j\ge1`$ are strict and the last absolute difference is zero with distinct slopes. Specifically the magnitude starts as an odd multiple of the second magnitude, stays odd at the higher powers, and lies in $`[0,2]`$ times that magnitude just before the last fold. The chosen linear forms retain determinant of magnitude one by signed shears. The two-slot comparison preserves the gap. The resulting nontrivial integral segment is parallel to $`(1,-1)`$. This is also the diagonal case of the [published pair test](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md#one-graph-at-fixed-precision).

By convexity every intermediate fiber contains a unit interval, interpolating the two end intervals with identical coefficients. This also works when $s$ is fixed. Since $`H_z\cdot w\ge0`$, the price on each fiber is nondecreasing in $p$. At a maximizing fiber take its top endpoint. Decreasing $p$ by one at fixed $s$ is feasible and subtracts $`H_z`$ in the original coordinates. For $`z=0`$ use the apex coordinate segment directly.

Keep all other summands fixed at maximizing points. We have a point $`b\in P^w`$ with $`b-H_z\in P`$. This point may depend on $z$. Since $`b-H_z=b+c_z-e\in P+C-e`$, it belongs to $Q$. At a contact $`h_C(w)=h_K(w)`$, proving the upper bound.

## Matching lower estimate

Fix $`k=2`$ and $`0\lt u\lt E/3`$, with $`E=2^{-16}/M`$ as in [the pair lemma](patches.md#an-interval-without-a-pair-comparison). Use the segment

```math
 w(t)=(2+(1+t)u,\ 2,\ 1+(2-t)u,\ -1-u),\qquad -1\le t\le1.
```

Throughout its interior the relative changes in magnitudes from $`(2,2,1,1)`$ have strict order

```math
                  0\lt (1+t)u/2\lt u\lt (2-t)u .
```

Hence every comparison is strict there and $`h_P`$ is affine up to both endpoints by continuity. At the center the full word ties the apex, with gap $u$ to the first singleton. At the negative endpoint the full word is strictly above the apex. At the positive endpoint the first singleton and full word both have score two, the remaining scores are lower and the apex price is $`2+2u`$. Therefore $`h_Q\le h_P`$ at the negative endpoint and $`h_Q\le h_P-2u`$ at the positive one. Convexity at the midpoint gives $`\Delta(w(0))\ge u`$, proving equality.

This equality concerns the whole displayed sequence. If one needs to remove equalities of inactive vertices as well, move inside the wall to generic points arbitrarily close to each center. Continuity preserves a ratio of defect to positive margin arbitrarily close to one. At every fixed $B$, both normalized quantities tend to zero while the simple patches remain missed.

[Margin.lean](Margin.lean) checks interpolation to the point one unit below the top, the strict relative order and the sandwich giving equality. The three reports use only `propext`, `Classical.choice` and `Quot.sound`. The geometric identification of the hypotheses is a written proof. The folding argument and source comparisons are as in [the main test](patches.md#verification-and-limits).

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-build
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Margin.lean")
node graph/github_math.cjs "$D/thin.md"
```
