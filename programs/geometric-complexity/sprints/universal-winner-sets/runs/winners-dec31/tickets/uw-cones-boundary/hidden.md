# A small change of lift can make the hull of lifted directions expensive

**Adverse result with the projected body fixed.** Take any $H$ in [the boundary test](boundary.md), any supplied lift with $b$ inequalities and any one base label $x$. Quotient lineality by a linear section as in that note. Consider the lifted edges projecting to nondegenerate subsegments of crossings of direction $`b_x`$. Orient them in increasing projected height $h$ and divide their full lifted differences by the change in $h$. This test forgets endpoint locations but **retains the lift coordinates**.

For every integer $`j\ge3`$ a change costing $`2j(j-1)`$ additional inequalities makes the convex hull of these differences have extension complexity $`2^{\Omega(j)}`$. The same holds with all crossing labels included. These claims concern the hull of **all** such witnesses, even when every projected crossing has adjacent endpoint representatives. A consistent choice of representatives can erase the new cost entirely.

## 1. A box of circulations

Use the complete bidirected graph on $j$ vertices with no loops and fix an arc $e$. Write $G$ for the polytope of real arc values in $[0,1]$ satisfying conservation at every vertex. All extra inequalities are just the two bounds per coordinate. Let $D$ be the hull of its edge directions with nonzero $e$ coordinate, oriented and normalized to value one there.

At a relative-interior point of an edge, the coordinates strictly between zero and one carry a one-dimensional space of signed circulations. Indeed the face directions are exactly the kernel of conservation with the other coordinates fixed, since every sufficiently small perturbation of the free coordinates preserves their bounds. A nonzero circulation has no degree-one vertex in its support. Its underlying undirected multigraph therefore contains a simple cycle, allowing the length-two cycle on opposite arcs. The signed unit vector of that cycle satisfies conservation and spans the one-dimensional space. Thus every normalized direction is zero off a simple cycle through $e$ and has values $`\pm1`$ on that cycle. Conversely every forward directed simple cycle through $e$ occurs on the edge from zero obtained by fixing all other coordinates to zero. This uses the standard support characterization, compare [Edge-Directions of Standard Polyhedra, Proposition 3 and Section 3](https://doi.org/10.1007/s10898-004-4313-z).

The sum of the entries is at most $j$, with equality exactly on the forward directed spanning cycles through $e$. Forget orientation by summing opposite arcs. The face at equality projects onto the undirected spanning cycle polytope with the underlying edge prescribed. Each such cycle can be oriented through the prescribed arc. This last polytope has extension complexity $`2^{\Omega(j)}`$ by [Rothvoß, v4, 17 March 2017, Corollary 2](https://arxiv.org/pdf/1311.2369v4#page=4). Indeed the cited result is for the unrestricted hull. That hull is the convex hull of the union of $j-1$ copies with an edge prescribed at one fixed node. All copies are isomorphic by relabeling and homogenizing their lifts as in [the two-layer bound](boundary.md#3-which-costs-survive) costs at most $j-1$ times the cost of one plus one extra inequality per weight. This proves the lower bound on $D$. Only the ordinary extension lower bound is used.

## 2. A single equation attaches the whole obstruction

Denote the original pointed lift by $Y$ and the projected height of a lifted point by $h(y)$. Choose $`a\gt0`$ and $c$ so $`t(y)=c+a h(y)`$ is strictly between zero and one everywhere. This is possible because the **output** is bounded. Use

```math
             \{(y,f)\in Y\times G:f_e=t(y)\} .                         \qquad (8)
```

The projection onto $Y$ is surjective. For instance scale the two-cycle on $e$ and its reverse by $`t(y)`$. Thus (8) preserves every projected face and the whole normal condition. It can be made after any common addition and after any earlier redesign.

Let $I$ be an old lifted edge projecting to a nondegenerate subsegment of a crossing of the specified label. Such an edge exists by [the projected edge argument](boundary.md#2-a-projected-direction-need-not-join-adjacent-preimages). For any forward spanning cycle through $e$ take its edge $J$ from zero in $G$. Within $`I\times J`$, the equation in (8) specifies a nonconstant affine copy of $I$. It is a face since both factor faces are exposed. It is therefore an edge, still with the same projected subsegment. In its normalized difference the new block is $a$ times the cycle vector.

Conversely, take a relative-interior point of any edge in (8) with nonconstant $h$. Let $I,J$ be the minimal faces of its two components in $Y,G$. Both have dimension at least one. The equation cuts their product transversely in its relative interior since $`f_e`$ varies on $J$. The minimal face dimension in the section is exactly $`\dim I+\dim J-1`$, by taking the small feasible steps in both signs at that point. Thus both faces are edges. The new normalized block belongs to $aD$. Its sum is at most $aj$. The previous paragraph realizes **every** tight forward spanning cycle even over the single chosen old edge. Taking the face at $aj$ and projecting proves the stated lower bound. This also treats invisible faces and interior subdivision of projected edges without assuming the supplied system is simple.

For example start at $H=K$ with the simplex of vertex weights. Every projected crossing has adjacent endpoint preimages, and the proof preserves those full projected segments as edges in (8). With $`j=d^2`$, the total cost is at most $`2^d+1+2d^4`$ and the hull of all lifted directions already costs $`2^{\Omega(d^2)}`$ at **one** projected label. More generally one may take $`j=b+d`$ at polynomial cost in the supplied size and dimension. This is a failure of a proposed bound on a mandatory intermediate object. It gives no such lower bound on $H$.

## 3. Exact escape

On every old edge use the two-cycle choice made above to witness surjectivity. It is itself an edge from zero in $G$, so the same argument gives adjacent representatives throughout, chosen by a single affine section. Their normalized new blocks are all identical. The added obstruction disappears, even if the old representatives must agree at shared endpoints. Consequently this test cannot rule out selecting a single lifted direction per crossing or discarding the hidden part before taking the hull. The [endpoint obstruction](endpoints.md) instead keeps the visible locations and allows all hidden coordinates to be discarded.

**Checks.** [Hidden.lean](Hidden.lean) checks the section slope and the equality case in the signed cycle length bound. The printed axioms use only `propext`, `Classical.choice` and `Quot.sound`. [hidden.py](hidden.py) checks the three- and four-vertex boxes with 10 and 152 vertices, 5 and 25 normalized directions and 1 and 2 tight directions respectively. For these small checks all vertices are binary, since a nonempty set of fractional arcs has no degree-one vertex by conservation, hence permits signed perturbation along a cycle. A pair of binary vertices is adjacent exactly when the face fixing their common coordinates has just those two vertices. The checks include the two-cycle section and rational subsegments. The polyhedral proof, projection lower bound and external theorem are outside Lean. This is an author application, with priority open.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary
python3 -B "$d/hidden.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Hidden.lean"
)
```
