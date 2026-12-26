# Matching the filtered counts before each choice

Fix the [previous construction, (1)–(5)](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/graphs.md) at `fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0`. Retain every edge rule except the internal edges of the outside common bank and the supports adjusted to realize the prescribed degrees. Here is the modification, including the counts needed from the original graph.

Write $`n=\binom v2`$, $`h=\lceil v/2\rceil`$, $`d=24\lfloor v/(24\cdot2048)\rfloor\ge24`$, $`H=66d`$, $`s=h-H`$. The joined clique $S$ of size $s$ sees all $`704d`$ active vertices. At least $`386d`$ further labels are isolated. Subtract $s$ from active degrees to get residual degrees. Blocks have $`d/4\le r\le d/3`$, with a final synchronization at $`d/3+1`$. Set

```math
W=d+1+2r,\quad D=86d+3+17r,\quad c_r=H-2+8W .
```

In each block use $T$ steps of $b$ central choices per list with $`bT\le d/16`$. At step $j$ starting at zero let $`m=bj`$. In each of two main lists and one outside matching list, every chosen central slot $`t\in[r,2r)`$ spends $`t-r,t,t+r`$. On each main side the $`k=3m`$ spent vertices have advanced. This number is independent of which slots were chosen or why.

## Which induced counts must agree

