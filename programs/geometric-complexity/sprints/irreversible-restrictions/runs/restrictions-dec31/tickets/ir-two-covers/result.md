# A shared negative maximum can replace exponentially many readings

**SIMPLIFY · [signed](../../../../../../OBLIGATIONS.md) · Open.** The answer depends on the kind of incompatibility. A shared negative maximum can remove a large clique of crossed-price conflicts even on the projected child. It cannot help against the translated-price clique from [ir-cover](../ir-cover/result.md) at `b2c032de06fea20ad6014a94f9f84f2c680fc146`. The saving needed at **exact minima** is unproved. The [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) remains $`\Omega(D_n\log D_n)`$ for $G$. No new bound for the unrestricted two-lift quantity $V$ or class conclusion follows.

## What changes on a real cut

Compute the support on singles and all unordered pairs at every real price. Homogenize as in [the brief](../../../../SPRINT.md). After one projection onto the full smaller problem retain a legal prefix, with compressed cost $r$ modulo raw linear readings. With arbitrary signs, depth and fan-out, try

```math
 h_n=\max_{1\le i\le u} a_i-\max_{1\le j\le v} b_j,\qquad
 M'\le r+u+v-2 .
```

All leaves are signed readings of the same available signals. The actual graph is fixed before the child price arrives. The [joint test](pair.md) allows the maximizing contacts of both lists to change. Charging two fresh trees gives the following distinctions.

| Situation | Consequence |
|---|---|
| A $d$-dimensional space of raw prices is missed by the retained gaps | At least $`2^{\Omega(\sqrt d)}`$ **positive** leaves for every negative count. The midpoint deficit persists under the convex negative maximum on a common translate. |
| [A supplied circuit](grid.md) within $`O(D_m)`$ gates of $`G(m)`$, with $`4s`$ core bits and extra bits fixed away | The projected prefix needs at least $`2^s`$ leaves for one maximum. One positive leaf minus a maximum of two readings suffices. The large clique uses the comparison between diagonal and crossed prices. |
| [A growing suffix](selectors.md) with $`U=2^t`$ selector words over the core | Exactly $U$ extra maxima for the specified two trees, versus at least $`U2^s`$ leaves for one tree. After fixing $k$ selectors, replace $U$ throughout by $`2^{t-k}`$. The literal construction loses the fraction $`1-2^{-k}`$ on this child. |

The first statement holds on any actual retained graph. The other two are supplied-prefix results. They permit every internal reading. Their costs include all preprocessing, and neither asserts that its full graph is minimum. In particular no lower bound here applies to an arbitrary signed continuation.

## The inequality at an exact minimum

For a genuine prefix of $p$ gates in a minimum $`M=G(m)`$, write $`e=u+v-2-(M-p)`$ for parent excess and $Z$ for the total leaves lost across both signs. The derivative inherits the saving $`p-r+Z-e`$. For generic bit fixings the best such expression over parent pairs is **exact** for fresh trees by [the two-list extension](inherit.md#lifting-both-lists-back). For general projections reverse extension uses a slice, where the excess need not be nonnegative. An order available only after cancellation must be costed on the child without assuming a genuine parent prefix.

For $J$ disjoint same-sign pairings, allow the common scalar to change and pay for independent columns of the joint witness evaluations. With parent rank $D$ and child rank $`D_q`$, [equation (11)](inherit.md#comparison-with-the-preceding-rank-loss) gives the comparison with (15) of the earlier ticket.

```math
         M-M'\ge p-r+Z-e+(J-D)+(D-D_q).
```

At an exact-cost parent cut $`D=J`$. The rank loss concerns the whole surviving space, including witnesses with changed negative contacts within the assignment. A separate [slope test](jumps.md) can remove the entire negative tree after paying for the positive one when each successive split is connected in the specified sense. In particular at a minimum every pair with $`e\lt v-1`$ forces disconnected splitting for every order of that positive tree. The grid gives a genuine obstruction to assuming automatic recovery from the existing span.

## Pressing the loss threshold

Set $`R=\lceil\alpha M\rceil`$, $`b=\lceil2\alpha M\rceil`$. If at least $R$ gates are strict at one allowed center, take that derivative. Otherwise omit the last $b$ ties in a legal order. For the choices of $`\alpha`$ below there are enough ties at large lengths. Then $`r\le M-b`$. A pair with $`u+v-2\le M-r-R`$ suffices directly. A positive refinement with $`u-1\le M-r-R`$ suffices under the slope test.

A further candidate starts from $`u+v\le b+2`$. Twice pair as many blocks **on each side** as possible and use the joint rank rule in each round, retaining all new signals for the second round. With ranks $`D_1,D_2`$ the remaining trees require

```math
 \lceil u/4\rceil+\lceil v/4\rceil-2
  =\lfloor(u-1)/4\rfloor+\lfloor(v-1)/4\rfloor
  \le\lfloor b/4\rfloor .
```

Thus $`D_1+D_2\le\lfloor b/4\rfloor`$ suffices. The full cost is at most $`M-b+2\lfloor b/4\rfloor\le M-R`$. If the initial pair is more expensive, use the displayed ceiling sum itself plus all paid ranks. No assumption of a cheap starting cover is justified by the old suffix cost.

Compare just this child with [the record inequality (2)](../../../../SPRINT.md#the-test-at-a-hard-length), using $`n=m-k`$, $`1\le k=O(\log m)`$.

* For every fixed integer $`A\ge4`$, with no upper limit on $A$, use $`\alpha=Ak/m\ge 1-(n/m)^A`$. Ruling out all such sufficiently large records would exclude every polynomial bound.
* Cubic uses $`3k/m`$. Near cubic uses $`1-(n/m)^3(\log_2(2m)/\log_2(2n))^2`$. A first diverging gain can use $`1-f(n)/f(m)`$ with $`f(m)=m^2\log_2(2m)\log_2\log_2(4m)`$.
* For a fixed $`0\lt\alpha\lt1/3`$ aim at every large minimum without a polynomial promise. Restarting from a minimum after each step, halving the label count takes $`\Omega(m/\log m)`$ steps. The fractional loss would give $`2^{\Omega(m/\log m)}`$. No losses on incomparable projections are added.

**First missing step.** At a putative record there may be few strict choices or dependencies. Every affordable positive refinement might exhibit inconsistent slope changes across the earlier splits. The negative tree could then be expensive, or the surviving joint tests could still have full rank after paying for any parent excess. The examples neither force nor exclude this situation at minima. Reopen by finding one child where the positive refinement fits the budget and the target's slope changes can be supplied by the earlier gates, or bound the surviving joint rank uniformly over the missing common scalar for a costed pairing. A large one-cover obstruction alone cannot settle that decision.

## Evidence

| Result | Revision |
|---|---|
| [Two-tree feasibility and midpoint obstruction](pair.md) | `e6e4d0f812c89c48d7f0e5fa42a6c3878b8e4a48` |
| [Grid with quadratic additive cost](grid.md) | `133d6d1e82650913476e834f238280254a9eaccc` |
| [Exact growing suffix](selectors.md) | `45bf66d7f4321b2e65bf84e6bd1d07c98b64edad` |
| [Extension and rank accounting](inherit.md) | `384132cacd6f8d580f979ce757fe16a7a7e983e1` |
| [Removing the negative tree](jumps.md) | `2ad17407cc751071f80719690b6efe788e51341f` |

[Prior work and replay](comparison.md) distinguish the Boolean stability assumptions, external comparisons, exact checks and partial Lean coverage. These are author results pending independent review.
