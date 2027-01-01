# The same separation preserves a supplied joint dictionary

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · conditional necessity test.** On the [fixed-winner mixture family](../../../../MODEL.md), let $`J(Q)`$ be the nonnegative width of all columns $`G_w(x)+T_w(q)`$ for words $x$ and vertices $q$ of $Q$. The [dilation identity](dilation.md) makes cheap shared shifted basis coefficients sufficient. The [separation](separation.md) rules out deducing them from individual slices, using the reviewed local input. Here we test the stronger premise of a cheap **joint** dictionary.

Suppose the input body $`Q_0`$ of [the separation](separation.md#geometry-required) has $`R(Q_0)=d`$, lift cost $a$ and $`J(Q_0)=b_0`$. We can choose the same parameters there so that for every sufficiently large dilation $`\gamma`$, the **one** body $`\gamma Q`$ satisfies

```math
 \begin{aligned}
 \mathrm{xc}(\gamma Q)&\le a+O(n^2),&
 J(\gamma Q)&\le b_0+O(n^2),\\[0pt]
 R(\gamma Q)&=d,&
 b_{\rm bas}(\gamma Q)&\ge(3/2)^{\lfloor r/100\rfloor}.
 \end{aligned}                                                               \qquad (1)
```

In particular, **if polynomial joint solutions exist**, [GROUP (33)](../om-group/local.md) at `ba4565429874f80e54c594f736824f27498f147b` and [its review](../om-check-regions/review.md) at `a5194517927facd9898cd69ab70ea4b9ee83f094` first give polynomial solutions with $`R=d`$. Equation (1) then supplies polynomial solutions on which the proposed basis criterion fails for every choice. This rules out a pointwise necessity argument in the positive case. Whether some different body can meet the criterion remains open. The polynomial local example alone supplies no bound on $`b_0`$.

## Two branches, actual slacks

Use [equation (4) of the separation](separation.md#a-body-enforcing-just-these-tests), with
```math
 \Delta_Z=h_Q-h_Z,\qquad
 \Delta_g=h_Q-h_{P_g}-\tau(h_{Q_0}-C).
```
All supports here are evaluated at the prescribed mixture. Both differences are nonnegative. Each vertex is in at least one branch. Fix its branch and a decomposition once for all rows. Give the two branches separate columns by setting the unused block of the column map to zero. These blocks share the same list of row functions across every mixture, including all ties.

For $`q=z+\tau(q_0-c)`$ in the second branch the actual deficit is $`\Delta_g+T_{P_g}(z)+\tau T_{Q_0}(q_0)`$. Extend old columns to nonvertices by fixed convex combinations. For $`\gamma\tau\ge1`$, use

```math
 G_w(x)+\gamma\tau T_{Q_0}(q_0)
 = (G_w(x)+T_{Q_0}(q_0))+(\gamma\tau-1)(G_w(0)+T_{Q_0}(q_0)).
```
The zero word wins throughout, so this needs only the old $`b_0`$ slots. Pay $`\gamma\Delta_g`$ once and $`\gamma T_{P_g}(z)`$ by the $`O(n^2)`$ slacks of the shared interval lift in the separation, taking only the test translates. Free equations have zero slack. A finite attained optimum and fixed preimages give this factorization even with unbounded fibers.

For a vertex from $Z$ use endpoint signs $`\xi_l`$ in the segment list, with singletons denoted by $`y_i`$. Such a vertex is extreme in $Z$, the image of a box. It has an endpoint representation. Now
```math
                T_Q(q)=\Delta_Z+K\sum_l(|D'_l|-\xi_lD'_l).
```
Outside word mode $`(0,1)`$, the loss is a nonnegative sum of actual pair and single frequencies. Add $`\gamma\Delta_Z`$ and the two endpoint indicators per segment, with row coefficients $`\gamma K(|D'_l|\mp D'_l)`$. This costs $`O(n^2)`$. Use a separate block for mode $`(0,1)`$ below.

## A common positive part in the remaining mode

Let $x$ range over **every** word of mode $`(0,1)`$. In pair coordinates write $`G_w(x)=\sum_e g_e(x)w_e`$. Fix $`A\ge1+\max_{e,x}|g_e(x)|`$. Both $`G_\mu(x)`$ and $`G_H(x)`$ are strictly positive by [the background estimate](marker.md#the-masks-and-a-background-with-one-tight-word). Indeed $H$ has no tight word of this mode. For any fixed sign $y$, $`\mu=(1-\beta)R_y^0+\beta A_y`$ and the only possible tight word at $`R_y^0`$ has loss $`g(\ell)\gt0`$ at $`A_y`$. Fix $`\kappa\gt0`$ below all these positive values.

Using the readings of [the closed tests](separation.md#linear-readings-for-the-signal), put
```math
 u=\min_i |D_i|,\qquad \sigma_i=\mathrm{sign}(D_i),\qquad
 h_+=\max(h,0),\qquad E=w-u A_\sigma-t\mu-h_+H .
```
Choose either sign at zero. The product $`u A_\sigma`$ is continuous, since a change of sign requires $`u=0`$. Here $t$ denotes the event coordinate of the tests. In particular $`t\ge0`$ everywhere. At exact tests $`u=L`$ and $`h_+=h`$. Even when $`L=0`$, test 3 gives
```math
 \|E\|_\infty\le
 t\|(1-\delta)\mu_\eta-\mu\|_\infty+\theta h\|H\|_\infty+\delta t+\theta h .
```
For fixed $n$ this is uniformly $`o(1)(t+h)`$ as $`\delta,\theta,\eta`$ decrease. Thus we can require the additional strict inequality
```math
            \Phi=\kappa(t+h_+)-A\sum_e |E_e|\gt0
```
on the exact tests, since $`t+h\ge\rho\gt0`$. First decrease $`\delta,\theta`$, then $`\eta,\rho`$ as in the separation. This estimate is independent of the final positive $`\rho`$. Include this one open condition in the same compactness argument before choosing $`\tau`$. It costs no extra tests or inequalities. Thus $`\Phi\gt0`$ whenever $`\Delta_Z=0`$. On the compact set $`\Phi\le0`$, if nonempty, $`\Delta_Z`$ has strictly positive minimum. Choose $`\gamma`$ large enough that $`\Phi+\gamma\Delta_Z\ge0`$ everywhere.

The following sum of nonnegative products uses $`2d+3`$ slots, with $`E_e^\pm=\max(\pm E_e,0)`$.
```math
 \begin{aligned}
 G_w(x)-uG_{A_\sigma}(x)+\gamma\Delta_Z
  ={}&t(G_\mu(x)-\kappa)+h_+(G_H(x)-\kappa)\\[0pt]
    &+\sum_e\big(E_e^+(A+g_e(x))+E_e^-(A-g_e(x))\big)
       +(\Phi+\gamma\Delta_Z).
 \end{aligned}                                                              \qquad (2)
```
The last column factor is one throughout this block.

## Payment from singleton endpoints

For $`\mathcal S=\{S\subseteq[\ell]:1\le |S|\le2\}`$ and $`\sigma_S=\prod_{i\in S}\sigma_i`$ write
```math
          G_{A_\sigma}(x)=a(x)+\sum_{S\in\mathcal S} b_S(x)\sigma_S .
```
This follows from the pair expansion of the selector masks. Take $`M\ge\max_{S,x}|b_S(x)|`$. Set $`a_i=1_{\sigma_i\ne y_i}`$. Add to (2) the terms
```math
 uG_{A_y}(x)+
 \sum_{S\in\mathcal S}u\left(b_S(x)(\sigma_S-y_S)+2M\sum_{i\in S}a_i\right).
```
The first slot uses the column's selector $y$. Each parenthesis is nonnegative, since different products require a mismatch. For each $S$ use at most four row functions, $u$ times the indicators of the patterns of $`\sigma|_S`$, with the indicated parenthesis evaluated at the pattern as column factor. This adapts [the mismatch payment (3)](../om-kernel/polygons.md) at `3391df6e052b18af605ce7f92c23023a1f396ec1` to a variable magnitude on the full simplex.

The sum just added equals $`uG_{A_\sigma}(x)+2M\ell u\sum_i a_i`$ since every position occurs in exactly $`\ell`$ sets. Leave the pair-sum segments unchanged. For each singleton endpoint sign $`y_i`$ use its indicator with the residual
```math
                 \gamma K(|D_i|-y_iD_i)-2M\ell u a_i .
```
This is a fixed pair of row functions per singleton, evaluated separately at the two possible endpoint signs. It is nonnegative for $`\gamma K\ge M\ell`$, since a mismatch pays $`2\gamma K|D_i|`$ and $`u\le |D_i|`$. The deduction vanishes on ties. Cancellation gives exactly $`G_w(x)+\gamma T_Q(q)`$ on every row, including when the vertex loses. The total width is $`b_0+O(n^2)`$ with one common dilation. It can also meet [GROUP (17)](../om-group/slice.md#exact-width-of-a-single-translated-slice). The lift cost, local ranks and simultaneous obstruction survive this dilation, proving (1).

## Checks and limits

[Joint.lean](Joint.lean) checks six pieces of the algebra, including the finite residual sum, monomial charge and endpoint sign. Lean 4.19.0 at trust zero with warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound`. [joint.py](joint.py) checks 48,000 entries of the remaining mode in the small [regions fixture](regions.py), including 8,580 losing sign entries, 960 common ties and 15 guard entries tied with the sign branch. It uses an old segment of constant scores and recalculates the guard support. The scale $`\tau=\rho/2`$ puts one probe exactly on a branch tie. This checks identities only. The proof for all mixtures, factor counts and parameter choices is by hand. The new argument awaits independent review. See [the comparison record](separation.md#verification-and-comparisons) for prior scope. No priority claim or unrestricted conclusion about $`B(n)`$ follows.

Replay the four sets of checks from the checkout root.

```sh
set -e
p=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases
for f in "$p"/*.py; do python3 -B "$f"; done
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for f in "../$p"/*.lean; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
done
```
