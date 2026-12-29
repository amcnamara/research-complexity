# The price of replacing one direct use at a time

**REDESIGN · compare · candidate.** The proposed separation at the reviewed NOT count is impossible under the three Lift2 lower premises. At a larger budget there is a separation, with a sharp price for the individual tests.

Keep the [fixed comparison](descent.md#experiment-and-direct-uses) at `c060812c806717c8acbca153a2de1d39121b3dfc`. This uses the original ordered split host, prescribed matching and singleton first-core charge, both full closures and zero error. Count all physical AND, OR and NOT gates including complements and shared producers once. The upper bound uses one decision on raw ports alone. The lower bound even allows testing on just the original residual $`X=U\cap Z,\ Y=V\cap Z`$. It assumes induced simultaneous packing, full Index lifting at $`2^{32784}`$ and connected rational Tseitin degree. There is no premise from Logic3.

## Separate, simultaneous and absent

For each ordered pair of NOTs replace the earlier output at **all** its uses in the exposed positive input cone of the later NOT only. Keep every other producer and every ordinary bypass. A fresh trial starts from the same DAG. A pair passes if at least one of the two constants preserves the required answers. Let $r$ count disjoint pairs passing individually. No joint success is required.

Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and $`g=\lfloor\ell/128\rfloor`$. At the literal $P^8$ cap the minimum NOT count for such an implementation is

```math
                \ell-L+\log_2(1+r)+O(1)                         \qquad (12)
```

uniformly for $`1\le r\le(\lceil\log_2(1+\lfloor P/g\rfloor)\rceil-3)/2`$. The lower direction holds for **every** $r$. The upper direction even requires all matched uses to be present and effective for both constants on both signs. The $r$ sources can precede all $r$ targets with any permutation matching.

* **Necessary uses.** [Common descent](descent.md) forces all successful trials to move together on one raw chain. Their effective changes consume distinct word slots within each polarity. [Prediction and erasure](matching.md) turn this into $`(r+16)|S|\le67\cdot2^k`$ there. At $`k\le\ell-L+O(1)`$ one can set aside boundedly many NOTs, leaving every earlier-to-later pair indispensable for the **final decision** in both directions. This is a necessary structure in each redesign. The witnesses may vary. [The original reviewed selector](opponent.md#keep-the-ordinary-forward-uses-in-checks-implementation) even gives explicit interior blocks forcing the two kinds of errors.
* **Sufficient budget.** [One selector](recovery.md) uses a logarithmic number of extra positions. A flipped target is followed by a run of its intended sign before resuming the payload. A positive producer can implement this rule using just earlier NOT outputs and raw thresholds. One decoder recovers all padding flags. The same circuit tolerates both constants on each of $`r^2`$ source-to-target uses and even a single changed complemented output at any of the $r$ targets.
* **In that same circuit**, [the two-change calculation](joint.md) shows that for any chosen matching, at most $`O(r\log_2 r)`$ pairs of its arcs can be changed together successfully in any direction as $r$ grows. The other pairs fail for all four choices. This needs the three lower premises and uses no bound on redesigned circuits with missing arcs.

**With unrestricted redesign subject to joint absence**, there is a further implication using a separate candidate. The [ordered square bound (9)](../l3-omitted-arcs/squares.md) at `7a03d68bffd08f26c7a66dcfe7b3a2610cc8b586` gives $`|S|(1+r)^{3/2}=O(2^k)`$ on any chain for a matching of unwitnessed pairs. Physical absence suffices, since a fall at the later input with only one earlier supply falling forces a direct positive path from that supply. Apply that bound on the ordinary hard chain. With the three lower premises this costs

```math
                  k\ge\ell-L+\tfrac32\log_2(1+r)-O(1) .        \qquad (13)
```

The [central-level construction (8)](../l3-omitted-arcs/selector.md#a-large-list-without-a-separate-header) at `268592d8cc825d6b467e13224fe7a8452e13a0a6` gives the corresponding upper for the same placement of earlier and later groups. Thus if those candidates hold, the cost difference for forbidding the whole matching after redesign is $`\tfrac12\log_2(1+r)+O(1)`$ throughout the range of (12). The earlier [variation bound](../l3-omitted-arcs/variation.md) at `677d4d83117fe5cd0d35745b5e7f44e5d6e78542` alone gives at least $`\tfrac14\log_2(1+r)-O(1)`$. Neither external candidate enters (12) or the in-place two-change result.

For joint constant substitution, buying one private cone per affected target costs at most $`s+r(s-k)`$ with the same $k$. The resultant graph really misses those dependencies because the corresponding supplies are cut at every direct occurrence in the copied inputs. A path via a different NOT is allowed. Even if copying exceeds the original cap, the resulting degree is fixed and (13) would still apply at that larger degree. The construction in (12) already separates the cones. An unconstrained redesign allowed to restore the dependencies can simply use the reviewed decision.

## Scaling and scope

| Passing matching required | Individual price at eight up to additive constants | Extra cost of joint absence from (13) over (12), conditional on the separate candidate |
|---|---|---|
| Bounded $r$ | $`\ell-L`$ | Bounded |
| Any divergent $r$ in range | $`\ell-L+\log_2 r`$ | At least $`\tfrac12\log_2 r-O(1)`$ |
| $`r=\lceil L\rceil`$ | $`\ell-L+\log_2 L`$ | At least $`\tfrac12\log_2 L-O(1)`$ |
| $`r=\lceil\sqrt\ell\rceil`$ | $`\ell-L/2`$ | At least $`L/4-O(1)`$ |
| $`r=\lfloor\ell/3\rfloor`$ | $`\ell`$ | At least $`L/2-O(1)`$ |

The lower costs hold at every fixed polynomial degree, on every large order and on subsequences with the indicated matching size. The upper works on every sufficiently large order with degree independent of $r$. Use [CHECK's four prices](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` for eight and every fixed degree above five. [CHECK's second interval supplier](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` permits every fixed degree above four. Change the width constant as specified in [the cost calculation](recovery.md#scale), and use the corresponding range of $r$ in (12). As a separate conditional improvement, [the newer identity-padding estimate](../l3-shared-amplification/transfer.md#direct-identity-padding-for-a-lower-fixed-degree) at `29430da2b56417c05437786e7d5366bf33cabd8d` would allow every fixed $`a\gt15/4`$ with $`g=\lfloor c\ell\rfloor`$, $`0\lt c\le1`$ and $`2c\lt a-15/4`$. The replacement selector contributes only $O(P^2)$ gates. There is no claim at its limiting exponent.

There is **no unrestricted lower gain**, even on a subsequence at eight. The [honest hard interval count](opponent.md#hard-intervals-use-the-actual-word) stays of order $`P/\ell`$ with the three premises. The first failing step in using one-at-a-time tests to force joint removal is persistence of the other successes after a change. A shared spare bit after ordinary search also loses reverse thresholds before it can be used to prove anything about arbitrary decisions. No defect in the reviewed implementation was found.

[Evidence and replay](checks.md) distinguish the published inputs, tests and formal scope. A distinct question after this result would be whether the same price holds for a whole positive replacement function independent of the source, with every other use fixed. Such a change need not have the same polarity on different points. It is outside the constant tests here.
