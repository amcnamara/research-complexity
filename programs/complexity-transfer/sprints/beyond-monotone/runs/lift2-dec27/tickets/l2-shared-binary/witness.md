# From a binary promise map to small communication trees

**Finite statement.** Use a simple host $H$ of order $v$, maximum degree $`\Delta`$, odd charge and two addresses. Let the $r$ blocks be independent connected simple graphs $`G_i`$ of orders $`n_i`$, maximum degree at most $D$ and arbitrary odd charges. Use one address bit and an arbitrary two-entry table per edge. A defect is a vertex whose incident selected values have the wrong parity. Let $`J_w`$ be fixed lists at the host vertices, each containing at most $`\lambda`$ pairs $(i,z)$ with $z$ a vertex of $`G_i`$.

Allow the following separate deterministic maps, with unrestricted local computation.

* **OR.** Each Alice block row has its own host row. Every tuple of Bob columns has **one** host column common to these rows.
* **AND.** Each Bob block column has its own host column. Every tuple of Alice rows has **one** host row common to these columns.

On every comparison with the separate side in block $i$, **each** host defect $w$ must have a pair $`(i,z)\in J_w`$ naming an actual defect on that source comparison. These conditions are on the full product, with no messages. There is no linearity assumption on any map.

Let $`K_i`$ count the host vertices listing any name from block $i$. Take $`z_i`$ in that block occurring in the fewest lists, with $`F_i`$ the set of lists containing it, indexed by host vertex. Any specified vertex can be made the sole defect by flat tables, since a tree realizes every even boundary by solving at leaves. Thus $`|F_i|\ge1`$ and

```math
\sum_i K_i\le \sum_w |J_w|\le\lambda v,\qquad
\sum_i n_i|F_i|\le\lambda v . \qquad (5)
```

Write $`D_i`$ for exact deterministic two-party communication depth of finding a defective vertex, with a common answer at each leaf. In OR take the **full two-address problem** on $`G_i`$. In AND use the **one-bit product** on $`G_i`$ with singleton charge at $`z_i`$. Both parties then have one independent bit per edge. These are tree costs. There is no claim that a general shared rectangle DAG has comparable depth.

For $`U\subseteq E(H)`$ write $j(U)$ for the largest number of edges off a spanning tree of any component of $(V(H),U)$, zero for a forest. There are disjoint edge sets $`U_i`$ and integers $`h_i\ge0`$ with

```math
\begin{aligned}
\sum_i h_i &\le 3B(H)+\Delta\sum_i (|F_i|-1),\\[0pt]
D_i &\le h_i+j(U_i)+(2\Delta+3+\lceil\log_2(\Delta+1)\rceil)\lceil\log_2 K_i\rceil+\lambda(D+1).
\end{aligned} \qquad (6)
```

Here $B(H)$ is the [independent marking parameter](split.md). The small tree in (6) is constructed **after** the map is given. The input maps themselves may use every edge for every block.

## Why the hypotheses include projections

