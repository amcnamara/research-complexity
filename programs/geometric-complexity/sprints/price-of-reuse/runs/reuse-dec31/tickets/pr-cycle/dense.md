# When every pair can share on the guarded tree

**CYCLE · [slack](../../../../../../OBLIGATIONS.md) · author argument.** On one fixed layout and one tree with the high-bit addition and guards of [the Hamming test](tree.md) at `e4a615d3e35cc641f5a7b14a64f9f80f75d4803c`, suppose every pair in any selected pool has $`K_{ef}\ge\kappa\gt0`$. Then **four** dominated products suffice to cover the diagonal up to a factor depending only on $`\kappa`$. In particular $`P(A)=O_\kappa(1)`$ even if tests from all prefixes, substeps and leaves are pooled. Thus the growing difference between $P$ and $`P_2`$ proved there needs poorly compatible pairs. On the [other ordered addition](switches.md#4-long-cycles-still-matter-inside-this-ceiling) a growing gap is possible even with $`K\equiv1`$.

Use a finite pool and the whole table, including the original positive witnesses. Only (16) and the pair hypothesis enter this proof. The stress costs $`8n(n-1)`$ extra inequalities across both bodies on any starting pair and permits arbitrary presentations of the altered bodies. The upper bound needs neither the special supplied payer lift nor the far restriction used to attain the tree prices.

## 1. Prefixes and scales

At stage $h$ a node $`\nu`$ is a prefix of length $`h-1`$. A test $e$ there has start mask $`X_e`$ and end leaf $`L_e`$ extending $`\nu`$ through child $`Y_e`$. Write $`\ell_e=H(X_e,Y_e)`$ for Hamming length, $`1\le\ell_e\le d`$. Divide each row by its positive scale $`s_e`$ from (16) and call the result $C$. This preserves all shares and pair ratios. The following are the properties used, with $`T=512`$ and $`J=(Td)^2`$.

* For $`L_f`$ through $`\nu`$, $`C_{ef}`$ lies between $`H(X_e,L_{f,h})`$ and $T$ times that number. In particular $`\ell_e\le C_{ee}\le T\ell_e`$.
* If $`L_f`$ first disagrees with $`\nu`$ at stage $`g\lt h`$, then $`C_{ef}\ge J^{h-g}`$.

Call an edge from $`\nu`$ to $`\nu Y`$ occupied if some test $p$ from a **strictly earlier** stage has $`L_p`$ through this child. The earlier test must be at the corresponding ancestor node. For such an edge and any row $e$ at $`\nu`$,

```math
             H(X_e,Y)\ge c\ell_e,\qquad c=\kappa/T^2.                 \qquad (21)
```

Indeed the column of $e$ follows the end mask of $p$ at its stage. Thus $`C_{pe}\le T\ell_p`$. Using the pair hypothesis gives $`T H(X_e,Y)\ge C_{ep}\ge\kappa\ell_e/T`$.

Use a positive scale $`M_\nu`$ on each node, starting at one. Keep the scale across occupied edges and divide it by $d$ on every other edge. The collection of tests determining occupancy will be specified for each product. A local row factor at $`\nu`$ is divided by $`M_\nu`$, a local column factor there multiplied by $`M_\nu`$. In particular the column factor of $f$ uses the **node of its own comparison**, denoted $`\mu`$.

## 2. One product on tests ending through occupied edges

Determine occupation using the entire pool. Place in class $A_0$ every test $e$ whose own end edge $`\nu\to\nu Y_e`$ is occupied. Use local factors $`c\ell_e`$ on rows and one on columns of this class. Zero out other rows and columns.

Suppose first that $`L_f`$ extends $`\nu`$. If $f$ is earlier, the scale from $`\mu`$ to $`\nu`$ is unchanged. The first edge is occupied by the class condition on $f$, and the later edges by $f$ itself. Also $f$ occupies the next edge at $`\nu`$. For equal stages the nodes coincide and $f$ ends through an occupied edge. If $f$ is later, $`M_\mu\le M_\nu`$, with ratio at most $`1/d`$ if the next edge is unoccupied. On an occupied next edge, (21) proves domination. On an unoccupied one the product is at most one, and the cross is at least one because the positive pair hypothesis excludes zero.

If instead the first disagreement is at $`g\lt h`$, let $`j=h-g`$. From the common prefix of length $`g-1`$ to $`\nu`$ there are $j$ edges. If $`\mu`$ is at or below that prefix, its scale is at most the prefix scale. If it is higher, the descent from $`\mu`$ down to the common prefix preserves its scale as above. Hence $`M_\mu/M_\nu\le d^j`$. The resulting product is at most $`d^{j+1}\le J^j`$, proving domination in this case too.

## 3. Three products on the remainder

Call the remaining tests $B_0$. At any node all strictly earlier $`B_0`$ tests whose terminal leaves reach that node come from at most one stage. Otherwise the later of two such stages would have had its own end edge occupied by the earlier one, contradicting its class. All these tests at that stage have the same node.

Color nodes carrying $`B_0`$ in order of increasing depth. At a node $`\nu`$ forbid the colors of earlier $`B_0`$ nodes with a terminal reaching the **parent** of $`\nu`$. These can include the parent itself and at most one earlier node by the preceding observation. At the root forbid nothing. Three colors suffice.

Fix a color. Recompute occupation for the scales using **only** tests in this color of $`B_0`$. Every edge out of a node carrying this color is now unoccupied. An earlier test in the same color reaching that node would have forbidden its color. Within each node the metric table has pair ratios at least $`\kappa/T^2`$ by the upper cross bounds and the lower diagonal bounds. By [the metric cycle argument](cycles.md#4-a-limit-on-dense-metric-tables), take local factors dominated by this metric table with diagonal $`\rho\ell_e`$, where

```math
                 \rho=\frac{(\kappa/T^2)^2}{9\exp(2)} .
```

Normalize the largest column factor to one at the node. Every row factor is then at most $d$. Apply the scales of this color and zero out all other tests. Check a cross $`e,f`$ of this color.

1. If $`L_f`$ extends $`\nu`$, $f$ cannot be earlier by the coloring. At the same stage use the local bound. If $f$ is later, the first descending edge divides the scale by $d$, so the product is at most one and the nonzero integer distance suffices.
2. For disagreement at $`g\lt h`$, again set $`j=h-g`$. If $`\mu`$ is at or below the common prefix, the product is at most $`d^{j+1}\le J^j`$. If higher, from $`\mu`$ to that prefix at most the first edge divides scale by $d$, since all later edges are occupied by $f$ in this color. Thus the product is at most $`d^{j+2}`$. In this last case $`j=1`$ is impossible. It would mean $`L_f`$ reaches the parent of $`\nu`$ from an earlier same-color node. Therefore $`j\ge2`$ and $`d^{j+2}\le J^j`$.

All four products pass every entrywise restriction, including unused crosses by zero extension. Giving the first coefficient $`T/c`$ and each of the other three coefficient $`T/\rho`$ covers the diagonal of $C$. Undoing the row scaling gives

```math
                       P(A)\le T/c+3T/\rho .
```

This bounds any optimized nonnegative weights on such a pool. It says nothing about the cost of covering the whole matrix or extracting a large pairwise compatible subset. No such extraction is used in the [full-tree lower bound](tree.md#4-what-one-product-can-pay-across-a-whole-tree).

**Checks.** [Exact replay](dense.py) reconstructs the products on 36 finite pools using canonical Hamming sums with $`T=1,J=d^2,\kappa=1/4`$ and a slightly smaller rational share. It exercises all four classes and checks 1,186,499 within-class crosses. Other crosses have a zero factor. Run `python3 -B programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/dense.py`. This finite test uses the inequalities of section 1 directly. The geometric hypotheses come from [the prior calculation](tree.md#2-the-needed-cross-estimates). [Lean](Cycles.lean) covers the positive diagonal criterion and summation, and [the local scaling check](Tree.lean) covers (17). The coloring, scale choices and general bound here are hand proofs. No independent verdict or priority claim.
