# Which cancellations must be chosen before the mask?

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author comparison.** The vectors in [the cut estimate (34)](paired.md) at `37f8edee579d9b68edbe326a5e3054969d98fb7f` can come from a larger list fixed at each end. This permits cancellations in arbitrarily large groups of small multiplier rank on the **original physical graph**. It also works on the [supervisor's graph of proportional columns](../../reports/2026-12-31-140500-ray-payments.md) at `b5ed0993914a0901ac2e6e828d7e8acf58b7e6b6`, using its prescribed minimum-norm solution. A stress test below explains the timing. A simultaneous perturbation of many copies defeats every permitted local span size in (34) on the raw columns at a stated width cost, even with the graph unchanged. Declaring their averages before testing starts defeats this perturbation.

## 1. Advance lists and small ranks

Use the full model and choices of [the adaptive cut](adaptive-cut.md) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531`. Before testing the starting mask, fix for each full end, stage and payload step a list of at most $`O(n^3)`$ vectors in $`\mathbb R^d`$. Include the original mixed vectors. The list can use information from the entire fixed price tree. It must be the same for all predecessor masks tested at that end and step. Apply (27) to this list. The change from $`a_*+1`$ to the list length plus one keeps the term $`3/256+o(1)`$ in the exponent. The union over steps and the rest of the adaptive path argument are unchanged. Extra lists need to be included **before** choosing the path for this argument.

On the resulting path the proof of [the paired estimate](paired.md#2-resource-bound) uses only the nonexceptionality conclusion for the available spans. Hence it works verbatim with (34) minimized over these enlarged lists. Write $`\widehat C_s`$ for that cost. The common correction can use up to $`\lfloor k/4\rfloor`$ listed vectors. Each edge can use another $s$. At integer cap $`B\ge\max(1,2^{32}\widehat C_s)`$, at least $`I\lfloor k/(4s)\rfloor/2`$ edges can be retained with the same exponential amounts after interval reselection. The supplementary directions contribute no graph edges or payments.

For a concrete use, partition the original negative slots into disjoint blocks $G$ before the choice of path. Let the multiplier matrix $`(\beta_{w\ell})_{w\in\mathcal W,\ell\in G}`$, with all starting prices # Which cancellations must be chosen before the mask?

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author comparison.** The vectors in [the cut estimate (34)](paired.md) at `37f8edee579d9b68edbe326a5e3054969d98fb7f` can come from a larger list fixed at each end. This permits cancellations in arbitrarily large groups of small multiplier rank on the **original physical graph**. It also works on the [supervisor's graph of proportional columns](../../reports/2026-12-31-140500-ray-payments.md) at `b5ed0993914a0901ac2e6e828d7e8acf58b7e6b6`, using its prescribed minimum-norm solution. A stress test below explains the timing. A simultaneous perturbation of many copies defeats *every* permitted local span size in (34) on the raw columns at a stated width cost, even with the graph unchanged. Declaring their averages before testing starts defeats this perturbation.

## 1. Advance lists and small ranks

Use the full model and choices of [the adaptive cut](adaptive-cut.md) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531`. Before testing the starting mask, fix for each full end, stage and payload step a list of at most $`O(n^3)`$ vectors in $`\mathbb R^d`$. Include the original mixed vectors. The list can use information from the entire fixed price tree. It must be the same for all predecessor masks tested at that end and step. Apply (27) to this list. The change from $`a_*+1`$ to the list length plus one keeps the term $`3/256+o(1)`$ in the exponent. The union over steps and the rest of the adaptive path argument are unchanged. Extra lists need to be included **before** choosing the path for this argument.

On the resulting path the proof of [the paired estimate](paired.md#2-resource-bound) uses only the nonexceptionality conclusion for the available spans. Hence it works verbatim with (34) minimized over these enlarged lists. Write $`\widehat C_s`$ for that cost. The common correction can use up to $`\lfloor k/4\rfloor`$ listed vectors. Each edge can use another $s$. At integer cap $`B\ge\max(1,2^{32}\widehat C_s)`$, at least $`I\lfloor k/(4s)\rfloor/2`$ edges can be retained with the same exponential amounts after interval reselection. The supplementary directions contribute no graph edges or payments.

For a concrete use, partition the original negative slots into disjoint blocks $G$ before the choice of path. Let the multiplier matrix $`(\beta_{w\ell})_{w\in\mathcal W,\ell\in G}`$, w\in\mathcal W`$ as rows and the positions in $G$ as columns, have rank at most $s$ in each block. At each fixed end and step use the actual unnormalized mixed vectors $`D_\ell`$. Add a basis of the span of

```math
                  \left\{\sum_{\ell\in G}\beta_{w\ell}D_\ell:
                                             w\text{ any start}\right\}
```

for each block. The sum of basis sizes is at most the original number of slots. On any selected source $p$ for which $`G\cap E_p`$ is nonempty, take the vector

```math
                 v_{pG}=-\frac1\lambda\sum_{\ell\in G}
                                        \beta_{p\ell}D_{p\ell}.      \qquad (37)
```

Distribute it in any nonnegative proportions summing to one over the actual edges in $`G\cap E_p`$ for that source. Each resulting vector uses at most $s$ basis directions. If there is no such edge, omit the entire block. All omitted entries individually have raw value below one, so together they cost at most $`a_*N/\lambda\lt1/4`$ in maximum norm. This proves feasibility. With proportions $`\theta_{p\ell}`$ it gives the explicit upper estimate

```math
 \widehat C_s\le
 \frac1{Id}\sum_G\sum_{\ell\in G}
      \left(\sum_{p:\ell\in E_p}\theta_{p\ell}\|v_{pG}\|_2\right)^2 .
```

Only the total in (37) matters even if individual coefficients of opposite mixed terms are extremely large. Proportions need not describe payments. The actual flow still uses each physical edge at most once. The proof does not require identical multipliers within a block and keeps every old payment. It requires control of the displayed total lengths.

### Relation to the supervisor's conditional result

The [supervisor comparison](../../reports/2026-12-31-140500-ray-payments.md) fixes a proportionality partition over all prices, merges the payment thresholds and uses a unique constrained minimum-norm solution determined by averaged payments and projected values. This has an additional invariance under changes in the kernel. The direct physical version of (37) uses the actual components and the separate unit thresholds. For example two payments of $`3/4`$ qualify as a group there, and neither qualifies here. No equality of the graphs is asserted.

Alternatively work on exactly the supervisor's group graph. Use its prescribed vectors $`Z_g^V e_j`$ in the exception count and the paired estimate. Its (1) supplies the original feasible representation. Equations (34)–(36) apply with positions replaced by groups. For the final physical count use its disjoint allocation and selection of a member with at least the group amount divided by $`a_*`$. The graph cap passes to the selected members. No original slot can represent two different groups. This formulation retains the supervisor's invariance. Allowing two directions per edge removes the ill-conditioning cost in the report's two-ray **linear control**. Indeed the two rows span the plane for every positive separation, so one may represent a target coordinate vector on a qualifying edge by that very vector of length one. This is a comparison of the length tests only. The two-dimensional control has no large-dimensional exception guarantee. Neither version bounds the cost of the remaining directions on arbitrary true pairs.

## 2. An adverse split before adding the advance list

This extends [ENERGY (16)–(20)](../pr-energy/tilt.md) at `b1bc1c958ea0bdabd6a8c39f3b562e2b1b0319fa`. For fixed large $n$ put $`r=\lfloor k/2\rfloor+1`$ in this section, the number of copies. Use the same preliminary scale $`L\ge1`$, $`M=(1+\lambda)L+\lambda`$ and $`T=(1+\lambda)L/\lambda`$. The pair is $`Q+MR,(1+M)R`$. Use one scaled $R$ lift on the positive side. On the negative side write every original $R$ slack as the sum of $r$ nonnegative variables. This costs

```math
                              a+(r+1)b .                             \qquad (38)
```

It is exact at every price and has arbitrary original fibers. This is a **growing** expense. To apply the adaptive theorem use only inputs satisfying the resulting polynomial budget, for instance $`a+(r+1)b\le2n^3`$. The construction gives no such input family and no constant-cost replacement when $b$ is a fixed fraction of the input width. Its purpose is testing a numerical inference about supplied readouts.

In $`\mathbb R^d`$ use the subspace $H$ of dimension $`r-1`$ spanned by the vectors with entries $`(1/2,1)`$ in one of the first $`r-1`$ disjoint coordinate pairs and zero elsewhere. This uses $`2(r-1)\le d`$. Every nonzero ternary vector has maximum-norm distance at least $`1/3`$ from $H$. Indeed closeness strictly below $`1/3`$ would force the integer $`2x_{2i-1}-x_{2i}`$ to vanish on each pair, forcing both entries zero. All remaining coordinates would be zero too.

Give the $r$ new positions over each old slot distinct real nodes $t$, with no node repeated anywhere. On a group of nodes $F$, place at $t$ the vector of $H$ with coefficients

```math
            \frac{(1,t,\dots,t^{r-2})}{\prod_{u\in F\setminus\{t\}}(t-u)}
```

in the indicated basis. These vectors sum to zero within the group by comparing the coefficient of degree $`r-1`$ in interpolation of each monomial of degree at most $`r-2`$ on the $r$ nodes. Any $`r-1`$ distinct vectors anywhere are independent by the Vandermonde determinant. Rescale the whole family by a common positive constant so the vectors $`h_t`$ have maximum norm at most one.

Use ENERGY's negative component points and its fixed old preimages on the full tree. For an original slack with values $`z_u`$ at the matched word labels $u$ and mean $`\bar z`$, set $`\phi_{tu}=(h_t)_i`$ on label $`(\{i\},e_j)`$ for every $j$, and zero on the other labels. Write $`\bar\phi_t`$ for its mean on the component grid. Assign

```math
 z_{tu}=\frac{T\bar z+z_u+(T\bar z/2)(\phi_{tu}-\bar\phi_t)}
                    {r(1+T)},\qquad
 D_t=\frac{D^0+(T\bar z/2)h_t}{r(1+T)}.                             \qquad (39)
```

Here $`D^0`$ is the old mixed vector at the selected step, and $`D_t`$ the new one. Every slack is nonnegative, since the centered perturbation is at least minus two. They sum to the correct old slack at the lifted mixture. Average slacks equal $`\bar z/r`$ in every copy. As in ENERGY the labels are used consistently on all prices, and the same decisions can be made on any coincident uses of a point. Leave the positive witnesses fixed. The averaged negative columns, multiplied payments, all projected losses, capacities and edges are exactly as for equal division at that scale. The fixed old $Q$ preimage contributes zero mixed vectors.

**Effect on (34) for original vectors only.** Keep $n$, the starting pair, price tree and old lifts fixed and let $L$ increase. A slot with $`\bar z=0`$ contributes zero. At all others, after individual rescaling, $`D_t`$ tends to $`h_t`$. Every span of at most $`r-1`$ original mixed vectors therefore satisfies

```math
              \mathrm{dist}_2(y,H)\le \delta_L\|y\|_2
                  \quad\text{for every vector }y\text{ in that span},
                  \qquad\delta_L\longrightarrow0 .
```

Indeed discard zero columns and use continuity of orthogonal projection by inversion of the Gram matrix at the independent limit. There are finitely many end grids, payloads and subsets at each fixed $n$. The estimate is uniform even over the subsequent adaptive choices. Its constants can depend arbitrarily on $n$ and the supplied lifts.

For any $`1\le s\le k/4`$ every vector in (34), including a charged vector plus its allowed common generators, is in such a span. Let $`A_p=\sum_{\ell\in E_p}\|b_{p\ell}\|_2`$. Approximation gives $`\|b_{p0}\|_2\le 2\sqrt d+A_p`$. Since $`x_p`$ at a switch is nonzero ternary, distance in maximum norm to $H$ after the allowed error is still at least $`1/12`$. Hence

```math
              1/12\le\delta_L(2\sqrt d+2A_p).
```

Eventually $`A_p\ge1/(48\delta_L)`$. Squaring and summing by Cauchy over at most $`a+rb`$ physical slots yields $`C_s\ge1/(48^2 d(a+rb)\delta_L^2)`$. Thus even the best charged lengths on these particular columns can diverge at unchanged width, simultaneously for all allowed local span sizes. This claims the estimate when the indicated switches exist. It gives no failure of the flow itself.

**Advance recovery.** For each old slot and end declare its average over the $r$ vectors (39) before testing predecessors. This is $`D^0/[r(1+T)]`$, exactly the equal-division mixed vector. There are at most $b$ additional directions. Use $`s=1`$ on the original graph. Any contribution from the corresponding equal-division test can now be used at the same edge and with the same length. As in [the paired comparison](paired.md#3-sensitivity-to-preimages), every relevant raw entry eventually qualifies for fixed input since it scales as $`M\beta^{\mathrm{old}}\bar z/r`$. The scale cancels from the product of $`-M\beta^{\mathrm{old}}/\lambda`$ with the declared vector, since $`M=\lambda(1+T)`$. Thus $`\widehat C_1`$ is bounded in $L$ for fixed input. The supervisor's proportional grouping also handles these copies in its own graph. This does not give the needed bound as $n$ grows.

## 3. Verification

[Groups.lean](Groups.lean) checks the ternary separation, length implication with a free correction, nonnegativity and scale cancellation. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](groups.py) check the pair gap, 1,627 maximal minors and 846 split slacks. Interpolation, the limiting subspace argument, overhead and the transfers from DESIGN, ENERGY and the supervisor comparison are hand arguments without independent review. This comparison uses their linked local statements and the [same external search scope](adaptive-cut.md#5-comparisons-and-verification). No priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/groups.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Groups.lean")
node graph/github_math.cjs "$d/groups.md"
```