Use the [vertex ports](../../../../CONTROL.md#the-promise-matters). A raw row enables exactly the incident tuple of its edge addresses at each vertex. A raw column enables all incident tuples with correct selected parity there. Positives contain a raw row. Negatives lie under a single raw column. The all-zero word is negative, the all-one word positive.

In the [partial OR](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md) put a raw row in one position and zeros elsewhere. Choose a host row contained in its positive image. On each tuple of raw columns choose one host column covering the whole negative image. In the [partial AND](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) choose one host row for the image of each tuple of raw rows. Use a raw column in one position and ones elsewhere for each separate negative. Even if the source specification asks only about inputs with every block promised, all these tests are required. Conversely a monotone map passing these witness tests has the two required implications on the full closures, by containment.

For a projection, at a host defect the selected port is enabled in the positive image and disabled in the negative image. It cannot be a constant. Its input wire gives a directed difference at a source port, necessarily in the active block. The source vertex is therefore a defect. List the names used by **all** ports at $w$. Repeated wires are harmless. More generally if each port is a monotone function of at most $l$ input ports, an output difference in that direction forces at least one such input difference. Take $`\lambda=2^\Delta l`$. A list alone need not reconstruct a projection. If the functions are actually substituted into a circuit, their physical implementation must also be counted. Constants and wires are free, and a truth table on $l$ inputs admits a monotone DNF costing $`O(l2^l)`$ binary gates for $`l\ge1`$.

## Making the idle comparisons local

Call the separate party's input in block $j$ the variable $x$ and the joint party's varying input in block $i$ the test $y$. Use the following subproducts, including one base choice on each side.

* For OR, $x$ is an unrestricted Alice row with base zero. Use all Bob tables as $y$. In each block the base table is flat with sole defect at $`z_j`$. For the test on $i$ vary only its tables and leave all others at base.
* For AND, $y$ is an unrestricted Alice row and all base rows are zero. Vary only row $i$. Write $`\sigma_j`$ for the original charge. Choose an edge word $a$ of boundary $`\sigma_j+\mathbf 1_{z_j}`$ once per block. For every Bob bit vector $x$ use the tables $`(a_e,a_e+x_e)`$, with base $x=0$. On an Alice row $y$ the source defect vector is exactly $`\mathbf 1_{z_j}+\partial(xy)`$ where the multiplication is coordinatewise. On the idle all-zero row its only defect is $`z_j`$, **for every** $x$. This changes no host charge or source promise. It uses allowed columns of the original full two-address problem.

For a test on $i$, compare the common image to the separate image from $j$, and write the host defect at $w$ as $`d_{jiw}(x,y)`$. Let $0$ in either argument mean its designated base. Form the mixed difference

```math
m_{jiw}(x,y)=d_{jiw}(x,y)+d_{jiw}(0,y)+d_{jiw}(x,0)+d_{jiw}(0,0).
```

A host edge with selector $s$ and cells $(a,a+b)$ contributes $a+sb$. Thus the mixed difference of its contribution is the product of the two changes in $s,b$. Offsets and public charges cancel. In OR define $`p_{jh}(x)`$ to be the selector change and $`q_h(i,y)`$ the common slope change. In AND define $`p_{jh}(x)`$ to be the slope change and $`q_h(i,y)`$ the common selector change. Always

```math
m_{jiw}(x,y)=\sum_{h\ni w}p_{jh}(x)q_h(i,y). \qquad (7)
```

Only the shared witness makes $q$ independent of $j$. When $`j\ne i`$, the decoder forces all four defect terms to be zero outside $`F_j`$. Inside $`F_j`$ they may vary arbitrarily. For each fixed test their mixed differences sum to zero over the whole host by (7). Therefore, omitting any one point of $`F_j`$, all idle mixed differences as functions of $x$ lie in the span of $`p_{jh}`$ incident to the remaining points of $`F_j`$. This costs at most $`\Delta(|F_j|-1)`$ dimensions. In particular a single possible idle location costs nothing.

Let $`P_j`$ be the space of functions of the private $x$ vanishing at its base. In the direct sum use $`p_h=(p_{jh})_j`$, and take $R$ to be the direct sum of the idle spans just bounded. For $`f_{i,w}(y)`$ take the function $`x\mapsto m_{iiw}(x,y)`$ in the one summand $`P_i`$. Equation (7) gives exactly (1) of the [splitting lemma](split.md). This applies to every active test simultaneously. In particular neither a hard subset of rows surviving many restrictions nor a third address is needed.

## Constructing a transcript

Use (3) with $`h_i=b_i+d_i`$. The separate party sends the $`b_i`$ evaluations $`e_{ij}(x)`$, the joint party the $`d_i`$ coefficients $`c_{ij}(y)`$. Each can now compute its own one-party terms of (3). Restoring $`d_{iiw}(0,y),d_{iiw}(x,0),d_{iiw}(0,0)`$ also needs only one-party terms. Conditional on the transcript, the **original** active defect vector therefore has the form

```math
d_{iiw}(x,y)=A_w(x)+C_w(y)+
    \sum_{h\in U_i:\ h\ni w} a_{ih}(x)t_{ih}(y). \qquad (8)
```

It has odd total and is zero outside the $`K_i`$ possible terminals. Each edge term cancels on any sum containing both endpoints.

1. Find an odd component by binary search over the components with terminals. A union of whole components needs only the two parties' local sums. Exchange both parities at each split, at cost at most $`2\lceil\log_2 K_i\rceil`$ bits.
2. Fix a public spanning tree in the chosen component. For the edges off the tree the separate party sends its factors in at most $`j(U_i)`$ bits. The other party adds the products to its own vertex terms at the two ends.
3. While at least two terminals remain, choose a tree vertex whose deletion leaves at most half of them in any branch. Walking into a branch with more than half must terminate since the walk cannot immediately reverse. Send the separate factors on the incident surviving edges in at most $`\Delta`$ bits. Absorb these products at the ends as above. The separate party sends its parity for each of the at most $`\Delta+1`$ parts including the removed vertex. The other party replies with an odd part in at most $`\lceil\log_2(\Delta+1)\rceil`$ bits. Cut-edge terms from prior rounds were already absorbed. A singleton part or the last terminal of an odd part determines a defect. This costs at most $`(2\Delta+1+\lceil\log_2(\Delta+1)\rceil)\lceil\log_2 K_i\rceil`$ bits.
4. Resolve the terminal list on the active block. Alice sends the at most $D$ incident addresses of each candidate and Bob replies with its defect bit. Costs are at most $`\lambda(D+1)`$ and the first success gives a public answer.

The protocol is exact on the stated product even if the maps' values elsewhere are arbitrary. It places no communication bound on any other use of the host.
