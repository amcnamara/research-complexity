# Labelled counts for the forced faces

COUNT · [arbitrary exteriors](cuts.md) · [tests](flat.py) · candidate

[LOCAL's obstruction](https://github.com/amcnamara/research-complexity/blob/f75c2c3a8fa349076196086b83e5fc8fa6cc3f2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.md#subdivision-pattern) forces a comparison across each of a torus's faces even if only one witness is protected per successful mark. Here we compute the multiplicities directly. Two sums have different answers.

* Selecting at least one designated root of every face on a bare torus gives a nonzero signed middle for arbitrarily large orders, **after** adding all hosts and completions of this exposure type.
* Adding all other selections on those same torus graphs makes their middle vanish. The entire correction on these tori, including the leaf variant and a class of attachments in unrestricted hosts, can be regrouped in polynomial bit time. Some attached versions themselves contribute to the exact middle.

## Which graphs and how many

Use periods $`\Lambda\subset\mathbb Z^2`$ of finite index $f$ preserving parity of coordinate sum. Exclude nonzero vectors with maximum absolute coordinate at most eight. In the hexagonal tiling call the coordinate vectors $a,b$ at angle 120 degrees. The face at $u$ has corners in order

```math
 U_u,\ V_{u+a},\ U_{u+b},\ V_u,\ U_{u-a},\ V_{u-b}.
```

Index by the quotient. The neighbour offsets across the successive sides are $`a,a+b,b,-a,-a-b,-b`$. Insert a midpoint on sides zero and two at even $u$, three and five at odd $u$. This specifies each side consistently. Call these midpoints $X$ on the first of the indicated sides, $Y$ on the second. The **plain** core has $2f$ cubic corners, $f/2$ points of each midpoint kind and $f$ faces. The **pendant** core adds one leaf to every $X$. The case of periods $ma,mb$ with even $`m\ge10`$ gives the two original families.

These are connected simple graphs. The faces are exactly the cycles of length at most eight by the [cited face argument](https://github.com/amcnamara/research-complexity/blob/f75c2c3a8fa349076196086b83e5fc8fa6cc3f2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.md#subdivision-pattern). In fact after suppressing the midpoints a walk of this length changes each coordinate by at most eight. Hence a cycle lifts to a cycle in the plane. A region of two or more hexagons needs at least ten boundary sides by counting occupied dual lines in three directions. Single hexagons give the eight-cycles. Neighbours and the two faces on each edge are distinct by the same period bound. There is no need for a rectangular period cell.

Let $N_f$ count the permitted lattices. Enumerate the triangular bases

```math
 (A,0),(B,D),\quad A,D\ge1,\quad AD=f,\quad
 0\le B\lt A,\quad A\equiv B+D\equiv0\pmod2 .
```

Take the least positive horizontal period and the least positive height, reducing the second generator horizontally. This proves existence and uniqueness by integer division and gives the index by the rectangle of representatives. Test the forbidden vectors by the same divisions. These are polynomially many candidates. For comparison see [Kundu and Maity, v4, p. 17](https://arxiv.org/pdf/2110.12375v4#page=17) for the Hermite form enumeration in a map covering problem. We must charge uncoloured graph labels and forget the period description.

Let $J$ interchange the coordinates. The **plain** cores for two periods are isomorphic if and only if the periods are equal or one is the $J$-image of the other. The automorphism count is $`f(1+\mathbf 1_{J\Lambda=\Lambda})`$. For **pendant** cores equality of the periods is necessary and sufficient and the automorphism count is $f$.

To prove this, first remove any leaves, retaining their locations as a colour. Graph isomorphisms carry faces to faces. On a face the two midpoints cut arcs of lengths three and five, so after specifying a target face for face zero there are exactly two possible restrictions, preserving or reversing its cyclic order. For a target at $v$ in the plane use

```math
 u\longmapsto v+(-1)^{v_1+v_2}Q u,\qquad Q\in\{1,J\}
```

on face indices. These symmetries of the tiling preserve the subdivision rule. Negation interchanges sides zero and three, and two and five, compensating for an odd translation. The reflection $J$ interchanges $X,Y$ while the other operations preserve them. Thus both restrictions occur in the plane, with only the first preserving the leaf locations.

The initial restriction forces the whole map from the plane to the target quotient. Across any edge of a known face take the other face at that edge. The ordered pair of endpoints determines the rest of its cyclic order. Adjacent faces always have distinct images, and the dual is connected. This propagation works also for a side of two edges. Compare the lift of a proposed graph isomorphism by precomposition with the source quotient map to the indicated plane symmetry followed by the target quotient map. They agree on the first face, hence everywhere. It follows that $`Q\Lambda`$ is contained in the target lattice by following images of translated faces. Indices agree, so equality holds. Conversely equality gives the isomorphism. Leaf extensions are unique. This proves the claims, including when a lattice is fixed by reflection.

The numbers of labelled graphs on a prescribed set of the appropriate size are therefore

```math
 L_f^{\rm plain}=\frac{(3f)!N_f}{2f},
 \qquad
 L_f^{\rm pendant}=\frac{(7f/2)!N_f}{f}.
 \qquad (13)
```

In the plain case a pair of interchanged lattices contributes the same as two fixed lattices. The formula follows by dividing the label permutations by automorphisms. Distinct bare graphs are counted before any choices of attachments.

## Scores and selectable roots

Each corner touches exactly one midpoint and different midpoints have distance at least three. In the plain core the two midpoints in each face are opposite its two designated roots $`U_u,V_u`$. Each corner is assigned once. Any nonleaf witness requires a cycle of length at most eight through it by the two-path argument of [(3)](growth.md#paying-for-winning-roots). The girth forces internally disjoint arms with different first steps. A cubic witness would give two faces sharing a path of four edges, impossible. Each winning corner therefore has just its assigned witness. No midpoint wins. No win meets the [stronger route rule](routes.md), since a face already has six cubic vertices.

In the pendant case the corners opposite $Y$ still have exactly that witness. Here are the leaf incidences for the whole core, computed in the plain graph before adding leaves.

| Site | Number of $X$ at distance three |
|---|---:|
| $U_u$ at even $u$, $V_u$ at odd $u$ | 0 |
| $V_u$ at even $u$, $U_u$ at odd $u$ | 2 |
| Any midpoint | 2 |

For instance write $`X_u,Y_u`$ for the two midpoints of the even face $u$. For that $u$, $U_u$ sees just $Y$ among midpoints at distance three, and $V_u$ sees $`X_{u-a-b},X_{u-a+b}`$. The corresponding sets of $X$ for $`X_u,Y_u`$ are $`\{X_{u-a-b},X_{u+a+b}\}`$ and $`\{X_u,X_{u-a+b}\}`$. These lists follow by the corner order. Odd translation with negation covers the other corners. Thus in the pendant case the second and third rows win via leaves. The first row is the set opposite $Y$. A leaf root cannot win via another leaf since two $X$ are at distance at least three. A nonleaf witness for a leaf root would need a cycle of length at most six.

## An exact deletion in the selection sum

At $n=3f$, in the [exposure of (5)](exposed.md#recovering-exactly-the-selected-neighbourhoods), take all terms whose exposed graph on all labels is one plain core as above and whose selection hits each of its $f$ designated pairs. In the plain core a selected root covers its entire assigned face within distance three except the opposite midpoint. Consequently every face edge is exposed. Any point outside the union of these three-balls must be an opposite midpoint for a selected mark. An extra edge at such a point gives that mark's only possible witness a neighbour outside its third layer. No witness can be created, by the exact exposure test. Thus there is only the empty completion. Conversely every such selection on a plain core is counted. The pairs are disjoint even though the faces overlap.

Summing all these terms and shifting gives the polynomial

```math
 L_f^{\rm plain}(2t+t^2)^f\big|_{t=z-1}
   = L_f^{\rm plain}(z^2-1)^f .
 \qquad (14)
```

For $`4\mid f`$ the middle is $`L_f^{\rm plain}(-1)^{f/4}\binom f{3f/4}`$, nonzero whenever there is a permitted lattice. This includes $`f=m^2`$ for the stated even periods. The sum over **all** selections on these hosts is $`L_f^{\rm plain}z^{2f}`$, with zero middle. The rest of their selections exactly cancel (14) there. Giving such a host $f$ isolated vertices instead puts the whole contribution $`\binom{4f}{3f}L_f^{\rm plain}`$ in the middle on $4f$ labels. These statements refer to specific families of summands. See [(11)](prime.md) for a deletion across all graphs without a family filter.

## Checks

Run `python3 -B flat.py`. The replay builds each quotient, compares faces with enumerated cycles and computes canonical codes separately from the lattice test. Start a face at either midpoint towards the other along its shorter arc, with only $X$ allowed as a start in the pendant case. Traverse the dual in order by directed edges, starting the next face at the same ordered edge. Record vertex labels in order of first encounter and the pendant colour. The least code identifies the class since it includes every face and edge. Its multiplicity counts automorphisms by the propagation argument. The code also checks the two witness descriptions and the distance-three table, and compares period ten to the [original constructor](https://github.com/amcnamara/research-complexity/blob/f75c2c3a8fa349076196086b83e5fc8fa6cc3f2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.py).

| Faces | Permitted lattices | Plain classes | Pendant classes |
|---:|---:|---:|---:|
| 82 | 2 | 1 | 2 |
| 84 | 4 | 2 | 4 |
| 96 | 12 | 6 | 12 |
| 100 | 17 | 9 | 17 |

The exposure test uses complete choices of one root per face at periods $`(10,0),(0,10)`$ and $`(82,0),(9,1)`$. For 100 faces the direct binomial shift in (5) gives $`-242519269720337121015504`$ per labelled graph in (14).
