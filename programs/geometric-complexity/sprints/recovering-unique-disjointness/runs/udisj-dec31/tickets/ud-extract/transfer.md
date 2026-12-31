# From grouped support slacks to a lower bound

**EXTRACT · Author proof for [slack](../../../../../../OBLIGATIONS.md).** This implication uses the witness as a hypothesis. It gives no existence guarantee. [Assignment](../../../../SPRINT.md). Historical project references on this page use main at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`.

## 1. The grouped implication

Let $`k,L\ge1`$ be integers and $`\rho\ge1`$ real. Partition the nonempty subsets $A$ of $[k]$ into $L$ groups. In group $j$ take a polytope $`T_j`$ with a real lift of $`b_j`$ inequalities, free equations, arbitrary affine output and possibly unbounded fibers. Choose one point $`z_{jB}\in T_j`$ for every subset $B$ of $[k]$, including the empty set, common across this group. For each of its rows assume a price $`w_A`$, scale $`\lambda_A\gt0`$ and number $`0\le\delta_A\le\rho-1`$ satisfying, when $`t=|A\cap B|\le1`$,

```math
 \frac{h_{T_j}(w_A)-w_A\cdot z_{jB}}{\lambda_A}
       =(1-t)^2+\delta_A,\qquad h_K(w)=\max_{z\in K}w\cdot z.
```

Then

```math
 1+\sum_{j=1}^L b_j\ \ge\ 2^{k/(8\rho)}. \qquad (1)
```

In particular $`Lb+1\ge 2^{k/(8\rho)}`$ if each $`b_j\le b`$.

**Proof.** Fix one preimage $`y_{jB}`$ for each point. Write a group's lift as $`Fy\le g,\ Hy=d`$, with output $`Py+p`$. Linear programming strong duality at the attained finite support gives $`u_A\ge0`$ and free $`v_A`$ with

```math
 P^\top w_A=F^\top u_A+H^\top v_A,\qquad
 h_{T_j}(w_A)-w_A\cdot p=g^\top u_A+d^\top v_A.
```

Hence the normalized slack on **all** columns equals $`u_A^\top(g-Fy_{jB})/\lambda_A`$. There is no constant left over. Both factors are nonnegative, including on entries with $`t\ge2`$. Extend the row factors by zero on every row outside the group and on the new empty row. Concatenating uses $`\sum_j b_j`$ factors. The column index set is identical across groups even though the point for that index can change.

Add one column factor identically one with row coefficient $`\rho-1-\delta_A`$ on nonempty rows and $`\rho`$ on the empty row. All entries are now nonnegative with value $`\rho`$ at disjoint pairs and $`\rho-1`$ at singleton intersections. This is a full nonnegative completion of precisely the partial matrix in [Braun and Pokutta, Theorem 4.4, p. 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). Their nonnegative rank bound gives (1). The empty row was never required to be an attained support slack.

**Scale.** Write $`D=n(n+1)/2`$ and take binary logarithms. With $`\rho=2`$ and one group, $`k=\lceil24\log D\rceil`$ gives $`b+1\ge D^{3/2}`$. With $`L\le D`$ and $`k=\lceil40\log D\rceil`$ one has $`D(b+1)\ge Lb+1\ge D^{5/2}`$. These choices fit $`k\le n`$ eventually. Either suffices for the combined bound $`a+b+1\ge D^{3/2}`$ with any nonnegative charge $a$ for the negative lift. To infer this for the minimum over all pairs, one must still exclude every cheaper pair, for example by proving the witness exists for each such pair.

## 2. How tightening supplies the hypothesis

Let $C$ be the binary correlation hull $`C_n`$ of the singles and distinct unordered products, or its image after taking a common exposed face and a linear projection on all three terms of $`R=C_n+Q`$. Support adds, and equality in the sum of support inequalities holds exactly at sums of maximizers. Each exposed face pulls back to a free equation on the lift.

For one group let points $`c_B\in C`$ have normalized slacks $`(1-t)^2`$ at $`t\le1`$. Pick one $`q\in Q`$ and any preimages in the positive lift of $`c_B+q`$, common across all rows. Replace every inequality right side by the maximum of its left side on the selected preimages. The new image $T$ is a polytope because it is a polyhedral image contained in the old bounded image. It contains all $`c_B+q`$. Each row has a singleton-intersection column, so

```math
 0\le\delta_A=
 \frac{h_T(w_A)-w_A\cdot q-h_C(w_A)}{\lambda_A}
 \le\frac{h_Q(w_A)-w_A\cdot q}{\lambda_A}.
