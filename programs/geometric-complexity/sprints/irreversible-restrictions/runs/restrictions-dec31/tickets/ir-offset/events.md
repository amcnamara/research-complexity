# Keeping every offset jump gives an exact rank criterion

ADVERSARY · Author result for the [signed model](../../../../../../OBLIGATIONS.md). Rates **Open**.

The [centered sums](moments.md) at `e0727cb8fe46d92848596d9a89310a4830a3c2e0` may compress many independent internal events. Suppose instead we keep **every individual jump vector** at an offset where the output slope is unchanged. Use one fixed physical graph throughout. With a full set of offset directions, these vectors span precisely the part of its nonlinear variation invisible to the scalar. The remaining issue is how much variation one child retains.

## Two sets of real probes

Write $`H=h_m`$ on the original prices $`w=(v,F)`$, singles and pairs. Write $`H(w)=\ell w+cX(w)`$ in the homogeneous signed form of (11), with $M$ physical positive parts in $X$. Define $W$ as the span of columns of all differences of full Jacobians of $X$ between open cells. Define $`S\subseteq W`$ the same way with pair prices identical and generic within each difference, as in (21) applied to the **parent**. Thus $`W^\perp`$ consists of readings linear in raw prices and $`S^\perp`$ consists of readings of form (23), linear in singles plus a function of pair prices.

For an offset direction $d$ and a generic line $`w+t d`$, measure the vector of slope jumps of $X$ separately at each distinct time, combining simultaneous changes at that time. Discard the time where $H$ changes slope. Use the following two spans of the remaining vectors over **all** such lines.

* $`R_1`$ uses the $m$ single directions $`d_i`$, increasing the price of the bit $`x_i`$.
* $`R_2`$ also uses the directions $`d_{ij}`$ pricing the bit $`x_i+x_j-2x_ix_j`$, namely disagreement of labels $i,j$. Thus the two singles increase by one and the pair price decreases by two per unit offset.

Every line is a genuine offset test. Each feature is zero or one, attaining both values, so the scalar along the line has one transition from slope zero to slope one. To see that the latter directions also arise by full label splits, take $`y_i=x_i`$ and $`y_j=x_i+x_j-2x_ix_j`$ for $`j\ne i`$. This is its own inverse. Products $`y_i y_j=x_i-x_i x_j`$ are available, and for distinct $`j,k\ne i`$,

```math
 2y_jy_k=y_j+y_k-x_j-x_k+2x_jx_k.
```

This gives invertible linear coordinates on the vector of all singles and pairs, so varying one new single price is exactly the asserted direction on the old graph. Holding all other prices fixed is legal. The measurements cost no new gate in the parent or reduced graph.

**Claim.** With $`m\ge2`$,

```math
 R_1=S\cap\ker c,\qquad R_2=W\cap\ker c.                       \qquad (26)
```

