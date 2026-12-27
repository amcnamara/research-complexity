# A sublinear loss in the girth factor using three-edge cuts

Here are two families of counterexamples in [the full model](girth.md). Fix $`M\ge3`$. Write $n$ for source edges, $N$ for host edges and $g$ for actual host girth. In both constructions $G$ is simple cubic and three-edge-connected. We can take $H$ simple cubic with **uniform expansion** and $`g=\Theta(\log N)=\Theta(\log n)`$. Both have

```math
N+\sum_i |K_i|=O_M(n g^{1-\epsilon}),\qquad
\epsilon=\log_{2R}3\gt0.
```

| Construction | $R$ | Addresses read by one selector | Source cells read by one Bob entry |
|---|---:|---:|---:|
| Alice chooses the branches | $`3M^3`$ | $`3(d+1)`$ or fewer | At most four, affine over $`\mathbb F_2`$ |
| Bob chooses the branches | $`3\cdot 2^{3M}`$ | At most seven | At most $`3+3Md`$, nonlinear |

Here $`d=\Theta_M(\log g)`$. Constants in affine entries are allowed. The two examples violate different hypotheses of [the forest bound](forest.md). Neither has uniform source expansion.

## Source blocks

Start with a simple three-edge-connected cubic graph on $t$ vertices. For every even $`t\ge6`$ take two cycles of length $`t/2`$ joined by corresponding rungs. A cut splitting both cycles costs at least four, one splitting just one cycle costs at least two there and at least one rung, and separating the intact cycles costs all rungs.

In each of $d$ rounds replace every vertex by a triangle, attaching its three old edges to different corners. This preserves simplicity and cubicity. A cut of size at most two cannot split two triangles. If it splits exactly one, all its crossing edges lie inside that triangle. Rounding that triangle to its majority side makes a nontrivial cut of size one in the previous graph, since its minority corner has an external neighbor on the minority side. A cut splitting no triangle descends directly. Induction proves three-edge connectivity.

Each original vertex now represents a block of $`3^d`$ vertices with three external edges. There are $`n=3t3^d/2`$ source edges. Each nontrivial block has three children, one old boundary edge for each and three edges between the children, one per pair. Each source vertex is a singleton block. For an indexed source word $z$ put

```math
P(B)=\bigoplus_{v\in B} c_v \ \oplus\ \bigoplus_{e\in\delta(B)} z_e .
```

This bit is the XOR of the source defects in $B$. A parent's bit is the XOR of its three children's bits. Each block bit uses only three boundary cells once their addresses have been specified. A union of two children has four boundary edges. All charges here are public and may be any vector of odd sum.

## A common graph for the top level

