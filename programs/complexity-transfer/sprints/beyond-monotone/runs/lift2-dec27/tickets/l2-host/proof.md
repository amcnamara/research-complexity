# Two fixed gadgets on any bounded-degree edge expander

**HOST · gadget obligation.** Both bounds follow from the fixed-alphabet lifting and rational degree results in the external Lean release below, together with the general minor theorem. This reconstruction gives a direct source construction and explicit size accounting. It concerns exact rectangle DAGs. The effect of a NOT gate remains open here.

For a graph $G$ write $`\partial_G`$ for its vertex-by-edge incidence map over $`\mathbb F_2`$. A word $z$ with public charge $`\sigma`$ has defect vector $`\partial_G z+\sigma`$. A sink may name any coordinate equal to one throughout its rectangle. Denote the minimum number of physical vertices by $`S_g(G,\sigma)`$ for edge gadget $g$. Each instance uses the full product of the two private spaces, no distribution or allowed error, and arbitrary binary covering DAGs including overlaps, enlargement and reuse.

Fix $`\Delta\ge3`$ and $`\alpha\gt0`$. Let $G$ be simple undirected on $v$ vertices of maximum degree at most $`\Delta`$ with $`|\delta(U)|\ge\alpha|U|`$ for $`|U|\le v/2`$. For every odd-total $`\sigma`$ and all sufficiently large $v$,

```math
\min\{S_{\mathrm{Ind}_2}(G,\sigma),S_{\mathrm{IP}_2}(G,\sigma)\}
\ \ge\ 2^{c v/\log_2 v}.
```

Index has one address bit and a two-bit table on each edge. Inner product has two bits per party per edge. The threshold and $`c\gt0`$ depend only on $`\Delta,\alpha`$. The two input lengths are $`|E(G)|,2|E(G)|`$ and $`2|E(G)|,2|E(G)|`$ respectively. Expansion implies connectivity, so $`v-1\le |E(G)|\le\Delta v/2`$ for $`v\ge2`$.

## Source theorem and its price

Use Sam McGuire's [PCDAG release](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG), revision `1c9f5388130f439e65dc1f7cbf900ff4863ad0df` of 26 December 2026. The following are external premises. I checked the statements and common definitions, without a local rebuild or certification of review.