In particular even the ordinary single offsets alone carry rank at least $`\lceil\log_3 N(C_m)\rceil-1`$ across labels, by [the count with free pair functions](faces.md#counting-with-arbitrary-functions-of-pair-prices). No horizontal changes or moment weights enter (26).

## Annihilating all hidden events

For either set of directions let a row $\rho$ kill the measured span and put $`f=\rho X`$. Along a generic line in direction $d$, the only possible jump of the slope of $f$ is at the true transition of $H$. Both extreme slopes are independent of the line. The right one is $f(d)$ and the left one is $`-f(-d)`$ by homogeneity. Write $`a_d=f(d)+f(-d)`$ and $`b_d=-f(-d)`$. The two-piece description and continuity give

```math
 f(w+t d)-f(w)=a_d\big(H(w+t d)-H(w)\big)+t b_d               \qquad (27)
```

for every real $t$. For any fixed $t$ both sides are continuous in $w$. Hence the formula holds even along all nongeneric lines. In particular it handles coincident changes and intervals of persistent ties.

The coefficients $`a_d`$ must coincide. For any two distinct directions $d,e$ choose a binary word $z$ with both features one. For two singles set both bits. For a single and a disagreement set that bit and make the endpoints differ. For two disagreements assign opposite values on each edge, possible even with a shared endpoint. Zero gives both features zero.

There is a price $`w_0`$ exposing exactly zero and $z$. Penalize each bit outside the support of $z$ and each squared difference of bits inside it, with coefficient $-1$ throughout. The resulting score is zero on those two words and at most $-1$ elsewhere. The squares reduce to available prices. For $`|t|+|u|\lt1`$,

```math
 H(w_0+t d+u e)=\max(0,t+u).
```

Take $`0\lt t\lt1/2`$ and $`u=-t`$. The alternating four-corner difference of this scalar is $-t$. Taking the same mixed difference of $f$ using (27) first along $d$ gives $`-t a_d`$. Taking it first along $e$ gives $`-t a_e`$. The corners are identical, so $`a_d=a_e`$. Call the common value $\alpha$.

By (27), $`f-\alpha H`$ has constant increments in every tested direction. With just the single prices this means it is a linear function of singles plus a function of pair prices. With both sets it is linear in all prices, since the single and disagreement directions are a basis and the reading vanishes at zero. Conversely either stated type of reading combined with $`\alpha H`$ kills all measured jumps for its respective set. Using the free linear output bypass gives

```math
 R_1^\perp=S^\perp+\mathop{\mathrm{span}}\nolimits\{c\},\qquad
 R_2^\perp=W^\perp+\mathop{\mathrm{span}}\nolimits\{c\}.
```

Taking annihilators proves (26). The codimensions in $S,W$ are one because the scalar has changing single-price gradients.

## Payment on one child

Take any legal [exposure and projection, (3)](../../../../SPRINT.md#expose-a-smaller-problem-and-eliminate-strict-comparisons) giving a full smaller support on at least one bit. Use its complete derivative vector and $U$ of (11). Every linear identity modulo raw prices on the parent gives one on the derivative, so $`U\subseteq W`$. Since $`h_{m-k}`$ is nonlinear, $`cU\ne0`$. Consequently $`R_2+U=W`$. Implement the **whole derivative vector** by the basis substitution in (11) with exactly $`M'=\dim U`$ paid maxima before output pruning. Then

```math
 M-M'=(M-\dim W)+\dim R_2-\dim(R_2\cap U).                   \qquad (28)
```

For a minimum parent the first term is zero. Otherwise the same basis substitution on the parent itself would reduce its cost. Thus in a minimum the raw jump rank is always $M-1$, and its rank modulo this single child is **exactly** the saving by that substitution. This statement also permits any extra changes of representation after the reduction, with their own full costs. It does not upper-bound their potential savings.

Equation (28) shows why obtaining more total rank cannot by itself finish the deletion argument. Keeping every individual event and even permitting changes of root recovers the entire available nonlinear rank up to one. It leaves the task of forcing a small intersection for one legal projection. Neither the jumps at equal times nor the alternative children have been counted by multiplicity.

## Comparison and verification

The [count with pair prices held fixed during each derivative](faces.md) is at `318e866840a0bd321baf9725bfbc183e83bd2361`. The [earlier wall work](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/wall-reversals/result.md#primary-comparisons-and-coverage) at `e935cf4422ebfd86659f92be44f809a0b5dfdf06` already uses cut coordinates. [Deza, Laurent and Poljak, The Cut Cone III, Theorem 2.4 and Corollary 2.5](https://pure.uvt.nl/ws/portalfiles/portal/1216097/ConeIII.pdf#page=5) give stronger neighborliness than the explicit two-word exposure above. There is also a [1993 updated record](https://research.tilburguniversity.edu/en/publications/the-cut-cone-iii-on-the-role-of-triangle-facets-updated-version/). I use the displayed penalty directly. No claim of novelty is made for the change of root, the exposure or the elementary mixed difference.

I compared the original paper and the program and cumulative history on cut coordinates, shared comparisons and simultaneous slope jumps. The [coverage limits](moments.md#scope-and-replay) apply. The scholarly title search found two records, `10.1007/BF02350631` and `10.1007/BF02988300`. Citations and references in the local CS snapshot gave one citation on the former, none on the latter, and no references on either. No arXiv counterpart was located in that title search. Changes of edition and priority of the combined argument remain open.

[Events.lean](Events.lean) checks that the four increment equations force the two coefficients equal and that the indicated subspaces give the dimension identity in (28). Both axiom reports use only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. The line and continuity arguments, exposures, annihilator characterization, graph substitution and application to a minimum are hand proofs. This is author evidence pending independent review.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-offset
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Events.lean"
)
node graph/github_math.cjs "$d/events.md"
```