This part is a modification of the [incident tuple routing](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#two-different-maps-on-this-graph). The notation “gate $p$ carrying $b$” means Alice uses binary address $`p(x)`$ and Bob sets the table to $`(0,b(Y))`$. Thus the bit is zero when disabled. Use fixed lexicographic orders. Every fan below is a full binary tree, recursively splitting choices of the next coordinate into two nonempty parts until it is specified.

Write $`B_0=M^3`$. Give a top block one triple of host vertices $`a_\alpha,b_\alpha,c_\alpha`$ for every tuple $`\alpha`$ of its three boundary addresses. Alice selects the matching tuple. We first describe edges of a subcubic graph, before subdivision or completion.

1. For each coarse edge and each address $j$, join the roots of two binary trees, one per incidence. The leaves on each side are the $`M^2`$ matching tuples at that end. Identify their terminals with $`a_\alpha`$ for incidences one and two and $`b_\alpha`$ for incidence three. Alice enables the whole path between the selected tuples in the trees for the actual address, including their root link. Each gate tests only one end's boundary addresses, or the common address for a root link. Bob supplies that edge's cell at $j$ throughout.
2. At each tuple, send the XOR of its first two specified boundary cells along $`a_\alpha b_\alpha`$ and the XOR of all three along $`b_\alpha c_\alpha`$. Gate both by tuple selection.
3. In each top block install one more binary tree with leaves identified with the $`c_\alpha`$. Put the block's charge sum at its root, with zero charge at all other host vertices. Route that constant down the path to the selected tuple. This is the only source of host charge. Its global sum is odd.

Consequently the wire leaving $`c_\alpha`$ should carry the block defect bit when selected and zero otherwise. Use the tuple test and the block parity computed at those specified addresses. This balances all vertices described so far. An internal tree vertex sees two equal bits or all zeros, except the charge root where the two outgoing bits have the prescribed XOR. At a tuple, the two successive partial parities and then the charge give the claimed value. All unused tuples are balanced. Counting the three incidence families, root links, two tuple edges and charge tree gives

```math
t\left(3M(2M^2-2)+3M/2+2B_0+2B_0-2\right)
=t(10B_0-9M/2-2)
```

edges before the outgoing delivery wires. Tree interiors are private. The graph is connected because tuples in a block can be joined by changing one coordinate at a time and thus sharing another coordinate, and the coarse edges join the blocks.

## Two ways to distribute the block bit

Attach a separate tree to each $`c_\alpha`$. Its single incoming wire is counted with this tree. A singleton block ends in a new leaf. Map the leaf to that singleton source vertex. At every nontrivial block, send the incoming bit to one of many copies of a two-vertex split, using a binary fan. The split emits the first child's bit and the XOR of the other two, then splits the latter into their individual bits. The three outgoing wires are the incoming wires of recursive calls. There is no reconnection between these calls. Every branching vertex has degree three.

### Alice chooses, with affine Bob entries

At a nontrivial block the incoming wire is gated by all address guesses along the current branch, starting with $`\alpha`$. Bob knows the guessed addresses, which are fixed by the wire. Use $`B_0`$ alternatives for the next three interchild addresses. At each fan edge refine Alice's gate to the alternatives below that edge, keeping the incoming Bob value. At a split, the addresses for the three child boundaries are now specified. Use their actual cell names on Bob's side and the refined gate on Alice's side. The middle edge needs only four cells, since the common edge of the last two children cancels. Disabled copies receive and emit only zeros. The active split balances by the block identity. At most $`3(d+1)`$ addresses have been tested on any path.

For fan size $b$ the number $`A_d`$ of edges per delivery tree, including its incoming edge, satisfies

```math
A_0=1,\qquad A_d=1+2(b-1)+b(1+3A_{d-1})=2(3b)^d-1.
```

Here $`b=B_0`$. The first term is the incoming wire, the next counts the fan and the last counts the middle edge and three recursive calls per split.

### Bob chooses, with bounded Alice dependence

First branch on Bob's three **bits** at the fixed external tuple $`\alpha`$, using eight alternatives. Then at each depth branch on the three complete Bob tables of the new interchild edges, with $`b=2^{3M}`$ alternatives. The matching predicates of the branch and all its ancestors are Boolean functions of Bob alone.

More explicitly, at the first fan keep Alice's top tuple gate. For each edge use Bob's block parity at $`\alpha`$ multiplied by membership in the group of guesses below that edge. At the end of this fan the three external bits are fixed in each copy. There the incoming value can equivalently be written as a product of two indicators.

* Alice tests her top tuple and the parity bit of the current block using **hardwired guesses** of the relevant Bob data. She uses her own addresses to index guessed tables. For an external edge the top tuple already specifies its address.
* Bob tests consistency with the entire guessed prefix. His two entries are zero and this test.

The last edge into a copy may use either expression. In every subsequent fan keep Alice's current indicator and refine Bob's test down to the indicated group of tables. At the two-vertex split, Bob keeps the now fully refined test while Alice recomputes the required child parities with the guessed data. This is possible because each boundary edge is either external or first appeared between siblings at an ancestor or the present split. No earlier **address** tests other than the top tuple are needed. A child bit uses at most three current addresses and a pair of children at most four more than the top tuple test. The consistency test involves at most $`3+3Md`$ cells. These are separate local functions, with no communication or shared input.

For the one matching prefix the guessed tables give the actual parities. An incorrect prefix forces all its descendant values to zero by Bob's test. A wrong top tuple forces zeros by Alice's test. The fan preserves the incoming value even when it is zero and the split then emits two ones. This case is why one must check the whole split identity. The extra eight-way fan costs only a constant factor, so the bound is $`O_M((3b)^d)`$ per delivery tree.

In either version there is one selected leaf per source vertex, whether its defect is zero or one. Exactly these leaves carry the true source defects. An unselected leaf never fails. All other vertices are balanced on the image and may have any fixed source label. This verifies every possible defective-vertex output under the required decoder.

## Girth, exact degree and expansion at the target

Let $`\ell\ge4`$ be a desired minimum girth and set

```math
R=3b,\qquad d=\lfloor\log_{2R}\ell\rfloor .
```

Replace every top-level edge by a path of length $`\ell`$ and every delivery-tree edge by a path of length two. Repeat both local inputs on each such path. New vertices see two equal values and have charge zero. Every cycle in this subcubic graph lies in the subdivided top level, so has length at least $`\ell`$. Every original vertex now has an incident subdivision vertex, where at least one more edge can be attached.

There are $`O_M(t\ell)`$ edges. On top-level paths selectors have at most three dependencies. The total dependence on the delivery trees is $`O_M(t(d+1)R^d)=O_M(t\ell)`$ since $`d+1\le 2^d`$. Fix a constant $`C_M`$ large enough that the number of missing incidences to make the graph cubic is at most $`C_M t\ell`$. The estimates are uniform in $t$.

**Choice of a separate core.** Take an infinite family of simple cubic expanders $X$ with $m$ vertices and girth at least $`c\log_2 m`$ for a constant $`c\gt0`$. We recall how the standard external input suffices. The [Lubotzky–Phillips–Sarnak construction, Combinatorica 1988](https://www.ma.huji.ac.il/~alexlub/PAPERS/ramanujan%20graphs/ramanujanGraphs.pdf) in the [form quoted by Alon and Nenadov, Theorem 3.1](https://web.math.princeton.edu/~nalon/PDFS/indunivsodar1.pdf#page=3) gives simple six-regular nonbipartite Ramanujan graphs of logarithmic girth for $`p=5`$ and arbitrarily large primes $`q\equiv1\bmod20`$. Such primes exist by Dirichlet's theorem, and five is a square modulo them by quadratic reciprocity. The upper bound $`2\sqrt5\lt6`$ on nontrivial eigenvalues gives positive edge expansion by the centered indicator estimate. Replace each vertex by a tree of four vertices in a path, using the six unused incidences for its six original edges. This gives cubic graphs. Every cycle projects to a nonempty closed trail using distinct original edges, so girth does not decrease. Expansion follows from the connected parts observation below.

Along this family take $`\ell=\lfloor c'\log_2 m\rfloor`$ with $`0\lt c'\lt\min(c,1)`$, and $`t=2\lfloor m/(4C_M\ell)\rfloor`$. Thus $`t=\Theta_M(m/\ell)`$ is even, eventually at least six, and there are at most $`m/2`$ missing incidences in the routed graph.

**Attach the deficits.** For each missing incidence at $u$ select a still unsubdivided original edge of $X$ with both endpoints at distance at least $`\ell`$ from $u$ in the current graph. Initially use infinite distance between components. Such an edge always exists. Of the $`3m/2`$ original edges, fewer than $`m/2`$ have been used. Maximum degree three bounds the number incident to the ball of radius $`\ell-1`$ by $`O(2^\ell)=o(m)`$. Subdivide the chosen edge once and join its new midpoint to $u$. Subdivision shortens no cycle. Every new cycle through the attachment has a long return path by the distance test. This works also when the same $u$ needs two incidences.

Give this core and all attachments charge zero and constant zero edge values. All original values and defects are unchanged. These edges use constant selectors. The final graph is simple, connected and cubic. For other prescribed odd host charges, pair vertices of the even charge difference and take the symmetric difference of paths joining each pair. Complement both cells of each edge on this fixed set. This preserves all defect indicators and dependencies.

**Connected parts observation.** Suppose a bounded-degree expander of maximum degree $D$ and expansion $h$ has been replaced by connected parts of size at most $K$, with distinct edges retained between the corresponding parts for all original edges. Extra edges are allowed. For a set of size $s$ at most half the new order, let $p$ be the number of partial parts and $z$ its edge boundary. Then $`p\le z`$ by connectedness. The set of full parts and its complement each have size at least $`s/K-p`$. Its old boundary is at most $`z+Dp`$. Therefore $`h(s/K-p)\le z+Dp`$ gives expansion at least $`h/(K(1+D+h))`$.

For the final graph start a part at each vertex of $X$. Assign a subdivision midpoint to either original endpoint. Assign each routed vertex with a missing incidence to the part of one attached midpoint. Every remaining routed vertex is adjacent to one so assigned, by subdivision of every routed edge. Assign it to such a neighbor's part. Each part is connected and has bounded size since these assignments take at most three steps at degree three. Distinct original core edges still have distinct representatives between parts. Thus the actual host expands uniformly.

**Size.** We have $`N=\Theta_M(m)=\Theta_M(t\ell)`$ by the counts above and $`g\ge\ell`$. The usual tree ball of radius $`\lfloor(g-1)/2\rfloor`$ in the cubic graph has exponentially many vertices in its radius, hence $`g=O(\log N)`$. Also $`3^d=\Theta_M(\ell^\epsilon)`$ for $`\epsilon=\log_{2R}3`$. Substituting $`n=3t3^d/2`$ gives the stated size and dependence bound. All inputs on the target side remain unrestricted in the lifted search problem. Only the image of the separate maps has the displayed structure.

## Why this does not improve a lower bound on every expander

One top block has $`3^d`$ vertices and just three boundary edges. Its expansion tends to zero. Even if the starting coarse graph expanded, a union of half its blocks is a middle shore with boundary at most $`3t/2`$.

There is a direct upper bound on this **source** search. Alice gives all $`3t/2`$ external addresses, Bob finds a top block of odd defect parity and reports its index. At each descent Alice gives three new sibling addresses, and Bob chooses a child of odd parity. The chosen leaf is defective. This costs $`O_M(t+\log t+d)`$ bits and hence at most $`2^{O_M(t)}`$ vertices even as a communication tree in these parameters. The reduction preserves lower bounds in the other direction. Thus even an optimal source lower bound in this construction can only transfer an exponent of order at most $`t=\Theta_M(N/g)`$. This argument supplies no upper bound on the host DAG.
