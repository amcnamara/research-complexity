# Independent choices of cuts for repeated classes

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author obstruction to extending [the tree construction](trees.md) by letting each class choose a cut. Work in [the physical triple model](order.md#1-prices-and-contacts). The issue with a tree is immediate. Two labels of opposite sign must split at their common node. Four labels with two of each sign need not admit any one node with the required split. We test offering many more nodes and allowing different cuts to overlap.

## 1. Hypotheses and result

Take $`N=4m`$. A menu consists of a list of cuts $`(A_v,B_v)`$ with disjoint sides, possibly omitting labels. Charge

```math
              S=\sum_v |A_v|\,|B_v|
```

per menu, counting repeated pairs. This counts the possible cross pairs listed separately per node, as in a lift putting bounds on each of them. For [a single tree](trees.md#1-a-tree-with-only-quadratically-many-inequalities) each physical pair is listed exactly once. Treat $S$ as a structural parameter, **independent** of the number of inequalities in an arbitrary redesign.

A component polytope $Q$ for the menu has these properties.

1. All its triangle readings are at most one.
2. For any two nodes, each label in both nodes can independently mark either one. The corresponding joint readings on these labels occur in $Q$. Two labels marking different nodes give zero. At a common node opposite sides give one, the same side minus one. We need this only for subsets of their intersection.
3. At every point $q$ of $Q$ there are nonnegative marks $`x_{iv}`$, of total at most one per label, with
```math
         q_{ij}\ \le\ \sum_{v\text{ separating }i,j}
                                     \min(x_{iv},x_{jv}).              \qquad (1)
```

A node separates two labels if it contains one in each side. All three requirements hold for one tree before averaging. They need not hold for a general lift.

Use $`\exp(o(N))`$ such menus or fewer. Allow a final body contained in the convex hull of the components, also allowing coordinatewise decreases from that hull. Impose any further restrictions. Assume only that **for each grouping into four-label classes with two labels of each sign**, there is a final point $q$ with
```math
      q(t)=1\quad\text{on every tight triple},\qquad
                  \sum_{ij}(q_{ij}-1/64)_+=o(N^2),                   \qquad (2)
```
uniformly in the grouping. This is the saturation and budget method of the tree proof. No comparison on a nontight pattern is required.

**Conclusion.** Some single menu with component cost $`a=\mathrm{xc}(Q)`$ satisfies

```math
                             (1+a)S^3=\Omega(N^9).                   \qquad (3)
```

Thus listing $`O(N^2\log N)`$ cross pairs per menu forces $`\Omega(N^3/\log^3 N)`$ inequalities for at least one component. A design paying both costs separately needs $`\Omega(N^{9/4})`$ even if they are balanced. The conclusion concerns representing the required components. It gives no lower bound for the final image alone after free redesign.

## 2. Fractional marks require a menu covering most quartets

Say a menu covers an ordered quartet when some node puts its first two labels in one side and last two in the other, allowing either orientation.

At the final point in (2) all opposite edges have one common value $u$. For two disjoint opposite pairs, add the two tight equalities through the first pair and subtract the two through the second. Opposite pairs meeting each other can be compared through a third class. For an opposite pair $i,j$ and any other label $k$ we have $`q_{ik}+q_{jk}=1-u`$. Sum over a perfect matching of opposite pairs and all allowed third labels. The left side uses each nonmatching edge twice, so
```math
                (N/2)(N-2)(1-u)\le (N/2)(N-2)/32+o(N^2).
```
In particular $`1-u\le1/32+o(1)`$.

In one component pick three opposite edges forming a path through a given quartet. If the sum of the three deficits $`1-q_{ij}`$ in that component is below one, the menu covers it. To see this, suppose that no single node separates all three path edges, which would separate the quartet by alternation. At any node denote its contributions to (1) in path order by $a,b,c$, and the marks at the two internal labels by $x,y$. Then $`a,b\le x`$, $`b,c\le y`$ and at least one of $a,b,c$ is zero. Thus $`a+b+c\le x+y`$ in all three cases. Summing over the nodes gives at most two, a contradiction. This test includes all fractional choices.

Decompose a point dominating the final point into component points. The weighted mean fraction of uncovered quartets of the grouping is at most $`3(1-u)`$ by this path test. Hence one menu covers at least $`7/8`$ of the grouping for large $N$. The menu may depend on the grouping.

Some menu must therefore cover at least $`3/4`$ of **all** ordered quartets. Otherwise form a uniform permutation and group consecutive fours. For any one menu the expected number covered is below $`3m/4`$. Expose the permutation one entry at a time and track conditional expectations of this count. Swapping two possible next entries bijects the completions and changes at most two groups. Thus each increment has mean zero conditionally and magnitude at most two. The [bounded-variable exponential estimate](trees.md#3-a-simultaneous-choice-of-the-placements) applied conditionally and iterated gives an upper tail at distance $`m/8`$ of at most $`\exp(-m^2/(512N))`$. The sum over the menus tends to zero, a contradiction.

## 3. Two orientations of the same four labels

Fix this menu. Write $`w_v=|A_v||B_v|`$ and $`D=N(N-1)(N-2)(N-3)`$. Node $v$ covers at most $`2w_v^2`$ ordered quartets. Delete the nodes with $`w_v\lt D/(32S)`$. They covered at most $`D/16`$ quartets altogether. There are at most $`32S^2/D`$ remaining nodes.

For at least $`3D/8`$ ordered distinct $`(i,j,k,l)`$ the remaining nodes cover **both** $`ij\mid kl`$ and $`ik\mid jl`$, by the union bound on the two orders. The two covering nodes must be distinct. Some ordered pair of nodes and fixed orientations thus works on at least $`cD^3/S^4`$ quartets for an absolute $`c\gt0`$. Write $`n_{00},n_{01},n_{10},n_{11}`$ for the four intersection sizes of their two sides. The product of the four sizes is at least that many. The two diagonals have products $`n_{00}n_{11}`$ and $`n_{01}n_{10}`$. The larger one therefore gives two label sets of sizes $x,y$ lying opposite in **both** nodes with
```math
                       xy\ \ge\ c' N^6/S^2 .                         \qquad (4)
```

## 4. Actual slacks in the component

Use just these two sets. Assign each label independently to either of the two nodes, as permitted in hypothesis 2. Consider each triple with two labels in one set and the third in the other. Its slack to one is two if the first two choose the same node and the third chooses the other node. In every other case the slack is zero. Thus each row has exactly one quarter of the assignments positive.

Take any lift with $a$ inequalities and fix a preimage of each such point. Each valid triangle bound is a nonnegative combination of the lift slacks and a nonnegative constant, by linear programming duality. Equations contribute zero. This covers the positives by at most $`a+1`$ rectangles even with arbitrary unbounded fibers. By [the pattern rectangle count](../om-dense-triples/walls.md#the-cubic-charge) each contains at most $`(5/8)2^{x+y}`$ entries. Indeed in a connected component on $v$ labels the required binary choices have at most two assignments. The number of triples is at most $`\binom v3\le(5/8)2^{v-1}`$, and across components the sum of the powers is at most their product. These columns are actual component points. No joint representation for the mixture problem has been assumed.

Consequently
```math
                 1+a\ge (2/5)\left(\binom x2 y+x\binom y2\right).
```
For $`xy\ge4`$ the right hand side is at least a constant times $`(xy)^{3/2}`$. Smaller products already satisfy that bound with the added one on the left. Substitution of (4) proves (3).

Thus even if a final budget removes the independent choices as actual winners, their inclusion in each component costs inequalities. Coupled choices within a component, cheaper ways to use many overlapping cuts, or competitors without (2) remain open. The argument is independent of the [packing correction](packing-correction.md).

## 5. Checks and premises

Use the [replay commands](checks.md#replay) with [cuts.py](cuts.py) and [Cuts.lean](Cuts.lean). The finite checks cover 229,104 binary slack entries with side sizes one through five, all 1,680 orders on four of eight labels using the 210 cuts of size two per side (420 ordered crossing pairs), and 63,504 fractional paths with two nodes on the half-unit grid and no common separating node.

The six Lean lemmas check the local node inequality and its sum for arbitrary finite node sets, the uncovered fraction at $`1-u\le1/24`$, the overlap estimate, all binary slack cases and the final rectangle conversion. All six axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The geometric premises, budget and averaging argument, permutation exposure, coverage count and application of slack factorization remain hand arguments. See the [concentration reference](trees-checks.md#formal-and-external-inputs) and [prior comparisons](checks.md#comparisons). The cost here uses overlap between two nodes even inside one component, unlike the [common list of third-label functions](features.md). Independent review and priority are open.
