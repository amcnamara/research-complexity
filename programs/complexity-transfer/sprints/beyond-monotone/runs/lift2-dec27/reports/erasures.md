# A total budget of Bob deletions independent of subdivision length

**Supervisor deduction for the circuit obligation, 27 December 2026.** Fix a simple four-regular graph on $v$ vertices with edge expansion at least a fixed $`\alpha\gt0`$ and any public odd charge. Use the [two-address ports](../../../CONTROL.md), $`P=16v`$. Accept the whole upward Alice closure. Reject words obtained from one raw Bob word by deleting at most **four ports per vertex and at most $b$ in total**. Write $`C_k(b)`$ for the minimum physical size with at most $k$ NOTs, counting unary gates including input complements and every binary AND and OR once, including shared producers. Allow free inputs, constants, fan-out, wires and depth, arbitrary redesign, exact answers on both sets and arbitrary behavior elsewhere.

For all sufficiently large $v$ and integers $`b,k\ge0`$, under the three external inputs below,

```math
\log_2(2C_k(b)+1)=\Omega_\alpha\left(\log_2 v+
\frac{\min\{b,v/\log_2 v\}}{2^k}\right).
\qquad (1)
```

Removing the per-vertex cap only strengthens the lower bound. At one NOT, **every** such expander requires superpolynomial size when $`b=\omega(\log v)`$, even under the cap. This differs from [total Alice additions](https://github.com/amcnamara/research-complexity/blob/944e6796e851ff6e7956bae02ae1c7670a737e08/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/sparse.md), where typical graphs admit polynomial size through $`O(\log^2 v)`$ additions. [The prior review](../tickets/l2-check-edits/review.md) confirms the separate per-vertex transition from three to four deletions. It did not bound the sum independently of path lengths. This argument is a hand proof awaiting independent review. It gives no upper bound at the new threshold.

## Source and graph price

Use [HOST's source and tuple trees](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md) at a multiple $t$ of six, $`t\ge48`$. This construction joins two cycles by a matching with every middle cut larger than $`t/256`$, then subdivides one edge and charges the new vertex $r$. At alphabet $`q=2^{32784}`$, Alice has one address per edge, Bob the full tables, independently. Every full-product binary rectangle DAG reporting a defective source vertex with overlap, enlargement and reuse allowed, size $S$ including sinks, satisfies

```math
\log_2 S\gt t/(256\cdot768)-2.
```

This uses the [Index lifting statement](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) with its [fixed witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and the [connected degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83), at the 26 December 2026 release, as external premises. HOST gives the middle-cut calculation and exact rational degree convention. No claim here certifies that release.

There are $`C=tq^3+q^2`$ tuples of incident addresses across the source vertices. There is a tree for each edge and table cell, with the tuples using that cell at either end as leaves. An extra tree has the tuples at $r$ and a special leaf $o$. All tree interiors are disjoint and trivalent. Each tuple has three incidences in total. For $`R=(3t/2+1)q+1`$ trees, HOST counts $`4C+2-2R`$ vertices and $`6C+2-3R`$ edges.

Replace each tuple by two adjacent trivalent vertices $`u,w`$ and one new leaf $p$. Put the first two old incidences at $u$, the third and the edge to $p$ at $w$. Call $`uw`$ the middle edge. Subdivide **each middle edge twice**. These changes add four vertices and four edges per tuple. The resulting simple subcubic guest has size in vertices plus edges

```math
18C+4-5R\le 20tq^3.
```

Use [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) of 29 January 2019 as the third external premise. Every guest up to size $`\gamma v/\log_2 v`$ fits as a minor for some $`\gamma\gt0`$ depending only on $`\alpha`$, using expansion parameter $`\min(\alpha,1/2)`$. Request the disjoint union of $`m=2^k`$ copies. Joining the at most three attachments in each branch tree at their median gives disjoint subdivisions, including repeated attachments with empty arms. Each middle path now has at least three edges. All unused edges, including chords and edges between copies, have free addresses and zero slope.

## One active copy

Represent Bob's table on any host edge as $`a_e+s_e j`$ at address $j$, over the binary field. A raw column at vertex $i$ enables exactly the tuples with $`\sum_{e\ni i}s_e j_e=d_i`$. Any prescribed slopes and any vector $d$ of odd total are possible. Indeed the public charge plus $d$ has even total, so it is the boundary of offsets $a$ obtained by summing demands up a spanning tree of the whole host. This handles every exterior component and every original odd charge.

Choose the indicated tuple at each source vertex from Alice's addresses. Write $`z=1`$ at a chosen tuple and $`z=0`$ at every other tuple. Use the following positive rows on the host, leaving unused coordinates free.

* Require even parity at each old trivalent tree interior, and address one at $o$.
* At both $`u,w`$ require equality of the three used addresses. At $p$ require address $z$.
* At internal path vertices require the two used addresses equal. On the first and last internal vertices of **each middle path** also fix both to $z$. These vertices are distinct.

A coherent assignment exists. In each used cell tree the two chosen leaves are joined by a path of ones, and in the extra tree the chosen leaf is joined to $o$. All other tree edges are zero. Each old incidence at a tuple carries $z$. Carry $z$ through its middle path and leaf edge. Copy all addresses along subdivisions.

The active negative uses **no deletions**. Use the corresponding Bob cell value as the slope throughout each old cell tree, so $`s_e=y_{f,j}`$ on every path edge in the tree for source edge $f$, cell $j$. Use slope one on the extra tree. For slopes $`h_1,h_2,h_3`$ on the three old incidences of a tuple set the middle slope to $`h_1+h_2`$ and the slope towards $p$ to $`h_1+h_2+h_3`$. Copy slopes along paths. On the active copy the only nonzero demand is one at $o$.

Every permitted positive tuple satisfies these local negative constraints except possibly at a leaf $p$. In particular the three incident slopes at either equality vertex sum to zero. At $p$ a forward difference occurs exactly for $`z=1`$ and $`h_1+h_2+h_3=1`$. This reports a true source defect at the vertex of this tuple, including the charge through the extra tree. No other port can be a forward answer. The maps use separate private inputs.

## Saving a positive for all later steps

Keep the positive rows above unchanged on this copy. We need an identical negative image here when a different copy becomes active. Set slopes **one on every used edge except the first and last edges of each middle path**, where they are zero. Set each demand to the slope sum evaluated on the saved coherent addresses. These demands have even total by edge cancellation, regardless of how many leaves are selected.

| Vertex | Raw negative condition | Deletions to recover the saved row |
|---|---|---|
| Old tree interior, $o$, or $p$ | The required parity or specified bit | Zero |
| Ordinary internal path vertex | Equality of the two addresses | Zero |
| $u$ or $w$ | Equality of the two nonmiddle addresses | Four, leaving all three equal |
| First or last internal vertex of a middle path | The address with slope one is $z$ | Four, leaving both equal to $z$ |

Each nonzero mask enables eight ports. Exactly four vertices per tuple each lose four ports, for **$`16C`$ deletions per saved copy**. The length requirement matters. With only two edges on a middle path, the sole relay would see two zero slopes and would need twelve deletions to keep just the specified pair of bits. With three or more edges the two changes of slope each have a separate vertex. Arbitrarily many intervening equalities cost nothing.

## Eliminating the negations

Run the [lexicographic comparison](packing.md#a-fixed-comparison-costs-one-binary-gate-per-not). Each step uses the active pair above on a fresh copy, identical saved rows on earlier copies, and full rows everywhere else. The latter use zero slopes and zero demand. The combined demand has odd total. Positive assignments combine because all unused coordinates are free. Every current negative lies below every previously saved positive. The total deletion cost never exceeds $`16C(m-1)`$.

For clarity, the topologically ordered NOT output word decreases weakly in lexicographic order on increasing inputs. At a first disagreement all previous cut outputs coincide. Start the comparison word at zero. If a positive has a strictly larger word, save it and use its word next. Nesting guarantees that all subsequent negatives have word at least this large. With at most $k$ NOTs there can be at most $`m-1`$ strict increases. At the successful step all positives have word at most the comparison word and all negatives at least that word. The cut circuit with a backward OR at each proposed one and AND at each proposed zero passes the original output on equality and decides at the first disagreement. It replaces each removed NOT by at most one binary gate. All producers are counted once.

A circuit of size $s$ thus gives a monotone separator of size at most $s$ on this step. The usual gate rectangles have left value one and right value zero. At OR branch on the left input word, at AND on the right. Every nonempty terminal decodes at $p$. The reachable binary cone has at most $`s+1`$ input vertices, hence $`S\le2s+1`$ even with arbitrary physical sharing.

Choose $t$ as the largest multiple of six at most

```math
\min\left\{\frac{\gamma v}{20m q^3\log_2 v},\frac{b}{32m q^3}\right\}.
```

When the displayed quantity is sufficiently large, the graph and deletion budgets both fit since $`C\le2tq^3`$. Otherwise the second term inside (1) is bounded by a fixed constant. For every budget each port is essential. A raw Bob word can be full except for one empty row by taking all slopes zero and demand one there. Adding just the indicated port in that row gives a positive. The output cone must therefore have at least $`16v-1`$ binary gates. Combining the two estimates proves (1).

[Finite checks](erasures.py) test all sixteen local slope and selection patterns and both slope choices on middle paths of seven lengths from three to 1,024. On a four-vertex complete source with one edge subdivided and alphabet two, all 2,097,152 row-column pairs give exactly the claimed decoded defect set. The script also checks the length-two failure. The external premises and arbitrary host routing lie outside these tests. The price and nesting are hand arguments. The proof uses HOST's construction and the earlier comparison. The added step is to separate the terminal defect from the two equality vertices and change slopes twice while saving a row. Priority is open.
