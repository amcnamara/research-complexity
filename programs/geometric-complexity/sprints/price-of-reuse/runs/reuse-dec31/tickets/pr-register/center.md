# Identical lifted averages can have arbitrarily different signed costs

**REGISTER · [faces](../../../../../../OBLIGATIONS.md) · author test.** The mixed readings use component preimages. Their averages alone do not price the cancellations. On the prescribed path of [the Vandermonde example](vandermonde.md) at `6e2a77c609fb55949ecfe3d72c4d6bc3a647657a`, take any desired ratio $`T\gt1`$. There is **one** pair of exact lifts with two choices of component preimages having all of the following properties.

* All prices, duals, projected points, averaged lifted points and translated positive witnesses coincide, including the losing crosses. Every raw payment on those averages, source order, interval capacity and membership in the actual graph stays fixed.
* The same designated switches pass even [CUT's robust exclusion](../pr-cut/adaptive-cut.md#2-robust-exception-test-at-a-fixed-end) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531`. On them the minimum signed cost in CUT (26) grows by a factor greater than $T$. The conclusion still holds for the minimum over choices of robust nonexceptional ends on this path, allowed to vary separately by source among the legal comparisons of that test.
* Separately, on the designated common ends the least surviving squared cost in [JOINT (14)–(15)](../pr-joint/many.md#1-what-one-list-has-to-do) at `44c1da91880bb871a68d6bd066969f918b492cfa` grows by a factor greater than $T$ at every stage. This allows optimizing the signed coefficients on the specified active set and deleting half the payload count in physical positions from the accounting.

For every sufficiently large $n$, use the starting pair, width $`2a+2b+O(D)`$, real coefficients, free equations, common addition and $`\lambda=n^9`$ of [the example](vandermonde.md#1-scope). The lift may depend on $T$ and the path. At starting width $`o(n^3)`$ the new size is eventually within CUT's $`2n^3`$ allowance. The unconditional point example remains exponential. No assertion of a polynomial pair is needed. The property holds for each path from a set of probability $`1-2^{-\Omega(d)}`$, **choosing the lift after fixing that path**. Only the component lifts vary between the two readings of this one presentation. There is no result here against a choice of the path after the lift, an optimized choice of preimages or an arbitrary redesign.

## 1. Two choices made before the path

Use the earlier $`m\times(m+k)`$ matrix $M$, right inverse $L$, kernel basis $K$ and injection $Z$. Choose the range of $Z$ inside the subspace of vectors with successive coordinate pairs $`(u,u/2)`$. The data count $d$ is even. The earlier avoidance argument still applies since $`t+1+2k\lt d/2`$ eventually. In particular the old positive component slacks, including inactive rows, enter the dictionaries before the random masks are chosen.

Every nonzero $`x\in\{-1,0,1\}^d`$ has maximum-norm distance at least $`1/3`$ from the paired subspace. Some pair $`(a,b)`$ is nonzero, so $`|a-2b|\ge1`$. Subtracting $`(u,u/2)`$ preserves this difference.

Strengthen the packing in [Section 2 of the example](vandermonde.md#2-choosing-the-path-and-protecting-the-old-payments). For each $h$, let $v$ be its designated sibling and let $E$ be spanned by the other path masks, $v$ and at most $k$ entries in one of that section's dictionaries. Require Euclidean distance at least $`\sqrt d/128`$ from $`P_h`$ to
```math
                 E+\mathrm{im}\,Z+[-1/3,1/3]^d .                    \qquad (23)
```
To count failures, condition on the other masks and sibling as before. The subspace contribution has norm at most $`2\sqrt d`$. Cover that ball by a net of radius $`\sqrt d/128`$ and size at most $`513^{t+2k}`$ by disjoint half-radius balls. Rounding the nearest net point coordinatewise at one half makes at most $`9d/1024`$ errors relative to the binary mask. Each error costs at least $`1/6`$ after the cube allowance, with residual norm at most $`\sqrt d/64`$. Thus for each space the number of bad masks is at most
```math
          513^{t+2k}\sum_{i\le9d/1024}\binom di .
```
The sum is at most $`(d+1)(1024e/9)^{9d/1024}`$, with $e$ Euler's number. Even after the union over $`tm(d+n^3+2)^k`$ choices this is exponentially small in probability by the maximum atom $`(2/3)^d`$. This is CUT's net argument with a larger space and allowance. The anchor, agreements and large matching events are unchanged.

## 2. A change inside the fibers

In [equation (19)](vandermonde.md#3-a-positive-matrix-and-the-actual-slacks) replace only the term involving $`\Gamma`$ by
```math
          \Gamma\left\langle z_\nu,x\sum_j y_j-\frac mN{\bf1}\right\rangle,
           \qquad z_\nu=ZK_{\nu,*}^{\top},\qquad
           N=1+d+\binom d2+m(d+1).                                  \qquad (24)
```
Here $x$ is the data word. Each component of $`x\sum_j y_j`$ has mean $`m/N`$ on every designated or other terminal average. The shift cancels in mixed differences. It also cancels against $M$ on every word since $`MK=0`$.

Choose two scales $`\Gamma_1\ge\Gamma_0`$ as below and one common anchor length $J$ large enough for [the positivity bound](vandermonde.md#financing-20-on-every-column) on the entire interval. The gap **equations** use the matrix $M$, box weights and the other old row factors, all fixed. The column formulas specify feasible values for the new nonnegative variables. They are not constraints equating those variables to a function of a word. Consequently (24) varies only the selected lifts of component points in these same fibers. The means of the two signed slots in (21) separately stay fixed since the anchor gates are constant over the components of each leaf. All the other negative coordinates and the entire positive construction are fixed. Even the unit and large-edge allocations from [Section 5](vandermonde.md#5-the-same-positions-really-have-large-edges) remain valid with exactly the same capacities.

### The designated switches stay robust

Write $`\Delta=P_h-v`$. Suppose a span of at most $k$ physical mixed vectors at one payload approximates $`\Delta`$ up to a cube error of radius $`1/4`$ and a Euclidean residual smaller than $`\sqrt d/256`$. By [the full dictionary check](vandermonde.md#4-every-physical-position-in-the-mixed-test), the approximant has form
```math
             e+\sum_\nu a_\nu(-L_{\nu j}\Delta+\Gamma z_\nu),
             \qquad e\in E,
```
with at most $k$ distinct indices after merging opposite signs. In the quotient by $`E+\mathbb R\Delta`$, their noise vectors are independent. The approximation error has bounded norm for fixed $n$, so $`|a_\nu|\le C_0/\Gamma`$ uniformly over these finitely many tests by a bounded inverse on each image. Take $`\Gamma_0`$ large enough for $`|\sum_\nu a_\nu L_{\nu j}|\lt1/4`$. Dividing the approximation by $`1+\sum_\nu a_\nu L_{\nu j}`$ now places $`\Delta`$ within $`\sqrt d/192`$ of (23). Adding back $`v\in E`$ contradicts the choice of $`P_h`$. Thus the physical positions really pass the stronger exclusion. For any end containing the anchor the single direct slot already makes the start exceptional, as before.

## 3. Step-dependent ends and a quarter of error

Use the definitions of $`E_p,D_{p\ell},R_\ell,C`$ in [CUT (26)](../pr-cut/adaptive-cut.md#1-the-same-path-and-physical-positions). For every source $`p=(h,j)`$ choose a legal robust nonexceptional sibling end with the prescribed suffix, possibly different for each $p$. Write $`x_p=P_h-v_p`$. The anchor is absent at such an end. Thus all $`r'=m+k`$ plus positions of this stage belong to $`E_p`$, and all other members have zero mixed vector. This follows from the fixed path-start multipliers, including the choice of old constant slacks. On the plus positions the unnormalized mixed vectors are
```math
               D_{p\nu}=-L_{\nu j}x_p+\Gamma z_\nu.                 \qquad (25)
```
In particular exact reconstruction is possible using $`-M_{j\nu}`$. It does not depend on a truncation estimate or polynomial width.

Let $`b_0=\min_\nu\|z_\nu\|_2\gt0`$ and $`L_0=\max_j\|L_{*,j}\|_2`$. Increase $`\Gamma_0`$ if necessary so that every vector in (25) has Euclidean norm at least $`\Gamma b_0/2`$, uniformly over the masks. For any signed coefficients attaining maximum error at most $`1/4`$, the paired coordinate bound in Section 1 gives
```math
   \frac13\left|1+\sum_\nu\eta_{p\nu}L_{\nu j}\right|\le1/4,\qquad
                   \sum_\nu\eta_{p\nu}^2\ge\frac{1}{16L_0^2}.
```
The second inequality uses Cauchy–Schwarz. Here $`\nu`$ ranges only over the plus positions of this stage. Each such position has all $m$ incidences, so $`R_\nu^2\ge m\Gamma^2 b_0^2/4`$. Summing over all sources and dividing by $`tmd`$ proves
```math
                      C\ge\frac{m\Gamma^2 b_0^2}{64d L_0^2}.          \qquad (26a)
```
This is a lower bound on the **minimum**, even allowing the step-dependent ends above. It is uniform over those ends and applies when further restricting to the large-neighborhood condition. The designated switches meet that condition at both scales. This is a physical instance of the type of instability in [CUT's linear test](../pr-cut/adaptive-cut.md#4-a-separated-linear-test-with-arbitrarily-high-cost). The old raw recipients remain eligible, but cannot help in this mixed calculation.

## 4. One common end and deletion from the cost

Separately use the negative component version of JOINT (14) on the same price tree. At each stage take its designated common end. This is one fixed entry for that prefix, also available to test other masks. One may complete the list on the rest of the tree by the original product certificates with zero coefficients on the extra variables and the already fixed preimages. There is no assertion of success on many paths of this list.

On the positions active at this child but unused at ancestor payload steps, the only nonzero mixed arrays are again the $`r'`$ plus arrays. They are new at this stage. At position $`\nu`$ the array $`D_\nu^{\rm mix}`$ has columns (25) divided by $`\lambda`$, all at the common end. These arrays are linearly independent by the [stacked argument](vandermonde.md#which-positions-are-indispensable). The unique coefficients on these positions solving JOINT (14) are therefore $`u_{\nu j}=-\lambda M_{j\nu}`$. Zero-array positions are immaterial. For every $`\nu`$,
```math
    \|u_\nu\|_2^2\|D_\nu^{\rm mix}\|_F^2
       \ge \|M_{*,\nu}\|_2^2\,m\Gamma^2 b_0^2/4.
```
Even after deleting $`\lfloor m/2\rfloor`$ positions from the sum, JOINT (15) gives at each designated child
```math
         W\ge
         \frac{(r'-\lfloor m/2\rfloor)\Gamma^2 b_0^2}{4d}
                         \min_\nu\|M_{*,\nu}\|_2^2.                 \qquad (26b)
```
This uses the exact stacked identity. It is separate from (26a), which allows independent approximate reconstructions. JOINT's [change of mixed coordinates](../pr-joint/many.md) already demonstrates a large cost on a chosen family. The comparison here varies the component preimages **within a single lift and a single set of averaged preimages**, with all switch capacities fixed.

Both lower bounds have positive constants independent of $J$ and $`\Gamma`$ once the masks and matrices are fixed. At $`\Gamma_0`$ the explicit decoders give finite upper bounds independent of $J$. First take $`\Gamma_1`$ large enough for both lower bounds to exceed $T$ times those upper bounds, then choose the common $J$. Individual component payments do change. The conclusion concerns the actual averages and the graph constructed from them. No costs from the two tests are added.

## 5. Checks

[Exact replay](center.py) checks all eight nonzero ternary coordinate pairs, 131 component words at each of ten ends, 120 unchanged mean slacks and two stages with both ratios greater than $`10^6`$. It checks the independent elementary identities and compares a lower bound at the large scale to a feasible upper bound at the small scale. This finite case uses the earlier toy dimensions and paired coordinates after permutation. It is not a test of the path probability. [Lean](Center.lean) checks the sum after centering, the mixed difference, separation of a nonzero pair and the necessary signed signal coefficient. All four declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero on Lean 4.19.0. The net, choice of injection, lift, incidence and cost arguments are hand deductions. The [prior comparison](crosses.md#controls-comparisons-and-checks) and the pinned local tests above apply. No independent verdict on this extension or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-register
python3 -B "$d/center.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Center.lean")
node graph/github_math.cjs "$d/center.md"
```
