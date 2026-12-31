# Tied deletions in the triangular representation

**LIFT · one endpoint with all temporary inequalities charged.** This is a sufficient rule. Its cost is a number of inequalities in a pair. It gives no converse compilation into a circuit. It uses the [endpoint count](endpoint.md) and the [reviewed triangular representation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `a0914b44ee47bc9553c7d4aeb79983d46ce681e4`.

## How to pay for a change within the old column supports

On any one inherited table take a physical slack row $`s=(s_j)_j`$ with multiplier column $\mu$. Suppose we want new coefficients $`t_j\ge0`$ with $`s_j=0\Rightarrow t_j=0`$. Require the aggregate change of all products on the two sides to have the common affine form of (1). This allows a different factor of change for each column.

If $`t=\rho s`$ use the scalar weight $\rho$, including zero for full deletion. For every other changed row use
```math
 B=\max_{j:s_j\gt0}t_j/s_j,\qquad s^{(1)}_j=t_j/B,\qquad
 s^{(2)}_j=s_j-t_j/B.                                                  \qquad (13)
```
These are genuine preimages in a new lift. Replace the old inequality by two nonnegative slacks summing to the original affine slack through an equation. The two multipliers both equal $\mu$. This costs **one extra inequality** per split. Select the two slacks as in (13) at each matched column. Weights $`(B,0)`$ now realize the prescribed row. Thus a single feasible vector in $`\mathbf1+K`$ on the enlarged table kills all second slots plus all whole rows designated for deletion. Each split is paid back once. Zero products can be dropped once as well. If there is any deletion the vector lies at the endpoint on that ray. All its zeros are one extremal tie in (2).

One may start with preimages attaining the union of attainable supports per column, by averaging one feasible witness for each possible positive slack. The [adaptive obstruction](adaptive.md#4-testing-every-slot-of-an-apex-column) still applies to this operation. It tests the original multipliers and precisely that union of supports. The construction here implements such a change as a paid endpoint on a specific extension. It does not assert equality with (2) on an unsplit table. For related changes in a fixed cone of multiplier columns see [the earlier normalization](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-normalize/normalization.md#3-two-signed-lists-with-exact-price-balance).

## A direct test before splitting

For positive and negative products paired so that $`B_i^+=\rho_i B_i^-`$ as single matrices with $`\rho_i\gt0`$, discard joint zeros. Suppose every remaining pair satisfies this identity. Let $`l=\min_i\rho_i`$ and $`u=\max_i\rho_i`$. The positive slack sum equals the negative plus a nonzero nonnegative target slack, so $`u\gt1`$. If $`l\ge1`$, subtract the entire negative table on both sides. Weights are zero on the negative side and $`1-1/\rho_i`$ on the positive side.

If $`l\lt1`$, let $`g(r)=a r+b`$ interpolate $`g(l)=l`$ and $`g(u)=1`$. It satisfies $`g(r)\le\min(r,1)`$ on the interval. Use
```math
 \theta_i^+=1-g(\rho_i)/\rho_i,\qquad
 \theta_i^-=1-g(\rho_i).
```
The common change is $`-aS_X-bS_Y`$ in terms of the two slack tables, so is affine. All positive slots at the minimum and all negative slots at the maximum vanish **together**. This gives a tie on the original table. Even in strict triangular systems, ratios need not be constant across columns within one row.

## After one actual path

Consider a strict triangular lift pair with common coefficients, using the two caps of the review. A common exposure fixes each strictly optimized interval to its appropriate endpoint throughout both optimal faces. Substitute those endpoints, working backwards in the suffix to express each in the remaining variables. For a fixed coordinate its other inequality can go too, by strict positivity of the original width on every feasible suffix. The free intervals still have strictly positive widths on all feasible suffixes. Indeed any such suffix extends through the prescribed later endpoints. The signed linear coefficients of the new intervals and outputs are common to the two systems, with possibly different offsets and translations. This remains true after projection and iteration. Count the removed coordinates once, including their forced rows. The following uses just the remaining $g$ coordinates.

Equivalently, start from an exact homogeneous derivative circuit after removing strict gates on one path. Write every surviving physical maximum as a linear expression plus one positive part in topological order. Substitute only the linear expressions, retaining fan-out and raw bypasses. Write
```math
 z_i(w)=w\cdot v_i+\sum_{j\lt i}a_{ji} r_j(w),\qquad
 r_i(w)=[z_i(w)]_+,\qquad h_n(w)=w\cdot v+\sum_i d_i r_i(w).
```
The associated $`4g`$ inequalities are
```math
 0\le p_i^\pm\le b_i^\pm+\sum_{h\gt i}a_{ih}p_h^\pm,\qquad
 b_i^+-b_i^-=d_i .                                                     \qquad (14)
```
The outputs are $`v^\pm+\sum_i v_i p_i^\pm`$ with $`v^+-v^-=v`$. Choose the common padding backwards so every width is at least one on both feasible suffixes by compactness. Elimination in increasing order gives support $`w\cdot v^\pm+\sum b_i^\pm r_i(w)`$ and hence the exact required difference. This version uses two offsets per coordinate and needs no appended output cap. The restricted pair in the preceding paragraph also has form (14), taking the differences of offsets and translations.

Use all positive image vertices as columns and the facet prices $W$ as before. For each column $j$ choose a generic price exposing that positive vertex alone. A matched bit string $`\sigma_{ij}\in\{0,1\}`$ takes the upper endpoint for positive gaps and the lower for negative ones. Choose either at ties, the same on both sides. Elimination gives the old matched column on both sides by uniqueness of the summands of a positive vertex. On any facet price the common multipliers of lower and upper slots at $i$ are respectively $`[-z_i]_+`$ and $`r_i`$.

## Make many widths vanish at one endpoint

Choose new offsets backwards over the finite columns. At coordinate $i$ put
```math
 \begin{aligned}
 F_{ij}^-&=\sum_{h\gt i}a_{ih}p_{hj}^-,&
 F_{ij}^+&=d_i+\sum_{h\gt i}a_{ih}p_{hj}^+,\\[0pt]
 m_i&=\min_{\pm,j}F_{ij}^\pm,&
 \bar b_i^-&=-m_i,\qquad \bar b_i^+=d_i-m_i,\\[0pt]
 U_{ij}^\pm&=F_{ij}^\pm-m_i,& p_{ij}^\pm&=\sigma_{ij} U_{ij}^\pm.
 \end{aligned}                                                        \qquad (15)
```
These $p$ values are the new ones. Use as coefficients of the two slots $`p_{ij}^\pm`$ and $`U_{ij}^\pm-p_{ij}^\pm`$. They are nonnegative and supported in the respective old slacks by the matched bits and strict original widths.

For either side their payment sum at column $j$ and price $w$ telescopes as follows.
```math
 \sum_i\left([-z_i]_+p_{ij}^\pm+r_i(U_{ij}^\pm-p_{ij}^\pm)\right)
   =\sum_i r_i\bar b_i^\pm-w\cdot\sum_i v_i p_{ij}^\pm .                 \qquad (16)
```
Indeed $`[-z_i]_+-r_i=-z_i`$, cancelling each signed suffix term once. Moreover the differences $`p_{ij}^+-p_{ij}^-`$ are unchanged by backward induction using the same bits and offset differences. Thus (16) shifts the two old tables by the same affine matrix. Equations (13) and (1) realize the new pair for **all** prices. We need no claim that the new widths stay nonnegative outside the chosen columns. The final systems are the slack lifts, so no extra interval constraints are charged.

For $`e=1`$ test the lower slot, and for $`e=0`$ test the upper. Count triples $`(i,\pm,e)`$ for which
```math
 \text{every }j\text{ with }\sigma_{ij}=e\text{ satisfies }F_{ij}^\pm=m_i .  \qquad (17)
```
An empty class qualifies. Write $L$ for the number of qualifying triples. Every one of these slots vanishes on all columns. Hence the final pair costs at most $`4g-L`$. This includes all repairs for (13). A row already zero earns one deletion from $`4g`$, with no separate credit. If starting from a pair costing $M$ before redesign, the guaranteed net loss is $`M-4g+L`$, which can be negative.

* At each gate with no later consumer, $`F^-`$ and $`F^+`$ are constant over the columns, so at least two slots disappear from one side. They disappear on the same endpoint across all such gates.
* For a set closed under later consumers, suppose the full width differences $`d_i+\sum_{h\gt i}a_{ih}(p_{hj}^+-p_{hj}^-)\ge0`$ on every column throughout that set, including at lower endpoints. Then all its negative widths vanish. Induct backwards. All later relevant negative values are zero, hence $`F^-_{ij}=0`$ and $`F^+_{ij}\ge0`$ for every column. The reversed signs give the other side.
* For example, a binary tree of maxima over all word scores uses $`2^n-1`$ gates. At each column the width difference is the coefficient of the gate's positive part in the backward evaluation with later winners fixed. It is one along the winning route and zero elsewhere, since an operand of a maximum is passed with coefficient one or zero. Thus all negative slots disappear. Taking a simplex over the words directly already costs $`2^n`$. The example illustrates a simultaneous tie only. For polynomial $g$ and large $n$ disappearance of the whole negative system is impossible by the [ordinary correlation lower bound](https://arxiv.org/pdf/1307.3543v6#page=3).

**Adverse example for constant ratios.** On $`C_2`$ take scores $`0,x,y,x+y+z`$ and use
```math
 r_1=[x]_+,\quad r_2=[x+z]_+,\quad r_3=[r_1-y-r_2]_+,\quad
 h_2=y+r_2+r_3 .
```
Use $`b^-=(1,3,1)`$ and $`b^+=(1,4,2)`$. At prices $`(2,0,-3)`$ and $`(1,3,-2)`$ the first bit is one and the last bit is respectively one and zero, with no ties. The first lower slack has positive-to-negative ratios $`3/2`$ and $1$ on these columns. Its multiplier is nonzero somewhere on $W$ by positive spanning. Both prices expose vertices, since the maximizing lifted corners are unique. The coincidence of the price multipliers does not imply proportional products. Equation (15) instead gives all negative widths zero and positive widths $`(\sigma_3,1-\sigma_3,1)`$ on each column.

**Rate gap.** The cost $`4g-L`$ bounds $`V(n)`$. The outstanding inequality at a record for $V$ would require this cost, or a different costed child, to be at most $`V(m)f(n)/f(m)`$. Neither comparison with the circuit count nor a large $L$ on a freely chosen expensive tree guarantees it. There is no deduction of a smaller signed circuit from these slack systems.
