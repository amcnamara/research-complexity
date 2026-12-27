# Exactly what early stopping buys on invariant tables

Under the [independent path model](coupling.md), let $`T(f)`$ be the number of source calls on one uniform rank and let $d$ bound all transcript lengths at size $u$. Draw an invariant input $I$ uniformly by assigning each graph orbit an independent fair bit. We claim

```math
\mathbb E_{I,r} T_r(I)\ge 2\left(1-\sqrt{\epsilon+(u+1)2^{-u}+d\,u!/N}\right). \qquad (17)
```

Thus for polynomial $d$ and vanishing worst-case relative error, even the **average** over invariant inputs is at least $`2-o(1)`$. Conversely an adaptive compiler can stop after at most two calls on every invariant input while retaining the [expected-cost rates](sampling.md#uniformity-fallback-and-rates) over all inputs. In particular two is the sharp asymptotic bound for the maximum expected cost restricted to invariant inputs. A nonadaptive schedule whose call count is fixed by rank must spend a diverging mean on every table by (2).

## Removing a table-dependent common answer

Zero disagreement on an invariant input means all path orders have the same bit. The common bit might depend on the input. Fix any one path order and partition the invariant inputs by the leaf reached in its decision tree. Each nonempty part fixes the colors of at most $d$ orbits, namely those queried on that transcript. It imposes no condition on any other orbit, since matching the answers on the path reproduces the transcript. Within a part, the common bit is a fixed $c$.

Fix such a part. Compare two distributions, keeping every pinned orbit constant at its specified value. Under the first distribution the other orbits get independent fair **orbit** bits as before. Under the second, each matrix in an unpinned orbit gets an independent fair **entry** bit. Write $g$ for the latter table. The squared sign mean on an unpinned orbit has expectation $`1/|O|`$. There are at most $`(u+1)2^{u^2-u}`$ orbits, since each has a representative with sorted diagonal bits. The pinned mass is at most $`d\,u!/N`$. Thus

```math
\mathbb E_g S_g\le (u+1)2^{-u}+d\,u!/N,\qquad
\Pr_{g,r}[\text{output}\ne c]
 \ge \frac{1-\sqrt{\epsilon+\mathbb E_g S_g}}2. \qquad (18)
```

For the second inequality, the probability at fixed $g$ is at least $`(1-|\Phi_g|)/2`$. Apply (1) and Cauchy–Schwarz. This uses accuracy over all tables including the promise of zero on invariant ones.

## Counting consistent leaves

Now fix the rank being tested. At each leaf reachable under the orbit distribution, let $v$ be the number of distinct queried unpinned matrices and $a$ the number of unpinned orbits visited. Its probability is $`2^{-a}`$ under orbit bits and $`2^{-v}`$ under entry bits. This remains true with adaptive addresses and stopping. Reaching one specified leaf fixes the answers on that path, and repeated addresses add no constraints.

Put $`s=v-a`$. A leaf consistent with orbit bits necessarily outputs $c$. The combined entry probability of these leaves is exactly the orbit expectation of $`2^{-s}`$. Consequently the chance of a different output under entry bits is at most the orbit expectation of $`1-2^{-s}`$. Pointwise on the consistent transcripts we have

```math
4(1-2^{-s})\le T .
```

Indeed $`s=0`$ costs nothing in this inequality. For $`s\ge1`$ the transcript costs at least $`s+1`$ calls. This gives equality in the numerical comparison at $`s=1,2`$ and suffices since $`s+1\ge4`$ thereafter. Taking expectations over the uniform rank and applying (18) proves (17) on each part, and then on their union.

This argument is about spending calls when the source is invariant. The [fixed nearly balanced input](coupling.md#a-fixed-efficiently-evaluable-input) is where the necessary divergence was proved. The former conclusion cannot be substituted for the latter.

## One pair is enough to trigger the expensive computation

The [two-pair construction](levels.md) used an interior conditional probability so either sign of a small correction could be tolerated. There is a stronger version. Keep its rank budget, but skip the first two source calls entirely while advancing the walk as scheduled. The remaining pair still starts uniformly. Let $G$ indicate that its two answers differ. Then $`\mathbb E G=\Delta+O(\rho\Delta)`$ by the same correlation calculation. If the pair agrees, immediately reject in adaptive mode. The nonadaptive mode evaluates the remaining scheduled queries regardless, then returns the same bit.

Change the conditional target to

```math
F_1(t)=\frac1{1+\sqrt{\min(t,2)}},\qquad
\Delta F_1(S)=\frac{1-\sqrt S}{2}.
```

Use $`U_1(t)=\lfloor K F_1(t)\rfloor/K`$ for all the level payoffs. The calculation of (11) still holds since $`F_1`$ is 1-Lipschitz in the square root and smooth in that variable before the same cutoff. It can reach one, so a generic positive correction would be problematic.

**Direction of correction.** The function $`F_1`$ is convex and nonincreasing. Indeed $`t\mapsto\sqrt t`$ is concave and $`x\mapsto1/(1+x)`$ convex decreasing, and clipping at two takes the maximum with a constant. For any array in the quarter-sample construction the mean retained statistic $v$ is at most $`T_m`$. Hence

```math
F_1(T_m)\le F_1(v)\le\mathbb E_{\rm sub}F_1(T').
```

After rounding the unscaled correction $`C_j=U_1(T_m)-\mathbb E_{\rm sub}U_1(T')`$ can exceed zero by at most $`1/K`$. Replace it by $`\min(0,C_j)`$. The loss in the overall mean is at most $`(\ell-8)/K`$, since the scaling by $`1/\pi_j`$ cancels the level probability. This bound holds on any distribution of arrays. Compare to the linear, unmodified correction first when replacing global gaps by projections. A nonlinear truncated payoff need not be a function of one partial sum. The absolute bound in (12) improves to $`10/2^j`$ by the smaller Lipschitz constant. The final conditional score lies in $`[1/3,1]`$, using the baseline lower bound $`1/(1+\sqrt 2)-1/K`$ and the maximum decrement $`10/256`$.

**A rounding check.** For $`K=16`$ consider a fine statistic one, with smaller statistic equally likely to be $`2/3`$ or $`4/3`$. In units of $`1/16`$ the rounded fine value is eight, versus $`15/2`$ on average for the rounded smaller value. The direction of Jensen's inequality for the unrounded scores would fail here after rounding. The clamp addresses this loss.

On internally constant clusters the score is $`F_1(1)=1/2`$. Thus [the relative covariance estimate](sampling.md#the-trigger-and-the-score) applies with that constant in place of $`1/4`$. The total extra mean loss from rounding, clipping the correction, mixing and incomplete blocks is $`O(\Delta/M)`$ since $`\ell/K\le1/M`$. Equation (11) and the same quadratic disagreement identity give relative error $`O(1/M)`$.

For $`\Delta\gt0`$ the trigger has probability at least $`(1-\rho)\Delta\gt0`$ and at most $`(1+\rho)/2\lt1`$. At least one threshold accepts on a hit, and the failed triggers ensure rejection is possible. When $`\Delta=0`$ the pair always agrees. On the fallback use the same adjacent comparisons as before. All sizes and inclusive bounds are unchanged.

The complete-block schedule still fits. It saves two calls from every nonadaptive count in (15). Expected adaptive cost on any fixed table is at most

```math
2+(1+\rho)\Delta\,\bar q_\ell
```

when a level fits, and at most two otherwise. At every invariant input even the maximum over ranks is at most two. This shows a benefit from reply-dependent stopping while keeping the same rate in worst-table expected cost available without it.

## Comparison and verification

[Blais, Weinstein and Yoshida, v1, Definition 4 and Lemma 3](https://arxiv.org/pdf/1112.5741v1#page=7), [journal version](https://doi.org/10.1137/140971877), study symmetric influence by comparing with a random permutation of designated input coordinates and relate it to distance from invariance. Our group acts simultaneously on the two endpoints of each arc. The additional requirement is calibration of disagreement from two independently run output bits. The consistent-leaf argument counts the cost on exact yes instances, allowing the common output on such instances to vary.

Run `python3 -B invariant.py` in this directory. [The test](invariant.py) compares both distributions exactly on 48 fixed-part and rank combinations with branching and repeated probes. It checks the rounding reversal and 3,888 arrays, then compares both modes on a reduced walk, with a single flip and two invariant tables. On the genuine size-two fallback it checks the two-call cap on all 5,040 orders for the parity of the arc count. In [levels.py](levels.py), set `single=True, adaptive=True` for this variant or `single=True, adaptive=False` for the identical answers with a predetermined call list.

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-adaptive/Leaves.lean
```

[Leaves.lean](Leaves.lean) checks the leaf charge and its aggregation with entry mass in integer units, orbit mass larger by $`2^s`$ on each consistent leaf. The normalization and absence of changed outputs on consistent leaves are hypotheses. The three declarations use `propext` and `Quot.sound`. The distributional comparison, Jensen argument and walk calculation are hand proofs.
