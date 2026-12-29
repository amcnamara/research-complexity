# One fixed triangle and two rows of boxes

Here is a family for testing whether **one** or **three** unlisted ports of the same sign can be treated like an exact count. It retains the prescribed exterior contribution. A query for one vertex label costs at most two table entries. In particular a test can look anywhere in the geometry, including the part responsible for the exterior contribution.

Use the [signed grid](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.md#the-signed-data) with cap three and radius zero. Count the exterior among the ports. In an occupied box require all ports to have the same sign. Continue to require every occupied box to be charged and all charges of one half to agree in sign when nonzero. The number of boxes per half along one axis is $t=2$. Set $L=4n$, $S=36L$ and $W=2S$ for $n\ge3$. Of the eight boxes only four can use labels other than $2$. Denote the two adjacent to the seam in the lower row by $X,Y$ in west to east order and the two above them by $U,V$. Thus the east wall of $X$ is at $x=W$.

## Two tables and three cases

Use a table $F$ on rows $0$ through $n-1$. A zero denotes a missing image, a value in $1$ through $n-1$ denotes an ordinary column and the value $n$ denotes an exit. On ordinary columns $j$ a table $P$ gives the unique preimage row, or $n$ for absence. Start with any permutation of $0$ through $n-1$ as $F$.

* Keep it as is for a blue control.
* For a red control replace just its zero by $n$. This preserves $P$.
* For a blue deletion set the preimages of any two different positive columns to zero and those two entries of $P$ to $n$.

Let $b$ be one for red and zero for blue. Let $k$ count rows with value $0$ or $n$. The pair of tables will matter for the cost of looking at the lower row in either direction.

## The lower two boxes

Use tiles of side $36$. Index columns from zero at the west wall of $X$, with $Y$ starting at column $L$. Index rows from zero at the bottom. Place the [special inlet and its neighbor](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md#the-corner-at-the-exterior-source) at $`(L-1,0),(L,0)`$. Specifically, use just the two side-$36$ squares with the explicit corner fill. The bottom pair of the first tile at offsets $35,36$ is $01$, the top pair at $17,18$ is $01$ in increasing horizontal order, and the common east wall begins with three ones followed by background. There is no seam port here. The bottom pair at $`(W-1,0),(W,0)`$ is the only exterior port in the entire grid.

In tile row one put $`A_i`$ in column $`o_i`$ and $`B_j`$ in column $`c_j`$, using

```math
o_0=L-1,\qquad o_j=2j-1,\qquad c_j=2j-2\qquad (1\le j\lt n).
```

The inlet goes north to $`A_0`$. Always run one step east from each $`B_j`$ to $`A_j`$. Every $`A_i`$ therefore has an entrance even if its own image and the preimage of column $i$ are both missing.

For $F(i)=0$ stop there. Otherwise run north from $`A_i`$ to row $i+2$. For $F(i)=j$ ordinary, go across to column $`c_j`$ and down to $`B_j`$. For $F(i)=n$, go east to column $L$ and stop in that tile of $Y$. There is space since $n+1\lt L-1$. Each column has at most one vertical run and each positive row above row one has at most one horizontal run. At a turn both are already used by that same route.

Apply the [ordinary and crossing fills](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#vertex-labels-and-all-faces). An entrance reads $01$ and an exit $10$ on the counterclockwise perimeter, at offsets $17,18$ along its side. Unused positions are $2$. One used side with interior $2$ gives one full face with the sign of the port. A through tile uses the cyclically carried binary labels on the first interior ring and zero inside it. The carried values change only across the two ports, so no triangle meeting $2$ sees both binary labels. At a crossing subdivide into nine squares of side $12$ and turn from each entrance to the adjacent exit via their common corner square. This gives two disjoint through routes with the same wall labels and no full triangle. Changing which entrance reaches which exit is allowed. The four edges at such an intersection belong to internal tile walls, all in $X$.

Consequently $X$ has one positive full face per missing row, one negative per missing ordinary column, and no others. The exterior contributes one incoming port to $X$. In a blue deletion **three positive and two negative faces cancel down to one** inside this box. For red, $X$ is unoccupied with a single exit east in addition to the inlet. Only then does $Y$ have a port and a full face, both positive.

## The upper two boxes

In background $2$, give the diagonal of the cell with southwest corner $`(W-S/2,S+S/2)`$ labels $0,1$ from southwest to northeast. Supply the lower full triangle of word $021$. The other triangle has word $012$. This is the [isolated pair](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#an-exact-classification) with charge zero. The entire component and all labels strictly inside $U$ are fixed.

For each row $i$ with $F(i)$ equal to zero or $n$, let $z=[F(i)=n]$. Give the upward edge on the seam starting at height $S+4i+2$ labels $`(z,1-z)`$. These edges are separated by background and lie well clear of the box corners and fixed diagonal. Each has one full triangle per side, and these and the diagonal account for all full triangles in $U,V$. In every instance $z=b$ on all used edges. The edge is read upward on the left. Its contribution to $U$ is $1-2b$ and to $V$ is $2b-1$.

| Input | $k$ | $X$ | $Y$ | $U$ | $V$ | Right sum $d$ |
|---|---|---|---|---|---|---|
| Blue control | $1$ | $1$ | $0$ | $1$ | $-1$ | $-1$ |
| Red control | $1$ | $0$ | $1$ | $-1$ | $1$ | $2$ |
| Blue deletion | $3$ | $1$ | $0$ | $3$ | $-3$ | $-3$ |

Entries under the boxes are charges. Each occupied box has exactly the absolute value of its charge in ports. All other boxes have at most two ports. The sum is always one, $`[d\gt0]=b`$, and **the supplied parity is always odd**. This construction concerns the signed decision. It imposes no promise identifying the southwest colour of a full face with the bit.

## Cost and replay

The size, the supplied address and its parity are public functions of $n$. For a vertex on a common wall choose a fixed incident tile. A horizontal run in tile row $i+2$ needs only $F(i)$. The column needs at most one entry, either $F(a)$ for column $`o_a`$ or $P(j)$ for column $`c_j`$. In row one the fixed edges use no reads. The tile fill is a constant table with the special inlet independent of both tables. The upper seam uses at most one $F$ entry. This proves the two-entry bound even with unrestricted access to the exterior and all interiors.

Run `python3 -B layout.py` in this directory. [The check](layout.py) uses the earlier [tile routines](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) and [inlet](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.py), caching the actual face and wall enumeration per tile type. It checks all adjoining walls, external labels, the faces of every possibly nonconstant upper cell, the port counts and signs, and the read budget. For $n=3,4,5$ there are respectively $13$, $60$, $360$ distinct layouts, with $16$, $146$, $1378$ crossing tiles and $73$, $396$, $2760$ full triangles in aggregate at the respective sizes. The proof for arbitrary size is by hand.
