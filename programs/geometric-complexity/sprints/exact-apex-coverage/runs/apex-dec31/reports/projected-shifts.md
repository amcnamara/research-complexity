# One omitted bit removes the extra rank in two shift examples

**Alignment test for [signed reuse](../../../../../OBLIGATIONS.md).** Start from a supplied full exact cover $G$ on $k$ bits with $g$ physical maxima. For the balanced version of [GLUE's flag shifts](../tickets/ac-glue-local/forest.md) and for [SUBTRACT's two height shifts](../tickets/ac-subtract-span/shear.md), there is a common exposure retaining $`k-1`$ bits and a pure [wall record table](wall-rank.md) of rank at most $g$ modulo raw prices. This counts **all** columns of the exposed projected graph. It is independent of the number of flags and the size of the shifts. The same rank bound holds after omitting any further bits by zero substitution.

These are tests of two explicit enlargements. They are consistent with [the exact level obstruction](../tickets/ac-glue-local/threshold.md) and the convex span obstruction, which concern other measurements on the full graph. Obtaining a comparable fractional rank loss in a graph with the minimum number of maxima is open.

## Exposure rule

Write $`H_z=e-c_z`$ as in the [brief](../../../SPRINT.md). At a fixed high price $c$ keep maximizing faces at all gates. Strict maxima pass the selected face and tied maxima keep the hull. Read these faces on smaller directions $`T v`$, where in the cases below each raw wire receives one smaller coordinate or zero. Height is retained. At the center each tight label $z$ has $`T^\top H_z=H_x`$ for its projected label $x$, and all smaller words occur.

The resulting graph covers. At a smaller simple price $v$, for all sufficiently small $`\epsilon\gt0`$ the price $`c+\epsilon T v`$ is high with the desired tight extensions. Approach through original simple generic prices for one of them. Finiteness retains a pair of exposed slopes with distinct heights on one maximum in the limit. These are second exposures on the center faces, and height is unchanged by the pullback. Width propagates through any strict bypass to a surviving maximum. This is [CHARGE's face argument](../tickets/ac-charge-pruning/pruning.md#the-choices-in-the-infimum) with a possible reassignment of one raw coordinate. All prices and arbitrarily thin margins are allowed.

## A negative fourth singleton fixes all flags

Use the notation of GLUE (3)–(9) at `4c1e2fe2871d3ac57cf2c83585a611d4b0bd1709`, with balanced block size at least eight. Set only $`y_4=-1`$ at the center, all other entries zero. Drop position four by the ordinary zero lift. The tight words have bit four zero. The sum of the free singles is $`-1`$ and all three auxiliary forms $`F_i`$ vanish. Consequently $`\ell_i=-\beta d_i\lt0`$ for **every** flag. The individual positive shifts vanish on a neighborhood. The residual shift there is linear and at the center has value

```math
                 S_\circ=T_{\rm flag}\,\beta\sum_i d_i\gt 2^s,
```

where $s$ is the old physical size and $`T_{\rm flag}=2mA`$ is GLUE's scale. Every nonzero old formal comparison row $R$ has $`|R(c)|\le 2^s`$ and $`|R(v_{\rm flag})|\ge1`$ on the integral high direction from that proof. Hence no such row ties in the residual copy. Every old wire there is locally linear. Indeed at a tied maximum the two already linear children must have identical slopes. The translations and auxiliary flags are locally linear as well.

The other copies have the same exposed original graph up to linear terms. Resolve all corresponding ties identically, choosing the two records to realize a height difference in that graph. The extra raw trees and translations have linear readings. Thus the columns modulo raw inputs lie in the span of the original exposed maxima columns. This holds also for repeated uses of a flag. It proves the rank bound despite an arbitrarily large first exclusion level in the full example.

## A common pair coordinate cancels both height shifts

In SUBTRACT's graph at `4c39ead3a19d7b08f3add3036c3397481c70ede2` set $`y_1=y_2=-1`$ and $`y_{12}=2`$, all other entries zero. The apex gap is $`(x_1-x_2)^2`$. The tight extensions have $`x_1=x_2`$. Omit bit one. In the direction map put the smaller singleton price of bit two in the **pair** coordinate $`y_{12}`$, set both old singleton prices to zero and set every other pair incident to bit one to zero. Retain every remaining coordinate, including pairs from two to later bits. This gives the required normal equalities on all tight extensions.

The transverse difference $`y_1-y_2`$ vanishes at the center and on the entire image of the direction map. The shared transverse maximum has zero projected slopes. The two copies therefore expose identical original faces up to linear offsets by SUBTRACT's pair identities. The intermediate cross sums are translated inputs, and every second slot is linear. Using the same choices in both copies proves the bound. Of $`2g+1`$ maxima before restriction at most $g$ independent columns remain, without pricing any new lift. The raw reassignment incurs no gate cost.

For either proof, further zero substitutions preserve the equality of the copies up to linear terms. Apply the wall record argument on the remaining cube. The bound concerns the **comparison count**. Any new sums used in the general rank compression have the separate cost in [the rank note](wall-rank.md#a-bounded-cost-version-for-pure-choices).

**Verification.** Supervisor deductions using the published physical formulas, with the two new substitutions checked by hand. The underlying local Lean and exact replays concern the parent claims. There is no formal proof of this transfer or independent review. The separate [two-pyramid fan example](../tickets/ac-subtract-span/fan.md) has different wires and is outside this argument. No unrestricted growth or class conclusion follows.
