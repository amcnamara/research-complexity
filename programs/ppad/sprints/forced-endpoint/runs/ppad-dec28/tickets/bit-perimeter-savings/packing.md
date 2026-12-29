# Packing several scales inside one box

A group occupies a square. It connects a binary tree to its four neighboring groups. Every edge has two banks, each with $`2b`$ potential slots. A load $x$ means $`b+x`$ active slots forward and $b$ back. Both endpoints use the same slots. Direction and the order within each bank are fixed before choosing any subsets. The tree points away from its root. Group adjacencies point north and west. An assembly router joins these adjacencies to the root via a single tree edge called the neck.

Interior ports here are auxiliary. Only the original boxes have the three-port restriction. For every choice of active slots and reciprocal input-output matches at each router, the following placement has three properties.

* There is one full face per unmatched terminal, positive for an input and negative for an output. Its southwest colour is zero.
* A vertex label uses at most four terminal records at addresses determined by its coordinates, including absent candidates. Each record gives absence or direction together with the mate's index or an unmatched flag.
* A large number of sites can fit even when the links near the root have much larger capacity than those near the leaves. We give the precise loss in side length below.

## A rectangular router

Work in units of the [side-108 tiles](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#a-finite-tile-alphabet). A through path or turn leaves no full face. Where a horizontal and a vertical passage cross, the two incoming and two outgoing ports can be joined by adjacent turns, again leaving none. Path identities inside the fill are immaterial. A single terminal uses the ring fill for exactly one face with the stated sign and literal colour. Used edges have offsets $`53,54`$ with $`01`$ for an entrance and $`10`$ for an exit in counterclockwise order. All other wall labels are $2$ except at the fixed inlet corner.

Modify the [square placement](https://github.com/amcnamara/research-complexity/blob/17733124413d2f05e74aa6a707547cc5578e0124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-logarithmic-raw/routing.md#cell-records-and-physical-labels). Each side has $m$ terminal indices in increasing order, some of which may be permanently absent. Number all records $v$ from zero, south, north, west, east, then a possible extra exterior input called the pin. Set

```math
N=4m+1,\quad D=N+2,\quad U=8m+16,\quad c(v)=w-N-1+v .
```

Use width $w$ and height $U$ with coordinates starting at zero. South and north slot $j$ use the same column $`x_j`$, with $`2\le x_0\lt\cdots\lt x_{m-1}\lt c(0)`$. Starting at $`(c(v),D)`$ go north to the listed turn row and continue outward as follows. Reverse this description for incoming terminals.

| Terminal | Turn row | Remaining steps |
|---|---|---|
| South | $`D+1+j`$ | West to $`x_j`$, then south |
| North | $`D+1+m+j`$ | West to $`x_j`$, then north |
| Pin | $`D+1+2m`$ | East to $`w-1`$, then south |
| West or east | $`D+2+2m+j`$ | Straight to that wall |

For an input $v$ matched to output $`v'`$ go south from its central end to row $`1+v`$, horizontally to $`c(v')`$, then north to the other central end. Leave unmatched ends at their central tiles. The pin uses the special southeast inlet tile and the tile just east of it from the same tile alphabet. Neither contributes a face.

South legs end below north legs. West arms lie strictly west of the east arms sharing their rows. The pin column lies beyond all central columns, and the pin turn is below every side arm. Central columns are dedicated. Below $D$ there is one possible horizontal per input row. Thus each turn and each end is alone. Every other overlap is a straight crossing. A tile has at most two possible column records and two row records. These determine its full state, since even the column of a matched output knows the input index from its own record. Choose a fixed incident tile at shared vertices. When changing the orientation of a rectangle, transform the **ports and steps** first and apply the physical tile alphabet in the final coordinates. This keeps the southwest to northeast diagonal convention and the literal colours.

## Recursion and interfaces

Every tree vertex has a rectangle with its parent interface on the west. Give it $`m=4b`$ terminal indices per side where $b$ is its parent-edge parameter. Each identical child has $`m'\le m`$ indices on its west side. Write $`w',u'`$ for the child dimensions and $`o'`$ for the first row of that interface. Use zeros for all three when there are no children.

Use a router strip with

```math
w=u'+2m+N+8,\qquad x_j=2+o'+j .
```

Place a transposed child immediately above the strip, with its former west edge on the south and its left edge at column $2$. Place the other child reflected across the strip below. Their former west slots meet the first $`m'`$ north and south slots exactly. Leave excess slots, the east interface and the pin absent. Fill unused space with $2$. The new dimensions and first west row are

```math
(w,u)=(u'+2m+N+8,\,2w'+U),\qquad o=w'+D+2+2m .
```

In particular $`o+m\le u`$ and $`x_{m-1}\lt c(0)`$. This also works at a leaf, where only the parent edge is present.

Let the full tree have dimensions $`w_*,u_*`$ and offset $`o_*`$. Write $d$ for the neck slot count. Use an assembly strip with $`m=2d`$ at the bottom of a square group of side

```math
R=U+w_*+u_*+2m+N+16
```

in tiles. Its width is $R$. For $`0\le j\lt d`$ set $`x_j=2+j`$ and $`x_{d+j}=4+d+o_*+j`$. Place the transposed tree immediately above at column $`4+d`$. The last $d$ north slots are its neck. Extend the first $d$ vertically to the top boundary through the vacant columns to the left. A tile in such an extension needs only the presence of that slot. South, west and east use their first $d$ indices for group adjacencies. All neighboring interfaces align. Leave unused indices absent. In particular on the outer east boundary these slots are free for seam experiments. Use the pin only in the southeast group, whose bottom and east sides are flush with the bottom and seam of the named box.

## Counting sites

For a probe allowance $p$ tending to infinity take

```math
a=\lfloor(\log_2 p)/2\rfloor,\quad k=2^a,\quad h=3a,\quad
\ell=a+10,\quad B_0=2^{20}p,\quad b_j=\lceil B_0\,2^j\rceil .
```

Each group contains $`H=4^h=k^6`$ sites at equal depth $`2h`$ in its full binary tree. Below each site grow another $`2\ell`$ binary levels. Use $`b_0`$ for the edge into each site. At heights $`2j-1,2j`$ above the sites use $`b_j`$ for the edge into that vertex. This includes the neck at height $`2h`$. At depths $`2j-1,2j`$ below the sites use $`b_{-j}`$. Thus all child widths fit, $`b_{-\ell}\ge 1024 k`$, and $`d=4b_h`$. Group adjacencies also use $`b_h=B_0 k^3`$.

Composing the dimension recursion twice gives twice **each** old dimension plus $`O(b)`$ for the larger of the two new edge parameters. Indeed the one-level linear part sends $`(w',u')`$ to $`(u',2w')`$. Starting at the leaves, each pair of added levels on the way to a site costs $`O(B_0)`$ after propagation to that site, since $`2^j b_{-j}=O(B_0)`$. Likewise every pair above the site costs $`O(B_0 2^h)`$ after propagation to the root. The assembly and padding add at most a constant times the root dimensions plus $`O(b_h)`$. Consequently

```math
R=O\big(B_0\,2^h(1+h+\ell)\big)=O(p k^3\log p).
```

For original box side $S$ and $`p=\Theta(\log S)`$ take $`L=\lfloor S/(108R)\rfloor`$ groups per side anchored at the southeast corner, and $`G=L^2`$. In particular $L$ grows faster than every fixed polynomial in $p$. The number of sites is

```math
GH=\Omega\!\left(\frac{S^2}{p^2(\log p)^2}\right).
```

Every group and all the records required to describe it have size polynomial in $p$. This calculation charges the full reserved area even for unused lanes.

## Physical audits

Run `python3 -B packing.py` with assertions, Python 3.10 or later. [The check](packing.py) imports the earlier [path expansion](https://github.com/amcnamara/research-complexity/blob/17733124413d2f05e74aa6a707547cc5578e0124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-logarithmic-raw/routes.py) and [tile test](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/tiles.py). It compares fixed record access with explicit paths in rectangles, tests recursive interface alignment by the dimension formulas and checks the size estimates numerically. The dimension and crossing arguments give the general assertions.
