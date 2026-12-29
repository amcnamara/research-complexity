# Many disjoint places to force an observation

Use the [named candidate model](https://github.com/amcnamara/research-complexity/blob/4eb9cd1ea9ca691a50e096d747ea71cd623458ef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-location/result.md#model-and-result) with $t=2$ and side $S$ a multiple of $`36`$. Take the seam at $`W=2S`$. Call the two adjacent bottom boxes $`X,Y`$ from west to east, and those immediately above them $`A,B`$. Only $X$ may have a mixed triple. All other boxes are constant $2$. Blue denotes $`d\le 0`$ and red denotes $`d\gt 0`$, where $d$ is the right signed total.

Place a single positive triangle at any of many sites inside $X$. Reroute its supply through a narrow strip if necessary. Separately, allow a common family of mixed boards to reproduce small observations from many sites. All full triangles have southwest colour $0$ regardless of the decision.

## A finite tile alphabet

Let $T=108$ and $`L=\lfloor S/T\rfloor`$. Tile the first $`LT`$ units in height of each box from its bottom and the first $`LT`$ units away from the seam. Unused space has colour $2$. Tiles are auxiliary squares of cells. The three-port restriction applies to the original boxes.

On each tile side allow either no port or one port with sign $`+1`$ for entrance and $`-1`$ for exit. A port uses vertices at offsets $`53,54`$ in increasing coordinate order. Read the labels counterclockwise as $`01`$ for entrance and $`10`$ for exit. Every other wall vertex has colour $2$. Opposite incidences agree at shared vertices. Use a deterministic fill for each of the $`81`$ states.

* A blank tile has all labels $2$. With one entrance and one exit use the [ordinary fill](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py). Carry the most recent binary colour forward on the perimeter through runs of $2$. Copy the carried colour to the first interior layer by orthogonal projection. At each double projection the two colours agree since the ports are far from corners. Fill deeper vertices with $0$. At a wall colour change both wall labels are binary, and next to a wall $2$ the available binary labels agree. There are no full triangles.
* With four ports and opposite sides of opposite signs, join each entrance to its adjacent exit using three ordinary tiles of side $`36`$ on the outer ring of a three by three subdivision. The turns are disjoint. This [crossing rule](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#routing-on-boxes) preserves incidences and creates no full triangles. It need not preserve which paths connect.
* In **all other states** use a separate terminal of side $`36`$ in the middle outer subsquare at each used side. Fill the remaining subsquares with $2$. Each terminal gives one full triangle of the indicated sign. To enforce the southwest colour, [route on its ring](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/result.md#literal-colours-and-scale) of side-$`12`$ subsquares from the middle of the chosen side, counterclockwise to the bottom middle for a positive sign or the west middle for a negative sign. Turn into the central square, reversing the arrows for negative sign. The central square has just that one port and interior $2$. Its binary edge gives the only full face, with southwest colour $0$ in both cases. Nested ports align since $`12+5=17`$ and $`36+17=53`$.

Tile coordinates start at zero, increasing east and north in each box. Use the [special inlet](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md#the-corner-at-the-exterior-source) scaled to side $T$ at $`(L-1,0)`$ in $X$, with a top exit. Its bottom is $2$ except for $`0,1`$ at offsets $`T-1,T`$. On its eastern wall put $1$ at heights $`0,1,2`$ and $2$ elsewhere. Its eastern neighbor in $Y$ is blank off this shared wall. The inlet's western wall is blank. The exact binary interior is [first_square](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.py), with $S$ there set to $T$. Neither tile contributes a full triangle. Thus the exterior has precisely the required exceptional vertices $`(W-1,0),(W,0)`$. The seam at this corner has no port.

[Physical check](tiles.py) exhausts all unit triangles and complete walls of these constant templates. This also verifies the fill rules. No triangle crosses a tile boundary.

## Controls and disjoint supports

Fix integers $`p,r\ge 1`$ bounding setup plus a raw answer test and the additional correction test respectively, in label probes. Take

```math
n=4r+3,\qquad h=(p+1)(n+2),\qquad
M=\left\lfloor\frac{L-2}{3}\right\rfloor .
```

Assume $`L\ge 2(h+2)`$ and $`M\ge 4(p+r+1)`$. These hold for all sufficiently large sides at fixed budgets. In $X$ start north from the inlet, go west in tile row $1$ to an odd column $`1\le x\le L-2`$, then go north there to row $`y=b+h-1`$, where

```math
b=2+a(h+1),\qquad 0\le a\lt\left\lfloor\frac{L-2}{h+1}\right\rfloor .
```

Stop there. All unspecified edges are absent. There is one positive terminal in $X$, none in $Y$. The protected region of this site is the closed union of tiles in column $x$ from $b$ to $y$ inclusive. Regions are pairwise disjoint even at vertices, with a gap of at least one tile. Their number is

```math
K=\left\lfloor\frac{L-1}{2}\right\rfloor
  \left\lfloor\frac{L-2}{h+1}\right\rfloor .
```

A set of at most $p$ vertex probes missing this region also misses a whole band of $`n+1`$ consecutive rows in its height range across the tiled parts of **both** lower boxes. Take the $`p+1`$ bands starting at $`j=b+c(n+2)`$ for $`0\le c\le p`$, again with closed tiles and guard rows. Turn the northbound control east along row $j$ to $Y$, deleting the remaining vertical suffix. The horizontal segment lies in the band. Every other deletion and the former terminal lie inside the protected region.

## Testing a return in the band

Use local row numbers $0$ through $n$ relative to $j$. Adapt the [two-record layout](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/layout.md#the-lower-two-boxes) to an entrance from the west. Let $F$ be any permutation of $`0,\ldots,n-1`$, with $0$ the missing symbol. Store $`P(k)`$ for the inverse position of each ordinary $`1\le k\lt n`$. Allow one of the following changes or neither.

* Delete $k$ by setting $`F(P(k))=0`$ and $`P(k)=n`$.
* Return by replacing the sole $0$ of the original permutation by $n$, without changing any inverse.

In row zero of $Y$ put $`a_0`$ at column zero with the incoming seam edge. For $`1\le i\lt n`$ put $`a_i,b_i`$ at columns $`2i-1,2i`$ with a permanent west edge from $`b_i`$ to $`a_i`$. If $`F(i)=0`$, stop at $`a_i`$. Otherwise go north from it to row $`i+1`$. For $`0\lt F(i)\lt n`$ continue horizontally to column $`2F(i)`$ and south to $`b_{F(i)}`$. For $`F(i)=n`$ go west to the first tile across the seam in $X$ and stop. This terminal is above the turn and strictly east of the former vertical segment.

Columns of rises and descents are disjoint, each positive row has at most one horizontal run, and every overlap away from turns is a crossing. A tile uses at most **two** record reads. Its own column uses $`F(i)`$ for a rise or $`P(k)`$ for a descent, with $`P(k)=n`$ indicating absence. A positive row uses $F$ at the row index minus one for the horizontal part, including the possible terminal in $X$. The zero row connectors are fixed. Any shared vertex can use either incident tile by a fixed convention.

| Lower layout | Ports of $X$ in, out | Ports of $Y$ in, out | Full signs in $X$ | Full signs in $Y$ | Decision |
|---|---|---|---|---|---|
| Site control | $`1,0`$ | $`0,0`$ | $+$ | none | blue |
| Band permutation | $`1,1`$ | $`1,0`$ | none | $+$ | red |
| Band deletion | $`1,1`$ | $`1,0`$ | none | $`+,+,-`$ | red |
| Band return | $`2,1`$ | $`1,1`$ | $+$ | none | blue |
| Two exits as below | $`1,2`$ | $`2,0`$ | net $`-1`$ | $`+,+`$ | red |

For a deletion the two zeros give sinks and the absent inverse gives a source. A return leaves no terminal in $Y$. This verifies **emptiness** in each neutral box, which cannot be inferred from zero charge alone. The bit in the table is unchanged by the matching upper choices below.

## Two exits and freely chosen internal edges

Reserve $M$ switches. Switch $m$, for $`0\le m\lt M`$, adds eastward seam edges at rows $`2+3m,3+3m`$, both ending in the adjacent $Y$ tiles. Only the four incident tiles need new fills. Different switches have disjoint closed supports.

In $X$ keep the inlet and its first northward step fixed. Allow a binary choice, absent or directed west, on every horizontal edge in row one. Independently allow absent or north on every vertical edge starting in row one or higher and ending inside $X$. Fix all other internal edges absent. This includes every control before switching. With **one** switch active every setting is legal. A tile can now have several unpaired ports, handled by the separate terminals. Across internal walls every signed edge contribution cancels. Thus the negative charge of $X$ is fixed regardless of the number of internal components or opposite full signs. The two arrivals in $Y$ have positive charge. A label off the selected switch's support depends on at most four internal choices, by fixing any one owner tile of a shared vertex.

## With and without a supply

Without a supplied face leave $`A,B`$ blank. Otherwise put $`0,1`$ at $`(W-S/2,S+S/2)`$ and the vertex one step northeast. Supply the lower full triangle there. In background $2$ these two vertices give exactly one negative and one positive triangle on their common diagonal. Both have southwest colour $0$. They are separated from the seam tiles and every other change. The pair is detached in the graph of binary edges.

Use the $M$ rows $`2+3m`$ in the upper boxes as distinct slots. A slot consists of one seam edge with a terminal tile on either side. Direct it from $A$ to $B$ for red, from $B$ to $A$ for blue. Activate either one or three distinct slots of that same direction. These closed supports are disjoint. The charges in $`A,B`$ are opposite, of magnitude one or three, with the required sign agreement within each half. The supplied box is pure with odd port count on every such completion. With the detached pair and **zero** slots we have an auxiliary input violating the occupied-box condition. No correctness assumption is made there.

## Replay

Run `python3 -B tiles.py` and `python3 -B bands.py` here using Python 3.10 or later with assertions. The former checks $`13`$ ordinary states, $4$ crossings and $`64`$ terminal patterns, the inlet, neighbor and detached pair. The latter [expands the walks](bands.py) and compares every tile with two-record access for $`2\le n\le5`$, including all permutations, returns and choices of deletion. The $`870`$ tests with repetitions visit $`43{,}605`$ ordinary tiles, $`2{,}002`$ terminal tiles and $`3{,}041`$ crossings. The general placement and support claims use the coordinate argument above.
