# An explicit signed witness and verification

The [conditional argument](conditional.md) at `8ae7c86124df932ffcc5a479c08da9f657013421` and [the adverse case](parity.md) at `2302f5228603fa7871c75c95fc9c7bd1cfa58e65` use the [same run comparison](incidence.md#scope-and-comparison). The following gives the actual signed vectors for the latter, with cancellation on just two coordinates. Author checks only.

## The witness without separation

Fix a winning digit string $x$ of [parity, section 1](parity.md#1-actual-contact-and-simultaneous-exposure). Use $`x'_j`$ for the lifted digits at a variable point $y$ in that proof, $a$ for its value in (1), and $`D_j=a-2Y_j`$ for (3). Put

```math
     e_j=1-2x_j,\qquad P_j=\prod_{h=1}^j e_h,\qquad
     r_j=|x'_j-x_j|,\qquad P_0=1 .
```

Here $`r_j`$ is affine since $x$ is fixed. Twice one chosen slack in (3) is

```math
      2\big(r_j-P_j(Y_j-e_jY_{j-1}-(1-e_j)a/2)\big)
           = 2r_j+P_jD_j-P_{j-1}D_{j-1} .
```

Let $`G_x(y)`$ be the physical supporting slack at the chosen tight contact $`u_c`$ exposing this polygon vertex. Some scalar $`C_x`$ satisfies

```math
                         C_xG_x\ge 2\sum_j r_j
```

on the entire lift. Both sides on the right and left before scaling vanish together wherever $`G_x=0`$, since that exposure fixes the polygon vertex. The bounded projection onto $`(G_x,r)`$ is a polytope, so finitely many vertices suffice. The nonnegative difference is a nonnegative combination of lifted slacks by duality with equality at the designated winner.

Take those coefficients and add twice the chosen slacks above. Finally subtract $`P_l D_l`$, a signed combination of $`a-Y_l`$ and $`Y_l`$. This gives an actual pullback of

```math
                             C_xG_x-a
```

by telescoping, with $`D_0=a`$. The slack vanishes at its own winner. Its change under $`-b`$ is $`-v^\top b/M\lt0`$ because $`G_x`$ is unchanged. Every coefficient except the final signed pair is nonnegative before aggregation. On multiplying by any of the stated features and summing over the cube, the added signed pair sums to zero by the degree bound. This proves (2) and (8) of [conditional](conditional.md#3-proof-by-allowing-the-step-length-to-vary) directly on the designated points, including at unbounded starting lifts.

## Checks

* [Exact arithmetic](conditional.py) checks 3,840 direct word entries at $r=2$, and the twelve last-bit cases of the rectangle count. The anchor is $`\{0,1\}`$, the pinned word selects $`\{0,2,4\}`$ and the map is $`L(w)=(w_{02}-w_{03},w_{04}-w_{05})`$. The uniform price gives $`a=1/5`$ at each unit translate when $M=1$. Across $`3\le l\le9`$, 1,016 unnormalized tight exposures give $`L(w)=(4t,-2)`$ for their integer labels $t$. The checks cover 349,504 ordered vertex pairs for the gap, folded values and displayed signed identity. The gap on the polygon is twice the squared label difference, so $`C_x=l`$ suffices with these unnormalized exposures. The box part adds a nonnegative gap. Multilinear coefficients on 1,512 coordinate and sign columns and 991 parity sums check the degree premises.
* [Lean 4.19.0](Condition.lean) checks persistence of strict sign in a cell, the forced zero, signed normalization of an affine slack, the common-support inequality, the reflected square identity, signal reflection, the selected slack identity, telescoped subtraction and the conclusion from parity cancellation. All nine axiom reports at trust zero have only `propext`, `Classical.choice` and `Quot.sound`. The lifting, separation, counting, affine pullback, degree argument, cost estimates and implications for the joint test are hand proofs.
* I checked [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138#page=4) for the reflected parabola. The binary preimage and conditional lift tests here have additional hypotheses. The two semantic indexes and reference and citation queries under `arXiv:1401.8138` and `10.1007/s00454-015-9682-1` were compared under [the prior coverage limits](incidence-checks.md), including selected OpenAlex links through 30 December 2026. Reference lists were empty in the checked local sources. The verification does not establish priority or independent review.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/conditional.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Condition.lean")
```
