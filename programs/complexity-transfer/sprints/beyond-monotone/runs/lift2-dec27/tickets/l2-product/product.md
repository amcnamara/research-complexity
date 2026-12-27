# One-bit products with a shared NOT

**HOST · circuit · conditional hand proof.** Fix positive edge expansion and a fixed degree bound. For a host $`G=(V,E)`$ of order $v$, fix any singleton charge. For all sufficiently large $v$, every exact separator with at most one NOT, even a globally shared one, needs

```math
s\ \ge\ 2^{\Omega(v/\log_2 v)}. \qquad (1)
```

The same proof works for every odd charge satisfying the residual condition below. On the [previously chosen four-regular family](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) we get the stronger simultaneous result for **all** odd charges and all NOT budgets. That family can be fixed before the charges and budgets. The corresponding all-charge claim for **arbitrary** four-regular expanders is separate.

## Exact model

All sums of edge values are modulo two. For each incidence tuple $`t\in\{0,1\}^{E(w)}`$ there is a port at $w$. Alice holds one bit $`x_e`$ per edge. Her raw vector has just the matching tuple at each vertex. Bob holds one bit $`b_e`$ per edge. His raw vector at $`(w,t)`$ is the indicator of

```math
\sum_{e\ni w} t_e b_e=\sigma_w.
```

Accept all words above any raw Alice vector and reject all words below any raw Bob vector. Otherwise the output is free. The public charge $`\sigma`$ has odd sum, so a matched raw pair has some positive-to-negative difference. Such a port names a vertex whose equation fails on the products $`x_e b_e`$. In degree four the private lengths are $`2v`$ each, the edge count $`2v`$ and the port count $`P=16v`$. Count every physical binary AND or OR and every unary NOT once, including input negations. Constants, inputs and wires are free. Reuse and depth are unrestricted. There are no coins and no errors.

## A projection to a partial conjunction

Take vertex-disjoint subgraphs $`H_i=(V_i,E_i)`$ with designated vertices $`o_i`$. They need not be induced. Each block is the same closed product problem on $`H_i`$ at charge $`\mathbf 1_{o_i}`$. Let

```math
E_0=E\setminus\bigcup_i E_i.
```

Assume that for each $i$ there is an edge mask $`m_i`$ supported on $`E_0`$ with $`\partial m_i=\sigma+\mathbf 1_{o_i}`$, where $`\partial`$ is the vertex incidence map. Equivalently the spanning graph $`(V,E_0)`$ has exactly one odd-charge component and that component contains **every** $`o_i`$. Necessity follows by summing in components. For sufficiency pair up the ones of the difference inside each component and add paths. Different active choices can use different masks. They need never work simultaneously on Bob's side.

Use this **one fixed** map from a list of arbitrary block words to the host port cube.

* At every port whose tuple fails to put **one on every incident edge of $`E_0`$**, output zero.
* At a remaining port at $`w\in V_i`$, copy the block port restricted to $`E_i`$.
* At a remaining port off all blocks, output one.

This costs no gates. It preserves the following two entire sets.

1. If **all** blocks are positive, choose a witnessing row in each independently. Extend the rows by one on $`E_0`$. The raw host row is below the projected word. This uses the upward closure, including when the blocks contain extra ports.
2. If **some** block $i$ is negative, take its witnessing Bob bits there. Put zero on every other block and $`m_i`$ on $`E_0`$. Every enabled host tuple sees the fixed exterior contribution $`\partial m_i`$. At the active block it therefore suffices to satisfy the singleton charge, true on every present port by the witness. At every other vertex it suffices to contribute zero, true even when **all** other block words are arbitrary. Thus the projected word is below the raw host column.

The map is monotone, with one copy per permitted local tuple. In particular it gives a partial AND, including inputs with one negative block and all other blocks positive. Those inputs preclude the analogous partial OR guarantee for this map. The [two-address comparison](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) could impose a mask at both table entries. Here $`0\cdot b=0`$ precludes this even on one wire. Setting the address to one on $`E_0`$ is what permits a nonzero mask. No variable data edge ever receives an offset.

