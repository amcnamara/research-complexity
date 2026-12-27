# Dense prescribed charges on the original WIDTH graph

**Claim.** Fix any $`\varepsilon\gt0`$. On each sufficiently large original WIDTH graph $`H_q`$ there is an explicit set of at least $`(1-\varepsilon)N`$ vertices on which the charge bits can be **arbitrary**. On the remaining set allow up to $`\delta_\varepsilon N`$ ones for a fixed $`\delta_\varepsilon\gt0`$. Subject only to odd total, every such charge gives

```math
\log_2 s=\Omega_\varepsilon(N/\log N)
```

for full one-bit product search with vertex answers. Here $`N=8q^2`$ is the number of vertices. This uses the [residual argument](positive.md) and its stated external premises. The charge restriction is positional. Taking $`\varepsilon`$ small permits fixed densities of ones as close to one as desired. The positions of the required zeros matter. The graph itself is unchanged.

## Two disjoint edge sets

Use [WIDTH's exact port order](../lift-width/width.md) at `b17b22d8af279e640c0116c137e3d3ed8b77ec4f`. Each base point $(x,y)$ modulo $q$ has eight cyclically ordered ports numbered zero through seven. Outgoing horizontal ports 0 and 1 lead to incoming ports 4 and 5 at $(x+2y,y)$ and $(x+2y+1,y)$ respectively. Outgoing vertical ports 2 and 3 use the transposed rule with incoming ports 6 and 7. All edges are undirected.

Choose an integer $`d\ge9`$ with $`2/d\le\varepsilon`$, take $`q\ge d^2`$, set $`m=\lfloor q/d\rfloor`$ and use the grid

```math
r_a=\lfloor aq/m\rfloor,\qquad L=\{r_0,\ldots,r_{m-1}\}.
```

Use the integer lift $`r_{a+m}=r_a+q`$ for computing offsets. Every gap is $d$ or $d+1$ since $q=md+b$ with $`0\le b\lt d\le m`$. Write $S$ for the vertices whose base point has $`x\in L`$ or $`y\in L`$, and $A$ for the other vertices. Then

```math
|A|=8(q-m)^2\ge(1-1/d)^2N\ge(1-\varepsilon)N,\qquad |S|=\Theta_d(N).
```

Keep the following edges for a subgraph $K$ on $S$.

* Keep all horizontal links in rows $`y\in L`$ and all vertical links in columns $`x\in L`$.
* At each base point of $S$ keep the port cycle, with one exception in each point on only one grid line. If $`x\in L,y\notin L`$, omit the edge between 4 and 5. If $`y\in L,x\notin L`$, omit the edge between 6 and 7. Each kept port block is still connected.

Call every edge outside $K$ free. We show that $K$ is an expander and **all** of $A$ lies in one connected component of the free edges. Their vertex sets may overlap. They share no edge.

## Why the kept graph expands

In a kept row a unit step in $x$ takes the second horizontal link forward, then the first backward, using the incoming port pair to connect them. Moving inside a kept port block takes at most seven steps. A kept column allows the transposed step. Consequently every vertex of $K$ is within distance $O(d)$ of a fixed representative at some crossing $`(r_a,r_b)`$, by moving along its line to a nearest crossing.

Simulate each horizontal edge of the coarse WIDTH **base** graph of side $m$ by a walk in $K$. From $`(r_a,r_b)`$ first move to $`(r_a+2r_b,r_b)`$ by its untranslated horizontal link. Use unit steps to reach $`(r_{a+2b+j},r_b)`$ for $j=0,1$. The required displacement is between zero and $d+3$ since

```math
0\le r_{a+2b}-r_a-2r_b\le2.
```

This is the sum of one floor error and twice another, rounded down. Vertical edges work by transposition. The representative-to-representative walks have length $O(d)$, including all movement inside port blocks. They can overlap. This comparison is only for expansion.

For details, let $D$ be a common length bound for the walks and the paths from each vertex of $K$ to its chosen crossing. A fixed edge belongs to paths for at most $`C_d`$ starting vertices and walks for at most $`C_d`$ coarse edges, since every start is within $D$ of an endpoint in a graph of maximum degree three and there are at most eight coarse incidences per crossing. The constant $`C_d`$ can also bound the number of vertices assigned to a crossing by the same ball estimate. If a cut of $K$ has size $u$, at most $`C_du`$ coarse edges cross between the sides of their representatives. The [WIDTH base expansion estimate](../lift-width/width.md) from the stated Hoory–Linial–Wigderson spectral input bounds the number of representatives on the side having fewer by $`O_d(u)`$. Only $`C_du`$ more vertices can be separated from their respective representatives. Thus one shore has $`O_d(u)`$ vertices, as required.

## Why the free graph connects the other vertices

Partition the base points off the grid into open tiles

```math
(r_a,r_{a+1})\times(r_b,r_{b+1})
```

with integer coordinates, taken modulo $q$. All eight ports of any point in a tile are connected by free edges. A horizontal unit step between consecutive points in a tile uses the two horizontal links just described in a row outside $L$. Its intermediate point may lie on a grid column, but the incoming pair 4 and 5 was left free precisely there. The vertical statement uses 6 and 7. Thus each tile is connected via free edges.

Fix a tile row $b$. In tile $(a,b)$ take $`y=r_b+3`$ and $`x=r_a+1`$ or $`x=r_a+d-1`$. These points are strictly inside that tile. Under the untranslated horizontal shear their new first coordinates relative to $`r_{a+2b}`$ are respectively

```math
1+6-e,\qquad d-1+6-e,\qquad e=r_{a+2b}-r_a-2r_b\in\{0,1,2\}.
```

The first is strictly between zero and the next gap. The second exceeds the next gap and is below the sum of the next two gaps. This uses $`d\ge9`$. Thus tile $(a,b)$ joins both $(a+2b,b)$ and $(a+2b+1,b)$ by free links. As $a$ varies every consecutive pair of tiles in that row is connected. Transposition connects every column of tiles as well. This proves the free component assertion even when $d$ does not divide $q$.

## Moving the charges

If the total on $A$ is odd choose the single allowed defect $v$ there. Otherwise choose it in $S$. The vector $`c\oplus\delta_v`$ has even sum separately on $A$ and on $S$. Realize its restriction to $A$ by pairing ones and adding paths in the free component modulo two. Intermediate vertices, even those in $S$, contribute zero boundary. In $K$ realize its restriction to $S$ using the [nearest-pair estimate](positive.md), with at most $`\delta_\varepsilon N+1`$ terminals. Since $`|S|=\Theta_d(N)`$ and $K$ has fixed positive expansion, taking $`\delta_\varepsilon`$ sufficiently small leaves a linear-size expander among its unused edges. The union of the two corrections is a one-defect assignment with that zero subgraph.

[The host map](positive.md) therefore uses a full Index source of order $`\Theta_d(N/\log N)`$, with no additional physical nodes. This holds for all choices on $A$ simultaneously in the sense that the set $A$ is determined by the graph alone. The corrections and maps can depend on the charge. Each named charge is public.

The conclusion is stable under deletion of up to two host edges. By [the WIDTH connectivity proof](receivers.md) the remainder is connected with expansion at least $1/120$. Replace any deleted edge carrying one in the correction by an endpoint path of length $`O(\log N)`$ in the remaining graph, using symmetric difference. This preserves the boundary and loses only $`O(\log N)`$ edges of the expanding zero subgraph. The few-deletions estimate inside that subgraph retains a linear expander. Thus all the [feasible reversed-port comparisons](receivers.md), including the converted formula and padding, apply at these dense charges too.

## Checks

Run `python3 -B grid.py` in this directory. [The port check](grid.py) constructs both disjoint edge sets for nine pairs of parameters, with step sizes 9, 10 and 11 and side lengths from 81 through 127. It checks connectivity on the specified vertices, the two target tiles, coarse displacement and gap bounds. [Grid.lean](Grid.lean) proves the integer bounds from quotient remainders and gap conditions. Run from `lean/` with `~/.elan/bin/lean` and its relative path. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. The expansion and routing arguments are by hand. This candidate uses WIDTH's graph and spectral premise. The placement of the two disjoint edge sets has no independent review or priority determination.
