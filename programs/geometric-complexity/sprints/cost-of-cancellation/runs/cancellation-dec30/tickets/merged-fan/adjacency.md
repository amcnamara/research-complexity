# Which adjacencies survive cancellation?

**Decision for `faces`.** The forced graph is exactly the vertex and edge graph of the resulting polytope. Every edge has a witness across a facet of the refined complex. The number of such witnesses and the gate that changes there are extra information. Even one physical comparison can witness exponentially many different edge directions. The [matching test](#one-matching-wall-many-witnesses) separates counting witnesses from counting edges.

## What is being merged

Fix a nonempty polytope $P$ in $`\mathbb R^d`$. Prices range over the whole space. Write $`h_P(w)=\max_{x\in P}w\cdot x`$ and let $`F_P(w)`$ include **all** optimizers. Allow lower-dimensional polytopes, lineality of normal cones, repeated forms, arbitrary real coefficients and ties on open sets. All graphs below are simple unless multiplicities are explicitly retained. Adjacency means sharing a facet in price space. Meeting at a lower-dimensional tie alone is insufficient.

Consider any finite, complete, face-to-face polyhedral subdivision on whose cells $`h_P`$ is affine. For an exact signed acyclic scalar graph, take the subdivision formed in topological order by comparing the two inputs at each physical maximum, counting it once regardless of fan-out. Affine gates, signed coefficients, arbitrary depth, skip wires and biases are allowed. On every existing cell the difference of the two inputs is affine. Cut the cell by its zero set, doing nothing for an identical tie. The cuts agree on common faces by continuity. Indeed on a common face the restrictions are the same affine function, and oppositely chosen halves can meet there only at equality, a face of both halves. Induction gives the required subdivision, including degenerate intersections.

On the relative interior of each cell the entire winning face is constant. For a vertex $x$, the nonnegative gap $`h_P(w)-w\cdot x`$ is affine on that cell. If zero at a relative-interior point it vanishes throughout, by extending any segment a little past that point. On a full cell this picks one vertex, its gradient. On a proper cell the set of labels of **all incident full cells** is precisely the vertex set of its winning face. Each such label wins by continuity. Conversely, perturb toward a price exposing any specified winning vertex uniquely. Arbitrarily near the point there are full-cell interiors with that unique label. Finiteness and the face-to-face property give incidence. This also recovers the whole face at zero.

Contract each full-cell adjacency with equal endpoint labels, discard loops and identify parallel edges. Three facts prove the decision.

1. Cells of a fixed label are connected through such facets. Join two generic interior points inside the open convex set where that vertex alone wins. Choose the segment to miss the finite union of faces of codimension at least two, by arbitrarily small changes of its endpoints. The segment crosses only facets, without leaving the set. The closures of these cells cover the closed normal cone by density.
2. Across a facet with distinct labels, both win on the facet. All differences of winners at a relative-interior point annihilate the space parallel to that facet, by the preceding gap argument. They therefore span a line. The exposed face is exactly the edge joining the labels.
3. Conversely, the prices exposing an edge $`[x,y]`$ alone contain a nonempty relatively open set in $`(x-y)^\perp`$. Use equality of the two scores and strict inequalities against every other vertex. Such prices cannot be in full-cell interiors. Avoid all faces of codimension at least two and take a point in a facet interior. Its incident labels are exactly $x,y$. The same argument works for a segment in dimension one.

Thus every edge is forced, with no other adjacency after merging. At a higher tie the analogous local graph is that of $`F_P(w)`$. Keep just incident cells and take their tangent cones at $w$. The directional support there is $`h_{F_P(w)}`$ because strict losers stay out for small positive steps along each fixed ray. The same proof applies. A bounded absolute error on **all** real prices permits this analysis on the homogeneous graph obtained by dividing the output at $`tw`$ by $t$ and letting $`t\to\infty`$. Gate induction drops biases and keeps all physical maxima. This says nothing about the original approximate graph's local ties or any finite grid.

## What a facet costs

Let $N$ be the number of full cells, $V$ the number of labels, $m_x$ the multiplicity of label $x$, $E$ the number of target edges, and $a$ the mean refined degree. Each label consumes at least $`m_x-1`$ internal edges. Distinct target edges require different crossing edges. Consequently

```math
 E\le aN/2-(N-V),\qquad
 \frac{2E}{V}\le 2+(a-2)\frac{N}{V}.
```

For $G$ binary maxima, every full cell is cut out by at most $G$ weak inequalities. Fix its choices, resolving identical ties consistently, and substitute them in order. Strict interior comparisons give the cell interior up to tautologies, with closure given by the weak system. Each facet must use at least one of its nontrivial rows. Thus $`a\le G`$, $`N\le 2^G`$ and, individually, $`\deg(x)\le 2+(G-2)m_x`$. This last estimate uses the sum of degrees over just that label. No general-position hypothesis enters. Even a separate proof of $`a\le 2d`$ would leave the factor $`N/V`$. An average over all refined cells also gives no automatic estimate on a chosen fiber.

**Physical gate bound.** Orientations are unoriented lines through zero, so parallel edges count once. For each visible facet charge the first comparison in topological order whose sign differs across it, including zero as a sign. All earlier choices agree. The chosen difference is therefore one common affine form on the two incident cells. It cannot be identically zero on one open cell and nonzero on the other. Its two strict signs oppose, with a nonzero linear part normal to the facet. The target jump is parallel to this linear part by continuity. Other comparisons can change there, even with cancellations.

Let $`b_i`$ count distinct physical maximum ancestors of gate $i$, excluding itself. Fixing one bit per ancestor fixes this form by substitution, resolving ties by the same convention. If $`L(P)`$ counts distinct edge directions, then

```math
 L(P)\le\sum_{i=1}^G 2^{b_i}\le 2^G-1 .
```

This charges only visible facets. It applies after any redesign, irrespective of the arithmetic cost of substitution for the proof. A sharper version projects the **directions**, even ones that cease to be edges. Write gate $i$ as a hinge $`z_i=\max(0,a_i\cdot w+c_i+\sum_{j\lt i}b_{ij}z_j)`$ by subtracting one slot and absorbing all affine parts into later forms. For any ancestor-closed set $I$ and linear map $T$ killing every $`a_i`$ for $`i\in I`$, directions charged inside $I$ vanish. For other gates, the projected comparison gradient is independent of choices in $I$, by induction on substitution. Hence

```math
 \#\{\mathbb R\,T(x-y):[x,y]\text{ an edge of }P,\ T(x-y)\ne0\}
 \ \le\ \sum_{i\notin I}2^{|\mathrm{Anc}(i)\setminus I|}
 \ \le\ 2^{G-|I|}-1 .
```

Here $`\mathrm{Anc}(i)`$ is the ancestor set just counted. The projected directions on the left need not come from adjacent vertices of $`TP`$. These are structural necessary conditions on a single graph. They give no automatic bound on the size of two ordinary lifts.

## Addition and projection

For $`R=P+Q`$ the maximizing face is $`F_P(w)+F_Q(w)`$. It determines both summand faces. In fact, in **any** decomposition of a point of this face both summands win, since the nonnegative gaps sum to zero. Conversely, each optimizer of either term occurs with any optimizer of the other. Therefore two prices expose the same face of $R$ exactly when they expose the same faces of both summands. The fan of $R$ refines that of $P$. The contraction above for this special case is already [Deza and Pournin, v1, Lemmas 3.7 and 3.8](https://arxiv.org/pdf/1806.07643v1#page=9) ([journal edition](https://doi.org/10.4153/S0008439518000668)). It incurs no lift-cost conclusion.

Adding $H$ to both terms of a pair makes their joint partition refine by $H$ while preserving the scalar support. A segment of $R$ at a wall can be a translation of an edge of $Q$, a translation of an edge of $P$, or the sum of parallel edges. In the last case both terms change and a genuine wall survives.

For a linear image $T$, use $`F_{TP}(v)=T F_P(T^\top v)`$. Restrict the graph first to pulled-back prices, recompute full cells in the new space and use **projected** gradients. The restriction can lie entirely in old ties. The correct graph is that of $`TP`$. For example, the sum of coordinates maps a square to a segment whose endpoints come from opposite corners. These were never adjacent. Mapping the square to its first coordinate instead identifies whole edges. General projection cannot simply carry over the old adjacency list. Affine translations change only a linear score.

## One matching wall, many witnesses

Use [the matching polygon](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. Let $A$ be the segment joining $`(1,0,0,1)`$ to $`(0,1,1,0)`$ in row order. Put $`M=2^p`$ for $`p\ge1`$ and let $H$ have vertices $`q_i=(i,(M-1)i-i^2,0,0)`$ for $`0\le i\le M`$. For $`u_j=2j-M+1`$ take $`w_j=(u_j,1,u_j,1)`$. Both matchings win at all these prices. Since $`w_j\cdot q_i=j^2-(i-j)^2`$, the negative face at $`w_j`$ is just $`q_j`$.

| Pair | Positive faces at $`w_0,w_1`$ | Negative faces | Scalar maximizing face |
|---|---|---|---|
| Before | $A$, $A$ | zero, zero | $A$ at both |
| Add $H$ | $`A+q_0`$, $`A+q_1`$ | $`\{q_0\}`$, $`\{q_1\}`$ | $A$ at both |
| Remove $H$ | $A$, $A$ | zero, zero | $A$ at both |

At the midpoint the negative face is $`[q_0,q_1]`$ and the positive face is a parallelogram. The matching segment direction is independent of the polygon plane, so $`A+H`$ is an affine prism. It has $`2(M+1)`$ vertices of degree three. Contracting the two polygon cycles hides $`2(M+1)`$ edges. The $`M+1`$ remaining edges all witness one matching adjacency. The merged degree is one.

Choose the projection after addition. Keeping only row two deletes $H$ and preserves the matching segment up to relabeling. Keeping only row one leaves the segment between $`(1,0)`$ and $`(0,1)`$. At $`(1,1)`$ the polygon has unique winner $`M/2`$. At $`(-1,-1)`$ it has winners $0,M$, an edge parallel to the entire projected segment. In units of $`(1,-1)`$ the two edge lengths are now $`M+1`$ and $M$. Subtraction leaves length one. Projecting instead to the sum in row one collapses the target to a point. The matching tie can disappear only because the priced observation changed.

The earlier polygon lift uses $`2p+2`$ inequalities for $H$ and two more for $`A+H`$, free equations, $`O(p)`$ variables and $`O(p\log(2p))`$ sparse indexed bits. This cost is reproducible by the cited affine doubling recurrence. With the common summand removed, two inequalities and a point suffice. One binary maximum of the two matching sums suffices for the scalar, with constant depth and wires. No depth result from that source is needed here.

Run `python3 -B polygon.py` here. The [integer check](polygon.py) exposes all 783 prism edges at orders $p$ from one through seven, tests their labels and the 261 surviving witnesses, and checks the midpoints, zero and projections. This finite check is separate from the proof for every order.

## What the average theorem measures

[Gaines and Bi, ICLR 2026, v1, `2 and Theorems 3.1 and 3.4](https://arxiv.org/pdf/2606.07728v1#page=3) use a ReLU complex with nondegeneracy assumptions. Their $`2k`$ bound averages facet counts over the $k$-cells of that complex. [Masden, v1, Theorem 14 and Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) distinguish identification by signs from the generic, supertransversal count of zero signs. Duplicating a hinge already gives two zero signs on one codimension-one wall. A signed graph can also cut a wall and lose it in the output. Neither result is invoked to bound averages on arbitrary degenerate refinements. The unconditional facet estimate above uses $G$. The next test is whether the loss in merging persists **even for a minimum graph whose refined average is small**.
