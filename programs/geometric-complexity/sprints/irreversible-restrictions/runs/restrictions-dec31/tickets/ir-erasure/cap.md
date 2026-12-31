# An exact graph with simultaneous erasure and a dormant raw basis

**RECURSE · signed · author construction.** Fix the banks and register of [the packing test (27)](packing.md#graph-and-patches) at `46b341d76dc227ce2811c1726ddcb03679f9f7a4`. Write $`D_n=n(n+1)/2`$ and take integers $`1\le p\le u`$, $`K=2^p\gt4t`$. There is a single graph exact on **every real price** with the following properties for every choice of the patches in (27).

* One fixed set $H$ of $`12u+(4u+2)(K-1)`$ new gates suffices. Every position outside it is strict only on a fraction at most $`1/K`$ of the signs, even allowing all perturbations at each sign. Thus no $t$ outside positions recover a nonzero affine row with error at most one quarter, for **any** coefficients or decoder. Each fixed decoder still retains at least $`u^2-2|H|`$ mixed dimensions there. The same conclusions hold for the empirical $`H_t\subseteq H`$ in (28), using (28) for the short recovery claim.
* Before the original graph, there are at least $`u^2`$ independent raw rows of variation, all tied on every patch. Each of these comparisons has at least $`Ku`$ direct predecessors in $`H_t`$ in normalized wiring when $K$ is the least power of two strictly greater than $`4t`$. There are also genuinely varying outside predecessors.
* Starting from any exact homogeneous graph of cost $M$, the displayed implementation costs $`M+E`$, where

```math
      P_0=u^2+\binom u2,\qquad
      E=12u+(4u+2)(K-1)+(K+1)P_0+D_n.                                        \qquad (36)
```

Take $`M=G(n)`$ to measure the excess over the true optimum. The original graph is used exactly once. All its gaps tie on (27). The implementation has at least $`u^2`$ **other** strict gates on every such trial. Thus both its cost and its strict count miss the hypothetical counting record. The example defeats an inference from rarity and raw independence **alone**.

## Capping common penalties

Fix a binary word with feature vector $`q_*`$, meaning its singles and products. Suppose $`v=\sum_i \lambda_i v_i`$ with $`\lambda_i\ge0`$. Each $`v_i`$ is integral and maximized at $`q_*`$. For any input $w$, put $`r=w-v`$, let $`B\ge\|r\|_1`$ and form

```math
 v'=\sum_i\min(\lambda_i,B)v_i,\qquad w'=r+v'.
```

Then the scalar identity is

```math
               h_n(w)=q_*\cdot(w-w')+h_n(w').                                \qquad (37)
```

Indeed compare any word with feature vector $q$ against $`q_*`$. Its residual gain is at most $B$. Each loss $`v_i\cdot(q_*-q)`$ is zero or at least one. If the word loses on any component whose coefficient is reduced, it still loses at least $B$ there after capping, and neither relative gain is positive. Otherwise its two gains agree. Taking the positive part and then the maximum proves the identity since the reference word is available. Equality at the cap suffices. This preserves the value even if the maximizing set changes. The component choices need only be valid pointwise. The formulas below implement the whole change continuously with signed linear operations and binary maxima.

## Extract a valid price on arbitrary inputs

Use $`U_0`$ for the unit bit of the register, and set

```math
 A_i=w_{x_i U_0}/2,\qquad Z_j=-w_{y_j U_0},\qquad
 s=\min_i |A_i|,\qquad \alpha_i=\mathrm{clip}(A_i,s).
```

Here $`\mathrm{clip}(x,c)=[x+c]_+-[x-c]_+-c`$ for $`c\ge0`$. We have $`\alpha_i=s a_i`$ for signs $a$ given by the signs of $A$, with arbitrary choices at zeros. The signs are only used for the proof. Starting with $`l_0=s`$, set $`z_j=\mathrm{clip}(Z_j,l_{j-1})`$ and $`l_j=l_{j-1}-|z_j|`$ in order. This uses $`7u-1`$ gates, including $`2u-1`$ for the absolute values and minimum in $s$ and $`3u`$ for the running clips and absolute values. On every price in (27), the raw readings return its signs and perturbations, $`s=1`$, and no perturbation is truncated.

For width $s$, signs carried by $`\alpha`$ and vector $z$ of norm at most $s$, define $`V(s,\alpha,z)`$ as the price of

```math
             -s(u+a\cdot x-U)^2+(u+a\cdot x-U)(z\cdot y).
```

All terms are linear in the three supplied readings except the products given by

```math
       s a_i a_l=|\alpha_i+\alpha_l|-s,\qquad
       a_i z_j=|\alpha_i+z_j|-s .                                            \qquad (38)
```

These identities also hold at width zero. The first products are used for distinct unordered pairs only. Reduce squares and drop constants exactly as in (27). For clarity, the single prices on $`x_i,y_j,U_k`$ are respectively $`-2u\alpha_i-s,uz_j,2^k(2u-2^k)s`$. The mixed prices on $`x_i U_k,y_j U_k`$ are $`2^{k+1}\alpha_i,-2^k z_j`$, and on $`U_k U_l`$ for $`k\lt l`$ they are $`-2^{k+l+1}s`$. The two products in (38) have multipliers $`-2,1`$ respectively. Unused coordinates are zero.

Write $`v=V(s,\alpha,z)`$. Its decomposition for (37) has coefficient $`l_u`$ at the unperturbed price and coefficient $`|z_j|`$ at perturbation $`\mathrm{sign}(z_j)e_j`$, all with this same $a$ and width one. Zero coefficients require no sign convention. At a signed unit perturbation an integer discrepancy $d$ has score at most $`-d^2+|d|\le0`$. All these prices are integral and have the same maximizing reference word, with $`x=y=0`$, $`U=u`$ and all unused labels zero. Ignore dropped constants in these comparisons. At a test price $`w=q_a(z)`$ we get $`v=w`$.

## Distribute the products, then use one copy of the graph

Split $`(s,\alpha,z)`$ down a complete binary tree of depth $p$. At prefix $b$ of length $k$ and width $`s_b`$, compute $`s_{b+}=[\min(A_{k+1},s_b)]_+`$, $`s_{b-}=s_b-s_{b+}`$. Send $`\mathrm{clip}(c,s_{b+})`$ to the plus child for each of its $`2u`$ payload coordinates $c$, and send the difference to the minus child. This costs $`4u+2`$ per internal node. At most one child has positive width because $`|A_{k+1}|\ge s`$. It receives the full payload. All other nodes of that level have zero width and zero payload. For $`s=0`$ everything sent is zero.

At each leaf $b$ apply (38) locally and sum the resulting prices. This still gives exactly $v$. Use one hinge per absolute value, with $`|x|=2[\theta_b x]_+-\theta_b x`$ and $`\theta_b`$ the last sign of the leaf. This costs $`K P_0`$ gates. On (27) every unselected leaf ties throughout. On the selected leaf **all** $`u^2`$ mixed gates are strict and respond, since $`|z_j|\lt1`$. Exactly the equal-sign pairs among the other products are strict. The prefix shifts with $a$.

To compute the cap from $`r=w-v`$, take the all-ones column $`\mathbf1`$ in price dimension, and use

```math
            L=I+\mathbf1\mathbf1^\top,\qquad B=2\|Lr\|_1 .
```

The inverse $`I-\mathbf1\mathbf1^\top/(1+D_n)`$ has absolute column sums at most two, giving the required bound. Use one hinge per absolute value, costing $`D_n`$. All $`D_n`$ gaps are zero on (27). These are the dormant rows.

Form $`s'=\min(l_u,B)+\sum_j\min(|z_j|,B)`$, $`z'_j=\mathrm{clip}(z_j,B)`$, $`\alpha'_i=\mathrm{clip}(\alpha_i,s')`$. These cost $`5u+1`$ gates. Since $`s'\le s`$, $`V(s',\alpha',z')`$ is precisely the capped $`v'`$. Form it once at cost $`P_0`$ by (38). Its products tie on all test prices because $`r=0`$ gives $`s'=0`$. Feed $`w'=r+v'`$ into every price input of the original homogeneous graph including its raw bypasses, and add the linear correction in (37). All original comparisons now tie on the test prices, since $`w'=0`$ there. Equation (37) proves global equality.

Take $H$ to be the initial extraction, all internal tree gates, and the $`5u+1`$ gates making the capped readings. This gives (36) and the claimed rarity. Each position outside $H$ is either tied throughout or on just one leaf's list. Any $t$ such positions can respond on at most $`t/K\lt1/4`$ of the signs, uniformly over patch choices. Apply (28) and the [parent's fixed-decoder argument](../ir-feasible/erasure.md#what-a-cheap-survivor-would-require). At most $`12u+2(K-1)+4up`$ gates of $H$ are strict on a trial, since only one node per level has a nonzero payload. This estimate also allows both width computations at every node.

## Raw rows and dense predecessors

In normalized wiring the $`Lr`$ gaps have raw coefficients on the $`u^2`$ mixed prices equal to the corresponding columns of $L$. All earlier readings depend on $w$ through $`A,Z`$ only. The mixed columns therefore have rank $`u^2`$, which is still visible as the coefficients of $`a_i z_j`$ in the raw variation. Choose that many independent rows. In the real graph the entire variation cancels on every patch, so all these rows can remain unused there.

For any one of the $`Lr`$ gaps, consider the two terminal children of a fixed prefix of length $`p-1`$. In the signed absolute value formula for their mixed products, the two linear terms have opposite orientations. For each $j$, their difference of routed perturbations is twice the plus payload minus the parent payload. In this difference both hinges of the final plus clip for coordinate $j$ have nonzero coefficients. The multiplier, up to an overall sign and the factor two, is the sum of the entries of this row of $L$ on the $u$ mixed coordinates with second index $j$. It is strictly positive. The other linear uses of these payloads sum across the two children, canceling their final clips, and the pair products in the first bank do not use them. Thus all $`2u(K/2)=Ku`$ hinge outputs occur with nonzero direct coefficients in (26).

On every sign reaching the parent, these clip gaps vary with $`z_j`$ even if the plus child has width zero. Off the parent they vanish. Thus $`p_i=2/K`$ there, which is at least $`1/(4t)`$ for $`K\le8t`$. This puts all those predecessors in the empirical common set. In addition each mixed leaf hinge contributes to every $`Lr`$ row with nonzero coefficient, with strict response confined to its own prefix. Its positive part varies with the sign and can be inactive. One cannot replace these outside predecessors by the common set in (29) without accounting for the residual.

## Budget and what the example rules out

Let $`t=\lfloor n/\log_2^3(2n)\rfloor`$, and take $K$ the least power of two strictly greater than $`4t`$. For large $n$, $`4t\lt K\le8t`$ and $`p\le u`$. The exceptional cost is $`O(n^2/\log^3(2n))`$, even below the parent's $`O(n^2/\log(2n))`$ allowance. The excess $E$ is $`\Theta(n^3/\log^3(2n))`$. At a hypothetical counting-scale cubic record, even a complete replacement at the same length incurs this excess over the true minimum. The strict count on each patch is $`\Theta(n^2)`$, compared to the $`O(n\log^2(2n))`$ record allowance for an affordable description. Most of the extra gates tie. Even deleting **all** additions would only pay back their insertion. The strict derivative alone saves at most $`P_0+12u+2(K-1)+4up-E`$ net relative to the original cost, a negative amount for large $n$. Further redesign might help but needs its own witness.

This realizes the simultaneous erasure condition with arbitrary actual sign patches, dense common predecessors and a full raw basis tied everywhere. It does not realize low total activity at an affordable minimum. Applying the construction anew after a short first step requires charging (36) at the current length. Changing the banks or using a different exposure is allowed to defeat the example.

## Attribution and checks

The [earlier tree test](../ir-feasible/split_check.py) and [common erasure](../ir-feasible/erasure.md) are read at `b8d3947135e45485e6f7c431dd80d86a88d28c0a`. The [historical control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) at `81a9c69df9ff40ecefe28213ffb707354b12f65e` changes the backward paths at centers with a zero single price. Here the claim concerns actual signs of the entire graph on a fixed register family. There is no claim about survival of individual slot fixes.

Penalty domination is classical. Compare [Gusmeroli and Wiegele, Theorem 2 and its proof](https://arxiv.org/pdf/1912.09739v4#page=6) ([journal](https://doi.org/10.1016/j.disopt.2021.100622)). Their discrete exact penalty criterion separates all infeasible values strictly from feasible ones at a threshold. Here the components already have a common optimal word, only the scalar is required, and **reducing** each coefficient to the same residual bound when necessary preserves positive relative gains. The switching construction and consumption of the original graph on a price identically zero on the patches are author deductions. Priority is open.

[Cap.lean](Cap.lean) verifies equality of the positive relative gains for a finite family, assuming nonnegative weights, the zero-or-at-least-one gaps, and a nonnegative bound on the residual gain. Its axiom report uses `propext`, `Classical.choice` and `Quot.sound`. The proof of these premises, wiring and costs is by hand. [cap_check.py](cap_check.py) checks exact rational arithmetic, including 20,480 word checks on 40 prices with $`u=3`$, of which nine prices change. At $`u=4`$, $`K=8`$ it checks all signs with a ternary perturbation grid. The common set has size 174, the excess is 450 and the outside strict counts are 18, 19 or 22. These finite tests do not certify a minimum.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-erasure
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cap.lean")
python3 -B "$d/cap_check.py"
node graph/github_math.cjs "$d/cap.md"
```