## Extract one monotone block at physical cost

Let $k$ be the actual number of NOTs in the output cone and $s$ the total gate count. One may use $`Q=2^k`$ blocks. More sharply use $Q$ equal to one plus the number of nonempty directed paths in the graph of consecutive NOTs, singletons included. Use one arc $`j\to i`$ for reachability from NOT $j$ to NOT $i$ through wires and binary gates with no intervening NOT. Then $`1\le Q\le2^k`$. The following argument uses the [saved-row comparison](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md) and [path count](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md).

On an increasing input chain, the word of NOT outputs in topological order weakly decreases lexicographically. At a first change the producer is monotone in the inputs with all earlier NOT outputs fixed. The fall count $`f_i`$ for gate $i$ satisfies $`f_i\le 1+\sum_{j\to i}f_j`$, since between consecutive falls it must rise and its monotone producer must see a direct predecessor fall. These intervening intervals are disjoint for fixed $i$. Equality in the recursion counts paths ending at $i$. Thus the word changes at most $`Q-1`$ times.

Substitute the projection into the separator, keeping the same shared circuit. Start at all ones **in block space**. At each step consider varying just one fresh block, leaving saved positive rows fixed and other fresh blocks at all ones. If some raw positive row changes the NOT word, save it and continue. The sequence descends. Reversing it bounds failed steps by $`Q-1`$. At some block every positive row has the saved NOT word $a$, and every raw negative column has word lexicographically at least $a$, since either replacement only lowers the current word. By the projection the true outputs are one and zero respectively.

Cut every use of each NOT to its saved bit. Keep its cut input $`p_j`$. Starting with the cut output as tail and working backwards, OR $`p_j`$ into the tail when $`a_j=1`$ and AND it in when $`a_j=0`$. At matching positions before the first mismatch these guards pass the tail unchanged. On equality the true output is recovered. A first mismatch with a lexicographically larger actual word forces zero. This gives a monotone separator of the raw block images at cost at most $`(s-k)+k=s`$, even for shared producers.

Associate to a gate or input the rectangle of block rows on which it is one times block columns on which it is zero. At an OR a left one comes from a child, and at an AND a right zero comes from a child, so children cover each parent. The root is full. Constants give empty rectangles, and every nonempty input rectangle gives a common defective vertex. Discard empty parts and repeat a child if necessary. Counting wires in the reachable cone of $g$ binary gates gives at most $`g+1`$ distinct input and constant nodes. Thus, writing $`D_i`$ for the full-product minimum number of physical rectangle DAG nodes including sinks for the singleton product search on $`H_i`$,

```math
2s+1\ \ge\ \min_{1\le i\le Q}D_i. \qquad (2)
```

For a single NOT this uses just two blocks. In particular a first positive that flips the NOT forces every negative of the second block, with that positive saved, to stay on the new side. No bound on the support of the producer is used.

## Hard singleton blocks

