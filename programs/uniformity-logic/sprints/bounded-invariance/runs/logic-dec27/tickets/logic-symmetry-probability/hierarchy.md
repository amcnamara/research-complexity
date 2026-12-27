# Local expansions with a clock in the last rectangle

Fix a blank nondeterministic machine with one or more one-sided tapes and simultaneous moves of at most one. Every head starts at column zero. A distinguished accepting halt has no continuation. We construct a finite local test for a cell with three permutations $`H,V,J`$ and a finite alphabet. It can inspect letters and equalities of endpoints at any of a fixed finite list of words in the permutations and their inverses. On a damaged graph these are partial injections on [checked cells](ports.md). At a good cell all walks used by its test, including prefixes, must be defined there.

## Addresses and edges

A label records a column letter $A$ or $B$, status (expand or leaf), first-column and first-row bits $`X,Y`$, and either root or a slot $`(i,j)`$ with $`0\le i\lt7`$ and $`0\le j\lt2`$. There is also a computation field below. Write $`a(u)`$ for the column letter of $u$, and $`m(u)=|\sigma(a(u))|`$ for its substituted length, where $`\sigma(A)=AAABB`$ and $`\sigma(B)=AAAABBB`$. Use zero-based indices. Write

```math
 D_{ij}(u)=H^i V^j J(u)
```

with the rightmost step taken first. Check the following at $u$.

**Marks.** Status agrees across $`H,V`$. Column letter and $X$ agree across $V$. The bit $Y$ and activity agree across $H$. At a root require letter $A$, both marks, and $`H(u)=V(u)=u`$.

**Expansion.** At an expanding cell require the following for every $`i\lt m(u)`$ and $`j\lt 2`$. Cell $`D_{ij}(u)`$ has slot $`(i,j)`$ (so is a nonroot), letter $`\sigma(a(u))_i`$, and bits $`X(u)\land(i=0)`$ and $`Y(u)\land(j=0)`$. Require the exact links

```math
   \begin{aligned}
   H(D_{ij}(u)) &=
     \begin{cases}
       D_{i+1,j}(u)&i+1\lt m(u),\\[0pt]
       D_{0j}(H(u))&i+1=m(u),
     \end{cases}\\[0pt]
   V(D_{ij}(u)) &=
     \begin{cases}
       D_{i1}(u)&j=0,\\[0pt]
       D_{i0}(V(u))&j=1.
     \end{cases}
   \end{aligned}
```

**Reverse check.** Every nonroot with slot $`(i,j)`$ must find $`p=J^{-1}V^{-j}H^{-i}(u)`$ expanding, with $`i\lt m(p)`$ and $`D_{ij}(p)=u`$. The unused outputs of $J$ at leaves have no required geometry.

Each slot is a composition of partial injections, and the output label fixes its slot even at a failed checked child. Thus two slots used by good expanding parents cannot share a child. For every good nonroot the inverse walk finds a checked parent. If the parent is good, this is one of its required children. Each failed parent can account for at most fourteen other such nonroots, since for any slot its forward walk has at most one result. This supplies the parent hypotheses of the [counting proof](defects.md), including its bound on incomplete rows. No test at $u$ demands a recursively defined verdict at a neighbor.

## Geometry from one clean root

Suppose a good root has only good descendants. At level zero there is a single cell. Inductively, at level $`\ell`$ we have a rectangle of width $`|\sigma^\ell(A)|`$ and height $`2^\ell`$, horizontal and vertical successors modular, column word $`\sigma^\ell(A)`$ repeated on each row, and the two bits marking just the initial column and row. Its status is constant because the rectangle is connected by the two steps.

