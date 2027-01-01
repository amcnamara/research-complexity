# A cost for coordinating preimages, and its limit

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · [model checks and notation](menu.md) · author argument.

Let $Z$ be the open winners of the fixed comparison body $H$. Take **any** finite family $`(u_j)`$ such that $`z-u_j\in H`$ for every $`z\in Z`$ and at least one $`u_j`$ pairs negatively with each marked facet normal. A family using different positive scales for the different directions is allowed. For example the [exposed-list inclusion](../../reports/2027-01-01-exposed-list.md) supplies one with all scaled direct words. At a marked facet choose one such index. All directions are nonnegative on actual masks by supporting at the retained winners.

In **any** lift of $H$ with $b$ inequalities, choose any one preimage per $`z-u_j`$. Record its slacks as a matrix $R$ with rows $`(j,i)`$ indexing directions and inequalities, and columns $z$. Under the [first-residual premise](menu.md#a-marked-ray-close-to-each-tight-average),

```math
                    b\,\mathrm{rank}_+(R)\ \ge\ 2^{\Omega(r)}.         \qquad (1)
```

The same holds after keeping just **one** retained winner per pure mask. This is the rank with all the displacement indices on the side of the inequalities. The ordinary joint table groups those indices with the points on the opposite side.

## Why a common affine choice would cost too much

For each mask $A$, fix a retained winner $`z_A`$. It exists by density of full regions and continuity. Fix supporting multipliers $`c_{Ai}`$ of the outer lift. With $R=UV$ a nonnegative factorization,

```math
 w_A^\top u_j=\sum_i c_{Ai}R_{ji,z_A}
             =\sum_{i,l} c_{Ai} V_{l,z_A} U_{ji,l}.
```

The [last step of the sign-cover proof](menu.md#charging-the-common-lift) bounds the nonnegative rank on the left from below. It uses only one column per selected marked ray, scaled to unit norm, so it also applies to an infinite family after restricting to these finitely many witnesses. For the actual scaled word list the ordinary disjointness bound already suffices by [the pure mask restriction](../../../../MODEL.md#cheap-checks-before-investing). That version needs no residual premise.

Suppose a common lifted domain $X$ with $a$ inequalities maps onto a proposed intermediate body $Q$. Allow a different affine map from $X$ into the outer lift per displacement, with projected output $`q-u_j`$ above each $q$. Choose one point of $X$ over each $`z_A`$. Every outer slack after each affine map is a nonnegative affine functional throughout $X$. Duality supplies a nonnegative combination of the $a$ slacks and a constant, hence $`\mathrm{rank}_+(R)\le a+1`$. This also holds if feasible affine choices are supplied separately on a **common** cover by polyhedra, replacing $a+1$ by the sum of these costs on the pieces. Choose one piece per point of the list, and pad by zeros on the other pieces. Thus even this weaker task of coordinating just enough shifts to move off the marked facets has exponential product cost. Neither smallness nor bounded fibers of the lifts were used.

The regrouping of factors and affine-domain comparison are the [earlier transport argument, (8)](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-transport/decision.md#3-what-a-fresh-presentation-must-pay), applied here to signs alone. Compare the [earlier nonlinear variation test](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/defect.md) and the affine containment condition of [Sadraddini and Tedrake, Theorem 1](https://arxiv.org/pdf/1903.05214#page=4). The new input to (1) for **arbitrary sign covers** is the quantitative estimate at the nearby marked rays.

## A common midpoint defeats the affine inference

Use just the [two-label layer control](menu.md#model-and-first-adverse-tests) $`H_0=[-1,0]^{15}+[0,e_1-e_2]`$, and take $`Q_0=[-7/8,0]^{15}+[0,e_1-e_2]`$. The open winners stay. At dilation 24 every word translation fits simultaneously at every point. In the box-and-segment lift keep the segment parameter and increase the nonnegative box losses by the word losses divided by 24. Each increase is at most $1/8$. These are affine maps of the simple lift.

Now let $a,b,c$ denote the third through fifth box losses and augment the **outer** lift by a scalar $t$ with four bounds

```math
                  |b-c|\le t\le 2-a-|b+c-1|.
```

This leaves the projection unchanged, since $`|b-c|+|b+c-1|=\max(|2b-1|,|2c-1|)\le1`$. Take as domain the full preimage of $`Q_0`$ in that lift. It is cheap, for membership in $`Q_0`$ needs only another box and segment. These extra variables can also be retained.

Hold $a=1/2$, $t=3/4$ and take $b,c$ independently in $`\{1/8,7/8\}`$. Set the segment parameter and all other losses to zero. All four points are tied at $`w=e_6`$. The two equal choices activate the upper bound, the opposite choices activate the lower. The two pairs have the same lifted midpoint, also if the inner representation duplicates the chosen segment and losses.

For a constant projected displacement increasing $a,b,c$ by $`\alpha,\beta,\eta`$, any affine map into the augmented outer lift gives the two upper points new scalar values at most

```math
          3/4-\alpha+\beta+\eta,\qquad 3/4-\alpha-\beta-\eta ,
```

and the two lower points values at least $`3/4-\beta+\eta`$ and $`3/4+\beta-\eta`$. Equality of the sums forces $`\alpha\le0`$. But the marked third lower facet requires $`\alpha\gt0`$ to cover it by sign. The third pair word alone needs $`\alpha=1/24`$. Independent preimages still exist for **every** required point. Thus even use of the entire preimage of a successful inner body in a cheap augmented outer lift does not justify that affine step. This control concerns the inference on a supplied lift. It gives no impossibility for all choices of a domain or for the fixed larger-layer comparison question.

[Exact tests](fibers.py) check all 256 combinations of the four points and the possible three coordinate increases, enlarging the tested triples to the full grid of integers from zero through three divided by 24. They also check the midpoint conflict at two scales. [Lean](Faces.lean) verifies the final midpoint implication. The selection of directions, geometric conclusions and rank accounting are by hand. Priority and independent review remain open.
