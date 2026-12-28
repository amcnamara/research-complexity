# Two periodic tests for the cancellation method

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate obstruction to a proof method

[The cover test](proof.md) need not have a bounded number of rounds. There are even families of girth five and six for which **no** map with uniform degree, fibre and stretch bounds can cancel sufficient old returns in the following sense. Lift to the tree of the target graph and read each original edge by its prescribed walk. Require this unfolding to preserve the indicated true tests at each root. Every facial walk in the examples must then cancel. The examples admit bounded replacements for the actual ticket, which allows a simultaneous change of all the short walk records.

## Maps of the torus

Use a triangular lattice with integer coordinates and edge directions $`e=(1,0)`$, $`f=(0,1)`$ and $`f-e`$. In every horizontal edge with initial vertex $`x=(2i,2j)`$ and terminal vertex $`x+e`$, flip the diagonal to join $`x+f`$ and $`x+e-f`$. The quadrilaterals have disjoint vertex sets. Use periods $`(2m,0),(0,2n)`$ with $`m,n\ge16`$. Take the **dual** graph $G$ of the resulting triangulation, one vertex per triangle. It is simple and cubic. This uses the familiar face degrees of a face-regular pentaheptite, as in Deza and coauthors, [Pentaheptite Modifications of the Graphite Sheet](https://doi.org/10.1021/ci000010j), p. 1325.

* An even-row lattice point loses one edge and has degree five. Its only even-row neighbour is its horizontal partner on the unflipped side.
* An odd-row point gains one edge and has degree seven. It has two old horizontal neighbours and one new odd-row neighbour. Of its two pairs of even neighbours, exactly one pair is still horizontally joined. The other pair is separated around it by the new edge.

We use face sizes to label the corners of $G$. Each triangle has both row parities. Every pentagon shares exactly one edge with another pentagon, so it has two corners of type $557$ and three of type $577$. Every heptagon has exactly one corner of type $557$, the triangle at its one horizontally joined pair of even neighbours. Its six others have type $577$.

A second graph $H$ subdivides each shared pentagon-pentagon edge once. The old pentagons become hexagons. Each has just one degree-two point, and its opposite corner was of type $577$. The heptagons are unchanged.

## No other short cycles

Every simple cycle of length at most seven in $G$ is facial. Indeed a walk of this length returning on the torus lifts closed in the plane. Choosing one corner per triangle, adjacent triangles change either coordinate by at most four since they share a corner and have coordinate spans at most two. Thus the total displacement is less than either period.

In the plane a simple cycle surrounds a nonempty finite set of faces. Its length is the edge boundary of the corresponding set of $s$ lattice vertices. For $s=2,3$ this boundary is at least $`5s-s(s-1)\ge 8`$ by simplicity. For $`s\ge4`$ the unflipped directions $f$ and $`f-e`$ alone form a square grid. If the set uses $a$ rows and $b$ columns in those coordinates, its boundary has size at least

```math
 2a+2b \ge 4\sqrt{ab}\ge 4\sqrt s\ge 8 .
```

Hence there is only one enclosed face. Suppressing subdivision points proves the same statement for $H$. Distinct faces in $G$ have at most one edge in common by simplicity of its dual. In particular each heptagon in $G$ witnesses $`\phi_7`$ at every corner. A shortcut to a third vertex would make a pentagon sharing three consecutive edges, since the girth is five. In $H$ the girth is six, so the same shortestness is automatic.

## Forcing returns

For a graph map as in [the test](proof.md), project original port walks to walks in the target multigraph. In the unfolding start at an original vertex and follow those same port walks, keeping the current original vertex and the reduced target walk from the initial image. This is the component of the corresponding vertex in the pullback of the target's universal covering tree. It covers the original component. In particular closed walks project to old closed walks, and an old return closes there exactly when its image cancels. We only ask about the local tests below. They make sense even in an infinite unfolding.

Write $`L_i`$ for exact distance $i$ from the mark. It is a unary two-name formula of rank $i$ by recursive neighbour tests for distance at most $i$ and subtraction of the preceding layer. Two ordinary rank-four votes we can ask for are

```math
 \begin{aligned}
 &\exists x\, (L_2(x)\land\exists y\,(E(x,y)\land L_2(y))),\\[0pt]
 &\exists x\, (L_3(x)\land\forall y\,(E(x,y)\to L_2(y))).
 \end{aligned}
```

Here each layer formula can shadow the other name.

1. In $G$ the first vote at a $577$ corner forces its unique pentagon to cancel. Indeed the unfolding has girth at least five by the covering property. The vote yields a five-cycle through that root, necessarily projecting to the old five-cycle. Every pentagon has such a corner.
2. In $H$ take the second vote at the vertex opposite the degree-two point of a hexagon. It is true since the two neighbours of that point are both in layer two. In the unfolding all degrees are at least two and the girth is at least six. A surviving witness therefore gives two length-three paths with distinct final edges, hence a six-cycle through the root. Distinct paths cannot share an internal point by girth. The projected cycle is the unique hexagon there since this was a $577$ corner. So every hexagon must cancel.
3. At the unique old $557$ corner of each heptagon the lateral bit forces that very heptagon to cancel. In $H$ this follows by girth. In $G$, two witnessing shortest paths with a common first step would give a pentagon through that neighbour avoiding the root. Indeed they must separate there by girth five, and the two remaining steps on each path stay away from the root. Their pentagon projects to a simple pentagon by girth. A projected pentagon using the edge back to the root is impossible by local bijectivity at that first neighbour. At this corner both pentagons through the neighbour across the shared edge, and the only pentagon through either other neighbour, use that edge to the root. This excludes a common first step. If the first steps differ, a common later vertex at layer two would give a square. The witness therefore gives a cyclically nonretracing closed seven-walk. Its projection is simple, since a repeated vertex would require two nonretracing pieces each of length at least five. This leaves only the assigned heptagon.

These implications require just the two ordinary tests and the lateral bit, even if all other old short data are left unprotected.

## Why the projections cannot have uniform bounds

Suppose there were bounds $D$ on edge lengths, $M$ on fibres and $d$ on target degree. Pass back to the infinite periodic plane. All face boundaries cancel. Every closed plane walk therefore cancels, by splitting at repeated vertices and filling simple cycles by the finite disks of their faces. Equivalently, extend the map across the filled faces using their null-homotopic images and use simple connectivity of the plane. The map consequently lifts to a tree, with each edge still represented by a walk of length at most $D$. On any patch injecting into the original torus at most $M$ vertices can have the same tree image.

Take arbitrarily many odd horizontal rows of lattice points four apart, and the same number of columns at constant first coordinate spaced at least three apart. Use finite segments spanning all their intersections. For each segment take the union of the corresponding face boundaries in the plane graph. Each union is connected, by the horizontal edges in odd rows and the $f$ edges in columns. The row unions are pairwise disjoint, since no triangle spans four row steps. The column unions are pairwise disjoint by the coordinate span bound. Subdivision preserves disjointness. Every row union meets every column union. Increase the two periods to contain this finite patch injectively.

Replace each row or column union by its connected image subtree, including the walks on edges. The unions of one row subtree and one column subtree are pairwise intersecting. By the finite Helly property for subtrees they share a point. To see this, root the tree and choose a deepest closest-to-root vertex among these unions. Each other union contains it on the path to an intersection. The common vertex must meet all row subtrees or all column subtrees, since a missed pair would give a missed union. In either case a ball of radius $D$ around it contains vertex images from arbitrarily many disjoint segments. This exceeds $`M\sum_{i=0}^D\max(1,d)^i`$. Thus no such uniform bounds exist, even if the map is chosen separately for each torus.

## Actual replacements

In either family write each of $m,n$ as a sum of integers from 16 to 31, by taking out 16 until the remainder is in that interval. Take the disjoint union of the tori with side parameters ranging over the product of the two lists, with repetitions. There are $mn$ fundamental cells in total, just as before, each with eight old vertices and in $H$ one subdivision point. Match vertices by their positions within cells. All parameters are large enough for exactly the plane induced three-balls, including the same degrees, by the displacement estimate through seven. The live threshold holds and there are no isolates. Thus every ordinary rank-four vote and the lateral bit agree at each matched vertex by the [record proof](proof.md). Relabel back to the same vertices. The component bound $`9\cdot31^2`$ works in both families.

So this obstruction is specific to enforcing the outputs by cancellation in an unfolding. A graph assembled with new short returns, or even accidental closures of noncancelling walks, need not satisfy that stronger demand. The [finite check](tiles.py) tests the face lists, true tests and forcing sites on two tori from each family. The proof for arbitrary periods is by hand.
