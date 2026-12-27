# The lexicographic tree order can save sixteen NOTs

**ESCAPE · fixed construction · upper bound.** At $`P^8`$ I get a saving of **sixteen** on the following fully specified ordering of the [fixed host](groups.md#model-constants-and-dependencies). Use the [same explicit constants](zones.md#one-explicit-choice-of-the-constants) including $`\Delta=2^{40}`$ and $`J_0=1000\Delta`$. Within the previous convention allowing fixed local orders, put each original zone's **tuples first**, then anchors, then interiors in **consecutive blocks by tree**. The zone of a link tree's interiors for purposes of labelling remains the smaller skeleton endpoint. Within a type take increasing socket, edge, tuple, cell and construction indices as applicable. Use the same filler and core order, placing isolated fillers before edge fillers. Compare sorted adjacency lists vertex by vertex first, with any further ties broken in increasing construction order. Minimize over all valid trivalent tree shapes and all request matchings as part of the construction. Choose the lexicographically first valid labelled construction once for each sufficiently large order, before choosing any budget.

The six bound for arbitrary request matching and the eleven bound for the more general consecutive order still hold. **Sixteen uses the indicated local order.** This does not license changing local labels of an already fixed instance. The [HOST comparison](https://github.com/amcnamara/research-complexity/blob/59156e87de53d1b539f400cc6d54ef7f2afeaacd/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#what-can-be-gained-by-choosing-the-graph-first) at `59156e87de53d1b539f400cc6d54ef7f2afeaacd` supplied the idea to split a link into two ownership groups. Its fourteen bound chooses split trees and orders requests by the new owners. Here the split follows from minimization of the adjacency lists. The requests keep their original matching, with whole trees listed at one end.

## What the first adjacency lists force

Fix any one cell of a skeleton link. Its two leaf sets $`A,B`$ each have $`p=q^2`$ tuples. Write $`I_1,\ldots,I_{2p-2}`$ for its interiors, in label order. Within this tree all of $A$ precedes the interiors and all of $B$ follows them. Every trivalent labelled tree on these leaves and interiors can replace this one while fixing all other edges, the sizes and the charge. The degree of every vertex and its number of core requests stay fixed. Every edge involving a tree interior is private to this tree or the fixed request. Holding the rest of a sorted adjacency list fixed, replacing one neighbor by a smaller one improves the list. More generally merging a fixed list of distinct neighbors into either of two equal-length lists preserves their strict lexical order.

I claim that $A$ and $`I_1,\ldots,I_{p-1}`$ induce a rooted full binary tree with just one edge to the rest. Here $p$ is a power of two. First the leaves of $A$ attach in order in pairs to $`I_1,\ldots,I_{p/2}`$. A third attachment would saturate an entire component and disconnect the tree. The pair choices are feasible, as witnessed by the full balanced binary tree on $A$, with interiors labelled level by level upwards and its root joined to a separate full binary tree on $B$. Thus each earliest still feasible parent must be used.

At the next level the $`p/2`$ parents are roots of disjoint components with one remaining incidence each. Process them in label order. While there are at least two roots at the level, no two still unprocessed roots can be joined directly, since their union would have no edge to the rest. Previous levels are full. The least available neighbors are therefore the next fresh interiors, each used twice in order. Again the displayed balanced completion attains all these choices. Induction pairs the levels until one root remains. The number of interiors used is $`p/2+p/4+\cdots+1=p-1`$. All other vertices of the cell tree lie on the far side of the root's single remaining edge. This argument does **not** require that the far side be balanced.

## Keep the original requests and move the far side

For the separator only, give $`I_p,\ldots,I_{2p-2}`$ to the larger endpoint. They form **one interval** within the original label block. Each link cell now has one crossing edge. Write $N$ for the first skeleton order and $m$ for its edge count. Starting with the $N$ constant-size guest groups, at most $`mq`$ interval moves create at most $`N+2mq`$ consecutive runs of guest requests by new group. Indeed a relabelled interval adds only its two endpoints as possible breaks. Each vertex still has at most four consecutive requests. Each resulting group has size bounded in terms of the fixed constants.

By [the matching argument](groups.md#what-the-ordered-matching-adds) these request runs are consecutive on the core. Merge every core cycle wholly assigned to one guest group into that group. A cycle touching the guest and failing to merge straddles at least one run end, including possibly the last. Its length is at most $`J_0+3`$. Keep the same filler grouping as before. If $`\ell=\lfloor r'/(J_0+1)\rfloor`$ is the number of core cycles, the total number of crossing incidences satisfies

```math
D\le 2mq+2(J_0+3)(N+2mq)+(\Delta+6)\ell+40.
```

Here $`r'`$ is the core order. Each noncore vertex has at most four requests, so $`r'\le4(v-r')`$, giving $`r'\le4v/5`$. Use $`2m\le\Delta N`$ and $`v\ge40\Delta q^3 N`$. The first two terms divided by $v$ are at most $`101\Delta/q^2`$. Hence at all sufficiently large orders

```math
D/v\le 101\Delta/q^2+\frac{4(\Delta+6)}{5(1000\Delta+1)}+40/v
\le 0.000801 .
\qquad (1)
```

This entire counting argument uses the original graph. In particular the zones in the [projection](zones.md) keep their old assignment of link trees.

## Cost and scope

Apply the [same separator and selector](groups.md#separate-directly-on-the-boundary) to these bounded groups. The cost is $`O_w(P^{w+2})`$ including the producers and all calls. The count $`2^{16}\cdot0.000801\lt64`$ permits width four, so the saving sixteen holds at $`P^8`$ and already at each fixed $`a\gt6`$. For any fixed $a$ and positive integer $w$ with $`w+2\lt a`$, every fixed saving $s$ with $`2^s\cdot0.000801\lt16w`$ works. In particular width seven gives seventeen at each fixed $`a\gt9`$.

Separately, with width five at $`P^8`$ and $`2^{j-1}\lt v\le(3/4)2^j`$, the saving is at least seventeen since $`(3/4)2^{17}\cdot0.000801\lt80`$. This last bound uses rounding on that subsequence. All claims keep arbitrary answers outside the two full closures. They preserve the [original three lower premises](groups.md#model-constants-and-dependencies). No diverging saving at a fixed cap follows.

## Finite checks

[The tree replay](ordered.py) generates all leaf-labelled unrooted trivalent trees on four and eight leaves by attaching the last leaf on each possible edge. For each shape it minimizes the first leaf adjacency lists by assigning interior labels on first appearance, then exhausts the remaining permutations. The larger case has 10,395 shapes and 47,880 labellings after the forced prefix. Both minima give the claimed single crossing. With leaf sets interleaved even the first two siblings can belong to opposite sides, ruling out a single separating edge in these examples. A separate enumeration covers 3,584 interval changes and checks the constants by exact arithmetic. The asymptotic conclusion and induction are hand proofs.