```

Reoptimize on $T$. Its normalized slacks are exactly the hypothesized ones whenever the residual meets the upper limit. The same formula works for a different valid presentation of the same face if its inequalities are charged. Losing a row-dependent constant is harmless within the stated interval. An arbitrary cell-dependent error gives no such padding proof.

## 3. Adverse controls

* **Zero or box.** In the ordinary embedding use coefficient one on singles in $A$ and $-2$ on internal pairs. Every binary word scores $`2t-t^2`$ for its overlap $t$ with $A$, attaining one for overlap one. The box corner high on singles and low on pairs maximizes all rows, so the residual is zero even before tightening. This includes the singleton zero body.
* **Moving cube before fixing.** Let $`Q=\mu\sum_{i=1}^n[0,(n+1)e_i-\sum_j e_j]`$ in singles only, $`\mu\gt0`$. On any $k$ selected labels $K$ write $`q=\mu\sum_i z_i((n+1)e_i-\sum_j e_j)`$ with $`0\le z_i\le1`$. The singleton support of $Q$ is $`\mu n`$. For $`i\in K`$ its gap at $q$ divided by $`\mu`$ is $`n-(n+1)z_i+\sum_j z_j`$. At a minimizing $`z_i=m`$ among the selected labels this is at least $`n-(n+1-k)m\ge k-1`$. Choosing $`z=1_K`$ attains equality on all $k$ singleton rows. Thus the minimax gap before tightening is $`\mu(k-1)`$, including zero at $k=1$. This does not bound the gap below after reoptimization.
* **After fixing.** For $`k\lt n`$ fix one outside bit $`x_p=1`$ in all columns. Replace each selected single price by the same coefficient on its pair with $p$. The other prices are unchanged. At every word, including those outside the chosen columns, the score is $`x_p t-t(t-1)`$. Its maximum is one. All rows, singleton rows included, are constant on $Q$, so every common translation gives residual zero. This is the [pinned-bit repair](../../../../../../CONTROL.md#why-this-cannot-settle-the-problem).
* **Product factor.** If a polytope is added independently to both terms by separate product variables, fix one feasible preimage for that factor in every column. The tightened product constraints for it allow only outputs equal to the fixed one. Indeed the difference of any feasible point from that preimage satisfies all homogeneous recession constraints, and every recession direction has zero output under the linear part because the factor's image is bounded. This proof permits any scaling and unbounded fibers. It uses the product presentation. The [coupled example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/result.md) concerns a specific subtraction test, and the [repair review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) concerns specified translated changes. Neither implies a lower bound on the best residual after arbitrary redesign.

## 4. Provenance and checks

The external input is [Common information and unique disjointness, ECCC TR13-056, revision 5 of 23 June 2016](https://eccc.weizmann.ac.il/report/2013/056/), Theorem 4.4 as linked above. I checked its two levels, the unprescribed nonnegative entries, full index sets and exponent in that revision. The [journal paper](https://doi.org/10.1007/s00453-016-0132-0) appeared in Algorithmica. I use the published result without auditing the proof or equating all versions. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) is the factorization comparison for nested polyhedra. The [earlier single-translation argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/defect.md) already pads bounded row defects. Here the attained supports, disjoint row blocks and empty row give the single extra factor in (1). The [sprint brief](../../../../SPRINT.md) proposed this transfer. No priority claim.

[Grouped.lean](Grouped.lean) checks the single padding factor, nonnegativity, both levels and factor count for an arbitrary collection of groups with common width, allowing zero padding. Its inputs are the group factorizations and prescribed entries. The geometric and duality arguments, the external rank lower bound and the consequences are hand proofs. Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grouped.lean")
```
