# Controls for the random test

Keep the definitions of [the transfer](transfer.md) with $`h=g+s+1`$, $`s=O(g)`$. Here are both directions of comparison for the **same** signed representation. The rate and cost exponents may change as indicated. No implication in this file needs an ordinary upper bound.

## The earlier tests at the new rate

Suppose for one word that [the fractional condition (41)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test) holds through size $`h-1`$ at acceptance threshold $`\delta_0`$, with fractional cost $W$. For a given challenge use its weights. Whenever $`F_x(I\cup T_\alpha)\lt\delta_0`$, the fresh random positions must collect at least one unit. Their expected weight is at most $`\alpha W`$. Thus

```math
 \mathbb E F_x(I\cup T_\alpha)
 \ge \delta_0\max(0,1-\alpha W).
 \qquad (26)
```

If $`W=2^{O(g)}`$ we can choose a sufficiently large fixed $A$ to make $`\alpha W\le1/2`$. At a predetermined $A$ the factor in (26) matters.

* [The threshold example (49)–(50)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#boolean-survival-with-expensive-proofs) has $`W\le3`$ at threshold one for every challenge of the present size. Its mean is at least $`1-3\alpha`$ although every accepting proof reads all available negatives on at least half the choice pairs.
* In [the partition bound (51)–(52)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/slack.md#upper-bound-with-one-polynomial-degree), constant $W$ permits $`s=0`$. This stronger conclusion uses uniform control of **every** failure set through the fractional weights. Merely knowing the random means are at least a constant at rate $`2^{-Ag}`$ loses that guarantee.
* In [the example (53)–(54)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/slack.md#lower-bound-even-on-the-fixed-physical-layout), take $`W=1/(4\alpha)`$. For $`s=o(g)`$ its separated sets give the fractional covers through $`g+s`$ and kill every admissible partition. Equation (26) gives random mean at least $`3/4`$ there. This already proves necessity of linear slack in the worst case. [The new obstruction](obstruction.md) measures the leading exponent at linear slack as well.

## Rare successes with no usable common set of masks

On the [anchor law and layout of (20)](obstruction.md#realisation-on-the-given-outside), keep the fixed high cross guess, $`J=\varnothing`$, and the same sound positive decision. Assign disjoint old choice pairs to the following labels. Each label denotes the low link for that word. Use the same pair absence tests. On the partially erased input at a low lift, a test passes exactly when the corresponding low link was **not** erased.

Make $h$ disjoint groups of $`u=\lceil(\ln N)/\alpha\rceil`$ labels. Require at least one group to have every absence test pass. Independently of these choices of labels, take the remaining pairs in disjoint rows of size

```math
 d_1=h+\lceil 2g/A\rceil ,
 \qquad R=\lfloor(k-1-hu)/d_1\rfloor .
 \qquad (27)
```

Require in every full row that at least one absence test pass. Ignore leftover pairs for these extra tests. Here $`hu=v^{o(1)}`$, $`R=\Theta(v/g)`$ and the threshold and Boolean costs are at most $`O(rD_{\mathrm{phys}}^2+r^2)`$ in addition to the optional decoder. Every assertion is for the same old population, entry and menu.

Every challenge of size at most $`h-1`$ leaves at least one group untouched. The chance for that group to survive the random extra erasures is

```math
 \theta=(1-\alpha)^u=N^{-1}\exp(o(1)).
 \qquad (28)
```

Indeed $`\alpha u=\ln N+O(\alpha)`$ and $`\alpha^2u=o(1)`$. Each row has at least $`d_1-h+1`$ fresh labels even after a challenge. The chance that some row fails is at most $`R\alpha^{d_1-h+1}=o(1)`$. Group and row events are independent given the challenge and old word. Hence the means in (1) are between $`(1-o(1))\theta`$ and $`h\theta`$ for **every** challenge. In particular $`C=2`$ works eventually.

For the natural coupling by one product draw $`T_\alpha`$, accepting after **all** challenges requires every group to have survived that draw. Otherwise one can erase a single label of each remaining intact group in one challenge of size at most $`h-1`$. Conversely if all groups survive, at least one survives any allowed challenge, though the rows could impose further constraints. Therefore

```math
 \Pr[\forall |I|\lt h,\ F_x(I\cup T_\alpha)=1]
 \le\theta^h=N^{-\Omega(g)} .
 \qquad (29)
```

This is a statement about an intersection of events, with no adaptation of the challenged set in the assumption (1). Each proof must commit to an entire group. Any such group can be killed by a single challenged label. The transfer does not require a successful common draw or a common proof.

## A separation from fractional certificates

At the empty challenge the $R$ disjoint rows in (27) are each bad when entirely erased, at **every** positive threshold. A fractional certificate must charge at least one unit to each, hence has cost at least $`R=2^{\Omega(g^2)}`$. This disproves necessity of the earlier $`2^{O(g)}`$ bound even in the setting with rare successes. For $`s=\Theta(g)`$ the new transfer nevertheless applies.

Even changing to an arbitrary polynomial menu of $`c,J`$ for this fixed DAG cannot restore the fractional bound on an inverse-polynomial population. Group the rows into bundles of $`b=\lceil(\log_2 r)^2\rceil`$ disjoint rows apiece. On the uniform anchor law, a fixed $J$ compatible with $x$ and guessing at least $b$ low choice links has probability at most $`2^{-b}`$, since guessing both members of a pair is incompatible and each guessed link fixes an independent orientation. Union over the menu. Except with probability $`\mathrm{poly}(N)2^{-b}`$, no compatible guess protects even one link in each of the $b$ rows of any bundle. Thus erasing any whole bundle kills every compatible copy. The disjoint bundles require fractional cost at least $`\lfloor R/b\rfloor=2^{\Omega(g^2)}`$. The positive decision without the extra gates remains easy.

[Menu.lean](Menu.lean) checks disjoint charging and [menu.py](menu.py) checks rare events and their intersection.
