# Rank one across a group, many indispensable exact choices

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [test](exposed.py) · [Lean identity](Section.lean)

The rank of the crossing matrix alone does not bound the number of representatives needed in a convex lower comparison with **no subtraction**. Here a specified group has rank one to the entire outside. Each choice of a given size is uniquely cheapest on some outside cut, even competing against choices of all other sizes. Yet the [paid comparison](tree.md) succeeds with two representatives per count on this same family.

## A strictly positive genuine input

Take $`4\le t\le s/2`$, $`2t\mid s`$. Use $s$ rare options $G$, their $s$ outside indices $H$, a marker $a$ and $s-1$ fillers. Write $`i=0,\ldots,s-1`$ for indices, and work in unnormalized units where a pattern of weight one has mass one. Put

```math
 \begin{aligned}
 w_i&=1+2^{i-10s},& W&=\sum_i w_i,& P&=\sum_i w_i^2,\\[0pt]
 B&=4s^2,& K&=\frac{s-3}{2((s-1)(t-1)-s+2)},&
 \epsilon&=2^{-9s}.
 \end{aligned}
```

Here $`0\lt K\le1/4`$ and $`\sum_i(w_i-1)\lt\epsilon`$. Take patterns on $G$ consisting of each pair with weight $`Z_{ij}`$ and each singleton with weight $`v_i`$ given by

```math
 \begin{aligned}
 Z_{ij}&=w_iw_j+K(w_i^2+w_j^2),\\[0pt]
 R_i&=\sum_{j\ne i}Z_{ij}=Ww_i+[K(s-2)-1]w_i^2+KP,\\[0pt]
 v_i&=\frac{Bw_i-(s-2)R_i}{s-1}.
 \end{aligned}
```

In particular $`R_i\lt 2s`$ and $`0\lt v_i\lt 5s`$. To complete a pattern of size $u=1,2$ give each outside label $x$ frequency $`(s-u)p_x`$, where

```math
     Bp_{H_i}=2-w_i,\qquad Bp_a=\frac{W+B}{s-1}-2t .
```

Distribute the remaining probability evenly among the fillers. For feasibility take a marker coin and independently a categorical choice of at most one index in $H$, with the indicated rates. Both totals are strictly between zero and one since $`(s-1)2t\gt W`$ and $`(s-1)s\lt B`$. Complete uniformly with fillers. Thus the option incidence is $`(Bw_i+R_i)/(s-1)`$ and the crossing entry is exactly $`Bw_i p_x`$, since $`(s-1)v_i+(s-2)R_i=Bw_i`$.

Give one additional mass unit to the uniform $s$-subset of the $2s$ outsiders. Finally put mass $`s^8`$ on the marker, $d=s/(2t)$ uniform distinct indices and the remaining $s-1-d$ uniform fillers. Denote the total mass by $M$. All pairs are positive. No fixed cell must give a single mask member. Sorting by incidence recovers $G,H$, fillers and marker in order. Indeed the dominant rates are $0,d/s,1-d/(s-1),1$, whose successive gaps are at least $1/s$, and the remaining mass is at most $`20s^2`$. In particular the option means are $`O(s^{-7})`$. The rational input fits [the grid](../../../../MODEL.md#the-registered-test). The scores have a common dyadic denominator of $O(s)$ bits. All further probabilities and weights involve bounded products of these denominators, small integers and the two fixed-size sampling rules. Even clearing all atom denominators using products of the possible binomial counts costs $`O(s^2)`$ bits. Pairs are generated directly from incidence rates and probabilities of two specified hits.

## Exposing every section

For $`T\subseteq G`$ of size $t$ let $`U_T`$ consist of the marker and the corresponding indices in $H$. Use $`W_X,P_X`$ for the two partial sums on any $`X\subseteq G`$, $`u=|X|`$. Then

```math
 Bp(U_T)=\frac{W+B}{s-1}-W_T .
```

Every $`X\cup U_T`$ has mean in $(7/5,8/5)$ by the dominant mean $1+td/s=3/2$ and the remaining mass bound. Thus the mean window keeps all these comparisons. With $`L(X,U)=MF(X\cup U)`$ we obtain

```math
 L(X,U_T)-L(T,U_T)=\frac{(W_X-W_T)^2}{2}
       +K(u-t)\left(P_X-\frac{P}{s-1}\right).                     \qquad (1)
```

Indeed the internal term is $`(W_X^2-P_X)/2+K(u-1)P_X`$. Subtracting incidences and adding the crossing leaves, up to the outside constant,

```math
        W_X^2/2-W_TW_X+K(u-t)P_X-KPu/(s-1)
```

by the chosen $K$. The final cancellation is `exposed` in [Section.lean](Section.lean), with its last scalar parameter equal to $P/(s-1)$.

When $u=t$, distinct selections have distinct sums by binary expansion. When $`u\ne t`$, first set all scores to one. Above $t$ the gap is at least $1/2$. Below $t$ put $j=t-u$. The gap is

```math
 j\left[\frac12-K\left(t-1-\frac{s}{s-1}\right)
                 +(j-1)(1/2+K)\right].
```

The first two terms inside the brackets sum to $`(t-1-1/(s-1))/((s-1)(t-1)-s+2)\ge1/(2s)`$. Restoring the scores changes any partial first sum by at most $`\epsilon`$, any second sum by at most $`3\epsilon`$ and hence (1) by at most $`20s\epsilon`$. This preserves strictness.

Thus a lower comparison by any convex combination of actual choices at $`U_T`$ must use $T$ alone. This includes weights chosen after the cut is given. The list needs $`\binom st`$ choices, exponential at $t=s/2$ and still superquasipolynomial for $`t=\sqrt s`$ on even squares. This conclusion uses a normalized convex comparison and the indicated group. Allowing an offset, total weight below one or discharging these positive tests separately changes the premise.

## Two choices suffice after subtraction

Use four trees on the recovered groups. Compare with the reference in which every score equals one. In the chosen mass units the change of any cut loss is at most $`1000s^5\epsilon`$. To see this, each option pair changes by at most $`6\epsilon`$, each row by $`6s\epsilon`$, and each singleton weight by at most $`20s\epsilon`$. The sum of absolute pattern weight changes is below $`30s^2\epsilon`$. For a fixed pattern the marker and index rates change by total variation at most $`10s\epsilon`$ by the displayed probability formulas, coupling the two independent draws and using identical filler completion on agreement. The pattern mass is below $`20s^2`$ and a mask contributes between zero and $`s^2`$. Both additional outside laws stay fixed.

In the reference each group is symmetric. The bound in [the additive estimate](tree.md#where-the-bound-is-exact-or-affordable) therefore applies with $`2000s^5\epsilon`$ at every node. The total subtraction is at most $`6000s^6\epsilon`$. Meanwhile the uniform outside unit alone gives at $v$ selected outsiders

```math
            1-v/2+\frac{s(s-1)}{2s(2s-1)}\binom v2 .
```

The first difference changes sign at the minimum $v=3$, where the value is $`(s-2)/(2(2s-1))\ge1/6`$. All other masks give nonnegative loss. This leaves at least $1/7$ after all subtractions, with $C=2$ and polynomial cost including the sorting circuit. The [replay](exposed.py) checks the sorting, strict gaps on selected probes and the actual final bills. The abundance of exact exposed choices alone cannot rule out the paid comparison.
