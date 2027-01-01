# Charge the best lift of the whole sum

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · author strengthening of [the obstruction](tuple.md) at `27815582f29028e04a66c9dc9cb876ceb2a97056` and [its sharpness](threshold.md) at `da8756f7a487d9cfd91753a5a3068d09f599e754`.

## Verdict on the short tuple

The proposed universal recovery fails. Fix the polynomial body $H$ of [Sections 3–5](tuple.md#3-geometry-needed-on-a-closed-cell) for the [direct table](../../../../../objective-mixtures/MODEL.md). Let $R$ be **any** nonempty additional polytope, including a point. Write $`Q=H+R`$ and $`a=\mathrm{xc}(Q)`$, allowing a full redesign of the lift. Every admissible tuple in [test (2)](../../../../TRANSFER.md#6-coordinated-recovery) satisfies

```math
 3^m\le a^t2^m .                                                       \qquad (6)
```

This removes the additive $d$ even when only the cost of the sum is known. One implication is the following sharpening of [inequalities (1) and (3)](threshold.md#what-is-optimized), under the same dimension condition $`h=1+\ell+\binom\ell2\le d-1`$, $`\ell=\lceil m/t\rceil`$, and $`p\ge\mathrm{xc}(H)`$.

```math
 (3/2)^{m/t}
 \ \le\ \min_{R:\,\tau_m(H+R)\le t}\mathrm{xc}(H+R)
 \ \le\ p+2h+128(\ell+1)^4(3/2)^\ell .
```

In particular $`\mathrm{xc}(R)\ge(3/2)^{m/t}-p`$ for any feasible addition. At fixed $`K\gt2`$ with $`p=o(n^K)`$ the lower estimate on tuple length is now $`m\log(3/2)/(K\log n)`$ for every retained sum within budget $`n^K`$. The construction in [the sharpness proof](threshold.md#reuse-and-leading-constant) reaches that leading constant for $`m/\log n\to\infty`$. Just one chosen polynomial budget disproves the universal quantifier. Separately, [the chain count](chains.md) at `c4224ae3583e44f29283d4becf4db24c3fbea759` gives a guarantee for all unchanged bodies below exponent four by a fixed margin.

## Move one column at a time

Write $T_P(v)$ for the nonnegative deficit of a point of $P$, considered as a function of the mixture. Use the positive pair coordinates of [Section 1](tuple.md#1-one-color-for-a-whole-row), with the physical embedding understood. Write $`c_x=b_x/L`$ for the vector with reading $`M_x`$. By [Section 4](tuple.md#4-keeping-every-column) there are a single $`\gamma\ge1`$ and a point $`u_h\in H`$ per vertex $h$ of $H$, independent of the row and word, such that

```math
 T_H(u_h)\le T_H(h),\qquad u_h-c_x/\gamma\in H\quad\text{for every }x.
```

The second inclusion holds first for each vertex winning strictly somewhere, then for the chosen dominating convex combination. No requirement is made that a vertex which wins only on a tie has a strict win.

For each vertex $z$ of $Q$ fix a decomposition $`z=h+r`$ into vertices by exposing it. On a mixture set $`T=T_Q(z)=T_H(h)+T_R(r)`$. At scale $`\lambda\gt\gamma`$ the actual column of the dilated sum is $`S_\lambda=M_x+\lambda T`$. Use this point **of the original sum** to compute an auxiliary column.

```math
 y_{x,z}=\frac{(\lambda-\gamma)z+\gamma(u_h-c_x/\gamma+r)}{\lambda}
 \in Q,\qquad
 Y_{x,z}=\lambda T_Q(y_{x,z}).
```

By affinity in the point argument,

```math
 \begin{aligned}
 Y_{x,z}
 &=M_x+\gamma(T_H(u_h)+T_R(r))+(\lambda-\gamma)T,\\[0pt]
 S_\lambda-Y_{x,z}
 &=\gamma\big(T_H(h)-T_H(u_h)\big)\in[0,\gamma T].
 \end{aligned}
```

This one identity includes every loser, however small its gap. The discrepancy is independent of both the word and the $R$ component. In particular

```math
 (1-\gamma/\lambda)S_\lambda\le Y\le S_\lambda,\qquad
 Y=S_\lambda\quad\text{at every contact}.
```

Support is unchanged by any positive dilation of $Q$, even when actual entries change. Thus the argument proves (6) also at the original scale. To see the charge, take any lift of $Q$ and fix one preimage per $`y_{x,z}`$. Pairing its inequality slacks with the row's optimal support multipliers gives the displayed $Y$ simultaneously for all columns, scaling the multipliers by $`\lambda`$. This costs at most $a$ terms in a smallest lift, even if that lift has no variables for the original summands.

## Equality of support costs

More precisely, let $D$ be the deficit table at vertices of $Q$. Each positive support column of $S$ is a union of positive support columns of $D$. Expand the corresponding $`y_{x,z}`$ as a fixed convex combination of vertices and take precisely its positive coefficients. Conversely $D$ is the zero-word restriction. Hence $S$ and $D$ have the same integral and fractional positive rectangle cover numbers. In the forward construction emit each old rectangle at all new columns having a representative in that rectangle. Every positive entry still has at least one representative getting its full covering weight. This also proves equality of the smallest nonnegative rank **among tables with the prescribed support**, by forming the same convex combinations in an arbitrary such table. The argument works on any common row restriction. The numerical ranks of $S$ and $D$ need not follow from it.

Pulling back the $a$ rectangles of $Y$ by the legal separate maps and intersecting across the $t$ tests now gives (6) by [Section 1](tuple.md#1-one-color-for-a-whole-row). No auxiliary point is offered to either map as a vertex. Each crossed single hit may use its own failed test.

## Exact weights and their limit

For any $`0\lt\epsilon\lt1`$, let $J$ count **only** vertices $h$ of $H$ with a nonzero discrepancy function. Take $`\lambda\ge\gamma\max(1,J)/\epsilon`$. The same $Y$ then gives a relative approximation from below within $`\epsilon`$ at width $a$. Its terms are individually dominated by $`S_\lambda`$. For each of the $J$ vertices append the rank-one table

```math
 \lambda\big(T_H(h)-T_H(u_h)\big)\,
 \mathbf1_{\{\text{the fixed decomposition uses }h\}}
```

with weight $`\gamma/\lambda`$. This atom is also dominated by $`S_\lambda`$. The resulting sum is **exact**, at total weight at most $`a+\epsilon`$. The scale works for all further summands $R$ because $J$ and $`\gamma`$ depend on $H$ alone. The earlier [ESCAPE construction](../tp-escape/flags.md) and [independent review](../tp-check-contacts/review.md) at `53953758afc181a0f8088cba385858107269c6dc` establish a related contact and correction argument at width $`a+d`$ and total weight $`a+d+1`$ for their body. That review excludes the present claims. Here the dominating points permit charging everything except the correction to the optimum lift of the sum.

At unit cost per term there may still be $`a+J`$ terms. The [domination counterexample](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-dominance.md) warns against requiring a separate low-rank payment of such differences. Dilation changes the numerical instance. A bound on the exact jointly refitted width, even just for $H$, remains missing. This does not decide the unrestricted minimum of lift cost plus exact width.

**Verification.** In [Tuple.lean](Tuple.lean), `at_cost` formalizes the column union argument and (6) given the deficit cover and the support equivalence. `debit` checks the algebra, relative comparison, support and equality on contacts given the deficit inequalities. The hypotheses $`0\le U\le H\le T`$ there use $U$ and $H$ as the two component deficits. Run [the pinned replay](checks.md#lean). Both theorems printed only `[propext, Classical.choice, Quot.sound]`. The point construction, duality and weighted accounting are by hand. The [prior comparison](checks.md#sources-and-priority) applies. Independent review and priority of the combined results remain open.