* [PCAll.lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) uses the witness $`q=2\cdot32768\cdot2^{32768}=2^{32784}`$ by [PCAll.all_degrees](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30). On any finite Boolean coordinates, a size $s$ [full Index DAG](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) at this fixed alphabet implies a derivation of one of degree at most $`D=256\lceil\log_2(2s)\rceil`$. Specialize to the rationals. The [calculus](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L57-L68) allows literal products for every subcube with one common answer, addition, scaling and degree-bounded multiplication by a variable.
* [PCL.tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes this derivation for the **vertex** relation on a connected graph $F$ of order $`n\ge4`$ if the minimum boundary $b$ of a shore of size in $`[n/3,2n/3]`$ exceeds $`3D`$. Indeed, [ShoreGap](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) counts edges with odd incidence in the shore, precisely the crossing edges. Connectivity excludes any proper nonempty zero cut.
* [PCL.RectDAG and PCL.Tseitin](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) use two earlier covering vertices or a common valid output. Reverse topological numbering suffices. A unary step can use the same child twice. Empty rectangles are allowed. Every counted index represents one physical vertex. The answer in both premises is a vertex alone, with no address or incident bit pattern required.

For any source charge $`\tau`$ of odd total, putting $`s=S_{\mathrm{Ind}_q}(F,\tau)`$ gives

```math
b\le 3D,\qquad
\left\lceil b/3\right\rceil\le 256\lceil\log_2(2s)\rceil
\lt 256(\log_2 s+2). \qquad (1)
```

## Two cycles give sources at all required scales

Take any multiple $t$ of six with $`t\ge48`$. Let $`m=t/2`$ and $`\beta=1/256`$. Join two disjoint $m$-cycles by a uniform random perfect matching between them. The result is simple, connected and cubic. We show some matching makes every middle shore have boundary larger than $`\beta t`$.

Fix a starting vertex and direction on each cycle. A shore with at most $`\beta t`$ crossings determines two initial membership bits and at most $`\beta t`$ transitions among the $t$ cyclic steps. Thus at most $`4L`$ shores need consideration, where

```math
L=\sum_{0\le i\le\beta t}\binom ti
\le 256^{\beta t}(1+1/256)^t\le 2^{5t/128}.
```

The binomial expansion gives the first bound, and $`\log_2(1+x)\le2x`$ for $`x\ge0`$ gives the second. For each candidate let $`a,b'`$ be the two membership counts. A small matching boundary requires $`|a-b'|\le\beta t`$. Together with $`t/3\le a+b'\le2t/3`$ this implies $`k=\min(a,m-a)\ge t/8`$. The matched image of the first subset is uniform among the $`\binom ma`$ subsets of that size. At most $L$ are within symmetric difference $`\beta t`$ of the second subset. Since $`\binom ma=\binom mk\ge 2^k`$ by choosing one point from each of $k$ disjoint pairs, the failure probability is at most

```math
4L^2 2^{-t/8}\le 4\cdot 2^{-3t/64}\lt1 .
```

Fix a successful matching. Subdivide one edge once to form $F$ and charge only the new vertex $r$. Any middle shore on $`t+1`$ vertices has between $`t/3`$ and $`2t/3`$ old vertices by integer rounding. Every old crossing still contributes at least one crossing. Thus $`b\gt\beta t`$ in (1). This calculation uses randomness only to prove existence. The source has $`3t/2+1`$ edge coordinates, each with $`\log_2 q`$ Alice bits and $q$ Bob bits.

## A routed graph with its tuples as leaves

For every vertex $u$ of $F$ put a vertex for each tuple of addresses on its incident edges. These are the $`C=tq^3+q^2`$ tuple vertices of a guest $H$. Also put one special vertex $o$ with charge one. All other guest charges are zero.

For each source edge $`e=uw`$ and cell $`j\in[q]`$, build **one** tree whose leaves are exactly the tuples at $`u,w`$ with entry $j$ at $e$. Give all its edges the label $`(e,j)`$. Build one additional tree, labelled $`\star`$, on the tuples at $r$ and the vertex $o$ as leaves. Use unrooted trees with fresh degree-three interiors. Such a tree on $`\ell\ge3`$ prescribed leaves exists by starting from a tripod and successively subdividing an edge and attaching a new leaf. Each tuple is a leaf in exactly three trees, including the extra tree for tuples at $r$. All these trees have at least three leaves. No edge joins two leaves, so fresh interiors ensure simplicity even when many leaves coincide across trees.

There are $`R=(3t/2+1)q+1`$ trees with $`3C+1`$ leaf incidences. A tree with $`\ell`$ leaves uses $`\ell-2`$ interior vertices and $`2\ell-3`$ edges by the degree sum. Thus $H$ is subcubic and

```math
\begin{aligned}
|V(H)|&=4C+2-2R, & |E(H)|&=6C+2-3R,\\[0pt]
|V(H)|+|E(H)|&=10C+4-5R\le12tq^3 . &&
\end{aligned} \qquad (2)
```

For Alice's row $x$ select the matching tuple at every source vertex. In tree $`(e,x_e)`$ enable the path between the two selected endpoint tuples. In the extra tree enable the path from $o$ to the selected tuple at $r$. Other edges are off. Only one path in each tree is used on a row. Every alternative use of a shared segment has the same Bob label. On a data tree Bob's two entries are $`(0,y_{e,j})`$, where $y$ is his full table assignment. On the extra tree they are $`(0,1)`$. Alice selects the second entry exactly on enabled edges.

Writing $`z_e=y_{e,x_e}`$, the data paths contribute $`z_e`$ at their two ends and zero everywhere else. The extra path supplies one at $o$ and at the selected tuple over $r$. In particular every unselected tuple has zero incident parity. With $`L_x`$ the coordinate injection onto selected tuples and $w$ the guest word,

```math
\partial_H w+\mathbf 1_o=L_x(\partial_F z+\mathbf 1_r). \qquad (3)
```

## Every host edge and every answer

Use Chuzhoy and Nimavat, [Large Minors in Expanders, v2, 29 January 2019, Theorem 1.1, p. 3](https://arxiv.org/pdf/1901.09349v2#page=3), as an external preprint. It uses edge expansion on the smaller shore and counts vertices **plus** edges. With $`\min(\alpha,1/2)`$ and $`\Delta`$ it gives a $`\gamma\gt0`$ depending only on those parameters such that every simple guest of combined size at most $`\gamma v/\log_2 v`$ is a minor. Absorb the logarithm base into $`\gamma`$. Only existence is used.

For a fitting $H$ fix disjoint connected branch sets and one connecting edge per guest edge. In a tree spanning each branch set, take the median of the three attachment points, counting repetitions. The three arms share only the median. In particular two repeated points force that point as median and give two zero-length arms. If all three coincide all arms are empty. For one or two attachments use one of them as center. Distinct connecting edges and disjoint arms make each host edge carry at most one guest edge. Write $J$ for injection at the centers and $P$ for copying along these paths, with zero elsewhere. Internal incidences cancel in pairs and hence $`\partial_G P=J\partial_H`$.

The vector $`d=\sigma+J\mathbf 1_o`$ has even sum. Root a spanning tree of $G$ and put on each parent edge the sum of $d$ below it, zero on nontree edges. The resulting public mask $a$ satisfies $`\partial_G a=d`$ by cancellation of subtrees, including at the root by evenness. A bridge must carry the parity on either shore, even when unused by the subdivision. The mask may also toggle a data path. From (3),

```math
\partial_G(a+Pw)+\sigma=JL_x(\partial_F z+\mathbf 1_r). \qquad (4)
```

On each physical edge $f$ let $p$ be its copied enable bit and $B$ its fixed Bob cell or the constant one for the extra tree. On unused edges set both to zero. Bob uses $`(a_f,a_f+B)`$. Alice uses $p$ for Index or the unit vector $`(1+p,p)`$ for inner product. Either edge value is $`a_f+pB`$. These are separate deterministic maps $`\phi,\psi`$ of the two private inputs. Their image lies in the full host product. No uniform search for the minor, message, coin or computational charge for the local substitutions enters rectangle size.

Fix the decoder $`\pi`$ by sending the center of **every** tuple over $u$ to $u$, and all other vertices to $r$. This is a left inverse on every selected image at once. By (4), on every input, **every** defective host name decodes correctly. Unused vertices, interiors, the special center and unselected tuples have no defect there. Without the mask even a single unused charged pendant vertex could violate this property.

At each physical node with rectangle $`A\times B'`$ use $`\phi^{-1}(A)\times\psi^{-1}(B')`$. The root remains full. Inverse image preserves inclusion and binary union, so every cover holds, even when a child extends beyond both parents. A common host answer becomes its single fixed image under $`\pi`$ on the entire sink. An impossible answer has empty pullback. Keep those empty nodes as allowed in the source definition. Every node including a sink costs one, independent of indegree or the number of traversals. Consequently **for each** gadget $g$,

```math
S_g(G,\sigma)\ \ge\ S_{\mathrm{Ind}_q}(F,\mathbf 1_r)=s,
\qquad \log_2 s\gt\beta t/768-2. \qquad (5)
```

## Uniform threshold and scope

Put $`T=\gamma v/(12q^3\log_2 v)`$ and $`t=6\lfloor T/6\rfloor`$. Take $`v\ge4`$ large enough for the minor theorem and $`T\ge2\max\{48,3072/\beta\}`$. These conditions persist as $v$ increases. Now $`T/2\le t\le T`$, (2) fits, and (5) gives

```math
\log_2 S_g(G,\sigma)\ \gt\ \frac{\beta t}{1536}
\ \ge\ \frac{\beta\gamma}{36864q^3}\frac{v}{\log_2 v}.
```

This supplies one constant and threshold simultaneously for both gadgets and all allowed charges. The huge alphabet is a constant in the proof. There is no numerical claim at moderate graph orders. No extra premise on expansion of the guest, placement of charges, disjointness of rectangles or independence of the copied cells is needed. A growing-alphabet theorem alone would leave the factor $`q^3`$ in the size budget. A theorem requiring sinks to output a forbidden pattern alone would leave the vertex-answer step open.

## Provenance

The [public benchmark](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11) asks for this scale on four-regular expanders. ChihweiLHBird's [24 December notes](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) beginning `592ca034` and `889cae20` already use a subcubic comparison graph, median paths, charge correction and a fixed output pullback for a different indexed source. I read the seven-entry snapshot generated 27 December at 04:34 UTC. It does not certify priority.

The edge-tuple construction and fixed-alphabet combination are in the [earlier startup and recovery](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md), [degree comparison](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md) and [historical review](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md). I used those records. The two-cycle source count and the tree budget above are local derivations. This is a hand proof with prior exposure. Independent review and priority for this version remain open.