For any two fresh central mains on opposite sides, their common active vertices consist of the other $`H-2`$ core labels and eight sets of prefix helpers, one per side and group. Each set contains a left prefix and a right prefix of total length $W$. As in the [old reference table](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/comparisons.md#reference-profiles), their full degrees less $s$ split as follows.

| Common vertices in the active set | Number | Residual degree |
| --- | ---: | ---: |
| Remainder | $`64d`$ | $`116d`$ |
| Already advanced mains | $`6m`$ | $`D+17`$ |
| Already advanced common boundaries | $`24m`$ | $`D+17`$ |
| Other common vertices | $`c_r-64d-30m`$ | $D$ |

The total number of edges on the active common set is $`E_r+24m`$ by the [old cancellation](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/graphs.md#why-the-direct-edge-count-is-independent-of-slot), where

```math
E_r=\binom{H-2}{2}+8\left((50d-2)W+\binom W2-\binom d2-(d+r)(1+r)\right)+4W^2 .
\qquad (1)
```

The new requirement has two parts. The remainder must be complete. The edges inside the union of the remainder and the promoted labels must total

```math
\binom{64d}{2}+1536dm+198m^2-3m .
\qquad (2)
```

Indeed the promoted mains see the full remainder and the promoted boundaries each see $`48d`$ of it. To count edges among the promoted labels alone, fix one side, a group and the fresh slot $p$ on that side. Let $a$ spent slots exceed $p$ and $`b'`$ lie below, with $`a+b'=k`$. From each higher slot the left boundary belongs to the common set. From each lower one the right boundary does. The advanced mains on that side see the left boundary of a higher slot precisely for main indices at most that slot. For right boundaries the comparison is reversed. Adding the two list cliques gives

```math
2ab'+\binom{a+1}{2}+\binom{b'+1}{2}+\binom a2+\binom{b'}2=k^2 .
\qquad (3)
```

There are eight such contributions. Opposite mains give eight more, and cross joins of the same group give four more, all of size $`k^2`$. The main clique adds $`\binom{2k}{2}`$. Thus the answer is $`20k^2+\binom{2k}{2}=198m^2-3m`$. In particular even this filtered count does not reveal the earlier slots.

## A bank with the same three totals

The first $`64d`$ positions of the ordered common bank are stationary. Make them a clique. Match **every** variable position, including future ones, to a distinct stationary label and forbid that edge permanently. This is possible since the whole bank has at most $`81d`$ vertices. A bank clique now uses at most $`64d`$ labels. Adding at most two other vertices in the outside component still gives fewer than $H$. This replaces the old forbidden matching inside the stationary set that [exposed the earlier graph](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/control.md).

Among the initially included variables take 30 lists of length $`u=d/4`$, indexed from zero. There is room since initially $`c_{d/4}-64d=14d+6`$. Use these edges.

1. Give each member of the first six lists $`52d`$ stationary neighbors and each member of the others $`51d`$, always avoiding its forbidden edge. This supplies $`1536d`$ edges per set of 30 representatives.
2. Make each list a clique. Call the first fifteen lists left and the last fifteen right, numbered from zero on each side. Reserve 24 left to right pairs of lists. For $`0\le i\lt12`$ reserve left $i$ with right $i$ and with right $`i+1\bmod12`$. Among the remaining unordered pairs of lists completely join any fixed 171 and leave all others empty.
3. In each reserved pair preinstall left slot $x$ to right slot $y$ exactly when $`y\lt x`$. In block $r$ write $`a=r-d/4`$. At step $j$ for each unit $`m\le t\lt m+b`$, promote slot $t$ in every left list and $`t+a`$ in every right list. Insert the corresponding 24 edges between them. All slots fit because $`bT+d/12\lt u`$. All new edges are distinct since the offset determines the block and the left slot determines the unit. Degrees increase by at most two internally per block. Fill each promotion to $`D+17`$ by support edges as before.

Just before step $j$, in a reserved pair the promoted slots $x$ and $`y+a`$ for $`0\le x,y\lt m`$ are adjacent exactly when $`y\le x`$. A negative difference $`y+a-x`$ was preinstalled. Differences from zero through $`a-1`$ were inserted in earlier blocks since $`x\lt bT`$, and difference $a$ at this left slot was inserted in the current block. Larger differences have not been used. Thus the promoted variables have

```math
30\binom m2+171m^2+24\binom{m+1}{2}=198m^2-3m
\qquad (4)
```

internal edges, giving (2) for **every** history without changing the choice of matching slots.

## Exact total, degree supports and step cost

Initially the 30 lists have $`54\binom u2+171u^2`$ internal edges and $`1536du`$ edges to the stationary clique. To reach (1) add the following number of edges from the other initially included variables to the stationary clique, respecting the forbidden matching.

```math
\begin{aligned}
F&=E_{d/4}-\binom{64d}{2}-1536du-54\binom u2-171u^2\\[0pt]
 &=\frac{2761d^2+2094d-72}{8},\\[0pt]
(14d+6-30u)(64d-1)-F&=\frac{567d^2+926d+24}{8}.
\end{aligned}
\qquad (5)
```

Both quantities are positive. For every block preinstall $`E_{r+1}-E_r-24bT=800d-16+24W-24bT`$ edges from its sixteen upcoming positions to the stationary clique. This lies between zero and $`16(64d-1)`$. All unspecified bank edges are absent. These preinstalled edges first contribute to the common count when the positions enter the shared prefix. This gives $`E_r+24m`$ exactly before every step.

For clarity, common bank degrees count the links to both matching sides. The initial targets are $`116d`$ for stationary positions, $`D_{d/4}`$ for included variables and $`D_l-2d`$ for positions first fully included at synchronization $l$, writing $`D_l=86d+3+17l`$. They fit because there are at most $`81d`$ bank vertices, $`2d`$ matching vertices and $`120d`$ available supports. Use a support prefix for each remaining deficit. Only variable positions participate in the 24 new edges per unit. Private banks and all core rules are unchanged.

The old step and block costs [in (5)](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/graphs.md#clique-and-weight-tests) therefore hold with the starting weight of this graph. Each step adds $`2999b`$ edges before a possible deletion, and the block increment is $`1461d+272r-24bT`$. The single possible half-clique is $`S\cup C`$.

At any full-degree cutoff keep just the passing common labels. Among active labels the induced total is either (1) plus $`24m`$, (2), $`\binom{64d}{2}`$ or zero. The number passing also agrees. Add the common labels of $S$ if they pass, with their clique and all links to the passing active labels. Thus **all** these counts agree between a fresh main pair and a fresh matching pair. The exclusive classes and the old endpoint degrees are unchanged from the original reference table.
