# Three tests for proposed solutions

Working hand arguments for [exact balance](SPRINT.md). All need independent review. Priority is open.

## A connected counterexample to eliminating the marked vertex

Write `E` for adjacency and `F` for a singleton. Use two variable names, shadowing each inside the walk.

```math
\exists x\big(F(x)\land\exists y(E(x,y)\land
\exists x(E(y,x)\land\exists y(E(x,y)\land F(y))))\big).
```

On a simple graph this asks if the marked vertex lies on a triangle. A closed walk of length three cannot repeat a vertex except at its ends.

**Claim.** For every integer $`r\ge 2`$, two simple planar 3-connected cubic graphs on $6r$ vertices give respectively $3r$ and zero successful singleton choices. No unmarked two-variable counting sentence over adjacency and equality distinguishes them, even with arithmetic tests on the counts of unary sets definable with at most one other name fixed.

* Start with the prism of a cycle of length $2r$ and replace $r$ vertices of its top cycle by disjoint triangles. Attach each former incident edge at a different corner. The new size is $4r+2r$. Tiny disjoint disks around the old vertices give a planar drawing, and each corner has degree three. Any other triangle visiting three blocks would project to a triangle in the original triangle-free prism. One visiting two blocks would need parallel edges between them. Exactly the $3r$ new corners qualify.
* The prism of the cycle of length $3r$ has the same size and no triangles. Each original prism survives two deletions. With both deletions on one cycle the other is intact and every survivor has its rung. With one on each cycle, both remaining paths are connected by a surviving rung. The same argument covers fewer deletions.
* In the expansion exclude from the original prism each block touched by a deletion. The remaining connected prism subgraph lifts to a connected core. A damaged triangle with one survivor has an exit to this core because both deletions were used there. With two survivors, their exits go to distinct blocks and at most one more block was touched. The survivors are adjacent. Thus the expanded graph also survives.
* In an unmarked simple regular graph, the truth of every such formula depends only on the size, degree and equality or adjacency type of its free pair. Induct from atoms through Boolean operations. With one name fixed the numbers of equal, adjacent and remaining choices for the other are $1,d,n-d-1$. With none fixed, all vertices have the same type. Counts of definable unions and arithmetic comparisons agree. This includes global tests and guarded local tests.

This defeats a truth-preserving per-graph rewrite of exact half into that unmarked language. Replacing `F(t)` by `t=z` can require retaining a third name. It leaves open existential extra colours, a change of graph, richer types and every algorithm receiving only the size. Indeed the first graph already gives a yes witness at every displayed size.

Run `python3 -B control.py` in this directory. The [code](control.py) checks all deletions of at most two vertices, the degree and the walk counts for $`2\le r\le12`$. Planarity and the logical induction are hand arguments.

## Matching many moments on actual graph families

Use the same triangle sentence. For any positive even $m$, partition $6m$ labelled vertices into $m$ fixed blocks of six. In each block choose either a fixed six-cycle or a fixed pair of disjoint triangles. Take all choices with an even number of triangle blocks as one population and all choices with an odd number as the other. Both have the same size. Every graph has degree two. Exactly one population contains a graph with half the vertices successful, since that requires exactly $m/2$ triangle blocks.

Yet every joint distribution of the truth bits at fewer than $m$ specified vertices agrees. There is an untouched block, and toggling that block bijects the populations without disturbing any observed bit. Summing over ordered distinct choices of roots gives equality of the factorial moments through order $m-1$. Equivalently, the difference of the two generating polynomials is

```math
\sum_{i=0}^m(-1)^i\binom mi z^{6i}=(1-z^6)^m.
```

This is the ordinary parity identity applied to explicit admissible graphs. Thus even a linear number of low-order statistics can fail for arbitrary subfamilies. The two populations are restrictions imposed from outside. An algorithm for the full class may use facts about that class, or inspect the defining restriction when one is supplied. No lower bound on the full decision problem follows.

## Why bounded treewidth cannot supply infinitely many square witnesses

Fix a sentence, a treewidth bound and, optionally, a fixed MSO-definable graph condition. Permit arbitrarily many variable names **in this analysis**. The pairs of numbers of good and bad vertices realized by finite simple graphs meeting those conditions form an effectively semilinear subset of the nonnegative integer plane.

Add one unary colour `Good` and require at each vertex $z$ its equivalence to the formula with `F(t)` replaced by `t=z` using a fresh name. Add simplicity and the degree bound. Use the standard finite tree automaton for this MSO condition on finite labelled nice decompositions of fixed width, including consistency of the colours on overlaps. Use empty root and leaves. Emit one letter G or B each time a vertex is forgotten on the way to the root, and nothing at joins or introductions. The bags of each vertex form a connected subtree with a unique highest occurrence, so every vertex contributes once, even if introduced in several branches.

Make the automaton states grammar variables and each transition a production emitting that letter, if any, and the child states in order. Start from accepting states. The two letter counts are exactly the required pair. Apply Parikh's theorem, intersect with equality and project to the sum. These effective Presburger operations give an ultimately periodic set of balanced sizes. See the [width sources](LITERATURE.md#width-and-realization). This argument does not assume that exact half is itself MSO-definable.

**Consequence conditional on the square construction.** Every fixed-width portion of a spectrum contained in the sizes $`2c(t+1)^2`$ with fixed positive $c$ is finite. An infinite ultimately periodic subset contains an infinite arithmetic progression, impossible as consecutive permitted sizes have diverging gaps. Thus at all sufficiently large accepted sizes **every** witness exceeds the chosen width. This also holds for any subfamily of those witnesses. Applying the periodicity theorem directly to an arbitrary externally restricted family would need its own regularity proof.

This says nothing about an inspector which recognizes sizes without producing witnesses. For example, a blank machine may choose any number of waiting steps and then accept. Its scaled shifted squares are easy to recognize by arithmetic and have the same width obstruction. Any argument that charges for reconstructing a wide witness must survive this example.
