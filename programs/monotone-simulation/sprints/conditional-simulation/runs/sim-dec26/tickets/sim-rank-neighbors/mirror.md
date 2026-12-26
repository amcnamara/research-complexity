# A matching with the same common-neighbor degrees as the deletion

For native half-clique set $`n=\binom v2`$, $`h=\lceil v/2\rceil`$, $`u=v-h`$. Use

```math
d=\lfloor u/128\rfloor,\quad H=5d,\quad s=h-H,\qquad d\ge10 .
```

Use [the two residual graphs of the dense construction](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/graph.md#the-vertices) with [its reserved triple modification](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/unions.md#one-failure-and-one-repair). We give the details that matter for the new statistic. All degrees include the $s$ universal vertices unless called residual.

## The two components

The unique candidate clique consists of the universal vertices together with the $H$ vertices of a core $C$. Initially $C$ is complete. On each side $i=0,1$ it has $d$ main vertices $`A_i`$ and $d$ companions $`U_i`$. The remaining $d$ vertices are split as evenly as possible into two colors, with $`\lfloor d/2\rfloor`$ of color zero.

* Each side has stage helpers $`X_i=\{x^i_l,y^i_l:0\le l\le d\}`$ colored by stage parity, and $d$ ordered triples of helpers $`Z_i`$. Within the helpers, reserve the third of every triple. Join opposite reserved classes completely. On the unreserved helpers use the complete multipartite graph on four stage parts (side and color) and one part for all unreserved triple helpers. There are no other helper edges.
* Each stage helper sees the remainder vertices of its color and all opposite main and companion vertices. At level $r$ a main or companion on side $i$ sees both of its own stage helpers at every earlier stage, exactly one at stage $r$ ($`x^i_r`$ for main, $`y^i_r`$ for companion) and the first $r$ own triples. This specifies all helper to core edges. An advance adds five neighbors, namely the missing stage choice, the next stage choice of the same type as before, and the next triple.
* **New.** Add two separate independent sets of $`16d`$ vertices each. One sees all stage helpers, the other sees all triple helpers. They have no other residual neighbors. A single set seeing every helper would give an incident pair whose external union lost the opposite endpoint but gained nothing.
* In the second component, $P,Q$ are independent sets of $d$ vertices each. Each sees its own private bank of $`2(d+1)`$ vertices. Each level $r$ vertex also sees the first $`H+4r`$ vertices of a common bank of $`H+4d`$. All banks together are independent. Number $P,Q$ by slots modulo $d$. At synchronization $r$ the matchings of shifts $`0,\dots,r-1`$ have been inserted. A matching advance adds one edge of shift $r$ and advances both its endpoints, costing nine edges.
* **New.** Add an independent set of $`32d`$ vertices with edges only to the common bank. Each bank vertex can independently acquire an initial segment of this support in one fixed order. We specify these edges below.

All other residual vertices are isolated. The two components need $`30d+8+64d=94d+8\le u+H`$ vertices. Every nonuniversal vertex has residual degree at most $`32d`$ in our construction. For a helper the upper bound follows from $`16d+10d+4+5d\le32d`$. Every helper has residual degree at least $`16d`$. The bank bounds will also follow from the construction.

The [clique check](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/graph.md#a-core-with-two-sides) survives. At most four stage helpers fit in a clique and any one misses at least five core vertices. With a triple helper there are at most five helpers and at most $`2d`$ core vertices. Any of the new vertices excludes the entire core and sees a graph of clique number at most five in the residual graph. Without them the other component is tripartite. Thus deleting one core edge destroys every $h$-clique, including after partial advances.

## Which degrees must be matched

Use $T$ steps in each block $`0\le r\lt d`$, with $`2bT\le d`$ and $`b\ge1`$. In each step advance one fresh main and $`2b`$ fresh companions on **each** side and $b$ fresh matching edges in total. Fresh means still at level $r$. A temporary deletion of the edge between the two chosen main vertices is always restored before continuing. Complete all remaining advances at the end of the block.

Just before step $j$ (starting at zero), all fresh main vertices, companions and matching endpoints have the same degree, and the fresh cross-main and matching pairs have the same codegree, given by [the row count](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/graph.md#four-coordinates-at-a-step)

```math
D=h+2(d+1)+5r,\qquad C_r=h+4r .
\qquad (2)
```

The old common neighbors of the cross-main edge to be deleted have the following degrees.

1. The $s$ universal vertices have degree $`v-1`$.
2. The $d$ remainder vertices have fixed degrees. Among the $`4d-2`$ other main vertices and companions, exactly $`m_j=(2+4b)j`$ have degree $`D+5`$, and the rest have degree $D$.
3. There are $`4r+2`$ stage helpers, all from stages below $r$ and the two $`x^i_r`$. Earlier helpers have all their own main and companion neighbors. Each $`x^i_r`$ sees all $d$ own main vertices and $`2bj`$ own companions. No triple helper occurs.

A fresh matching pair has precisely the same universal vertices and the first $`H+4r`$ common bank vertices as common neighbors. The next construction makes the multiset of degrees of those bank vertices exactly the multiset in items 2 and 3. This also works at step zero of every block.

## Maintaining the bank

Allocate the first $H$ positions to $d$ remainder copies, $`4d-2`$ anonymous main or companion copies and two copies of $`x^i_0`$. Append a group of four in each block $r$, representing $`y^0_r,y^1_r,x^0_{r+1},x^1_{r+1}`$. A position first enters the full common prefix at a synchronization, level zero for the first $H$ and level $`r+1`$ for the group appended in block $r$.

For every position $z$ set $`t_z`$ to the **residual** degree it should have at this first synchronization in the prefix. Use the corresponding core or helper degree there, using $`D-s`$ at level zero for the anonymous copies. These numbers are deterministic. In particular a newly included $`y^i_r`$ sees all its own main and companion rows and $`x^i_{r+1}`$ sees all its own main rows only, among those two classes. Every target lies between $`2d`$ and $`32d`$. Give $z$ exactly $`t_z-2d`$ support edges at the very start of the entire construction. At first full inclusion it has exactly $`2d`$ neighbors in $P,Q$. Before then it can have fewer, and its degree is irrelevant to a fresh matching pair.

During a step add five support edges to each of the next $`2+4b`$ anonymous copies in a fixed order, restarted in each block. Also add $`2b`$ support edges to each of the two copies of $`x^i_r`$. These are exactly the required changes. Indeed $`m_T\le3d\le4d-2`$, and $`2bT\le d`$. At completion give the remaining anonymous copies their five edges each, and finish the $d$ total increments at each $`x^i_r`$ copy. The appended four positions now have all their $P,Q$ edges. No old completed stage or remainder copy needs further edges. This proves the matching of degrees by induction. Even at the final synchronization all targets are at most $`32d`$ in residual degree, so no support segment runs out. Support vertices themselves see at most $`9d`$ bank vertices.

## Exact count of edges

Let $W$ be [the initial weight (6)](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/graph.md#exact-weights-and-synchronization) with [the substitution (13)](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/unions.md#one-failure-and-one-repair) at our $d,s$. Our starting weight, step cost and full block cost are

```math
\begin{aligned}
W_0 &= W+16d(10d+4)+\sum_{z\text{ in common bank}}(t_z-2d),\\[0pt]
L &= 10+29b+5(2+4b)+4b =20+53b,\\[0pt]
B &= 29d+5(4d-2)+2d=51d-10 .
\end{aligned}
\qquad (3)
```

The extra support edges can be added in any order within each transition. The ordered pairs of yes and temporary no weights, independent of the labelling and every choice of fresh rows, are

```math
(W_0+rB+jL,\ W_0+rB+(j+1)L-1),
\qquad 0\le r\lt d,\quad 0\le j\lt T .
\qquad (4)
```

Restoration and completion are monotone. In particular these pairs are strictly increasing even at block boundaries.
