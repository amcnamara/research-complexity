# Five answers with a fixed cancelling pair

Here is a local construction on a fixed triangulation. Two answers form an isolated pair whose labelled neighborhood is independent of the decision. The other three answers come from one path, with two positive answers in its terminal half and one negative answer in the other half. Each vertex label depends on at most one query to that path. The distance between the pair and the nearest box with nonzero signed count can be prescribed.

## Setup

Use [the previous grid convention](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#model-and-decision). Let $S=36m$ for a positive integer $m$, $W=tS$ with integer $t\ge2$, and $`1\le k\le t`$ with $k$ integral. The grid is $`[0,2W]\times[0,W]`$. Split every unit cell along its southwest to northeast diagonal, including cells in reflected copies. The seam is $x=W$. Give the vertices $`(W-1,0),(W,0)`$ labels $0,1$ respectively and all other exterior vertices label $2$. Unspecified labels everywhere are $2$.

A full triangle has all three labels. In counterclockwise order a cyclic permutation of $012$ has sign $+1$, and a cyclic permutation of $102$ has sign $-1$. An oriented $01$ edge receives a directed arc into its triangle, and a $10$ edge sends one out. Use the single exterior arc from a distinguished source. As in [the incidence check](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/flip.md), the full triangles are precisely the other endpoints. Write $d$ for their signed sum on the right and $`b=[d\gt0]`$. Partition cells into $`S\times S`$ boxes from the origin. A triangle belongs to its cell's box, even at a shared boundary.

Set $n=mk$ and $L=6n$, so $6L=kS$. Take a simple path on a rectangular array of $2n$ columns and $n$ rows, indexed from zero, with horizontal or vertical steps. It starts at $`(n-1,0)`$ and ends in column $n-1$ or $n$. A one-vertex path is allowed. Write $a=0$ in the first case and $a=1$ in the second, according to the terminal column. A query names one array vertex and returns absence or its incoming and outgoing path edges, with an external entry at the start and no outgoing edge at the end.

## Encoding a path

Use a square tile of side six per array vertex. For each crossed side use the edge between offsets $2$ and $3$, measured from left to right or bottom to top. In counterclockwise traversal of the tile label the incoming edge $01$ and any outgoing edge $10$. Opposite traversals on neighboring tiles agree at both shared vertices. Unused boundary vertices are labelled $2$. The start receives from below. Only this entry crosses the boundary of the array.

* An unused tile is constant $2$.
* A terminal tile has interior $2$. The only full face is incident to the incoming edge. It has sign $+1$.
* For a tile with both edges, form an auxiliary cyclic word by carrying the last non-$2$ label forward over every $2$ on the perimeter. Leave the actual perimeter unchanged. Give each interior vertex one step from a side the auxiliary label of its perpendicular projection to that side. At a corner of this inner ring the two choices agree. Fill the remaining interior with $0$.

The auxiliary word changes only across the two specified edges. Neither change is within one step of a corner. A triangle that could be full must touch a boundary vertex labelled $2$. In a noncorner boundary cell, both perimeter vertices and the projections lie on the same unit edge. Its auxiliary labels agree because one endpoint is $2$. A corner cell has three perimeter vertices labelled $2$. Thus in either case all non-$2$ labels in the cell agree. Hence the third tile type has no full face. This proof also works with the other diagonal, and for the rectangular strips used below. At least two edge lengths separate each specified edge from either end of its side.

## Three copies on the same grid

View the tile array with horizontal coordinates from $W-L$ to $W+L$, and vertical coordinates $0$ to $L$. Its entry has endpoints at $x=W-4,W-3$, labelled $0,1$ in increasing order. Map the vertex labels to the following three bands. The maps act on labels at vertices. Every physical face still uses the fixed diagonal.

| Copy | Image of $`(x,y)`$ | Change to labels | Full face sign | Half |
|---|---|---|---|---|
| A | $`(x,L+y)`$ | none | $+1$ | $a$ |
| B | $`(x,3L-y)`$ | swap $0,1$ | $+1$ | $a$ |
| C | $`(2W-x,4L+y)`$ | none | $-1$ | $1-a$ |

A reflection reverses boundary order, and the label swap reverses the sign once more. Only the terminal tile of each copy has a full face. The row shared by A and B is constant $2$.

Use the same horizontal interval for two rectangles filled by the rule for a tile with two specified edges. The table gives labels in **increasing horizontal order**. In each row all other perimeter vertices are $2$.

| Vertical range | Bottom edge, labels | Top edge, labels |
|---|---|---|
| $`[0,L]`$ | $W-1,W$ with $01$ | $W-4,W-3$ with $01$ |
| $`[3L,4L]`$ | $W-4,W-3$ with $10$ | $W+3,W+4$ with $10$ |

The first rectangle passes the exterior arc into A. The second receives from C and sends into B. All shared vertices agree, and neither rectangle contributes an answer. The resulting three answers meet the original restriction of one sign per half.

The location of a vertex determines which tile or strip contains it. On a shared boundary choose any incident piece by a fixed geometric convention. The labels agree for all paths. Thus **a vertex label requires at most one query to the array**, even with three copies. All strip labels are fixed by the dimensions. No information about the terminal location enters the placement.

## Insert the same pair at a chosen distance

Put $X=W+6L-S/2+2$ and $Y=3L+2$. In the unit cell at $`(X,Y)`$ set the southwest label to $0$ and the northeast label to $1$. The other two corners remain $2$. This cell lies strictly inside one box on the right. The only new edge with both labels $0,1$ is its diagonal. It directs an isolated arc from the lower triangle of order $021$ to the upper triangle of order $012$. Either is a legal answer.

Every vertex within Chebyshev distance $2L$ of this cell, clipped to the board, is fixed across all paths. In fact the variable part has $x\le W+L$, while $`X-(W+L)=5L-S/2+2\ge2L+2`$. The patch contributes zero to its box and to the right half. The complete list of signs now gives

```math
d=2a-(1-a)=3a-1,\qquad b=a.
```

There are exactly five answers, even when the path consists of a single tile. The prior side and individual sign rule gives different bits on the two new answers.

Count box columns on the right from zero at the seam. Every right answer among A, B and C is in column zero, since the path ends in a central column and $S\ge36$. Their box rows are between $0$ and $k-1$ since $5L\lt kS$. At least one is on the right. All these right contributions have the same sign. The corresponding assertion holds on the left. The pair is in right column $k-1$ and row $`\lfloor k/2\rfloor`$. Its box therefore has Chebyshev distance **exactly** $k-1$ to the nearest right box with nonzero signed count. Here distance zero includes the box itself.

For $k=1$ the modification is inside an already occupied box. For $k\ge2$ exactly one occupied box has signed count zero. All other occupied boxes still have nonzero signed count with a common sign per half. Thus the same geometry of an isolated pair works at all distances from zero to $t-1$.

## Replay

Run `python3 -B patches.py` here. The [finite check](patches.py) examines all 17 tile states on each diagonal, then 46 complete fixed-diagonal boards at scales through six. It checks shared labels, exterior normalization, all directed incidences, the isolated pair, all 230 answers, per-box counts, distance, common neighborhoods and the vote obtained by expanding perimeters of boxes. A board's test paths include the two opposite terminal halves. These are controls for the general argument, with no claim to an exhaustive path test.
