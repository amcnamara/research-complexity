# What survives both orders

**For two prescribed disjoint groups, the surviving graph can be identical, gate for gate.** This includes the residual restrictions in the [proposed size recurrence](collapse.md#what-would-make-a-recurrence-work). Exactly two maxima need ever become strict on the two orders before the subsequent refinements. More generally the sharp number is $l$ for a fixed family of $l$ disjoint nonempty groups. The construction permits all positive group weights.

There is also a statement uniform in the choice of groups. In the [single graph of the quadratic bound](collapse.md#removing-all-ordered-prices-in-one-graph), every order of a common family gives the same copied comparison gaps in **every** sufficiently small common signed perturbation. After restriction, matched families of actual witnesses can share all but $`O(k^2)`$ physical gates in their full ancestry, even when required to be within $`O(k^2)`$ gates of the cheapest such families. That bound counts both slots, losing inputs, ties and reconverging paths.

Both statements concern redesigns of a supplied cover. Neither preserves size minimality. They separate the charge of a surviving subgraph from the cost of changing the directions, as measured in [the reversal test](collapse.md#actual-changes-of-direction).

## Prescribe the groups before the graph

Use the [sprint model](../../../../SPRINT.md). Let $`\mathcal A`$ be $l$ disjoint nonempty subsets of $`[k]`$ with total size $p$. For each $A$ choose a fixed $`h\in A`$ and put $`z_A=y_h`$. Define

```math
 \begin{aligned}
 R_A&=\sum_{i\in A}|y_i-z_A|
       +\sum_{\{i,j\}\subseteq A}|y_{ij}+2z_A|
       +\sum_{i\in A,\ j\notin A}|y_{ij}|,\\[0pt]
 b_A&=(z_A-R_A)_+,\qquad
 \Psi(w)=w-\sum_{A\in\mathcal A} b_A w_A.
 \end{aligned}
```

Here $`w_A`$ has height one, singles one in $A$, internal pairs $-2$ and zero elsewhere. As before $`H_x=e-c_x`$ denotes the apex minus a base vertex.

For $`w\in X=\{w:H_x\cdot w\ge0\ \forall x\}`$,

```math
 H_x\cdot w\ge\sum_A b_A (1-|x\cap A|)^2,\qquad \Psi(w)\in X .
```

Indeed for each positive $`b_A`$ with $`r=|x\cap A|\ne1`$, compare with the word in which the group is replaced by its marker alone. Holding all external positions fixed, the base-price difference in that direction is $`z_A(1-r)^2`$ on the ideal entries $`z_A w_A`$. Only singles and pairs touching $A$ can affect the change. Their errors enter with coefficients of absolute value at most one. The actual increase is at least $`z_A(1-r)^2-R_A\ge b_A(1-r)^2`$. This bound is independent of external membership. Apply it successively since the groups are disjoint and compare the final reading with the height. No comparison is needed for a one-hit group.

Each absolute value is implemented by $`|u-v|=2\max(u,v)-u-v`$ using signed slots. Use exactly one further maximum for $`b_A`$, comparing $`z_A+R_A^-`$ with $`R_A^+`$ for $`R_A=R_A^+-R_A^-`$. All other operations in the input map use additions and slot exchanges. It costs $`O(kp)`$ total gates. Composing a supplied graph of cost $s$ with $`\Psi`$ gives at most $`4s+O(kp)`$ gates. It covers the full wall family by [the high-chamber argument](collapse.md#full-coverage-including-arbitrarily-small-margins). Indeed at any interior high point the image is in $X$, the copied signed gaps keep its entire chamber inside an old high chamber after mapping, and adding back the displayed nonnegative coefficients makes every original reading nonnegative. A stable assignment, if supplied, pulls back with constant coefficients $`(1-|x\cap A|)^2`$ in the positive orientation and zero in the other.

### Identical physical restrictions

At **every** nonnegative combination $`v=\sum_A t_A w_A`$, all $`R_A`$ vanish, $`b_A=t_A`$ and $`\Psi(v)=0`$. Every absolute-value comparison is tied. The only strict maxima are precisely the $`b_A`$ comparisons with $`t_A\gt0`$, each oriented toward its first input. In particular for $A,B$ the strict labels on the two orders are the same two, in opposite order of first appearance. Each is supplied by a fixed set of predecessors.

Taking an exposed face of every wire bypasses exactly the strict maxima and keeps both arms of every tie. Thus for any common set of groups present the exposed graph including the labels and all surviving operations is identical. Further common exposures and projections preserve identity. For example keep one common marker per present group by a negative single penalty on the others and project to the remaining positions. Whenever the free instance has at least two positions these are full residual covers by [the restriction argument](collapse.md#what-would-make-a-recurrence-work). All further prunings using the same rules on these identical graphs can be matched, including prunings of minimum cost. This is an existence of complete overlap. It does not force an arbitrary pair of choices to agree.

The strict count is optimal for the prescribed families. In any full cover one high chamber contains the successive ordered truncations for small $t$. At each step a word with one representative in each earlier group and no other positions has zero earlier gap and positive current gap. In a nonnegative identity for that word on the high chamber, at least one comparison becomes strict for the first time. These $l$ comparisons are distinct by persistence. This uses only [the leading-sign argument](../../../../../parity-of-optimization/runs/parity-dec31/reports/winning.md#setup-and-result).

The exact count fixes the groups before redesign. It does not provide one graph with $l$ strict labels over all *choices* of those groups.

## One redesign before the groups

Use instead the map $`\Phi`$ in [the quadratic bound](collapse.md#removing-all-ordered-prices-in-one-graph) at `c6b913b3c5b61cc7a7abf50b4c338ea45f5feb5c`. This costs $`4s+O(k^2)`$ for all families. Fix a common unordered collection of disjoint groups and use two mixtures $`v,v'`$ with all their weights positive, assigning successive groups in each order weights with ratio less than $`1/4`$. Then on an ambient open ball about zero,

```math
                         \Phi(v+\delta)=\Phi(v'+\delta).                         \qquad (1)
```

The ball may depend on the weights. There is no prescribed lower bound on the perturbation size or final margin. For a finite family of orders take the common smaller ball.

### Proof of (1)

Write $t_A$ for the weight on group $A$ in one of these mixtures. In the defect $E$ of the cited map there are three cases.

* For a pair in $A$, the two clipped singles near the mixture are $`t_A+\delta_i,t_A+\delta_j`$. Both positive parts $`F_3,F_4`$ use their nonzero branches. The pair field is $`-2t_A+\delta_{ij}`$. The contribution to $E$ is exactly

```math
 \left|\delta_{ij}+\delta_i+\delta_j-3|\delta_i-\delta_j|\right|+|\delta_i-\delta_j|.
```

* Between distinct groups, or from a group to an unused position, both positive parts stay zero by strict separation at the center. The contribution is $`|\delta_{ij}|`$.
* With both positions unused every field is already a perturbation.

Hence $E$ is independent of the weights locally and vanishes at zero perturbation. Each original group remains an entire active band. Its top value is $`t_A+\max_{i\in A}\delta_i`$, so its subtracted coefficient is $`t_A+\max_{i\in A}\delta_i-16kE`$. Any additional active bands are confined to the unused positions and determined by their perturbations and $E$. Subtracting these terms cancels the entire dependence on the original group weights. This proves (1).

### Copies, ties and actual residual witnesses

Let $`n=k-p\ge2`$ positions remain free. Expose the wires at each mixture, apply the same marker penalty $d$ fixing one member of each group, and project to the height and free coordinates. By (1), before projection, all original copied gaps at $`v+\delta`$ are identical to their counterparts at $`v'+\delta`$. This holds for all directions at once. At the mixtures the copied maxima are tied, and under the marker penalty their strictness and bypass decisions agree. The only differences of surviving topology are within the auxiliary graph of at most $`R=O(k^2)`$ gates.

Here is a check that **actual** projected contact labels also agree on a common dense set. The positive slot of each copied wire is its original support evaluated on $`\Phi`$, plus a negative slot depending only on $y$. The latter fact follows inductively from the signed arithmetic, including height represented by adding its raw price to a slot depending only on $y$. For each direction $z$ on the free coordinates including height, use

```math
                 v+\epsilon d+\epsilon\tau z,\qquad \epsilon,\tau\downarrow0
```

with $\epsilon$ sufficiently small for fixed $\tau$, then $\tau$ sufficiently small. Equivalently, take the one-sided directional derivative at $v$ in direction $`d+\tau z`$, then the derivative of this new support at $d$ in direction $z$. For finite polytopes this gives the support of the two successive exposed faces projected to the stated coordinates. Equality (1) makes the first term of the positive slot identical through these operations, without requiring that this term separately be convex. All functions involved are piecewise linear with finitely many pieces.

The residual negative slots have no height dependence. On a dense relative open part of each generic simple wall they are locally linear, by removing equality hyperplanes for their finitely many slopes. This removal can be made simultaneously for every order. Adding a locally linear function preserves differentiability and its failure. Thus the retained copied maxima with nonpoint faces are the same labels. Every auxiliary maximum has a point face there. This argument allows multiple witnesses and shared predecessors. It does not use a rule for deciding which of the many height breaks is useful.

### Quantifying the common ancestry

Work after those strict bypasses, retaining physical labels for every surviving operation and allowing discarding. Consider any subset $J$ of retained copied maxima that witnesses every generic simple residual wall by at least one member on each price. Such subsets exist by full coverage and density. Sufficiency is the same for all the orders, since it can be tested on the common dense parts above and the union of nonpoint loci of a finite set of maxima is closed. In particular the sufficiency test is unchanged by keeping just the subgraph of all predecessors of $J$.

For each order $\sigma$ let $`T_\sigma(J)`$ be that subgraph's physical gates including $J$. Its portion on copied labels is an identical set $`C(J)`$ for all orders, including copied additions. Indeed the full ancestral walk takes both branches at retained maxima, uses the same bypasses and cannot reenter the copy once it reaches the auxiliary graph. Thus

```math
 L(n)\le |T_\sigma(J)|\le |C(J)|+R,\qquad
 \left|\bigcap_\sigma T_\sigma(J)\right|\ge |C(J)|\ge L(n)-R .
```

Even the union contains at most $`|C(J)|+R`$ gates since all auxiliary labels belong to one graph. Taking a sufficient $J$ minimizing $`|C(J)|`$ gives a simultaneous choice within $R$ of the cheapest sufficient full ancestry on **each** order. This is a comparison of sizes in the given graph, with no assumption of a unique witness or a unique minimizing subset. For example, if $`n\ge k/2`$ and $`L(n)/k^2`$ grows without bound, this common portion alone is at least $`(1-o(1))L(n)`$.

This proves why the [fractional overlap premise](collapse.md#what-would-make-a-recurrence-work) would need a restriction on the supplied graph or a different choice argument. Neither existence of heavily overlapping choices nor a redesign yielding identical graphs proves that all choices in a size minimum behave this way. Conversely the small union of strictly decided gates gives no upper bound on the common tied subgraph. The exact coverage, approximation, last comparison and extra break controls in [the main proof](collapse.md#controls-and-verification) apply. No bound on a residual intersection polytope or class conclusion is used.

## Scope and checks

For related work see the [single-code subtraction](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/components.md#independent-coordinates) and [leading-level restrictions](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/levels.md#all-approaches-and-a-missing-cost-bound) at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The added conclusions here are simultaneous removal of a prescribed family for all positive weights, exact physical identity under refinement and order independence of the universal map on perturbation balls. Literature gaps are as in [the comparison](orders.md#exactness-controls-and-attribution). Independent review and priority are open.

[Common.lean](Common.lean) verifies the finite error estimate, full payment, absolute-value slot and local scale cancellations. The six reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](common.py), using [the gate fixture](suppliers.py) and [the universal map](collapse.py), covers 202 families on five positions, 1,081 orders, 3,601 truncations, 879 order matches at signed perturbations and 606 further mixtures. These are checks on the maps and auxiliary comparisons. The fan, derivative, full graph and ancestry arguments are written proofs.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge
python3 -B "$d/common.py"
node graph/github_math.cjs "$d/common.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Common.lean")
```
