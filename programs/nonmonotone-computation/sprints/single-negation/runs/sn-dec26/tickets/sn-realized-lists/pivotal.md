# What the total source permits at a tie

This is an exact reduction for the [one-output total problem](signals.md#inputs). Fix a minimum one-NOT circuit and write $`h(x)=F(x,\neg G(x))`$, cutting the one NOT into a positive guard and a positive continuation with one free port. If a positive minimum suffices then $`M\le a`$ and the estimate is immediate. Use the [earlier pivotal restriction](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#pivotal-restrictions-and-a-dual-obstruction), retaining precisely the extrema with $`F(x,0)=0`$ and $`F(x,1)=1`$. Denote the two retained sets by $`Y_*,Z_*`$. If either side is empty, fixing the port to the constant giving the correct remaining label computes the bit at cost below $a$.

On these sets $G$ is zero at winners and one at losers. If a retained loser were below a retained winner this would contradict positivity of $G$. The other comparability is impossible by monotonicity of $h$. Thus $`Y_*\cup Z_*`$ is an antichain. This uses the same source that pays for the charge in all lists.

## Comparing both product prices

Restrict an arbitrary prescribed full family, changing no gates or weights. Write $`R_*`$ for its maximum eligible product price on $`Y_*,Z_*`$, and $`M_*`$ for their separator price. Then

```math
M_*\le M\le M_*+a-1,\qquad
R_*\le R\le R_*+a-1 .
\qquad (33)
```

For any eligible full product, restrict each side to its retained points. The result is eligible there, or has an empty side. Use its separator $Q$ or an appropriate constant, and implement $`F(x,Q(x))`$. This handles every deleted point correctly, with the upper bound on cost in (33). The same reasoning applies to the whole extremal set. The reverse inequalities are restrictions of the demands on the same input wires.

Conversely start with arbitrary lists meeting the unit gaps only on the retained sets, still at charge $a$. Replace each test $P$ by $`F(x,P(x))`$. The charge per unit grows by at most $`a-1`$ and thus the total price grows by a factor at most two. Gaps at any pair involving deleted points are at least one, by replacing such points first by retained ones of the same labels and using the fact that the new values are exact there. Every such pair now has zero reverse weight. Hence the eligible products are **exactly** the eligible products on the retained sides, with identical separator prices. This applies simultaneously to all $t$ lists. In particular for any fixed exponent at least one the full inequality and that on these retained sets at charge $a$ are equivalent up to length factors, by (33) and $`T\ge a`$.

## Freedom on the retained antichain

In the extension just constructed, choose any subset of the ties $`B_i=b g_i`$ among retained extrema in each list. By [the perturbation (17)](ties.md#a-construction-with-two-point-sets) these can be made strict exceptions and all other retained ties strict nonexceptions at arbitrarily small additional charge. One may perform the perturbation first on the retained sets and then extend. This causes no new eligible product involving a deleted point.

Even starting from the **original full lists**, one can make these tie choices with arbitrarily small price increase by wrapping only the added votes of (17) in $F$. They can use the full exact bit as their exact vote. Their gap on a mixed pair or one with both points deleted is at least their unit gap on retained pairs. Their reverse contribution there vanishes. Thus other ties outside the retained sets become strict exceptions and all originally strict signs survive for small enough added weight. In particular every unit gap remains valid without scaling.

These statements control alternatives to the prescribed lists. They do not remove any exception when bounding the original $R$ from below. They give no low-cost gate for distinguishing the two labels on the antichain. The [two-sign vote construction](diagonal.md#realizing-arbitrary-pairs-at-that-price) on tagged promises uses access to a separate tag split. Fixing the **same** valid tag at an outside address would make the ordinary and masked scores equal for a winner and a loser before perturbation. Even after sufficiently small perturbation the gap on such a pair is below one. The existence of a cheap complete pivotal solution remains a separate requirement.
