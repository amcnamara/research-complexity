# Sharing the projection among a linear number of shifted targets

**Upper control.** On the same [ordered split host and full closures](paths.md) one common list of monotone column permissions supports $`\Theta(P)`$ different binary targets, each in rank $`\Theta(P)`$. We can evaluate **all** these memberships simultaneously, exactly on the entire mask cube, and combine them to separate both closures. One implementation uses $`O(P^7)`$ physical gates including at most $`\lceil\log_2 P\rceil-17`$ NOTs, hence fits $`P^8`$ eventually. It reuses the actual projected linear systems. The selector reads affine ranks. This gives an example on all weights with paid NOTs. The [growing Hamming interval obstruction](sharing.md) applies under its own split hypothesis.

## Columns and meaning of a shifted target

Use the [reviewed groups](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) of the [WINDOW construction](https://github.com/amcnamara/research-complexity/blob/40cdfd0e51d172679391ac8538b1ddabe8a2018e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#model-and-consequence). There are $`N=\Theta(P)`$ groups of bounded size. Let $`d_i`$ count incidences with edges leaving group $i$, $`1\le d_i\le d`$ for a fixed constant $d$, and $`D=\sum_i d_i`$, with $`D+1\le v/1200`$ eventually. Each group lists the strings $z$ of its crossing addresses extendible to internal edge addresses using enabled tuples throughout the group. Each list is computed by a constant-size enumeration with positive AND and OR gates. Compute liveness (all lists nonempty) once. The permission $`p_{i,z}`$ is the AND of liveness and that string's list bit. All permissions together cost $O(P)$.

Take a common coordinate per group and per crossing edge. For each possible group string use one label

```math
 u_{i,z}=e_i+\sum_{e\text{ leaving }i} z_e e_e,\qquad
 \tau=\sum_i e_i .
```

The same edge coordinate occurs at both ends. The rank is $N+D/2$ since zero and unit strings supply the coordinate basis by differences, and all permissions are possible at the all-one input. Write $W$ for the span of enabled labels.

For each possible $(i,z)$ ask for membership of $`\tau+u_{i,z}`$ in $W$. These targets are distinct. Output the OR of the respective answers ANDed with $`p_{i,z}`$ at $O(P)$ additional cost. This is exactly $`[\tau\in W]`$. An enabled column belongs to $W$, so its addition preserves membership. Without any enabled column the nonzero target $`\tau`$ is absent. When liveness fails, all shifted targets are also nonzero for $`N\ge2`$ and the evaluator masks all outputs to zero.

On a live word let $`S_i`$ denote the affine hull of the listed strings. For $`\tau`$, selecting an odd number of columns per group gives exactly a point of its affine hull, and the edge coordinates impose equality across group boundaries. Thus all coherent assignments pass. On a negative, sum the given table parity equations within a group. Internal terms cancel and the resulting affine equation on the boundary holds for every listed string, hence on the whole hull. Simultaneous choices agreeing across all groups would sum to the impossible odd charge. Thus the decision is correct on both full closures.

For $`\tau+u_{i,z}`$, group $i$ instead selects an **even** sum of columns. Its possible address contributions are the direction subspace $`S_i+S_i`$. Indeed any even sum splits into two odd sums (including zero as two equal terms), and duplicate labels cancel. The target adds boundary offset $z$ to these contributions. Impose the **same** equality equations as before, replacing only this hull by

```math
 S_i^{(z)}=z+S_i+S_i .
```

This is a translate of $`S_i`$ with unchanged dimension. Its membership bits are positive functions of the ordinary hull bits by enumerating pairs. All local preparations for all targets cost $`O_d(P)`$. All target systems therefore have the same group scores $`r_i=\dim S_i`$, sums $`r(U)=\sum_{i\in U}r_i`$ and total $R$. They can have different answers when the queried column is absent.

## One exterior system per union and index

Here is an explicit joint evaluator. Fix a gap $`g\ge3`$, constant group bound $d$, and an anchor $a$. On a union $U$ of groups and integer $`0\le t\le D_U=\sum_{i\in U}d_i`$, use the [reviewed exterior projection](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md). For every query $(i,z)$ with $`i\in U`$ the exterior hulls are unchanged, so store the projection only once. At

```math
 r(\bar U)+t=a
 \qquad (1)
```

its signed entries describe exactly the projection of the equality equations with just the exterior hulls imposed. At the root use the fixed equations. When dropping a bin $B$ from parent $U$ to child $V$, select parent entries at index $t+j$ by

```math
 [r(\bar U)+t+j\ge a]\land[r(B)\ge j],\qquad 0\le j\le D_B .
```

Their OR gives the child exterior threshold. At a matched child the only successful guess is $j=r(B)$, giving a matched parent. The local hyperplane exclusions and their opposite signs at this rank use the same intersection thresholds as in [the projection recurrence](https://github.com/amcnamara/research-complexity/blob/40cdfd0e51d172679391ac8538b1ddabe8a2018e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#passing-the-exterior-equations-down-once). A nonempty proper intersection with a hyperplane strictly drops rank. Require nonemptiness separately. Append the local equations and eliminate the dropped coordinates on the two signs. Only one incoming parent supplies these data to any child. At (1) the system is exact regardless of the selected incoming parent. This computation contains **no target index**.

For each query still in $U$ one answer is required under (1). Accept a feasible query when $r(U)=t$. Reject an infeasible query whenever $`t\le r(U)\le t+g`$. For terminal unions of $g+1$ groups enumerate assignments to their boundedly many coordinates against the common signed exterior system and the local hulls, substituting $`S_i^{(z)}`$ at the queried group. This decides exactly at every match.

## Keep the queried group when combining answers

Start from $g+1$ balanced bins and keep all unions of $g+1$ bins. Split a largest bin into nearly equal halves until singletons. Nodes not using that bin persist. A union using it now has $g+2$ bins. All unions needed at the next stage are available by omitting one of those bins or by persistence. To see this, a new union containing one half can restore the other, and one containing both can restore an old outside bin.

For each query at this split let $C$ be the **one** bin containing the queried group and $`\mathcal B`$ the other $g+1$ bins. Only omit bins in $`\mathcal B`$ for this query. Write $`T_V`$ for its child answer with out-of-range indices set to zero. Compute

```math
\begin{aligned}
 p_B&=\max\Big(\{0\}\cup\{j+1:0\le j\le t,\ r(B)\ge j,\ T_{U\setminus B}(t-j)=1\}\Big),\\[0pt]
 T_U(t)&=\left[r(C)+\sum_{B\in\mathcal B}p_B\ge t+g+1\right].
\end{aligned}
\qquad (2)
```

The retained rank is added in unary, so this needs no complemented score.

* For a required true answer, $`j=r(B)`$ is available in each omitted bin, with a matched child at its own bottom rank. It contributes $`r(B)+1`$. The total is $t+g+1$.
* For a required false answer with surplus $`0\le e\le g`$, a bin of rank above $t$ contributes at most $`t+1\le r(B)`$. Otherwise the guess of its actual rank has a matched child with surplus $e$ and must fail. Larger guesses fail the rank test. Thus the total is at most $`r(U)=t+e`$.

This proves the joint induction. The terminal answers run upward only after the projections have run downward. There is no circular dependence through the query list.

## Price including the selector

For a split with $`M=1+D_U`$ the common projection costs $`O_{d,g}(M^4)`$ including all outgoing work. There are $O(M)$ indices with at most cubic work per index for selection and elimination. Per query and index, use AND gates, suffix ORs and at most quadratic unary counting work in (2). At most $`O_d(M)`$ queries are present. Thus the entire upward work per split is also $`O_{d,g}(M^4)`$ including all its queries and indices. Each terminal costs $`O_{d,g}(1)`$. At a stage of $b$ bins the number of splits is $`\binom{b-1}{g}`$ and $`M=O_{d,g}(N/b)`$ by largest-bin bisection. Consequently the joint price per anchor, including rank preparation, is at most

```math
 O_{d,g}\left(N^2+\binom{N}{g+1}+
 \sum_{b=g+1}^{N-1}\binom{b-1}{g}(N/b)^4\right).
```

For fixed $`g\ge4`$ this is $`O_{d,g}(N^{g+1})`$. Use one interval selector on $R$ for all queries. Take $`K=\lceil(D+1)/(g+1)\rceil`$ intervals and compute the threshold flags with $`\lceil\log_2 K\rceil`$ shared NOTs and $`O(D^2+K)`$ other gates by [balanced selection](receivers.md#selector-consequence). For each offset zero through $g$ use the selected interval start plus that offset as anchor. Prefix ORs of start flags supply root thresholds for that anchor. Gate each root answer at $t$ by the flag selecting anchor $t$ and by $`[R\ge t]`$. OR these over anchors per query and mask by liveness. This adds $`O_{d,g}(P^2)`$ binary gates. A feasible answer uses the anchor $R$, while every admitted anchor on an infeasible query has surplus at most $g$.

At $g=6$, $`D+1\le v/1200\le7\cdot 2^{\lceil\log_2 P\rceil-17}`$. Hence the claimed joint bound including all physical gates. At one *affine rank* interval of seven consecutive scores, the same computation takes the interval start as constant and uses zero NOTs. Neither statement supplies positive decisions on growing Hamming windows at a fixed degree.

**Scope of sharing.** Computing only one target by the reviewed construction already has a smaller $`O(P^6)`$ price. Separate copies per shifted query sharing the selector alone also give $`O(P^7)`$. The joint construction exhibits actual reuse of the entire exterior calculation, with no claim of an exponent improvement. The extra target outputs are optional. For example, in the final OR it suffices to keep all queries from one fixed group, since every live input enables a column there. A lower bound on producing all shifted answers would therefore miss the decision problem. The structural obstruction instead concerns the [final decision itself](sharing.md#the-class).
