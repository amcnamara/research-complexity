# Cubic rows with two or three enabled ports

**Projection lemma for the circuit obligation.** Let $H$ be a simple graph of maximum degree three on $N\ge 2$ vertices. On one bit $`x_e`$ per edge let $`D_H(x)`$ be one if deleting the edges with $`x_e=1`$ leaves a component of odd order. Keep all vertices. There is a simple subcubic graph $J$ with

```math
|V(J)|+|E(J)|\le 30N
```

such that on **every** connected simple cubic host $G$ containing $J$ as a minor, with **any** odd-total charge, a projection from the whole cube of $H$ to the [two-address vertex ports](../../../../CONTROL.md#the-promise-matters) has these properties.

* Each port is constant or a single input bit, used positively. Each $`x_e`$ feeds only two ports. Each row has **two or three** enabled tuples.
* If $`D_H(x)=1`$ the word contains the tuples of one global address assignment. It is in $`A_2`$, allowing at most two extra tuples in each row.
* If $`D_H(x)=0`$ the word is contained in a raw Bob word with **exactly four** enabled ports in every row. It is in $`B_2`$, allowing at most two deletions in each row.

Thus either answer is required on every projected word, even for a separator chosen arbitrarily off promise. No external hardness assumption enters the projection lemma.

## Why keep every ternary sum active?

In a cubic row a Bob table with mask $s$ and right side $r$ enables all tuples $a$ with $`s\cdot a=r`$ over $`\mathbb F_2`$. A nonzero mask gives four tuples. A zero mask consistent with a nonempty row gives eight. Thus a three-tuple row $`\{000,110,101\}`$ in a negative word forces mask $111$ under this deletion budget. An idle sum in the [earlier routing](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/spacing.md#supplying-a-nonzero-mask-without-a-second-layer) would require five deletions here. There is no spare edge at a cubic sum.

Instead, a positive input colors the vertices of $H$ by bits, constant on retained edges, with **one global equation** saying the sum of all colors is one. Such a coloring exists exactly when $`D_H(x)=1`$. For a negative input the retained graph has an odd factor, a subset $F$ of its edges of odd degree at every vertex. Indeed in each even component root a spanning tree and select its edges from leaves to root, using each parent edge exactly when needed to make the child's degree odd. The root then has odd degree by the even sum of degrees. Conversely an odd factor makes each component even. Summing the equalities on $F$ kills the global color sum. This certificate uses every gate of the sum tree, regardless of the retained graph.

## The guest and its rows

An edge carries one bit. A vertex specifies allowed tuples on incident edges. The same bit is read at the two ends. For now specify both the positive tuples and the desired negative mask just on used edges. A mask bit must agree at the two ends of every edge. The right side is zero except at the root pin.

**Sum of the colors.** Use a binary tree on the $N$ colors with one pin requiring its output to equal one. Replace each of its $N-1$ ternary parity nodes by a triangle. Each corner has one external edge, followed in the tuple order by its two cycle edges. Enable

```math
000,\quad 110,\quad 101 .
```

The external triple has even parity by cancellation. Every even triple extends. For $000$ take the empty set of cycle edges. For two external ones use just the edge between those two corners. For the negative mask put one on **all** edges of this tree, including triangle edges, color inputs and the edge of the pin. Every enabled tuple satisfies its local equation.

**Copy a color.** At a vertex of degree $d$ in $H$ connect its color input of the sum tree and its $d$ edge occurrences by equality. For two incidences use a degree-two equality. For three use a three-way equality. For four use two three-way equalities connected by an edge, two external incidences at each. For one incidence use a free end. The external mask is one at the tree, and on an edge occurrence it is the indicator of membership in $F$. The total is even because $F$ has odd degrees. In the four-incidence case choose the middle mask bit as the sum on either side. A free end can occur only on a positive instance, since an isolated vertex precludes an odd factor.

Replace **each three-way equality** by another triangle. At every corner allow just $000,111$. This forces all three external bits equal. Every even external mask extends to masks that are even and **nonzero at each corner**. When all external mask bits vanish, set all cycle mask bits to one. When exactly two are one, set their joining edge to zero and the other two to one. This is the equality triangle from [the prior deletion proof](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/radii.md#why-four-deletions-suffice-on-the-prism). The **sum** triangles above use the other relation and a different extension rule.

**Test an edge.** Order its endpoints arbitrarily. Between the corresponding copies of the two colors put two degree-two vertices in series. In left-to-right order both allow $00,11$. The first also allows $01$ when $`x_e=1`$, the second also allows $10$ when $`x_e=1`$. Hence an undeleted edge enforces equality. For a deleted edge any endpoint pair extends. A rise uses the first vertex, a fall the second, and agreement can use the same bit throughout. For a negative input copy $`[e\in F]`$ down this entire connection. A one can occur only for an undeleted edge. In particular neither endpoint nor the middle wire requires a complemented input. The two conditional tuples are the only variable ports.

Replacing nodes by triangles keeps the guest simple. Distinct edges of $H$ have separate test vertices. Each color uses at most six vertices, the two tests per edge use at most $3N$ in total, and the sum tree and pin use $`3(N-1)+1`$. The order is at most $12N$. The degree bound gives the stated size.

## The whole host, including unused vertices

From a minor model choose one connecting edge per guest edge. Inside each disjoint branch set use a tree connecting its attachment points. Choose the median of the three attachments for degree three, an attachment for degree one or two. Repeated attachments give zero-length arms at their common center. The arms meet only at the center, giving a subdivision. Impose equality on each internal path vertex and transport the mask bit along its path. Keep the center relations just specified.

Give every unused host edge address zero in the positive witness and mask one in the negative witness. Complete the rows as follows.

| Vertex | Enabled tuples in the host | Mask and right side on negatives |
|---|---|---|
| Degree three in the guest | As specified | Nonzero by the two triangle rules, right side zero |
| Degree two, including on a path | Append zero on the spare incidence to each allowed pair | Equal used bits, spare mask one, right side zero |
| Root pin | $100,111$ with used incidence first | $111$, right side one |
| Free end, if present | $000,100$ with used incidence first | No negative input exists in this case |
| Unused vertex | $000,110$ in any fixed order | $111$, right side zero |

The pin allows both spare bits to change together. Fixing both in the **row** would leave just one tuple. An internal path carrying mask zero still has its nonzero spare mask, even if both ends of the spare edge lie on routed paths. A discarded chord is unused at both ends.

This gives the positive global assignment by extension of a coloring. For the negative direction we have a shared mask $`s_e`$ on all host edges, nonzero at each vertex, and bits $`r_w`$ with sum one. For the prescribed charges $`c_w`$ choose bits $`p_e`$ with incidence sums $`c_w+r_w`$. Their requested boundary has even total, so the same spanning-tree elimination works on connected $G$. The two-entry tables

```math
b_e(j)=p_e+s_e j
```

then enable exactly the solutions of our local equations. All enabled tuples of the projected word satisfy those equations. Each row therefore retains two or three of four actual Bob tuples. All conditions hold simultaneously at every vertex. Construction of the witnesses is existential. The map into the circuit consists only of wires and constants.
