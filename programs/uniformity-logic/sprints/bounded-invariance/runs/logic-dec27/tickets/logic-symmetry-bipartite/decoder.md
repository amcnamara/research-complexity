# From unary tests to a complete interpretation

A local rule is a Boolean combination of letter tests and endpoint equalities on a fixed finite family of walks in $`H,V`$ and their inverses. A model is a nonempty finite set equipped with the two permutations $`H,V`$ and a letter at each point, where the rule holds everywhere. Let $`q\ge1`$ be the alphabet size and put $`k=q+5`$, $`C=48k+38`$.

**Translation lemma.** One can effectively compute an ordinary two-variable first-order sentence using only equality, adjacency and the singleton first point with these properties.

* On **every** simple cubic graph of order $n$, at most half the starts are true.
* At positive exact half the graph is bipartite, and it decodes to a rule model on $c$ cells, with $`n=cC`$.
* Conversely every model on $c$ cells gives a simple bipartite cubic graph with exactly half true at that same cost. No bipartition is supplied to the sentence.

The first two items even hold when the input is allowed to be nonbipartite. This matters for erroneous gluings. We use the [unit tests and code table](units.md) below.

## Naming cells

All names other than the original singleton are defined by unary formulas. Require uniqueness on every point operation, reject failed checks and expand finite alternatives into the formula. When a name is computed from a specified vertex the result depends only on that vertex, regardless of how it was obtained.

**Crossing.** Given a hub and a code, start with the named neighbor for that code. At a site with a known predecessor use the [site step](units.md#from-a-site), taking the unique neighbor left after excluding the predecessor and the detour neighbor. After $4k$ site steps the proposed next hub has been reached. Given a hub with the $X$ code table take it as its own cell name. At a hub with the $Y$ table cross the arm of code $`6+j`$ to obtain the proposed $X$.

**Weak cell at a named point.** Check the $X$ table. Cross arm one and require a different point with the $Y$ table. Read its letter $j$. From each hub follow its three named neighbors, checking the $k$ units of each arm in order, two sites per unit. Check the entire [detour](units.md#from-a-site) at the prescribed length, with a long unit just at the arm's code. At each site check the three specified neighbors, including the next point even at a tip. Require the two hubs, all site singletons and all interior groups to be pairwise disjoint. For each arm record the ordered pair consisting of its tip and the further neighbor. The internal arm records must be reverses. This fixes all incidences of the cell, leaving four external records to match. The cell set consists of its own hubs, sites and detours. Use [the voting table](units.md#units-and-votes) with each arm oriented from its own hub, including the vote for $X$ only among the hubs.

**Checked cell.** Require a weak cell. From each of its four external tips take the further neighbor, then $2k$ site steps with the original tip as initial predecessor. From the reached hub recover a cell name and require a weak cell there. Require the reached hub to equal the hub of the **matching arm**, and require that arm's record to reverse the original one. The matching codes are $`2\leftrightarrow4`$ and $`3\leftrightarrow5`$. For each such comparison require either identical cell names or disjoint cell sets.

These four operations give deterministic steps to weak cells. The tests ensure a full joined path between two distinct hubs, even when the cell names are identical. Indeed, the arms then belong to its two different hubs and are disjoint. Otherwise use the disjointness check on that pair. The internal path has the same property. Starting at the matching tip and walking back must follow the prescribed arm. At every site the detour neighbor is fixed independently of the predecessor, leaving the two path neighbors. At $Y$ the internal record similarly ensures recovery of the original $X$. This proves the reverse-step property whenever the other cell is also checked.

**Good cell.** Require a checked cell, checked immediate neighbors and checked cells at every prefix and endpoint of every rule walk. Apply the rule at the original cell by reading letters and comparing names of endpoint cells. These instructions have bounded depth. In particular a checked cell needs only weak cells across its joins.

**Actual sentence.** Try the first singleton itself as $X$ and the [recoveries by distance](units.md#from-an-eligible-start) with distances zero, one and two. From the recovered hub take the proposed cell name. Require a good cell at the resulting $X$ in the chosen trial and require the original singleton to belong to **that very cell's eligible set**. Take the disjunction of these trials. A start eligible in the intended graph of a rule model passes because the layer tests recover all required names. The soundness argument needs only the final requirements of any successful trial.

## Why cells cannot overlap

Work in an arbitrary simple cubic input. For this proof delete all vertices on four-cycles simultaneously, forming the induced graph of the survivors. The formula makes no four-cycle query.

1. Every detour vertex disappears. In each copy the two pairs of twins form a complete bipartite square. Each singleton end of the copy is also on a square through the opposite pair and one additional vertex. This uses the exact local neighbor checks. A simple cycle using both the detour interior and an outside point must cross the two attachment edges. It traverses at least five edges from one site to the other, even in the short case. Hence no four-cycle can use only part of a detour and pass outside it.
2. Every weak hub survives. A four-cycle through it would have to leave and return along two arms. Detours cannot participate by the preceding argument. The two arms stay distinct, with no other exits before their tips, each $2k$ steps away.
3. On a complete connection of a checked cell, **every** site survives, including the sites of the opposite weak half. A four-cycle through a site avoiding detours must follow the path in both directions up to its hubs. The sites are all distinct and $`4k+1\gt4`$. This is impossible. Each such site therefore has residual degree two. Every checked hub has residual degree three. The argument does not require its opposite weak hub to have three surviving neighbors.
4. If a vertex belongs to two checked cells, so does a surviving vertex. Indeed a shared deleted vertex must lie in a detour in each. Within the first cell follow it to a site along the detour. Every step before reaching the site stays in the second cell as well, since all neighbors of a deleted vertex of a checked cell belong to that cell. Both exits of every detour are in its own cell.
5. A shared survivor has a unique nearest residual degree-three vertex. For a hub this is itself. For a site at position $`1\le i\le2k`$ the length back to its checked hub is $i$. The remaining path to the opposite hub has length $`4k+1-i\gt i`$. Since the intervening sites have residual degree two, no shorter or tying path to a different degree-three vertex exists. Thus the checked cells share a hub. The two code tables are disjoint, and even a shared $Y$ determines $X$ by crossing the uniquely named internal arm. All data are deterministic from $X$.

This proves equality or disjointness for arbitrary checked cells, extending the tests on immediately adjoining cells. [Overlap.lean](Overlap.lean) formalizes steps four and five from the local incidence and recognition conditions, allowing the far endpoint to have arbitrary residual degree.

## Exact half and global coloring

Let $c$ count all checked cells, and $z$ count successful starts. By disjointness, exact unit sizes and containment of every success,

```math
 2z\le 2c(C/2)=cC\le n .
```

If $`2z=n\gt0`$ all vertices are covered, every eligible point votes and there is at least one checked cell. In particular the $X$ of each checked cell votes. Its trial can succeed only in that same cell, by disjointness. Thus every checked cell is good. All four steps stay in the checked family and are mutual inverses in the indicated pairs. The labels and these permutations give the rule model. All vertices now have their full prescribed neighborhoods, so the coloring with opposite colors at $`X,Y`$ extends to the entire graph by [the parity argument](units.md#cells-with-two-invisible-parts). This also handles components with inconsistent local guesses of the two colors, since the global coloring is obtained afresh from the named roles.

Conversely the graph built from any rule model has its full $`cC/2`$ intended successes. The upper bound excludes any others. This proves the lemma.

[Decoder checks](decoder.py) use commutation and a five-letter predicate. [Adverse joins and cyclic lifts](adverse.py) exercise twists preserving cubicity, with and without bipartiteness.
