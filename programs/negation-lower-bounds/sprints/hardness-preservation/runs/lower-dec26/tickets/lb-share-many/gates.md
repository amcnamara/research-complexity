# Physical gates

Use the construction with $D$ equal classes and one possible remainder. The integer $D$ is fixed by [the comparison of drift with growth](means.md#2-a-quantile-at-each-graph-total-and-remainder-count), independently of the input length. Count a binary AND or OR once including when shared. Wires, constants and fan-out are free. The following circuits use zero NOT gates in the original convention after dualizing the zero-set rejection calculation.

## The graph computation alone

The array (4) represents real targets for the lift. It is not evaluated as a random vote or as a real arithmetic gate. To price just its graph information, one may produce all positive superlevel indicators through graph total $V$, declaring them true above $V$. Each indicator is one Boolean graph vote. There are $`O_D(V)`$ distinct levels, since the remainder has fewer than $D$ possible positions and for each fixed total and remainder weight the quantile sum is specified by the numbers of classes strictly above and exactly at its boundary. Constant rows contribute one level each.

Prepare all class and total thresholds through $`V+1`$, including the sum on the large classes, by the usual prefix recurrence in $`O_D(QV)`$ gates. For each level, total and remainder weight, write the quantile comparison as a union of intersections of class lower thresholds. Indeed each coordinate has three categories (below, at or above the boundary). For every successful category vector require its indicated lower bounds, taking zero as the lower bound in the first category. Increasing a category only helps, so this costs $`O_D(1)`$ gates per row and level. Use a constant comparison on the constant rows.

Conjoin with the lower thresholds for the large-class total and the remainder count. Take the union over rows and add the test for graph weight above $V$. To check possible overacceptance from a smaller row, extend each quantile by one above its sample size as in (4). The order proof compares consecutive quantiles on all arguments, including that extension. Thus at the actual vector each smaller row in the two totals has value at most the actual row, and the exact row is present. All graph levels together cost $`O_D(QV+V^2)=O_D(w^3)`$ gates. A single such graph vote need not match the required counts.

## The whole output

Implement the **rounded** table of [equations (5)–(9)](integer.md) directly. Use precomputed thresholds through $`V+1`$ for the tree, graph classes and whole active set, costing $`O_D(nV)`$ gates. There are at most
```math
D(V+1)^{D+1}
```
cells in range, using one tree count, $D$ large-class counts and at most $D$ possible remainder weights including zero. The same bound covers the optional version with $D$ balanced classes.

For a nonempty cell of tree weight $h$, hardwire the last word of its initial segment as a binary string of length $r$ with $h$ ones. Test that the input tree has at least $h$ zeros, represented here by one bits, and is at least that string as a binary number with the first position most significant. By [the containment argument (28)](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/cost.md#testing-one-cell-from-above) and [the checked comparator](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/Compare.lean), this tests containment of some allowed word. In particular the first $h$ selected positions give such a word if the comparison passes. The lexicographic comparison prepends each one of the bound with AND and each zero with OR, starting from true at the empty suffix. Share the ORs of all power-of-two length intervals of the tree at $`O(r\log r)`$ total cost. Each zero run can use the two overlapping largest fitting intervals at its ends. Hence the additional cost per cell is $`O_D(h+1)`$, including the conjunction with class lower bounds.

Take the OR of all these terms and the active weight threshold $`V+1`$. Every term implies rejection by ordered containment, and the exact cell covers every rejection in range. This is one physical circuit. Its size is
```math
O_D(nV+r\log r+w^{D+2})=O_D(n^{(D+2)/2}). \qquad (10)
```
Nonuniform hardwiring supplies only the choices of gates and wires. This price has no charge for evaluating the original branches because no branch is evaluated. Exchanging gate types and constants gives the positive acceptance circuit on the original one bits, with the same unused suffix. No complexity bound for the pointwise K3 output follows.