If it expands, lay out the blocks in the order of the old columns and stack pairs of rows in the order of the old rows. Column widths match between old rows. Every slot is distinct, including from earlier levels by the [unique path argument](defects.md#a-clean-root-survives). The two link equations force precisely the new modular successors, both within blocks and across the seams. The letter and mark tests give the induction at level $`\ell+1`$. All levels are disjoint and the graph is finite. Thus at a final level $h$ all cells are leaves. No other component can reduce the number of cells already reached.

Conversely build all levels through any $`h\ge0`$ on disjoint sets. Give each nonroot the slot from its block. Set $J$ at each expanding parent to its first child in row zero. These outputs are distinct. Complete $J$ on the leaves by any bijection to the remaining cells. Inverse walks from each child reach the required parent irrespective of that completion. This fills all three permutations, including at height one.

## Computation on the leaves

Expansion is inactive and has no computation payload. Adapt the [square history rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#computation-inside-a-square) to the last rectangle, with $H$ rightward and $V$ forward in time. At leaves take a row tag, constant across $H$. A tag is inert, an accepting halt, or one indexed instruction (including source and target state and the read, write and move tuple on **all** tapes). All except inert are active. Active cells carry the tape symbols at the column and a head bit per tape. The state of an active row is its instruction's source or the accepting state for the halt. Use the following tests.

* At $Y$ require an active initial row in the initial state with blank tapes and head bits exactly at $X$. At a last row, recognized by $`Y(V(u))`$, forbid an instruction. No transition compares that last row to the first.
* Off the last row require the successor of a halt or an inert row to be inert. An instruction requires an active successor with its target state.
* For each instruction require the specified reads where heads are present. Forbid left moves from $X$ and right moves where $`X(H(u))`$. Compare the symbols at $`V(u)`$ to the new symbols under heads and to the old ones elsewhere. Require each new head bit to be exactly the disjunction of arrivals by staying, moving right from the left neighbor or moving left from the right neighbor. Ignore the incoming horizontal wrap at either boundary.

These are finite tests at walks of fixed length. On a clean rectangle, induction gives exactly one head per tape and a common legal step choice until the first halt. No active row can restart after that halt. There are exactly $`t+1`$ active rows for an accepting time $`t\lt 2^h`$. Conversely a computation with that time fits, since no head reaches beyond column $t$ and the width is at least $`5^h\ge 2^h`$. Fill remaining rows with the inert tag. The case $`h=0`$ works precisely for initial acceptance.

## Size and margin

Let $`A_\ell,B_\ell`$ count the two letters in a single row of level $`\ell`$. Then

```math
 (A_0,B_0)=(1,0),\qquad
 (A_{\ell+1},B_{\ell+1})=(3A_\ell+4B_\ell,\,2A_\ell+3B_\ell),
 \qquad p_\ell=116 A_\ell+164 B_\ell.
```

For the scale $K$ of the [graph](ports.md), double the **entire** cell size and vote allowance on active rows only. Thus a clean root with parameters $`h,t`$ uses exactly

```math
 N(h,t)=K\left(\sum_{\ell=0}^{h}2^\ell p_\ell+(t+1)p_h\right)
```

vertices. Its intended realization attains the allowances. The margin is then

```math
 K\delta\left(\sum_{\ell=0}^{h}(2\mu)^\ell +(t+1)\mu^h\right)\gt0 ,
```

since the row weight starts at one and contracts by $`\mu`$ at every substitution. Its graph passes the required test.

Let $`h(t)`$ be the least $h$ with $`2^h\ge t+1`$ and set $`S(t)=N(h(t),t)`$. For fixed $t$ increasing $h$ increases $N$, as $`p_\ell`$ strictly increases. For fixed $h$ the extra term increases by $`Kp_h`$ per step. As $`h(t)`$ never decreases, **every** pair of successive times has $`S(t+1)\gt S(t)`$, even within a single height. Without the extra term two such times could cost the same. At minimal height, $`p_\ell\le164\cdot7^\ell`$ and $`2^{h(t)}\lt2(t+1)`$, giving $`S(t)=O(K14^{h(t)})=O(K(t+1)^4)`$.

Every passing graph contains disjoint checked cells costing at least $`S(t)`$ for some accepting time $t$, by [survival](defects.md#a-clean-root-survives) and extraction. Conversely $`S(t)`$ itself is attained for every such $t$. This pair of bounds determines the **first** size and every inclusive answer. Additional sizes are possible. For example, enough disjoint copies of a valid realization pay for one extra isolated vertex, since they retain their local tests and have strictly positive margin per copy.

[Cost.lean](Cost.lean) checks the capacity, recurrence estimates, strict increase and inclusive transfer, with extraction and realization supplied for the last theorem. [Hierarchy controls](hierarchy.py) use the concrete walks and a single-tape instruction family. In a height-two rectangle ($`h=1`$, $`t=1`$), deleting a required symbol on the halt row loses just one cell's votes. At scale one the counts change from $`(2820,413)`$ to $`(2820,379)`$. With 1,652 intact copies added to the damaged one the test still fails, but with 1,653 it passes. Scaling all counts by $K$ preserves both comparisons. This is why the conclusion concerns the existence of **some** clean root.
