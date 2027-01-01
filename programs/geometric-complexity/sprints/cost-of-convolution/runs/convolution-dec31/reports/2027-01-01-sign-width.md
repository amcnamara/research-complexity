# Signed support tests on binary hulls force either many rows or large cancellation

**Supervisor comparison · convolution-dec31 · 1 January 2027.** For almost every binary hull in dimension $`d`$, even quarter-unit accuracy of a difference of two support functions at just the sign prices forces
```math
                    \Omega(2^{d/2}/\sqrt d)
```
total inequalities if the projected widths at those prices are at most singly exponential. Without a width cap, any presentation near the earlier cube-root budget must have doubly exponential widths on many of these prices. These are necessities on a family of varying targets. They do not give a higher lower bound on the particular binary moment hull.

## Samples and conclusion

Put $`N=2^d`$. For a nonempty subset $`X`$ of the binary cube let $`P`$ be its hull. Use $`u_x=2x-\mathbf1`$ at each binary word $`x`$. Take nonempty compact polytopes $`R,Q`$ in dimension $`d`$ with real affine lifts costing $`b,a`$ inequalities, free equations and possibly unbounded fibers. Redesign both freely for each $`X`$. Require only
```math
          |h_R(u_x)-h_Q(u_x)-h_P(u_x)|\le1/4
                 \qquad (x\in\{0,1\}^d).                              \qquad (1)
```
Every exact sum for all signed prices and ties qualifies. No convexity of the support difference or control at other prices is needed.

Except for a $`2^{-\Omega(N)}`$ fraction of the subsets, the following holds for every such pair, simultaneously at every $`L\ge0`$. If
```math
   h_Q(u_x)+h_Q(-u_x)\le L
       \quad\text{for all but at most }N/8\text{ of the absent }x ,
```
then with $`M=a+b+d+5`$ one has
```math
                     M^2\log_2(2M(1+L))=\Omega(N).                    \qquad (2)
```
The exception limit is relative to the whole cube. In particular $`L\le2^{C d}`$ gives the opening lower bound for fixed $`C`$. If $`a+b\le C2^{d/3}`$ then, for all sufficiently large $`d`$, more than $`N/8`$ absent words must instead have negative widths greater than $`2^{c_C 2^{d/3}}`$ for a sufficiently small $`c_C\gt0`$. The positive widths differ from these by at most $`2d+1`$ by (1) at the two signs. Widths are invariant under arbitrary translations. They concern the visible bodies, irrespective of the sizes of hidden coordinates.

## Why the prices can be restricted to an unknown subset

For binary $`x,y`$,
```math
       u_x\cdot y=|x|_1-\|x-y\|_1.
```
Thus the support at $`u_x`$ equals $`|x|_1`$ on present words and is at most $`|x|_1-1`$ on absent ones. The sign samples are closed under negation. For one system let $`E`$ consist of all absent words at which the width bound holds. We will compare systems without recording $`E`$.

For each body separately use the [bounded representative and simplex coordinates](2027-01-01-plane-width.md#control-the-negative-coordinates) proved for the plane comparison at `89a75c8419f432fbaef9547e15839286647e6638`. These give at most $`M`$ barycentric coordinates on each side, summing to one and each at most one in magnitude. The two sets of inequalities have coefficients in $`[0,1]`$ and at most $`a+1,b+1`$ rows respectively. At entrywise discrepancy at most $`\eta`$ the corresponding feasible coordinates match within $`2M^2\eta`$ in each direction. The images of the two representatives are still the two given bodies.

Translate both outputs by the negative of the image of the centroid of the chosen simplex on the $`Q`$ side. At every $`u_x`$ with $`x\in E`$ the values on $`Q`$ then have magnitudes at most $`L`$. The difference of support values has magnitude at most $`d+1`$, and the width of $`R`$ is at most $`L+2d+1`$. Hence the readings on both bodies have magnitude at most $`U=4(1+d+L)`$ at these prices. In particular this holds at their respective simplex vertices.

Choose a maximum-volume basis of the span of $`\{u_x:x\in E\}`$ from this set. All coordinates in the basis of any member of the set have magnitude at most one by determinant replacement. Record the basis prices exactly, in order, using at most $`d^2`$ bits plus the dimension. Record both inequality arrays and the readings of the basis prices on all their respective simplex vertices to interval length
```math
                         \eta=(128 U M^4)^{-1}.
```
Include the dimensions and budgets. This costs $`O(M^2\log_2(2M(1+L)))`$ bits. An empty basis is allowed.

Consider two systems with the same record. Fix $`x\in E`$ for the **first**. By linearity, on corresponding simplex vertices of either body the readings at $`u_x`$ differ across systems by at most $`d\eta`$. This holds even if $`x`$ is outside the second set. For matched feasible barycentric coordinates use the first readings to measure the displacement and the second coordinates to measure the coefficient error. The difference between the two resulting readings is at most
```math
                     2 U M^3\eta + M d\eta \lt 1/8.
```
Taking maxima in each direction gives the same bound between the translated supports of each body. The support **differences** of the two systems are therefore within $`1/4`$. If the second subset contained $`x`$, (1) and the integer gap would put these differences at least $`1/2`$ apart. Thus every such $`x`$ stays absent across the entire record.

Each subset consequently omits at most $`N/8`$ words from the union of the subsets in its record. The [same binomial comparison](2027-01-01-plane-width.md#counting-and-adverse-examples) gives fewer than $`2^{5N/8}`$ subsets per record. For a sufficiently small constant in (2), a violating budget uses fewer than $`N/8`$ bits in the record. Round $`1+L`$ up to a power of two and halve the constant if needed. The two integer budgets and the rounded exponent each have at most $`O(N)`$ possible values in a violation. The union bound proves (2).

## Scope and checks

The [earlier sign count](2027-01-01-common-rows.md#witnesses-and-scale) gives order $`2^{d/3}`$ for exact membership observations without a width restriction. Here the observations are numerical support values. For exact pairs both tests apply. For approximate support readings the membership premise need not hold. The maximum-volume argument is related to [Rothvoß v1, Theorem 3](https://arxiv.org/pdf/1105.0036v1#page=6) for ordinary formulations. The two normalized domains, common translation and choice of prices only from the first system's bounded observations account for cancellation here.

The full cube and an arbitrarily large added cube have inexpensive direct lifts and satisfy (1) exactly. A point addition also works on that target. The counting argument cannot charge the magnitude of a chosen addition or certify a prescribed target by its binary coordinates. No unrestricted exclusion of polynomial size for $`C_n`$ follows.

[SignWidth.lean](SignWidth.lean) verifies the scalar binary identity, width addition and the final sample separation under the comparison estimates. [PlaneWidth.lean](PlaneWidth.lean) and [the guard tests](plane_width.py) cover the earlier comparison steps. The transfer of the price basis and counting proof are by hand. No independent review or priority determination.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/SignWidth.lean")
```
