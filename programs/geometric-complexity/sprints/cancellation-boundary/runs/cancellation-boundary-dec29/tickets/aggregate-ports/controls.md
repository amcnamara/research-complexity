# Matching and common-addition controls

The same price tests give two different answers depending on the cost charged. They exclude one fixed matching representation paired with shallow negative support after adding the aggregate. They do not price arbitrary negative lifts, even when those lifts have to supply the full intersections in the test.

## Deleting the aggregate

Let $`P_2`$ keep the bits, all pair and exit indicators and the first two products per bit. The [two-port comparison](../face-transfer/boundary.md#two-ports) and [its rectangle proof](../face-transfer/count.md#proof) at `7f4606352866d56b144770002cdf978e05b5e86b` give

```math
 E=2\left(\binom s2+sm+3m\right)+s+m,\qquad
 \rho(P_2)\le E+\binom E2+8m.
```

Here $\rho$ covers positive support slacks with all-positive rectangles. The [matching argument](threshold.md#endpoints-and-exterior-prices) charges one labeled edge or two crossing edges in a tight odd cut. Recall the additional cost in the two-port case. At bit and product prices $c,a,b$ on the flags $u,v$ put

```math
 g=c+au+bv,\quad f_{uv}=\max(0,g),\quad
 \delta=f_{11}-f_{10}-f_{01}+f_{00}.
```

After charging $`f_{00}`$ separately, adjust each flag by its one-flag increase. The canonical matching uses a shared dummy on a single flag and the joint edge with increment $\delta$ on two flags. Private flag edges each lose $-\min(0,\delta)$. Thus when both flags use separate edges at least one is private and the joint option always attains the maximum. This is valid for either sign. At $(c,a,b)=(0,1,-1)$ with exit prices ten, joint selection ties an actual pair priced at twenty. Clipping the increment would break the tie.

The graph has one private dummy per row and one shared dummy per bit. Duplicate the layer with zero prices and join corresponding dummies to extend each canonical choice. This gives the displayed edge count. The matching chosen for each column is independent of every price. Its support gap plus $`\sum_i(\max(0,g_i)-x_i g_i)`$ is the exact original gap. Consequently the matching rectangles and one rectangle per bit and flag-bit triple suffice, taking directions where that bit is strictly suboptimal. A zero $`g_i`$ leaves both choices. All maximizing rows and exits decode, including noncanonical ties. No claim of unique extension is used.

Any projection discarding further products or bits inherits the same bound. Hence when $`(3/2)^n`$ exceeds that bound, no face in any of these displays can project onto $`C_n`$. This includes arbitrary fibers and arbitrary selectors. The [scalar threshold result](threshold.md) gives a different deletion test that keeps the unsigned product sum but discards every bit and individual product.

## Changing both sides of one identity

[CANCEL's cube identity](../signed-control/control.md) at `ae677341eb9e092af2cb086af7c35bee166b5ec8` gives a stronger control on $`P_2`$. With $B$ the unit cube in its bit coordinates there is one fixed simple graph $G$ and linear map $L$ with

```math
 P_2+B=L(\mathrm{PM}(G)).
```

This time every configuration is decorated by an independent bit per label. At each of the four flag patterns the local bit contribution is $g x+c w$, with $w$ the decoration. Thus at zero bit price each optimal configuration has both decorations there, independently of whether $g$ also vanishes. This uses $`O(m^{3/2})`$ vertices, $`O(m^2)`$ edges, $`O(m^2\log(2m))`$ wiring bits, and $m$ binary maxima plus $m-1$ additions and one subtraction outside one matching support primitive. It gives a positive side with polynomial $\rho$. It supplies no polynomial ordinary lift bound for that side.

Now restore one aggregate as in [the correlation transfer](span.md#statement), [the forced readers](availability.md#two-statements) or [the interior scalar](threshold.md#interior-prices), at the respective label budgets. Consider $P+S=R$ with exact negative support computed on **all real inputs** by signed affine operations and maxima of maximum depth $d$ with a total budget $B'\ge1$ of physical slot pairs. Suppose the positive side is an affine image of a face of a matching polytope of $E'$ labeled edges (perfect matching here), or more generally has positive support rectangle cost at most $b'$. In the former case use $b'=E'+\binom{E'}2$. Then

```math
 j=n-d\left\lceil\log_2(2nB'+1)\right\rceil\ge1
 \quad\Longrightarrow\quad b'\ge(3/2)^j .
```

Indeed expose one switched copy and apply its selector to the three maximizing faces. The exposed negative support is computed by one-sided differentiation with the same depth and comparison budget, retaining all tied slots. The [reviewed projected restriction](../check-depth/review.md) at `8cc0adacd0a635709d6830de6c9320275e05a665` and [FACE's rectangle consequence](../face-transfer/consequences.md#a-positive-side-with-a-matching-representation) give a face of the positive side projecting onto a translate of $`C_j`$. Pull back each successive face restriction through the previous map. Apply [the disjoint-pair count](span.md#the-ordinary-correlation-price). If the actual network has no comparisons, the allowed budget one is harmless. Paid maxima are charged by longest path, including skip wires.

For $m$ polynomial in $n$ and polynomial $b',B'$ this requires $d=\Omega(n/\log(2n))$. This excludes the cube comparison and any such redesign on the larger dictionary. A sum of polynomially many matching projections and polynomial-inequality lifts still has polynomial $\rho$. In fact for each column fix one summand decomposition. A slack is positive exactly when at least one constituent slack is positive. This gives subadditivity of $\rho$, and a polyhedral lift costs at most one rectangle per inequality. Arbitrary price-dependent nonlinear input maps to a matching routine do not fall under this geometric claim.

## Testing the proposed inference about negative size

**The same matching control.** Append the constant zero as the vacant aggregate of $`P_2`$ (the case $T=\varnothing$ in the display). Use the corresponding zero extension on the cube and the matching projection. Let $Z$ be the [bounded-price addition](ball.md#statement-and-quantifiers) with pivot four and price bound ten, taking $`p=\lceil\log_2^2(2D)\rceil`$. Then

```math
 P_2+(B+Z)=L(\mathrm{PM}(G))+Z .
```

The negative side has a polynomial lift and the positive side has polynomial $\rho$. Every tested intersection is the entire target direction space at that price. In particular the pure pivot price exposes all of $`P_2`$. The row contrasts alone span $\binom s2+s(m-1)$ dimensions in its projection by the reference-exit count. Thus $D-\dim W=O(m)$ even here. The residual bound in [the addition proof](ball.md#a-missing-direction-forces-many-breaks) applies after any rank-two or higher readout on the price kernel, including after removal of the cube. This comparison does not meet the active-label hypothesis of the lower bound.

**Both ordinary lifts small.** Use the $t$ by $t$ assignment polytope $A$ in $`D=t^2`$ entries, for $t\ge3$. Nonnegative entries with all row and column sums one give it a lift of $D$ inequalities. Indeed a cycle of positive entries admits a perturbation in both alternating directions. In a forest a leaf forces its edge to have weight one, exhausting the other endpoint as well. Thus every vertex is a permutation matrix. The strictly positive uniform matrix and the free upper left $(t-1)$ by $(t-1)$ block give dimension $`(t-1)^2`$.

Use $A+Z=R$ with the same addition, using pivot four. At the all-four price every assignment ties. Its directions are contained in the negative directions, so $`\dim W=(t-1)^2`$. Both sides of the support difference have ordinary lifts of size $`O(D\log^2(2D))`$. For an indecomposable negative term choose a row away from the pivot for [the pyramid version](ball.md#an-indecomposable-version-for-these-row-hulls). Its base hyperplane contains the assignment directions. The same equality for $W$ and the residual claim with that hyperplane continue to hold. This uses the same tractable assignment family as [the earlier depth controls](../local-classes/branches.md#complete-assignment-and-matching-consequences) at `3e41f01adc2976ee238afe5efc01905a7b016b00`. Here the test concerns simultaneous aligned spaces, including after shallow removal.

The common addition can also be made to both sides of any already supplied identity for the compressed dictionary. This keeps every support difference and every target tie. None of these controls supplies an initial cheap positive lift for that dictionary. A new inference would have to charge compatibility with that positive lift or use information beyond the measured intersections.

## Replay

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets
python3 -B "$d/aggregate-ports/controls.py"
python3 -B "$d/signed-control/control.py"
```

The [local tables](controls.py) check $500$ flag and price combinations across all signs and every bit and cube tie, $480$ odd-cut entries on six vertices, $43$ mirrored row records with $49$ extensions, and all assignments of orders two through five. The [signed-control replay](../signed-control/control.py) checks $261$ objectives on its small example with both wiring conventions and all original ties. These finite checks do not certify the general identities or the depth proof.
