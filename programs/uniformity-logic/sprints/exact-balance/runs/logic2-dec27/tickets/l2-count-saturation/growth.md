# How many labelled graphs balance fourth-layer saturation?

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Fix [LOCAL's ordinary vote](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences) $`\phi_{8s}`$. On one simple undirected graph $G$ on $`[n]`$ of maximum degree three, a root wins if some vertex $x$ at distance four has **all its neighbours** at distance three. Such an $x$ is a witness. Write $b$ for the number of winning roots and $`b_1`$ for those with at least one leaf witness. Write $`P_n(z)=\sum_G z^{b(G)}`$, over the entire labelled class.

**Theorem.** As $n$ tends to infinity through even integers,

```math
 \log [z^{n/2}]P_n(z)=\frac{23}{16}n\log n+O(n). \qquad (1)
```

The same estimate holds with any relabelling-invariant score between $`b_1`$ and $b$, inclusive. In particular one can get this leading term while missing some middle contributions. The proof also bounds the loss in logarithmic size from requiring linearly many winners without a leaf witness.

## Closing edges

Let $`n_i`$ count vertices of degree $i$ and $e$ count edges. Take the simple cycles of lengths four, six and eight in increasing order of length, breaking ties arbitrarily. Retain a cycle if it uses an edge outside the union of previously retained cycles. Let $h$ be the number retained. Write $H$ for their union, omitting isolated vertices. It contains every edge of every cycle on the list.

For fixed degree counts and $h$, the number of possible labelled graphs is at most

```math
 \exp(O(n))\, n^{e-h},\qquad
 e-h=\frac32 n-n_1-\frac12 n_2-\frac32 n_0-h . \qquad (2)
```

Indeed choose a fresh edge on each retained cycle. Give every vertex its degree and local port names from one through that degree. Mark the ports of the $h$ chosen edges. Pair the remaining ports in at most $`(3n)^{e-h}`$ ways. At each marked port store an instruction to follow the complementary path round its cycle by departure port numbers, and store the arrival port of the omitted edge at the destination. Each instruction has length at most seven. These data cost a constant per vertex apart from the explicit pairing.

The order of reconstruction costs nothing. Starting with the explicit pairs, read an instruction whenever the entire indicated path can already be followed. In valid data this restores exactly the claimed pair. Whenever some pair is still missing, the earliest missing one in the generating order has its path available. Later chosen edges were fresh at their own steps. Thus the data determine the graph even though the order and cycles were never encoded. This proves (2) including graphs with additional overlapping cycles.

## Paying for winning roots

A leaf has at most eight vertices at distance four, by branching. For the other witnesses we prove

```math
 b_1\le8n_1,\qquad b-b_1\le\frac{79}{10}\left(h+\frac{n_2}{2}\right).
 \qquad (3)
```

Assign each winning root without a leaf witness to one witness $x$. Take one shortest path ending through each neighbour of $x$. All these neighbours are distinct and distances from the root along any path give the depth of every shared vertex. Two paths after their last common vertex before $x$ form a simple cycle of length four, six or eight. Hence **every edge at $x$** lies in its component $C$ of $H$.

Charge the root to this component. Put $`t=|V(C)|`$, let $s$ count its vertices on four-cycles, $d$ count its degree-two vertices in $G$, and $j$ count retained cycles in $C$. At most $t$ of the assigned roots are internal. We bound the assigned roots outside $C$.

For an outside root $r$ all the chosen paths start with a common edge $`ry`$. Indeed, paths with different first edges give a cycle through $r$ up to their first meeting. If the meeting is before $x$ it can only be at depth two, and a second cycle through that meeting and $x$ puts $r$ in $C$ as well.

* **Degree two at the witness.** Fix one of the two neighbours $`p,q`$ of $x$, say $p$. In the path $`r,y,u,p,x`$ there are at most two choices for $u$ given $p,x$. If $u$ touches $q$, it has room for just one such $y$, and at most two roots via that $y$. If $u$ misses $q$, the path through $q$ uses another depth-two point. Thus $y$ is on a six-cycle of $C$, with two edges used there, and has at most one neighbour outside $C$. There are at most two choices for $y$ at $u$. In either case there are at most four outside roots per $x$.
* **Degree three at the witness.** The three paths must use exactly two depth-two points. There are at most two by degree at $y$ and one could reach only two penultimate points. One depth-two point $u$ reaches two of them. This puts $u$ on a four-cycle through $x$. The edge $`yu`$ and the edge from $y$ to the other depth-two point lie on a six-cycle through $x$. If $y$ lies on a four-cycle charge $r$ to $y$. Otherwise charge it to $u$. A receiving $y$ has just one edge to the exterior. A receiving $u$ has just one incident edge off the four-cycles, identifying $y$ and then $r$. The two roles cannot collide, since a receiving $u$ uses all three edges inside $C$. This gives at most $s$ outside roots across **all** cubic witnesses of the component.

The retained cycles in $C$ have connected intersection graph. Their lengths therefore sum to at least $`t+j-1`$. Every four-cycle vertex is covered already by retained four-cycles, by the processing order. Each such cycle can pay its own length twice from eight. Consequently

```math
 t+s\le 8j-(j-1),\qquad d\le t\le8j .
```

For $`j\ge2`$ this gives $`t+s+4d\le (79/10)(j+d/2)`$, since $`j-1\ge j/2`$ and $`j+d/2\le5j`$. For $`j=1`$ the component is a single cycle. Each witness there must have degree two in $G$. A pair of paths to it splits for the last time at the opposite point, since the cycle formed must be the whole component. For lengths four, six and eight respectively the root is two, one or zero steps before that split. In the first case there is at most one edge into the split from off the cycle and then at most two choices in reverse for the root. The incoming edge cannot be either cycle edge used by the two outgoing paths. The second case allows at most one root per opposite point, and so does the last. Thus there are at most eight roots in all three cases. If any is charged, $`d\ge1`$ and eight is within the bound. Summing proves (3).

Let $`D=h+n_2/2`$. Every graph with at least half its marks successful satisfies

```math
 e-h\le\frac{23}{16}n-\frac{D}{80}-\frac32 n_0 .
 \qquad (4)
```

Equations (2) and (4) give the upper bound of (1) even after summing the polynomially many parameter choices. For example, requiring $`b-b_1\ge\epsilon n`$ in this class saves at least $`(\epsilon/632)n\log n`$ in that upper bound.

## A family meeting the exponent

Use seventeen disjoint trees indexed by the residues modulo seventeen. Each has a leaf at depth zero and successive layers of sizes $`1,2,4,8`$ at depths one through four, with full binary branching from depth one. Give the last eight positions consistent names across the trees. For one sibling of each pair use step one and for the other use step four. At each position add a cycle through the trees by its step. Each tree accounts for sixteen vertices and twenty-three edges after adding the cycles. There is one leaf and fifteen cubic vertices per tree.

The resulting base has girth at least nine. A cycle inside the added edges has length seventeen. Any mixed simple cycle alternates tree paths between different last positions with nonempty segments at fixed positions. One tree path cannot change position and return by a single segment. Three or more tree paths cost at least nine edges. With two tree paths a cycle of length at most eight would need siblings, as two nonsibling distances already cost eight. Its two segments would require

```math
 i\equiv\pm 4j\pmod {17},\qquad i,j\ge1,\qquad i+j\le4 .
```

None of these possibilities works.

Replace each base vertex by a fixed set of $m$ labels and each base edge independently by any bijection between the two sets. Every cycle projects to a nonbacktracking closed walk, so girth remains at least nine. No nonleaf witness is possible by the two-path argument. Exactly the last positions win. From a leaf every nonbacktracking four-step path goes down its tree, and each last position has its unique upward path to a leaf. A shorter path to that leaf would violate girth.

There are $`(m!)^{391}`$ distinct labelled graphs on $`272m`$ labels just with these prescribed sets. Each of the 391 bijections is read from its own pair of sets. To cover all sufficiently large even $n$, take $`m=\lfloor(n-12)/272\rfloor`$. Fill the even remainder with balanced components of orders six and eight. For six take a path of three edges and attach two leaves at the far end. The start and both leaves win. For eight take a path of two edges with two new leaves at each end and add an isolate. Exactly the four leaves win. All these successes have leaf witnesses. Every integer at least six is a sum of threes and fours, so the padding is bounded. The factorial estimate now gives the lower bound in (1), since $`391/272=23/16`$.

In fact for any score in the stated range a uniformly chosen balanced labelled graph has at most $`K n/\log n`$ winners without leaf witnesses with probability tending to one, for a sufficiently large absolute constant $K$. Indeed the saving above can then exceed any fixed constant times $n$. This is a statement about the logarithm and concentration. It does not evaluate the exact coefficient.

## Comparison and checks

[Van der Hoorn, Lippner and Mossel, Lemma 6](https://pure.tue.nl/ws/files/293317315/10369_PDF_file_38942_1_10_20220118.pdf#page=8) ([journal record](https://doi.org/10.37236/10369)) already save a factor of order $n$ at fixed degree on steps creating a triangle in a fixed exposure order. In (2) the paths may have length seven, and their required order can depend on the graph. We store the paths by port instructions so that the reconstruction needs no encoding of that order. Here the extremal construction for the leading exponent uses leaves and high girth.

[The replay](growth.py) verifies the base and one lift each with two and five sheets. It checks the component inequality even charging a root to every eligible component, the four-edge, six-edge and eight-edge cycle lists, and reconstruction with fresh ports on all class representatives through order eight, 256 seeded examples and four targeted controls. The controls include an exterior root assigned to a cubic witness, [LOCAL's torus](https://github.com/amcnamara/research-complexity/blob/f75c2c3a8fa349076196086b83e5fc8fa6cc3f2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.md) at period ten and two examples with several witnesses. The test found 18 assignments of exterior roots to components via cubic witnesses. The imports through [scores.py](scores.py) are pinned by digest.

[Lean](Charges.lean) verifies the component arithmetic, summation over components, inequality (4) and a four-layer size inequality. The graph charges, reconstruction and asymptotic arguments are hand proofs. Under Lean 4.19.0 with `Std` all four declarations report `propext` and `Quot.sound`.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-saturation
python3 -B "$d/growth.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/Charges.lean"
```
