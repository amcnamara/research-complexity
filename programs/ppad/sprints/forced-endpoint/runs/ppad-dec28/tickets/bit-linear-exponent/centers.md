# Charging the centers a copy can realize

Fix one core and one term, even after the [entire list](printer.md) is known. Constants below depend only on the fixed parameters. Work with the original forbidden patterns given by the disallowed tuples of the name relations. Each literal specifies a map, source position, slot and target name. Drop impossible patterns, duplicates and supersets. An original empty prohibition makes the term impossible. An avoider is a print containing no forbidden pattern.

## Composing the witnesses

Use the [parent's center rule](../bit-fixed-arity-names/load.md#reducing-a-large-fan) at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0` with $`\kappa=m z^A`$. Process sizes $`r=h,\ldots,1`$. Whenever possible choose a largest proper center $`C'`$ with at least $`\kappa^{r-|C'|}`$ current size-$`r`$ extensions. This can include the empty center. Forbid $`C'`$ instead and delete supersets. Keep an antichain throughout. Ties may be resolved once for the entire list. Each step replaces at least one pattern by a strictly smaller one and no removed pattern can return. Denote the final family by $`\mathcal F`$. At every size, for all sets $`B'`$ of $j$ literals with $`0\le j\le r`$,

```math
\#\{e'\in\mathcal F: |e'|=r,\ B'\subseteq e'\}\le \kappa^{r-j}. \qquad (1)
```

Include $r=0$ if necessary. Later steps cannot add a pattern at an already processed size.

Carry a distribution at each current prohibition $`C'`$. A draw gives a residual $S$ disjoint from $`C'`$ such that $`C'\cup S`$ is an original prohibition. Start with the empty residual. At a promotion draw a uniform current size-$`r`$ extension $`e'`$ of the new center. Take $`e'\setminus C'`$ together with a draw of the older residual at $`e'`$. By maximality, the first difference includes any $j$ specified literals with probability at most $`\kappa^{-j}`$. Indeed a strictly larger proper center has fewer than its threshold number of extensions, and specifying the whole extension leaves at most one choice.

The composed residual remains spread, with a parameter-dependent constant. For any $j$-element request, split its literals between the first difference and the older residual. Each split costs at most the previous constant times $`\kappa^{-j}`$ even though the older distribution depends on the chosen extension. Sum at most $`2^j`$ splits. The recursion goes through at most $h$ strictly increasing sizes when traced back, and $`j\le h`$ suffices. [Compose.lean](Compose.lean) proves the weighted one-step inequality. Thus every **promoted** final center has a spread law on nonempty completions. An original avoider hitting it misses all those completions. A surviving original prohibition cannot be hit by such an avoider. No probability has yet been charged.

## Witnessed upper bounds

For the uniform catalog draws before filtering define $W_{C'}$ for a feasible center as follows. Sum over assignments of levels to the distinct source and target vertices. Require nonincreasing levels on each arrow and require exactly the vertices in $H$ to have level zero. Give each vertex at a catalog level one witnessing entry index in that catalog and sum over all such choices. Include a term only for simultaneous usable memberships, weighting it by

```math
\prod_{\text{arrows }x\to y\text{ of }C'} z^{20}/s_{\mathrm{level}(x)} . \qquad (2)
```

Use one empty term of weight one for the empty center. Top level needs no witness. Every retained tuple has a summand for its actual levels whenever $`C'`$ can occur. With uniform inner indices, the realization probability $`p_C`$ of [the record estimate](moments.md#record-estimate) is bounded by that summand by (1) of [the record rule](printer.md#choices-at-one-record).

For a print with literal set $Y$ also put

```math
D(Y)=\sum_{e'\in\mathcal F}\sum_{S\subseteq e'} m^{-|e'\setminus S|}\mathbf 1_{\{S\subseteq Y\}} .
```

We use the bounds

```math
\mathbb E_{\rm before}\sum_{C'\in\mathcal F} W_{C'}\le O(z^{(A+28)h}),\qquad
\Pr_{\rm list}\{D(Y)\gt z^{H_h}\}\le O(z^{-P}). \qquad (3)
```

Here are details to verify both costs, adapting [the cluster argument](../bit-fixed-arity-names/load.md#a-weighted-upper-moment). First use the actual selectors and retained catalogs with a uniform inner cube for $D$. Expand the uncentered moment of order $`p_0=\lceil P/h\rceil`$. Merge identical selected literals across factors, ignoring inconsistent requests. There are at most $`hp_0\le P+h`$ arrows and at most $`2hp_0`$ vertices. Specify the types of selected slots, equalities of arrows and vertices, levels and partition by shared witness entries. There are boundedly many types. Apply (2) to the union of selected arrows using at most $`hp_0`$ selectors. Sum all possible witnesses, dropping the filtering and least-level conditions after taking this bound. Conditioning on acceptance costs a bounded factor. For the first bound in (3) take one factor, its entire pattern selected, and start directly at the witness sum.

Group all anchor vertices into one cluster, each top vertex into its own cluster, and catalog vertices sharing an entry into one cluster. Form the undirected multigraph of distinct arrows on these clusters, retaining loops and parallel edges. A denominator in (2) can be assigned to either endpoint by monotonicity. Fix abstract distinct catalog indices first. Their values have independent laws before filtering, since there are at most $`2(P+h)\le D_0`$. After obtaining the estimates for their values, count assignments of indices by the product of their corresponding catalog sizes.

* In a component touching anchors root a spanning tree there. In a component with a cycle and no anchors choose a spanning tree and one extra edge, rooting at an endpoint of that edge. Assign the parent edge to every nonroot and the extra edge to the root in the second case. Sum labels freely here. A catalog cluster of $v$ vertices has at most $`r_i z^v\le s_i z^v`$ choices including its index, a top vertex costs $m$ and the anchors cost at most $`z^{4v}`$. All scale factors except those for anchors cancel by the assigned edges. Ignore unused denominators.
* In remaining trees, first fix actual labels. Each catalog cluster needs one prescribed membership, costing $`r_i z/m=s_i/m`$ after the index count. A top vertex costs $`1=s_{T+1}/m`$. Charge each edge to its child, rooting arbitrarily. This leaves $1/m$ per edge, with a root factor at most one. These estimates for fixed labels are uniform given entries of the first components, by independence.
* To sum tree labels and all unselected literals, take the factors in order. At size $r$ let $j$ be the number of already determined selected arrows, from the first components or earlier tree occurrences. Use (1) to bound remaining choices by $`m^{r-j}z^{Ah}`$ up to ordering constants. The power of $m$ cancels with $`m^{-|e'\setminus S|}`$ and the tree factors $`m^{-(|S|-j)}`$ for newly selected tree arrows. Each choice fixes both endpoints of every new arrow. Extra label equalities can be dropped in this bound.

Thus the cost per factor is at most $`z^{Ah+20h+8h}`$ up to constants, counting the numerator of (2) and up to $2h$ vertices per factor on average. This proves the first bound of (3) and gives the corresponding moment estimate for $D$. Substituting the inner sample changes the latter moment by at most

```math
O\big(m^{2hp_0}z^{hp_0}\beta_*\big)=O(z^{-P})
```

by summing over all pattern choices and assignments to the used indices at fixed outer data. Markov at $`z^{H_h}=z^{(A+100)h}`$ proves (3).

## Simultaneous charge

For each promoted final center take its distribution of residuals. For a retained tuple on which that center can occur, use the actual levels and one witnessing assignment, say the first. Call this assignment bad if the [placement conclusion](placement.md#order-of-conditioning) fails with those designated exposures. For any fixed assignment the failure probability conditional on the exposed pairs is $`O(z^{-P})`$ before filtering. Each summand of $W_{C'}$ depends only on the at most $2h$ designated pairs, **including** the membership indicators. Thus by dropping any condition that the assignment was first, gave the least levels, or passed the filter, the expected charge of bad assignments times (2) is at most

```math
O(z^{-P})\,\mathbb E_{\rm before}W_{C'} .
```

Indeed for each assignment in the sum perform the conditional calculation with just its specified indices, including the case of no exposed entries. Conditioning later on filter success costs at most a bounded factor. On a bad assignment the actual hit probability is at most $`p_C+z^h\beta_*`$ by comparing the center indices with uniform. On a good one, realizing $`C'`$ and avoiding the originals costs at most $`O(z^{-P})p_C+O(m^{20P}\beta_*)`$ by (4) of the record estimate. This uses only residuals whose source records avoid the center. The outer seed for record selectors is independent of the catalog coefficients.

Sum these charges over final centers. There are at most $`O_h(m^{2h})`$ even without sparsity. By (3) the total fraction of original avoiders hitting a final center is at most

```math
O\big(z^{-P+(A+28)h}+m^{2h+20P}\beta_*\big)=o(1/M).
```

Here $`(A+28)h\lt\tau`$ and $`P=2\tau(a+20)`$. Only the very small inner bias is paid separately for every possible center. This estimate includes an empty promoted center, in which case it covers every original avoider.

Outside this charge and the second exception in (3), each original avoider $Y$ avoids the final family. Delete the literals agreeing with $Y$ from each final pattern. The remainders are nonempty, all their literals disagree with $Y$, and their total weight with denominator $m$ is at most $`z^{H_h}`$ by the summands with $`S=e'\cap Y`$. Avoiding these remainders implies every original name condition. These are the inputs required for [the parent completion](../bit-fixed-arity-names/completion.md).
