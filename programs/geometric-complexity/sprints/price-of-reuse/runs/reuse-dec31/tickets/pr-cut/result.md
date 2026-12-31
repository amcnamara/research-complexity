# What a small cut still has to pay

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · candidate.** The unrestricted decision remains **open** at the [reviewed bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) $`\Omega(D\log D)`$. A cut surviving all divisions of the demand can be enforced on any small tree of starts named before the presentation. The adaptive test avoids that tree. I get a sufficient condition for capping the selected degree within a stage, with no uniform proof of its numerical premise.

## Same choices and review scope

Take any real lifts of $Q$ and $`R=Q+C_n`$ of widths $a,b$ in [the full model](../../../../SPRINT.md), $`a+b\le n^3`$. The [historical independent review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` concerns the original two register conclusions. In particular heavy recipients can change with the split and recur across sources.

Use $`\lambda=n^9`$ and the paid pair $`Q+\lambda R,(1+\lambda)R`$, with widths summing to at most $`a+2b`$ in the product and scaled lifts. Use the full price tree and matched components including pairs and unit payloads. Keep each lifted column across every price, all positive translations, every crossed loss and the actual retained payments. The [new independent review](../pr-check-03/review.md) at `1b5a907bbeb6ec888458457323e990227e8ec668` confirmed the two prescribed [DESIGN tests](../pr-design/adaptive.md) on parent `3588393a65f28ba10b7384be3b0525d05a5066c1`. It covers arbitrary redesign of the enlarged bodies within $`a_*+b_*\le2n^3`$. The same high-probability path, starting data and $`I=tm`$ sources admit both tests, possibly with different switches.

* A switch from each path start has $`k=\lfloor d/(256\log_2 n)\rfloor`$ marked raw payments of at least one. Marks do not recur between stages. One split after interval reselection pays more than $`2^{d/256}`$ to every marked pair.
* In each full group of $k$ steps at least $`\lceil k/2\rceil`$ normalized columns using a common end remain independent after any $k$ physical deletions.

The independent verdict does not cover the stronger exception test below, or the subsequent estimates and constructions. The latter are author arguments.

## Adaptive condition

Use the [stronger count (27)](adaptive-cut.md#2-robust-exception-test-at-a-fixed-end). Choose a disjoint-cell witness at each actual path start and a legal end per step as there. In the resulting graph $`E_p`$ of raw unit payments, give each source quota $`L_s=\lfloor k/(4s)\rfloor`$ for $`1\le s\le k/4`$. The [cut estimate (34)–(36)](paired.md) works with different end leaves across steps. One can add [fixed lists of directions](groups.md) at each end before the predecessor mask is tested. Use the resulting cost $`\widehat C_s`$. At cap $`B=\max(1,\lceil2^{32}\widehat C_s\rceil)`$ one split can realize at least $`IL_s/2`$ distinct selected edges with exponential amounts. For fixed $s$ this is a constant fraction of the requested quota.

Specifically, a failed cut leaves many sources with few neighbors outside $H$. Project their mask differences away from the vectors representing those exceptions and a small set of additional directions. Test the remaining correlations on the true incidences in $H$. Equation (36) lower-bounds the sum of squared total lengths there, charging each recipient once. Only the flow and the clipped interval allocations determine payments. Signed vectors and nonedge companions in the estimate never enter the split. All conclusions use the same fixed menu, price choices and lifted columns for that test.

If the chosen presentation costs at most $`K(a+b)`$ within the numerical width hypothesis, counting physical recipients gives

```math
 a+b=\Omega\!\left(\frac{n^3}{K s(1+\widehat C_s)\log^2 n}\right).
```

**Reopening condition.** For every putative benchmark sequence, including subsequences, obtain compatible choices with $`K s(1+\widehat C_s)=o(n/\log^3 n)`$, or bound within-stage degree by another operation that applies to such a sequence. There is no upper estimate of this order here. The [supervisor's grouped graph](../../reports/2026-12-31-140500-ray-payments.md) uses different raw thresholds and a dictionary independent of the component lifts at fixed averaged payments. [The comparison](groups.md#relation-to-the-supervisors-conditional-result) also allows short combinations there with allocation back to physical positions. These are alternative sufficient tests.

## Which failure survives reselection?

| Scope | Result and remaining escape |
|---|---|
| All switches in the original orders | [Individual clipped maxima](cut.md) admit simultaneous interval reselection up to polynomial loss in amount. For a failed cut, [two later steps per stage](helpers.md) suffice to confine full raw payments on many bundles to at most the cut value divided by $B$ positions, after the stated exceptions. This does not make every cross zero or separate contributions inside the set. |
| Common additions and padding | [The product test](box.md) keeps every old raw payment available for inherited switches. A bad split into added positions can be repaired. The outer example and its [branching variant](reserve.md) force confinement with stronger quantifiers but fail the objective $`x_1-x_{1,2}`$. |
| All optimal duals and end preimages | [The contact test](rectangle.md) characterizes the number of possible positive products on a complete comparison rectangle at constant cost. Even exponentially many such positions can be useless at all eligible siblings of the tested prefixes on an expensive true pair. |
| Any prescribed small tree on a true pair | [The construction (29)–(33)](tree.md) works for any supplied pair. For $`J=O(n\log n)`$ nonroot mask nodes it costs $`O(a+b)`$ using the baseline. With all sources in $X$ and $`U=(m+1)J`$ direct rows in $H$, **every** excluded raw product is zero. The cut is at most $`BU=o(IL)`$ in the requested range. Every prescribed start is exceptional at every sibling. Neither off-tree starts nor a fresh adaptive path are covered. |
| Fixed mixed differences | [ENERGY's centered perturbation](../pr-energy/tilt.md) defeats (26) at unchanged averaged payments. [Paired directions](paired.md#3-sensitivity-to-preimages) remove it on those same columns. [Wider perturbations (38)–(39)](groups.md) defeat all the stated local span sizes at a growing cost. Advance group means remove that scale dependence. These controls give no failure after optimizing all choices. |

## Evidence

The linked notes give the actual premises, comparisons, literature locators and replay commands. For [the group definition](groups.md) use the corrected main revision `5c8009b115ef7a06b70d57c7ca7dc88384ec5580`. The nine Python controls and nine Lean 4.19.0 files were replayed. At trust zero with warnings as errors the reported axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`. Formal coverage is limited to the individual lemmas named in the notes. The geometric arguments, probability estimates, transfers and rate are not fully formalized. Literature coverage is partial and priority remains open.