Use the [fixed-alphabet source](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#source-theorem-and-its-price). At $`q=2^{32784}`$, the external [lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) with [this witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and [connected rational degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) imply the following. On a connected simple source of order at least four, with odd charge and minimum middle boundary $b$ over shores between one and two thirds, an Index rectangle DAG with $D$ nodes has $`\log_2 D\gt b/768-2`$. At each source edge Alice supplies an independent address in $`[q]`$ and Bob an unrestricted $q$-bit table. [The definitions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) allow a vertex alone as answer and arbitrary overlapping binary covers, enlargement and reuse.

Recall [the two cycles and tuple trees](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#two-cycles-give-sources-at-all-required-scales). For every multiple $t$ of six at least 48 the earlier counting argument gives a connected simple cubic graph on $t$ vertices with each middle boundary above $`t/256`$. Subdivide one edge once. The middle bound survives by rounding and we charge the new degree-two vertex. This costs $`(3t/2+1)\log_2 q`$ private address bits and $`(3t/2+1)q`$ private table bits.

Build the subcubic guest with one center per incident address tuple and one anchor $o$. Each source edge and address has a trivalent tree on the centers at both ends with that entry. An extra tree has as leaves the anchor and all centers of the charged source vertex. The trees have fresh interiors and meet only at leaves. For $`C=tq^3+q^2`$ centers and $`R=q(3t/2+1)+1`$ trees, there are $`3C+1`$ leaf incidences. This gives $`4C+2-2R`$ vertices and $`6C+2-3R`$ edges, combined at most $`12tq^3`$. The anchor has degree one.

For **any subdivision** of this guest, use singleton block charge at the anchor. Select the center matching Alice's addresses at each source vertex. In each chosen cell tree she puts one along the path between its two selected centers. In the extra tree she puts one from the anchor to the selected charged center. Other addresses are zero. Bob uses the relevant table bit on every edge of each cell tree and one on the extra tree, independently of Alice. Copy both bits along subdivisions. These are one-bit products without any mask. Internal path contributions cancel. The extra path cancels the anchor charge and delivers a unit at the selected charged center. Defects occur precisely at selected centers of defective source vertices. Pull rectangles back by the separate maps and decode centers to source vertices, with arbitrary outputs on empty pullbacks. There is no splitting of physical nodes. This proves for each such block

```math
\log_2 D_i\gt t/(256\cdot768)-2. \qquad (3)
```

## Singleton on every host, then the residual test

First let $`\sigma=\mathbf 1_r`$ anywhere on the given expander $G$. Set $`m=Q+1`$. Form a subcubic graph consisting of $m$ copies of the guest and an external path on $m$ new vertices. Join each path vertex once to the anchor of its own guest. This adds $m$ vertices and $`2m-1`$ edges. Its combined size is at most $`15mtq^3`$.

Use [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) with the fixed degree bound and the smaller of the expansion bound and $`1/2`$. Write its combined vertex and edge budget as $`\gamma v/\log_2 v`$. Take

```math
t=6\left\lfloor\frac{\gamma v}{90m q^3\log_2 v}\right\rfloor.
```

Whenever $`v/(Q\log_2 v)`$ is above a sufficiently large fixed constant this fits with $`t\ge48`$. A minor of this subcubic graph yields a subdivision. In each branch set take a spanning tree and the median of its at most three attachment points, counting repeats and using one attachment for degree at most two. The arms meet only at the representative, including zero arms for repeated attachments. Distinct guest edges use distinct connecting edges. This accounts for the entire routed network within the physical host.

Follow a path from $r$ up to its first hit on the subdivision, possibly at $r$. If the hit belongs to a guest copy, discard that copy and use a path through it to its attachment. Otherwise discard any one copy. Keep the $Q$ surviving guest subdivisions as blocks, **excluding** every connecting path edge. In the graph of all remaining edges $`E_0`$ the vertex $r$ reaches the external path and all retained anchors. A hit at an anchor counts as a hit in its guest. The discarded vertices and edges are ordinary exterior resources. The projection now applies with masks equal to paths from $r$ to each active anchor. By (2) and (3),

```math
\log_2(2s+1)=\Omega\!\left(\frac{v}{Q\log_2 v}\right). \qquad (4)
```

This proves (1) for a singleton. It applies even on high-girth hosts, retaining the logarithm in (4).

Now take any odd $`\sigma`$. Suppose some $`F\subseteq E`$ has $`\partial F=\sigma+\mathbf 1_r`$ and $`G-F`$ contains a subgraph on at least $`\eta v`$ vertices with edge expansion at least $`\beta`$, for fixed $`\eta,\beta\gt0`$. This is the [one-defect residual test](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#the-construction-with-one-residual-defect). Apply the minor theorem inside that subgraph, decreasing $`\gamma`$ accordingly. It is enough that the **whole** host is connected. The first-hit path from $r$ may use $F$, as no retained block edge lies in $F$. For each active choice use $F$ added modulo two to the path to its anchor. The support still lies in $`E_0`$, which proves (4) with constants also depending on $`\eta,\beta`$. This step differs from a single search reduction because **all** inactive blocks must also admit arbitrary ports on the projected negative side.

At small ratios use the all-ones tuple at each vertex. The all-ones Alice assignment gives a positive. For a specified vertex $w$, put on Bob's edges a solution of $`\partial b=\sigma+\mathbf 1_w`$, available by connectivity. Deleting just that one port at $w$ from the positive gives a word below Bob. Thus at least $v$ input bits are essential. A connected output cone with unary and binary gates needs at least $`v-1`$ binary gates to read them. This gives the uniform version $`\log_2(2s+1)=\Omega(\log_2 v+v/(Q\log_2 v))`$ under the residual test even when the minor size formula is too small. We have used only one tuple per vertex for this last argument.

## One sequence before all charges and budgets

Take exactly the [simultaneous host construction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge) at each sufficiently large order $v$, now allowing **any** odd charge. Recall its premises and costs.

* The [earlier packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) with [independent graph review](https://github.com/amcnamara/research-complexity/blob/c2a5bfcca1f325c07d34d3f9f41666a967d1a2d7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-packings/review.md) gives one bounded-degree skeleton of order $`n=\Theta(v)`$ with pairwise disjoint induced expanders of each chosen order $`\lceil\log_2 n\rceil\le t\le n`$, covering at least $`\rho n`$ vertices at that order. Different orders can overlap.
* The [cycle split, ambient tuples and trees](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) are built only once. For a set of $t$ skeleton vertices, the source consists of their full socket cycles and internal links. Its middle boundary is at least $`\lambda t`$ with fixed $`\lambda\gt0`$. The set of guest vertices contains every tuple of these sockets, the anchors and unit trees of these cycles and the cell trees of **internal** edges only. Degrees stay at most three. It is connected since two cycle coordinates survive at each socket. A missing address coordinate of a tuple is padded by zero **in the source selection**, independently of the address one used outside the block in the projection.
* Use as $`E_i`$ exactly those block tree edges. With block charge at one of its unit anchors the [simulation](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#simulate-each-source-under-every-adjusted-odd-charge) has **zero** internal mask. Bob uses one bit per cell wire, equal to its table entry, and one throughout unit trees. Only the chosen unit tree has an enabled path. Thus the same product identity yields $`\log_2 D_i\gt\lambda t/768-2`$.
* The enlargement to order $v$ uses an expanding cubic core and one request per missing incidence at each noncore vertex. Every noncore vertex has at least one such edge. The entire core and **all** these attachments lie in $`E_0`$. Hence $`(V,E_0)`$ is connected for every chosen packing. All charge corrections, including for charges on the active tuples themselves, are possible there. The final graph has $`2v`$ physical edges, private lengths $`2v`$ each and $`16v`$ ports. Neither the graph nor the port order depends on the charge, the circuit or the negation budget.

Take $`t=\lfloor\rho n/Q\rfloor`$. If $`t\ge\lceil\log_2 n\rceil`$ there are at least $Q$ blocks and (2) applies. Otherwise $`v/Q=O(\log v)`$ and essential all-ones ports suffice. Thus on this family simultaneously in the charge and the circuit,

```math
\log_2(2s+1)=\Omega(\log_2 v+v/Q)
\quad\text{and hence}\quad
\log_2(2C_k+1)=\Omega(\log_2 v+v/2^k). \qquad (5)
```

Here $`C_k`$ is the minimum under a cap of $k$ NOTs. For size $`s\le P^a`$ and NOT depth at most $`d\ge1`$, fixed $`a,d`$, this gives $`k=\Omega_{a,d}((P/\log_2 P)^{1/d})`$ since a directed path chooses at most one NOT from each layer and $`Q\le(1+k/d)^d`$. This construction contains short cycles. The earlier graph review and [two-address results](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/result.md) provide no independent verdict on this change of gadget or on (1)–(5).
