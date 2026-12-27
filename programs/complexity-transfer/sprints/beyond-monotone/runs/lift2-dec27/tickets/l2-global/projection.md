# A shared charge tree protects the two-address lower bound against one global NOT

**GLOBAL · circuit · conditional hand proof.** Fix a simple undirected host $G$ of order $v$, maximum degree at most $\Delta$ and edge expansion at least $\alpha$, with fixed $\Delta\ge3$, $\alpha\gt0$. Use any public vertex charges of odd total. With the [sprint's ports and closures](../../../../CONTROL.md#the-promise-matters), one arbitrary shared NOT still requires

```math
C_1(G)\ \ge\ 2^{\Omega_{\alpha,\Delta}(v/\log_2 v)}.
\qquad (1)
```

The lower bound uses the two external results below. The port count is $`P=\sum_w2^{d_w}=\Theta_\Delta(v)`$. On the four-regular control with one charge this is $P=16v$, giving exponent $`\Omega_\alpha(P/\log_2 P)`$. Inputs, wires, constants, depth and fan-out are free. Each physical binary AND, binary OR and unary NOT costs one, including any negated input. The minimum ranges over all exact separators, with arbitrary redesign.

The structural claim is a **monotone projection** from two independent smaller instances to one host. A host input is a constant or one source port. The host accepts if either source is positive, regardless of the other word, and rejects if both are negative. It can behave arbitrarily in the gap. A size-preserving restriction then yields one monotone source circuit. In particular, the charge tree must work on all negative blocks *at once*. A decoder only on selected row-column pairs would leave that step open.

## The reverse region and the restriction

Write $U$ for the upward closure of the row images and $V$ for the downward closure of the column images of any one instance. They are disjoint and $0\in V$. In a one-NOT circuit let $g$ be its monotone producer, and $H\le J$ the two monotone outputs when all uses of the NOT are fixed to zero and one respectively. Thus $`F=H\lor(J\land\neg g)`$. This is a functional identity. The conversion keeps just one continuation and never charges a shared predecessor twice.

For every legal pair $a\in U$, $b\in V$, $H(b)=0$ and $J(a)=1$. If $g(a)=1$, $H$ separates the pair. If $g(b)=0$, $J$ separates it. In particular the forward disagreement $`(g(a),g(b))=(1,0)`$ admits both. In the reverse orientation $`(0,1)`$ neither need work. Across all pairs the unresolved product is exactly

```math
\{a\in U:H(a)=0\}\ \times\ \{b\in V:J(b)=1\}.
```

After the projection below apply this same analysis to the promise on two blocks. Denote the new producer and continuations by the same letters. There are two cases.

* If every $b\in V$ has $g(b,0)=0$, take $J(x,0)$. It accepts all $x\in U$ and agrees with the circuit on every negative $(b,0)$.
* Otherwise fix **one** $b\in V$ with $g(b,0)=1$. Then $g(b,y)=1$ for every $y$ by monotonicity. Take $H(b,y)$. The entire slice agrees with the original circuit and separates $U,V$ on the second block.

This is a nonuniform choice made once. It handles the full product on the retained copy, without finding a reverse port or adding a separate repair for each negative. With $B$ binary gates initially, the output uses at most $B$ binary gates including the producer. A circuit already free of NOTs simply takes the first slice. The claim concerns the smaller problem. It does not compute the original answers on the host's unpromised words.

**Iteration.** For $r=2^k$ blocks, accept if some block lies in $U$ and reject if all lie in $V$. Divide into two equal halves and take the first NOT in topological order. Its producer remains monotone. The fixed-negative case still works with later NOTs. In the other case keep $`g(x,0)\lor J(x,0)`$, where $J$ now fixes only that first NOT to one. On that slice all negatives have producer zero. A positive either uses the correct fixed value or is accepted by the added OR. Keep the producer in the same DAG. This deletes one NOT, adds at most one OR, and needs no added OR at the last deletion by the preceding argument. With $h\le k$ actual NOTs, restrict surplus blocks to zero. At most $`B+\max\{h-1,0\}`$ binary gates remain. This is Cruz's disjoint OR argument with the two promise obligations made explicit.

## Projecting the blocks

Use a simple connected cubic graph on $t$ old vertices, subdivide one edge once, and charge only the new vertex $z$. Call this source $D$. Each edge has $q\ge2$ addresses. A source port $(w,a)$ is indexed by a vertex and an incident tuple. The raw row enables the one matching tuple at each vertex. The raw column enables exactly the tuples where the selected table entries sum to the charge modulo two. Let $U,V$ now denote these source closures. Their disjointness follows by summing the parity equations. The host uses the same definitions with two addresses per edge. There are $`C=tq^3+q^2`$ ports per copy.

First build a simple subcubic guest $L$ with **binary** edge addresses. All the trees below are full binary trees with distinct leaves for their attachments. All vertices start uncharged except for one root.

1. Make a center for every $(i,w,a)$ for blocks $1\le i\le r$.
2. For every block, source edge $e=wu$ and address $j$, make one tree on each end. At the $w$ end attach by single links the centers with $a_e=j$, one per leaf. Do the same at $u$. Join the two roots by one edge. This entire connected set of wires, including the attachment links, carries the same data label $(i,e,j)$.
3. Make **one** extra tree, with $rq^2$ leaves, and attach all the centers over $z$ in all blocks, one per leaf. Its root alone has charge one. These wires, including the attachments, carry the label for the constant one.

Each center has exactly three incident wires. Per block there are $`3tq^3+2q^2`$ data leaves and $q^2$ charge leaves. The trees use at most twice their leaf count in vertices. Hence

```math
|V(L)|\le7rC,\qquad |V(L)|+|E(L)|\le(35/2)rC\le35rtq^3 .
\qquad (2)
```

A guest port is a local tuple of binary addresses. Give it the following value, using $`x_{i,w,a}`$ for a source input.

| Vertex | Enabled tuples |
|---|---|
| Center $(i,w,a)$ | Always $000$. Enable $111$ exactly when $`x_{i,w,a}=1`$. Disable every mixed tuple. |
| Tree vertex other than the charged root | Precisely the even-weight tuples. |
| Charged root | Precisely the odd-weight tuples. |

**Positive check.** Choose any block containing a row and fix its witnessing addresses. At every source edge use the path between the two matching centers through the chosen data trees and root link. Both centers agree on the address. Also use the path from the charged root to the matching center over $z$ in this block. Give address one to these paths and zero elsewhere. Every matched center sees three ones. Every other center sees three zeros, even in all unused blocks. The root sees one active edge and every other tree vertex sees zero or two. Thus the projected word contains a whole guest row. No assumption on the other inputs was used.

**Negative check.** For each block independently take tables witnessing membership in $V$. On every guest wire of data label $(i,e,j)$ put the table $`(0,b_{i,e}(j))`$. Put $(0,1)$ on charge wires. At any tree vertex all incident wires share a label, so every enabled tuple satisfies its equation. At centers $000$ always satisfies. An enabled $111$ sums the source entries, with an extra one exactly at $z$, so it too satisfies the uncharged center. This uses every enabled source port, including those outside any particular row. One guest column therefore dominates the entire projected word.

## From a minor to a projection on host ports

Suppose $L$ is a minor of $G$. Choose a connecting edge for each edge of $L$ and a tree in each branch set spanning the attachment points. For three attachments take their median in the tree, counting repeats. For two take either, and for one take that point. These representatives give a subdivision of $L$ in $G$ because the arms inside any branch set meet only at its representative, with zero-length arms permitted. Distinct guest edges use distinct first edges there. Interior vertices lie on just one path. Extra host edges will be idle.

Copy a guest port to the corresponding representative, using the first edges of the incident paths in the given local order. Force unused addresses to zero by disabling tuples where any unused edge has address one. At an interior vertex enable precisely the tuples having equal path addresses and all unused addresses zero. Elsewhere enable only the all-zero tuple. This remains a projection. A witnessing guest row lifts to the row using its chosen address throughout each path, zero elsewhere.

Transfer the guest charge to the representative of its root. The difference modulo two from the desired host charge has even total. In the connected host, pair up the differences and add the paths joining each pair modulo two. The resulting fixed edge mask $m$ has exactly the required boundary. For a witnessing guest column put its two entries on every edge of the corresponding path and put zero entries elsewhere. XOR *both* entries on host edge $f$ with $m_f$. At each enabled representative tuple the original entries satisfy the guest equation. At every other enabled tuple they cancel or vanish. The mask adds exactly the required change, including at vertices outside the subdivision. Thus every enabled host port satisfies the host equation. The XOR belongs to the column witness, costing no projected circuit gates.

This proves both inclusions with arbitrary slack in the source promises. Upward closure permits enabling unused options, and downward closure permits disabling other satisfied tuples. A claim solely for the raw images would not suffice.

## Parameters and gate inequality

* Use [Chuzhoy and Nimavat, v2, 29 January 2019, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) as an external preprint. For expansion parameter $`\min(\alpha,1/2)`$ and degree bound $\Delta$, choose $\gamma\gt0$ so every simple guest of combined size at most $`\gamma v/\log_2 v`$ is a minor. Only existence matters.
* Use McGuire's 26 December 2026 external Lean release at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`. [PCAll.lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) uses the fixed witness $`q=2\cdot32768\cdot2^{32768}=2^{32784}`$. A full [Index rectangle DAG](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) of size $s$ gives polynomial calculus degree at most $`256\lceil\log_2(2s)\rceil`$. Apply over the rationals to the relation returning any defective vertex. By [tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83), this degree must be at least $`\lceil b/3\rceil`$ on a connected source of order at least four and minimum middle-third edge boundary $b$. The cut requirement holds since $`3(\lceil b/3\rceil-1)\lt b`$. This external development was not rebuilt here.

Take $\beta=1/4096$. The [historical count](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#independent-size-check) and [simplicity argument](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md#check-of-the-pinned-argument) supply such a $D$ with $b\ge\beta t$ for every sufficiently large multiple of six $t$. Subdivision cannot lower the boundary on the old vertices, and a middle shore in the subdivided graph still contains between $t/3$ and $2t/3$ old vertices.

Choose

```math
r=2^k,\qquad
t=6\left\lfloor\frac{\gamma v}{210rq^3\log_2 v}\right\rfloor .
```

Equation (2) fits the minor budget. Assume $`v/(2^k\log_2 v)`$ exceeds a sufficiently large constant depending only on $\alpha,\Delta$. Then $`t\ge \gamma v/(70rq^3\log_2 v)`$. A host separator with $B$ binary gates and $h\le k$ NOTs supplies a monotone separator on $D$ of cost $`M\le B+\max\{h-1,0\}`$. On its raw rows and columns form the rectangle where each reachable gate is one on the row and zero on the column. The output rectangle is full. At OR a one child exists on the row, and at AND a zero child exists on the column. These two child rectangles cover the parent. A reached input port names a fixed defective vertex because the row's local tuple agrees and the column's parity fails. Constants have empty rectangles, so give them any fixed vertex label. Number the nodes in topological order and keep shared nodes once. A connected binary output cone uses at most $M+1$ distinct inputs by counting operand edges, including the direct input case. This gives $s\le2M+1$ with all sinks counted.

Consequently, for every such separator,

```math
\frac{\beta t}{3}
\le 256\left\lceil\log_2\!\left(2(2B+2\max\{h-1,0\}+1)\right)\right\rceil .
\qquad (3)
```

In particular $`\log_2(2C_k(G)+1)\gt\beta t/768-2`$. This proves (1) and gives exponent $`\Omega_{\alpha,\Delta}(v/(2^k\log_2 v))`$ in the stated range. It excludes polynomial size when $`2^k=o(v/(\log_2 v)^2)`$. Applying the large-alphabet result directly on each block avoids a second minor loss.

**Same host.** One may always OR the $`2^{|E(G)|}`$ conjunctions of the $v$ ports of a row. This computes the upward closure in $`v2^{|E(G)|}-1`$ gates. Since $`|E(G)|\le\Delta v/2`$, (1) therefore gives the conditional same-promise comparison

```math
C_0(G)+1\ \le\ (C_1(G)+1)^{O_{\alpha,\Delta}(\log_2 v)}.
```

This last redesign uses a truth table of the rows. A polynomial same-host comparison on every expander remains open here. The smaller-instance restriction itself has zero added gate cost at one NOT. The bound also applies to every fixed total extension correct on both closures. No unrestricted lower bound follows.

## Comparisons

The [earlier routing](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md) credits ChihweiLHBird for related path and charge methods. The [earlier receiver](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md) covers monotone circuits and a specified total span extension. The change here is to place one shared charge tree over independent blocks and specify **each enabled port**, giving the disjunction promise inside the original two closures.

The gate restriction is due to [Cruz, ECCC TR26-361, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/), as restated in [Thompson, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3). The live ECCC site returned a maintenance page. I checked the indexed restatement and gave the promise proof above. Compare [Kardeş v1, Lemma 2.1](https://arxiv.org/pdf/2612.00464v1#page=4) on recursive majorities and [Xie, p. 12](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=12) on a designed total span language with selectable scales. The [prior single-negation comparison](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-041346-closeout.md) reduces arbitrary adjacent deletion for total increasing functions to the final deletion on linear-size sources. Its hypothesis of a total increasing answer is absent here. We use a specific projection of the host promise and allow arbitrary behavior elsewhere. Neither priority nor independent verification is claimed.
