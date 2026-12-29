# Converting a residual with large changing layers

**MERGE · candidate for reuse · hour three.** At the eighth-power cap, linear cost is sufficient for two classes of dense residuals. One can stop replay at a chosen prefix and supply just the negative literals needed for the final decision. Inside that prefix, parts of expensive layers can be combined before replay. The latter test even [fits a residual of exactly the full budget](saturation.md) with a large shared producer and $`\Theta(P^7)`$ changing inputs per layer. **General linear cost is open. Neither unrestricted midpoint changes.**

Use the [fixed family and accounting](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) at every sufficiently large order. Freeze the labelled graph, matching, requests, split trees and singleton charge at the first core vertex before circuit choice. On $P=16v$ raw ports accept the entire upward closure $U$ of coherent address rows and reject the entire downward closure $V$ of common two-entry table words, with zero error and free answers elsewhere. Charge each physical binary AND, OR and unary NOT once, including input complements. Inputs, constants, wires, depth and fan-out are free. Everything below is deterministic and nonuniform.

Use the [checked pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) at its fixed scale. Write $`\ell=\log_2P`$, $`L=\log_2\ell`$, $`w=\lfloor c\ell\rfloor`$, $`R=\lfloor|x|/w\rfloor`$, $`m=1+\lfloor P/w\rfloor`$ and $`k_0=\lceil\log_2 m\rceil=\ell-L+O(1)`$. Let $`B=O(P^{7/2})`$ be its binary cost with unary rank thresholds but without the selector. The [residual](https://github.com/amcnamara/research-complexity/blob/650a92ed60cd5d5a827a8dcf55d6049786919779/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-000129-remaining.md) $G$ has $u$ binary gates and $k$ NOTs, $`s=u+k\le P^8`$. It gets no flags. It must separate the two signs just where $`(F_-,F_+)=(0,1)`$, denoted by $Z$. In every layout the final two gates compute

```math
 F_-\lor(F_+\land G_{\rm supplied}).
```

On required inputs in $Z$ the supplied bit is correct. Elsewhere $`F_+`$ passes on positives and $`F_-`$ fails on negatives, so the combination is exact. The supplied bit may disagree with $G$ even on some required inputs outside $Z$.

## Before and after sharing

Independent copies in the padded selector layout cost $`k+k_0`$ NOTs and $`s+B+4(2^{k_0}-1)+2`$ gates. Let $`h=\max(k,k_0)`$ and $`d_h=\lceil\log_2(h+1)\rceil`$. The [checked joint receiver](https://github.com/amcnamara/research-complexity/blob/370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) costs $h+3$ NOTs. With $E(h,m)$ the [specified control price](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/price.md#flags-and-lookups), a sufficient test for any raw residual is

```math
 (2d_h+3)u+B+E(h,m)+2\le P^8 .
 \qquad (5)
```

This needs no wiring assumption. In particular $`s=o(P^8/L)`$ suffices. It misses the desired linear guarantee on arbitrary larger residuals.

**New test.** Keep $`b\le k`$ original NOTs closed under NOT ancestry. For all remaining layers compute only the orientations needed to give the signed answer, with $`D\le u`$ extra dual gates. Let $A$ be the effective height of [the auxiliary vetoes](conversion.md#use-just-the-demands-of-the-signed-answer). One can always take $A=q$ for $q$ distinct positive observations needing a negative rail. Counts of grouped vetoes and the [one-sided certificates](guard.md#expose-the-requested-complements) may do better. The new comparison uses **both** the retained prefix and $`R+\delta(x)`$, $`0\le\delta\le A`$. It may ignore the rest of the old word. Put

```math
 H=\max(b,\lceil\log_2(m+A)\rceil),\qquad
 \nu=3\,\mathbf1_{b\gt 0}.
```

Write $C,W,E$ for [all added test gates, tables and search controls](conversion.md#literal-cost), including the $`H+\nu`$ NOTs. Let $`Q_0`$ count temporary copies outside [selected regions](settled.md) in the retained prefix, and let $`\Delta`$ be the signed change from replacing those regions by their tables and readouts. If there are no regions, use $`\Delta=0`$ and all prefix copies in $`Q_0`$. The new sufficient inequality is

```math
 u+D+Q_0+\Delta+B+C+W+E+2\le P^8 .
 \qquad (6)
```

Thus the literal additional room required relative to $s$ is $`D+Q_0+\Delta+B+C+W+E+2-k`$, with its sign. For full replay with no auxiliary tests use $b=k$, $D=A=C=W=0$ and feed $R$ directly. This specializes to the [settled price](settled.md#one-inequality-before-and-after-sharing). The total is $`O(s)+o(P^8)`$ if $`H\le\ell+O(1)`$ and $`Q_0+\Delta+C+W`$ is bounded above by $`O(s)+o(P^8)`$. For example with $`A=q=O(2^h)`$ existing negative entrances and no selected regions it suffices that the number of binary gates between **retained** NOTs be $`O(s/L)+o(P^8/L)`$. Gates after the retained prefix may all lie in equally expensive adjacent layers with arbitrary changing dependencies. At saturation one still needs (6).

## Two independent targets

For any fixed integer allowances $`c_\theta`$, write $`T_\theta=\lfloor\ell-\theta L\rfloor+c_\theta`$. The columns are alternatives. Every entry in the ordinary column requires (5), every entry in the new column requires (6).

| Desired upper | Arbitrary residual | Partial replay or decision-only |
|---|---|---|
| Midpoint, $`\theta=1/2`$ | $`\max(k,k_0)+3\le T_{1/2}`$ | $`b\le\min(k,T_{1/2}-\nu)`$ and $`m+A\le 2^{T_{1/2}-\nu}`$ |
| Stronger, $`\theta=1`$ | $`\max(k,k_0)+3\le T_1`$ | $`b\le\min(k,T_1-\nu)`$ and $`m+A\le 2^{T_1-\nu}`$ |

The latter column includes $`k_0`$ through $m$ and permits more old NOTs outside $b$. At either coefficient one can take $`b\le\ell-\theta L+O(1)`$ and $`A=O(P/\ell^\theta)`$ for an appropriate fixed allowance. Always retain the literal gate test. For example, even starting with the [known full separator](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) of size $`O(P^6)`$ restricted to $Z$, setting $b=0$ and supplying its needed slots at those heights with $`C+W=o(P^8)`$ would suffice. This removes any requirement for an already improved NOT count in this latter proposal. Supplying such slots is unresolved.

* **Degree eight, all orders.** A family meeting either column eventually gives the corresponding full upper. The [exact saturation test](saturation.md#physical-price-after-sharing) is realizable with the known constant saving. Its ordinary and shared prices are respectively $`\Omega(P^8L)`$ and $`o(P^8)`$. The initial dense signed circuit has a removable test branch. Its existence at either growing saving is conditional on an appropriate base residual.
* **Subsequence.** If the tests hold only along an unbounded subsequence, the same gain holds there. This would disprove a universal constant-gap lower, without giving an eventual upper. There is no unconditional growing subsequence here.
* **Higher fixed degree.** For arbitrary $`s\le P^8`$ and $`k\le\lceil\ell\rceil`$, the checked receiver gives $`O(P^8 L)`$, hence fits every fixed $`P^{8+\epsilon}`$ with $`\epsilon\gt 0`$ eventually. This transfers either residual coefficient at a fixed larger degree. It gives no new residual circuit. The signed test (6) can instead keep degree eight. No exponent grows with the saving.

## Lower challenge and the first failure of each route

The unrestricted lower comparison remains $`\ell-L-O(1)`$ under [induced packing, fixed-alphabet Index lifting and rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). The new circuit implications and marker tests do not assume those lower results.

1. **Actual use of raw inputs.** In [two pairs inside the residual](raw.md), separately on each sign, equal old NOT words and equal rank force different new histories in the proposed layout. Each part of the replacement AND is tested on required inputs. The comparison depends on additional raw information. The added branch may be omitted in another implementation.
2. **The cost of retaining a code.** In [a general simulation test](layers.md), every recoding depending only on the two records needs $`\Omega(P^8\sqrt{L})`$ gates at either target even for a specified single Boolean reply. The [array proof](array.md) charges distinct physical gates. Here the growth parameter named $L$ in that proof is $`\Theta(\log_2(P/2^n))=\Theta(L)`$ at $`n=\ell-\theta L+O(1)`$ with $`n\ge k_0`$. On those same synthetic inputs the [raw redesign](layers.md#a-cheaper-implementation-on-the-very-same-inputs) fits. The true full answer is constant there. Strictness of the array fails once this is the only required bit.
3. **Demanding too many simple complements.** [The marker inequality](markers.md) applies to any common physical supplier on a linear parity path inside $Z$. At the midpoint it forces many slots simultaneously to predict parity with error $`O(1/\sqrt\ell)`$ if all one-sided marker obligations are supplied. A single clipped group with such obligations and trigger and veto degrees $`o(\sqrt{P L})`$ needs $`K\ge\ell-o(L)`$, exceeding the lower midpoint. With degrees $`O(\sqrt P)`$ it needs $`K\ge\ell-O(1)`$. Both hold independently of the gate exponent. Omitting requests weakens the inequality by exactly the displayed deficit term. A shared positive computation escapes on the test inputs, and the final answer need not supply the slots at all.

A universal lower of $`\ell-O(1)`$ would have to rule out both upper tests even along subsequences. A lower of $`\ell-L/2-O(1)`$ would have to rule out the stronger upper test. Matching the two midpoint inequalities would be consistent. Neither an obstruction to recoding nor the local-degree test covers all redesigns.

**Next decision.** On the actual residual, seek witnesses for the negative slots of a cheap signed completion after high-degree signals shared by many slots are admitted. Measure the omitted demands on the simultaneous marker test and the true combined height $A$, including the cost of producing every high-degree signal before the search. Alternatively a general aggregate bound on the [settled coefficient tables](settled.md#compile-the-table) would remove the need for simple slots. The first missing implication is that small signed size by itself gives either such a cover or a small combined table price. [Sources and replay](checks.md) separate the two reviewed inputs from the new deductions.
