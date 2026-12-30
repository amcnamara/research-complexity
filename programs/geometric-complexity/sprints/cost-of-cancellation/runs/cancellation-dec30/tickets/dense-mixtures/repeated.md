# A continuous counterexample on the repeated comparisons

Use [the repeated family in (3)](variation.md), which gives cubic direction incidences in [formula (8)](directions.md) and the conditional near-cubic rank bound [in (20)](contrast.md). Take arbitrary fixed constants $0\lt L\le U$ and all independent real edge weights $`X_{aj}\in[L,U]`$. With a freely designed addition the **very same family** admits common width

```math
 O\big(n^{\log_2 7}\log(2n)\big)                                     \qquad (32)
```

and an added lift of the same order. In contrast to [the fractional menu bound](contraction.md), there is no need for a grid in the coefficients or selector amounts. The family can be enlarged in each of the two ways below. Both permit full-dimensional continuous variations in the totals at every selector, relative to total balance. Neither requires the experimenter to disclose the hidden orientation or the assignment.

## Recognize the repeated choice

For selector $i$ use an arbitrary binary row $A_i$ on the left labels. In the order of the three groups, its one-set comes first, then all right labels, then the remaining left labels. Initially assign every edge to its later endpoint. Write $`B_{ia}`$ for the bit and $b^0$ for the resulting totals. Thus

```math
 b^0_{ia}=(1-B_{ia})\sum_j X_{aj},\qquad
 b^0_{ij}=\sum_a B_{ia}X_{aj}.
```

If each left total differs from this value by at most $qL/4$, read the bit by clipping $`(3qL/4-b_{ia})/(qL/2)`$ to $[0,1]$. Require $`\min(B_{ia},1-B_{ia})=0`$ at exact height. Form all $b^0$ using the bounded tag switch and one simultaneous seven-product multiplication as in [the gate count](thresholds.md#a-short-certificate-for-all-selectors-together). Work in units of the common penalty scale and enforce the bounds and price pattern as there. Thus constraints using just the indicated gates, with the claimed number of further linear inequalities, give (32) by the [price cone](../paired-slack/cone.md). Every physical maximum is binary and used at its actual multiplicity in this directed graph. The estimates are for lifted inequalities and paired rank, with free equations.

## Any small perturbation of the totals

Allow **every** feasible assignment whose totals $b_i$ at each selector are within $L/4$ in sum norm of some such $b_i^0$. Require total balance and this distance for the decoded bits. The original nonwinning payload subsets at this selector had cut loss at least $L$, hence still satisfy the comparison. For a winning subset, membership of a vertex forces membership of its earlier neighbors. If both left groups are nonempty, all such subsets are prefixes of the three groups with an arbitrary subset of one group. If one left group is empty the same description with empty groups dropped is exact. Indeed each pair of adjacent nonempty groups has all crossing edges.

For $u=b_i-b_i^0$, require the sum of $u$ over every such prefix to be nonnegative. For each of the three positions this just says the sum on preceding groups plus the sum of the negative parts (with their signs) in the current group is nonnegative. Clipping and masking by the known bits costs $O(p+q)$ maxima per selector. These are exactly the remaining comparisons at one selector, including all ties. Thus all intended rows are accepted and every accepted row has valid support. Arbitrarily small transfers on a spanning tree from the initial paid ends to the other ends give independent directions in the total hyperplane, because the tree incidence differences are a basis. Strictly positive transfers small enough give relative interior points there.

## Many completely flexible edges

Alternatively prescribe an edge set $F$ of maximum **left** degree $h$ with $hU\le qL/4$. Permit arbitrary splits of all edges of $F$ at every selector and retain the repeated payments off $F$. The recognition bound still holds. For each flexible edge introduce continuous nonnegative payments summing to its weight. Subtract its original two contributions from the computed totals and add its new ones. These are linear conditions on gate values and witnesses because the original contributions use only the price-dependent bits and weights. Equality to the observed totals certifies exactly this family. The extra cost is $`O(t|F|)`$. Balanced sizes allow $h$ of order $`n^{\log_2 7-2}`$ within (32). One can include a spanning tree of bounded left degree.

The two enlargements can be covered by one summand by the [sum rule](../paired-slack/cone.md#using-several-absolute-values). For each family add the other negative lift cost to its factors, using one fixed decomposition per translated column. Stack the two results. This only changes the constant.

## An unavoidable large residual at subcubic width

Choose $L=1-\delta$, $U=1+\delta$ at any fixed $0\lt\delta\lt1$. Even when a designer sees just the repeated sign experiment, (32) suffices. By [the mean theorem](mean.md), at such width on balanced sizes **every** allowed fixed choice of translations and stripped offsets by pair has

```math
 d=\Omega\left(n^{3-\log_2 7}/\log^7 n\right).
```

Indeed (26) implies this on rearranging and larger $d$ than its hypothesis already suffices. Thus the residual condition cannot be recovered for free by changing to a different factorization of the same order or discarding separately paid summands. This rules out a near-cubic consequence from these weight variations alone, including their entire simultaneous incidence constraints. It leaves open a gain over counting for the unrestricted positive-only test.
