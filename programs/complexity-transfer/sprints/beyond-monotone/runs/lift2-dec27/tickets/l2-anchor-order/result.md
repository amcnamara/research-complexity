# A fixed idle defect can make the active tree shallow

**LOSS · candidate for the gadget obligation.** The proposed linear-depth replacement fails in both orientations on its sparse physical slope masks. Fixing an actual base makes these products easy even at full joint density. On a family of legal expanding blocks, even requiring only connected slope supports gives depth $`O(\log_2 n)`$ at a fixed idle defect. This supplies a method obstruction. The bound $`\min_i n_i=O(b\log_2 v)`$ for arbitrary adaptive menus remains open here.

## Fixed comparison

Keep [the exact menu](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/menu.md) on [the sparse four-regular sequence](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md#one-family-with-three-simultaneous-properties), one fixed host and odd charge before all budgets, $P=16v$, $`g=\log_2 v`$, $`r\asymp v/g^2`$ and $`1\le b\le g`$. Each of the $r$ independent simple connected blocks has order $`n_i`$, fixed maximum degree bound $D$, fixed positive lower bound on edge expansion and any odd charge. It has $`\sum_u 2^{\deg u}`$ ports. Each edge uses a binary address and two independent table bits. Positives are above a coherent raw row, negatives below one raw column, with arbitrary other answers. Private inputs range over the full product. Restrictions below are internal tests of this rule.

The joint player supplies at most $b$ host witnesses from the entire tuple. This player holds columns in OR and rows in AND. The separate player sees only a requested index and its opposite input. Some entry for that tuple and request must work against **all** such separate inputs. Every host defect must list a true source defect at the requested block. The public list at each host vertex has at most $`\lambda`$ names across all entries, for fixed $`\lambda`$. Local computation and the choice of witnesses are free. Full closures allow local selection of a contained row and a covering column. A defect between those witnesses persists as a directed difference between the words. All tree protocols are exact with a common answer at every leaf.

## Where the loss occurs

Let $n$ denote one block order. A slope is the XOR of the two table entries. The [unanchored test](https://github.com/amcnamara/research-complexity/blob/bdae17961e2c0e51cb507b8e11dd6fe251a4ddc0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-003342-binary-tree.md) keeps slopes one except for a sparse set of well-separated deletions. Its linear full-product conclusion is used provisionally only in the order comparisons below.

| Joint player | Base requirement | Actual anchored depth |
|---|---|---|
| Bob in OR | Base and active deletions are matchings | $`O_D(\log_2^2(2n))`$ |
| Alice in AND | Arbitrary base address, each retained deletion set an induced matching | $`O_D(\log_2(2n))`$ |
| Either on three-edge subdivisions | At most $q+1$ components of each slope support, counting the Bob base in OR | $`O_D(\log_2(2n)+q\log_2(2n/q))`$ |

The table assumes only that at the idle input there is one fixed source defect for every retained opposite input. It applies at **any** such vertex, so choosing the lightest one after inspecting all the options does not help. An idle vector specified in $p$ bits adds just $p$ to these bounds. The term with $q=0$ is zero.

* [Sparse deletions](sparse.md). In OR only the symmetric difference of two matchings can still carry private interactions. In AND the remaining unknown correction toggles disjoint, mutually nonadjacent pairs. An odd visible support has a local witness against all such corrections. The low density of the anchored separate inputs is a consequence of conditioning, separate from any loss on the joint side.
* [Subdivisions](paths.md). With connected slopes each three-edge path has at most one deletion. This forces agreements in OR and unique passing products in AND. Keeping even subexponential worst multiplicity of the physical middle-cut frequencies gives $q=o(n)$, still insufficient for linear depth.
* [Actual menu choices](selection.md). In OR a flat base outside the test distribution could avoid the obstruction. For every $`2\le b\le g`$ a supplied menu at order $`\Theta(bg)`$ separates flat bases from connected active masks at every nonfinal ordered coordinate. This uses the minor theorem and extra protected sites. It rules out forcing the needed choice by ordered extraction alone, including for sublogarithmic $b$.
* [Residual product](remaining.md). With all compatible Bob columns an Alice anchor leaves exactly the one-bit product game on translated addresses. Subdivision with an old singleton preserves its full depth up to logarithmic overhead. Repeating a logical zero slope along a path can disconnect the physical support. A separate norm calculation identifies why the unanchored estimate need not survive.

These comparisons return a true block defect. They also apply if every such answer decodes to another required answer at small communication cost. They say nothing about reversing a one-way decoder, about hypotheses requiring a specific choice among several true defects, or about new menu designs.

## Order consequences

Under the provisional full-product tree bound, OR with a fixed jointly served set of order $`\Omega(r/b)`$, in particular $b=1$, gives $`\min_i n_i=O(bg)`$ by (5)–(6). This uses a flat base and **all** options. On arbitrary adaptive menus keep both prior bounds. Combining [the earlier order and depth estimates](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/result.md) with the [provisional deduction](https://github.com/amcnamara/research-complexity/blob/bdae17961e2c0e51cb507b8e11dd6fe251a4ddc0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-003342-binary-tree.md#decision-for-the-general-host) gives

```math
 \min_i n_i=O\left(\min\{b g\log_2 g,\ g^{3/2}\sqrt b\}\right).
```

The first term uses the earlier minor-based anchored test. The second uses full depth and the one-sided cover argument. At $`b=\Theta(g)`$ the elementary listing bound already gives order $O(bg)$. [Fixed groups](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/layers.md) attain $`\Omega(bg)`$ under the minor theorem. The new construction does not violate this scale.

The next test is to allow many disconnected physical masks and work on the graph after suppressing paths, or to recover the active full product without imposing the idle vector on it. In AND a lower bound on the translated **option set**, with its actual density loss and a suitably light singleton, would be needed for that ordered approach. Nothing here changes the central fixed family or implies a lower bound on shared DAG size. See [verification](checks.md) for premises, sources and coverage.
