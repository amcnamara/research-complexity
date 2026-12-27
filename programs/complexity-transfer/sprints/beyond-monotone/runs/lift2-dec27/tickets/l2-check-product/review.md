# CHECK · One bit per party and one shared inversion

I reviewed the [published product proof](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/result.md) only for the two cases in [the assignment and frozen test](../../results/l2-check-product.json). Put $`u=\log_2 v`$ and write $s$ for total physical size.

| Case | Verdict under the three inputs below | How it handles the charge |
|---|---|---|
| (i) Singleton at any vertex, no girth assumption | **Confirmed**, $`s\ge2^{d v/u}`$ | Discard the first guest hit and use paths to two remaining anchors. |
| (ii) Girth at least $`u^{2/3}`$, arbitrary odd charge | **Confirmed**, $`s\ge2^{d v/u}`$ | Reconnect the unused edges at a bounded cost in lost routes. An independent Euler tour count checks the crucial probability estimate. |

In each case $`d\gt0`$ and the order threshold depend only on the fixed expansion bound $`\alpha\gt0`$. One can take the smaller constant and larger threshold for the pair. I found no missing premise within those scopes. All graphs under review are simple undirected four-regular with at least $`\alpha |S|`$ edges leaving any set $S$ of at most half the vertices.

**Review record.** I froze the adverse test and prior exposure at 17:07:42 UTC on 27 December 2026. After freezing I followed the [supervisor's hour-two reference](https://github.com/amcnamara/research-complexity/blob/578339bdb40e5d15a0ad098dca08873ae9cf084b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-164842-hour-two.md#L31) at its stated revision `af622d3210fe6348d61f30b55885674fe2e1214d`. The linked result resolves there to `551ecf0dd8e90359ac5b4b8c725d84baaed4ff23`. I used this full default pin at 17:09:22 UTC. The nine evidence files and result were byte-identical at the two revisions. All ten hashes matched.

Prior reviews covered the historical search, GLOBAL, per-row edits, uniform host, weighted parallel and total addition results. I already knew two-entry masks, monotone extraction, sparse matching and routing arguments and had seen product and girth comparisons. Before opening the proof I predicted discarding a copy to reach a spare anchor. That overlaps the pinned proof. I tested the missing table constant by cancelling equations across cuts, checked both signs of the projection, and independently counted distinct segments by [splitting an Euler tour](independent.md#counting-distinct-segments-by-an-euler-tour).

## Exact promise and costs

Each side has $`2v`$ independent bits, one per edge, on the whole Cartesian product. At a vertex a port specifies a bit on each incidence. There are $`P=16v`$ ports. For Alice the raw word picks her tuple at each vertex. Bob marks a tuple $z$ at $w$ exactly when $`\sum_{e\ni w} z_e b_e=c_w`$ over the binary field. The circuit sees only a port word. It must accept every superset of one raw row and reject every subset of one raw column. A row cannot lie below a column, since summing the equations on the shared edge addresses gives zero on the left and one on the right. The answer elsewhere is arbitrary. The deterministic circuit is exact, counts every physical binary AND, binary OR and unary NOT once including producers and input complements, and has at most one NOT. Inputs, constants, wires, fan-out and depth are free.

## External mathematical inputs for both cases

1. **Fixed Index alphabet.** I checked the 26 December 2026 external [McGuire lifting release](https://github.com/shmcg/lifting/commit/1c9f5388130f439e65dc1f7cbf900ff4863ad0df), [PCAll.lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) and [the explicit witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30). Fix $`q=2\cdot32768\cdot2^{32768}=2^{32784}`$ before source length, graph or relation. A full [Index DAG](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) of size $D$ implies a derivation of one of degree at most $`k=256\lceil\log_2(2D)\rceil`$ over the rationals in the [specified calculus](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L57-L68), including literal-product axioms on all subcubes with a common answer.
2. **Connected rational degree.** At the same release, [PCL.tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes that derivation on a connected simple graph of order $`n\ge4`$ if every shore in the inclusive middle third has more than $`3k`$ crossing edges. Indeed the [parity cut](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) counts exactly those edges and only trivial shores have empty cut. The [rectangle and relation definitions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) permit two overlapping, possibly enlarging children, arbitrary sharing and a vertex alone as the common answer. They count the full root and sinks.
3. **Expander minor existence.** [Chuzhoy and Nimavat, Large Minors in Expanders, v2, 29 January 2019, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) with degree bound four and $`\min(\alpha,1/2)`$ supplies every simple guest with vertices **plus** edges at most $`\gamma v/u`$ as a minor, for some fixed $`\gamma\gt0`$ depending only on expansion. I used only this existence statement from the preprint. All guests sent to this theorem are subcubic. Inside each disjoint branch set join the at most three chosen attachments in a tree, taking the median for three and an attachment for one or two. Repetitions give zero-length arms. This gives a subdivision, with internally disjoint paths and one use per physical edge.

I used the external statements without rebuilding the lifting project or certifying peer review. In particular odd charge makes the search total. If the minimum middle boundary is $b$, the first two inputs give

```math
b\le 3k=768\lceil\log_2(2D)\rceil\lt768(\log_2 D+2).
```

The finite source counts and local girth estimate are checked below. No packing theorem across simultaneous scales, sparse matching separation or general NOT elimination theorem is required here.

## The two common reductions

**Rival explanation.** A transfer from two Bob bits could be using a hidden constant. The term $`x_e b_e`$ vanishes at $`x_e=0`$ for every Bob choice. A charge correction on an arbitrary hard edge would fail. A second concern is that independently chosen local negative witnesses might conflict, or might require different circuit wirings for different blocks.

The [pinned map](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/product.md#a-projection-to-a-partial-conjunction) uses two vertex-disjoint blocks with edge sets $`E_1,E_2`$ and singleton anchors $`o_1,o_2`$. No induced-subgraph assumption is made. Let $`E_0`$ contain **every** remaining edge, including chords and edges between blocks. On each enabled tuple all exterior addresses must be one. For tuples respecting this, copy the local port in a block and put one outside. All other ports are zero. The map costs only wires and constants.

If both words are positive, combine the two witnessing assignments and set exterior bits to one. If word $i$ is negative, retain one witnessing Bob assignment in $`E_i`$, zero the other block, and on $`E_0`$ use a mask with boundary $`c+\mathbf1_{o_i}`$. Every enabled tuple has the same exterior contribution at its vertex. The active block supplies the singleton equation, and even an arbitrary inactive word contributes zero. This gives one host column. The mask may depend on the chosen negative block since only the port map must be fixed. For the two masks to exist, one odd-charge exterior component must contain both anchors and all other components must have even charge. The [independent cut certificate](independent.md#a-certificate-at-a-disconnected-exterior) checks necessity for this map even with a minimal inactive positive. It explains the difference between cases (i) and (ii).

**Shared inversion.** With this partial conjunction, put the second word at top. If some positive first row already makes the NOT input zero, fix that row. The producer stays zero for every second word, so feed one to every consumer. Otherwise feed zero to every consumer and vary the first word with the second still at top. This preserves all positive rows, and decreasing the cut bit preserves rejection on negative columns. With no NOT just fix top. The [independent proof](independent.md#cut-one-inversion-without-a-guard-gate) covers arbitrary producer support and all fan-out. The parent's comparison also works. Its one-bit saved value either agrees, or the actual NOT output rises from zero to one on a negative. In the latter case the producer is zero and the added AND rejects. Only one guard replaces one removed gate.

Take in the resulting monotone circuit the rectangle at each gate of rows with output one times columns with output zero. The root covers the full product. At OR the row gives a child, at AND the column does. A nonempty terminal at a port certifies the specified vertex defect on its whole rectangle. Empty terminals may have any vertex label. A connected output cone with $a$ binary gates and $l$ distinct input or constant leaves has $`2a\ge a+l-1`$. Thus the DAG costs at most $`2s+1`$ nodes including terminals even when a physical output is reused. At least one of the two block searches must admit this bound.

**Source rows and columns.** Each source edge has a full $q$-cell table on Bob's side and an independent address on Alice's. For $m$ logical edges these cost $`mq`$ and $`m\log_2 q`$ bits respectively. Use a center for every local address tuple. For each edge and address, join the centers on both ends with that address as leaves of a tree with trivalent private interiors. Each data tree carries one Bob entry on all of its physical edges. Alice selects one center per source vertex. In the tree for the actual address she puts one on the path between the two selected centers and zero elsewhere. Put a unit path from the block anchor to the selected center over the charged source vertex, in its own tree with Bob bit one. Repeat bits along each subdivision path. The maps are separate. No Bob cell depends on Alice and no internal offset is needed.

Every data path contributes only at its two endpoints. The unit path cancels the anchor charge, supplying one at the selected charged center. A nonselected tuple cannot be internal to a tree path because it is a leaf in every incident tree. Thus precisely the selected centers over source defects give block defects. The decoder sends **every** center to its source vertex, independent of the selected tuple. Pull back row and column sets by the two maps. Binary covers and the full root persist, and impossible terminals have empty pullback. No nodes split. This gives $`\log_2(2s+1)\gt b/768-2`$ with the smaller of the two resulting middle boundaries.

## (i) Singleton anywhere

I checked the [two-cycle source calculation](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#two-cycles-give-sources-at-all-required-scales). For $t$ a multiple of six at least 48, join two cycles of length $`t/2`$ by a uniform matching. Put $`\beta=1/256`$. With $`L=\sum_{j\le\beta t}\binom tj\le 2^{5t/128}`$ by binomial weighting at $`1/256`$, at most $`4L`$ sets have few enough changes on the cycles. A failing middle shore must also have shore counts within $`\beta t`$ of each other. The number chosen in the first cycle and the number omitted from it are therefore both at least $`t/8`$. Its uniform matched image has at least $`2^{t/8}`$ possibilities, of which at most $L$ fit the second set within $`\beta t`$ differences. The failure probability is at most $`4L^2 2^{-t/8}\le4\cdot2^{-3t/64}\lt1`$. Subdividing one edge and charging the new vertex preserves the bound. By rounding, removing that vertex from a middle shore leaves between $`t/3`$ and $`2t/3`$ old vertices. Each old crossing still contributes at least once.

There are $`C=tq^3+q^2`$ centers and $`R=q(3t/2+1)+1`$ trees including one extra tree joining all centers over the new degree-two vertex and a new anchor. This gives $`3C+1`$ leaf incidences. Each trivalent tree on $l$ leaves adds $`l-2`$ interiors and $`2l-3`$ edges. The resulting graph has combined size $`10C+4-5R\le12tq^3`$, is simple since no tree has a leaf-to-leaf edge, and has maximum degree three. It is connected. At a source vertex any two tuples can be joined by changing one entry at a time while preserving another entry, hence sharing a tree at each change. The original source is connected and cell trees also join across every source edge.

For the [pinned singleton construction](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/product.md#singleton-on-every-host-then-the-residual-test) take three copies. Join their degree-one anchors to three distinct new vertices forming a path, one per copy. The combined size is at most $`45tq^3`$. The choice

```math
t=6\left\lfloor\frac{\gamma v}{270q^3 u}\right\rfloor
```

fits the minor budget, tends to infinity and is at least $`\gamma v/(90q^3u)`$ eventually. Thus a subcubic subdivision is available on the actual host.

Reach this network from the prescribed charge by a path ending at its first hit. If already on the network the path is empty. A hit anywhere in a guest, including an anchor or a relay, discards that guest. Its connected subdivision gives access to the external path. A hit elsewhere already has such access and any guest may be discarded. All connectors stay external to the two retained blocks. Hence both retained anchors and the charge lie in one exterior component. The other components carry zero charge. Both masks exist, and the source gives $`b\gt t/256`$. This proves (i) without a bound on individual path lengths.

## (ii) All odd charges with the girth hypothesis

I checked the [high-girth construction](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/girth.md) in two steps. First reconnect unused edges while sacrificing a sufficiently small proportion of guest edges. Then absorb the losses before selecting the charged source vertex.

### Recover a connected spanning exterior

Write $`D_0`$ for the simple cubic input graph and $`d_0`$ for its order. Fix $`0\lt\varepsilon\lt1`$. Choose $`L\ge2`$ with $`1/(2L)\le\varepsilon/4`$. At each vertex use $L$ hubs and three incidence rings, each alternating $`L+2`$ positions with as many fillers. Supply a separate spoke from each candidate hub on each ring. Each input edge has two tracks using the two other positions at each end. Subdivide every spoke and track once. All midpoints and fillers attach to distinct vertices of one reserve cycle. There are $L$ hubs, $`6(L+2)`$ ring vertices, $`3L+3`$ midpoints and $`6L+9`$ reserve vertices per input vertex on average. Thus the enlarged simple cubic graph has combined size $`(40L+60)d_0`$. With $`a=\gamma/(4(40L+60))`$ it fits for

```math
av/u\le d_0\le4av/u.
```

Fix the subdivision first. Each edge in the enlarged graph corresponds to a physical segment. Choose independently one uniform hub per input vertex and one uniform track per input edge. Independently on each incidence ring pick one of the two arcs between the selected positions. These routes form a subdivision. Different active incidences use disjoint rings and only the intended common hub is shared by incident routes. Physical segment interiors and edges are disjoint.

All unused segments reach the reserve. In detail, the unused arc includes its endpoints and a filler even for adjacent positions. Every position interior to the used arc has an unused spoke or track to a midpoint. Each unselected hub reaches such a midpoint. Fillers and midpoints have unused reserve attachments. Consequently all representatives except possibly selected hubs are reachable. Dropping a further route makes all its segments reachable too, since each has at least one nonhub end. This last fact uses subdivision of each spoke.

Let $R$ be the fixed spanning graph after deleting every segment before any choices. Its degrees are one at representatives, two at segment interiors, four elsewhere. Every component still outside the reserve after the choices and route drops equals an entire component of $R$. Otherwise it contains a restored segment and reaches the reserve. In particular one can count fixed candidates before sampling.

Take $`K\ge12/(a\varepsilon)`$. Discard routes with any segment longer than $`Ku`$, at cost at most $`2v/(Ku)`$ since the host has $`2v`$ edges. For components still outside the reserve the following bounds suffice.

* With at least two representatives all of them must be selected hubs. At most $`Ld_0/2`$ components qualify even as candidates. Two specified hubs in one group cannot both win, and different groups cost $`1/L^2`$. Expected contribution is at most $`d_0/(2L)`$.
* At most $`v/(Ku)`$ components have more than $`Ku`$ vertices.
* Each remaining candidate has no representatives by parity and contains a cycle. Every segment meeting it must be short and selected. For $p$ prescribed distinct segments group spoke halves by input vertex, track halves by input edge and ring edges by incidence. Each nonempty group costs a factor at most one half, or is impossible. For ring groups condition first on **all** hub and track choices. Any specified ring edge belongs to exactly one of its two arcs. Arc choices remain independent. Permanently unused segments cannot contribute. Each group has size at most $`B=\max(6L,4,2(L+2))`$. Thus the probability is at most $`2^{-p/B}`$. No independence of repeated uses of a physical choice or of different components is assumed.


**Distinct segments.** The pinned first-to-last calculation works. In a small fixed component with no representatives write $`a_2,a_4`$ for the degree counts. The initial excess is $`a_4`$. A segment with $j$ interior hits adds exactly $`j-1`$ to the excess on adjoining its span between first and last hits. Indeed a span with $l$ new edges brings $`l+1-j`$ new vertices, and different segment interiors are disjoint. Adding all spans gives excess $`a_2+a_4-p`$ on order $`w\le Ku(1+p)`$.

For positive excess remove leaves and isolated vertices, retaining at least the excess. In the remaining graph with $n$ vertices and $m$ edges, start a nonreturning walk on a uniform directed edge and condition on that edge. At each of $`h=\lfloor(g-1)/2\rfloor`$ further steps choose uniformly among edges other than the reverse. The unconditional directed edge stays uniform by summing the reciprocal transition probabilities over all predecessors. Given the initial edge, two different continuations ending together would give a cycle of length at most $`2h\lt g`$. Thus the conditional entropy is at most $`\log_2 n`$. Its chain-rule value is at least $`h(m-n)/m`$ since $`j\log_2(j-1)\ge j-2`$ for $`j\ge2`$. Using $`m\le2w`$ and $`h\ge g/3`$ for $`g\ge6`$ gives an excess cap of $`6w\log_2 w/g`$. If $`p\le u^{1/4}`$, the cap is $`O_K(u^{7/12}\log u)`$, whereas the component has a cycle and the new excess is at least $`g-u^{1/4}`$. This is impossible for sufficiently large $v$.

The [independent visit count](independent.md#counting-distinct-segments-by-an-euler-tour) instead gives $`p\ge u^{1/3}/(72K)`$ for large orders. Either estimate gives $`o(v/u)`$ expected surviving small components even after summing over $v$ candidates.

Contract unused components. The connected host provides a tree joining them, costing one physical edge per component outside the reserve. Each tree edge damages at most one route. Remove those routes in their entirety. This reconnects the unused spanning graph, including every retained representative and relay. By averaging we can arrange total deletions at most

```math
\frac{3v}{Ku}+\frac{d_0}{2L}+o(v/u)\le\varepsilon d_0.
```

Indeed the first and second terms each cost at most one quarter of the allowance. All choices certify existence before the private inputs are known.

### Absorb the lost routes

The [source for every large even order](https://github.com/amcnamara/research-complexity/blob/56fc7972baa12e614ca1c629bef1fa59db01b72d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/regular.md#cubic-graph-at-the-required-order) uses a fixed perfect matching and a random Hamilton cycle on $t$ vertices. I checked the count for $`h_0=1/4096`$. For $`1\le j\le t/2`$, put $`B_j=\sum_{i\le h_0j}\binom ti`$. A candidate failing set has at most $`h_0j`$ split matching pairs. The chosen endpoints of split pairs contribute at most $`B_j`$ choices and whole pairs contribute at most $`\sqrt{\binom tj}`$, by squaring the binomial count on two halves. A marked cyclic order admits at most $`2B_j`$ binary membership strings with so few transitions. Thus failure probability at that size is at most

```math
2B_j^2/\sqrt{\binom tj}\le\space
2\left[(e/h_0)^{2h_0}(j/t)^{1/2-2h_0}\right]^j.
```

The bracket is below $`3/4`$ and tends to zero at each fixed $j$, so the sum tends to zero. Inclusion-exclusion through three specified matching edges in the Hamilton cycle gives a lower bound tending to $`1-1+1/2-1/6=1/3`$ for simplicity, by contracting the disjoint pairs with two orientations each. Therefore a suitable simple cubic source exists.

Set $`\delta=h_0/32`$, $`\varepsilon=\delta/(16q^3)`$ and take the resulting constant $a$ above. With four copies for two required blocks choose

```math
t=2\left\lfloor\frac{av}{8q^3u}\right\rfloor .
```

For large $v$, $`av/(8q^3u)\le t\le av/(4q^3u)`$. Use all $`q^3`$ tuples per source vertex and $`2q^2`$ leaves per cell tree. At this stage there is no unit tree. Every tuple belongs to three trees, so the input to the embedding is cubic of order $`d_0=4t(4q^3-3q)`$ within the allowed interval. Every lost edge belongs to a unique cell tree. Mark its logical edge, discarding **all** cells of that logical edge. At most $`\varepsilon d_0\le\delta t`$ logical edges are marked across all four copies, enough slack for two copies each with loss at most $`\delta t`$. Additional discards only enlarge the exterior.

In each retained source, if all remaining components had at most $`t/2`$ vertices, summing their original boundaries would require $`h_0t\le2\delta t`$. So there is a larger component $A$, and its outside vertices number at most $`2\delta t/h_0=t/16`$. At least $`3t/2-\delta t-3(t-|A|)\gt t`$ edges survive in it. Delete one cycle edge $`e_*`$ and charge an endpoint $r$. Connectivity persists. Each side of a middle cut in $A$ has at least $`t/6`$ vertices. To bound the original cut choose the smaller of the two sides **inside** $A$, of size at most $`t/2`$. All original edges from this side to outside $A$ were marked. Its remaining boundary is at least $`h_0t/6-\delta t-1\ge h_0t/12`$ eventually.

Keep the data trees on the surviving graph and use the intact address-zero tree for $`e_*`$ as the unit tree. It has internal vertices, one of which serves as anchor. Pad missing source coordinates by zero in the tuple selection. This selects a leaf at $r$ in the spare tree even if several coordinates are missing. The other endpoint is also a leaf there but cannot be internal to the unit path. Its data incidences remain correct. Padding is a label choice inside the block. The actual exterior addresses remain one. All block vertices are disjoint across copies, and deleting every omitted tree or route only restores exterior edges. The resulting exterior is connected, so both masks exist for **every** odd charge. This proves (ii).

## Uniform exponent, verification and limits

In (i) we have $`b\gt t/256`$ and in (ii) $`b\ge h_0t/12`$. For instance, both cases admit

```math
\log_2(2s+1)\gt c_{\ast} v/u-2,\qquad
c_{\ast}=\frac1{768}\min\left\{\frac{\gamma}{90\cdot256q^3},\frac{h_0a}{96q^3}\right\}.
```

Once the right side is positive, $`s\ge1`$, hence $`2s+1\le3s`$. Taking $`d=c_{\ast}/2`$ works once $`c_{\ast}v/u\ge 2(2+\log_2 3)`$ and the preceding thresholds hold. The alphabet, order and girth estimates impose very large thresholds. No uniform procedure for finding the embeddings is assumed.

**Verification.** I read the pinned objects with `git show` and ran the [parent replays](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/checks.md) from those bytes. The partial conjunction tests covered 6,144 word and charge cases, including 1,680 conflicts with disjunction and 36 failed exterior-zero controls. The reserve replay gave 80, 145 and 689 trials, including repeated hits on a single segment. Its small examples test reconnection. The asymptotic estimate uses the girth proof. The eight declarations in `Exterior.lean` and `Routing.lean` passed with Lean 4.19.0 at trust zero, warnings as errors. They cover the local projection, fixed components, span arithmetic, selection and the final cut estimate under hypotheses.

My [separate controls and reproduction instructions](independent.md#finite-adverse-controls) include 256 explicit cut obstructions, 6,310 tour rotations, correlated segment tests and four further [Lean implications](Product.lean). For the controls with the same two active four-cycles on the eight-vertex graph, changing the anchor locations changed feasibility from 64 odd charges to none. Returning one edge to the exterior allowed all 128. These checks do not formalize the whole proof.

**Closest comparisons.** The [earlier product argument](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md) addresses search and the spare connection. The [earlier closure descent](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) and [packing argument](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md) have two freely chosen entries on Bob's side. Here a single fixed projection works for both block choices even with the first entry prescribed zero. For extraction compare [Kardeş v1, Lemma 2.1](https://arxiv.org/pdf/2612.00464v1#page=4) on recursive majority and [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) on disjunction of copies. The latter endpoint was unavailable live. I used only the indexed comparison. The two partial block problems can differ.

[Kriesell](https://arxiv.org/abs/1101.5278) treats a fixed four-clique subdivision. The present proof restores a connected spanning complement of **edges** for a growing cubic input after bounded fractional loss. [Babu and Radhakrishnan](https://arxiv.org/pdf/1011.1058#page=2) give the entropy precedent for the Moore estimate. Neither is needed as an external hypothesis. The [public benchmark](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11) concerns rectangle lifting. Its snapshot is dated 04:34 UTC on 27 December and does not determine priority. The [prior attribution](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#attribution-and-verification) credits ChihweiLHBird for related routing and charge corrections.

I compared the program and historical indexes, semantic records, primary statements and both citation directions for arXiv 1901.09349, 1101.5278, 1011.1058 and 2612.00464, including DOI probes 10.48550/arXiv.1901.09349, 10.1002/jgt.22247 and 10.1007/s003730200002. Coverage includes S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv through July and arXiv through 25 December with selected updates. Outgoing references were often empty, some identifiers unresolved and edition coverage incomplete. Priority is open.

**Boundary of the decision.** The two verdicts cover the one-NOT statements only. Short cycles can invalidate the distinct-segment count. A disconnected exterior can fail the projection while another circuit argument remains possible. The question for unrestricted odd charges without the girth hypothesis is therefore separate. This review gives no verdict on the ternary comparison, exceptional-vertex extension, simultaneous chosen family or general path counts, and no unrestricted circuit conclusion.
