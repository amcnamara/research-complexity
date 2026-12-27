# Forcing shared negations on a single hard restriction

**SUPPORT · circuit · candidate hand proof, conditional on the source bounds below.** The two order closures admit a projection of an entire read-once AND/OR formula on independent parity-search instances. This permits first-NOT elimination even when every port affects the producer. All choices are nonuniform and exact.

## Claim

Fix $`\Delta\ge3`$ and $`0\lt\alpha\le\Delta`$. Use any simple undirected graph $G$ on $v$ vertices of maximum degree at most $`\Delta`$, with at least $`\alpha |S|`$ edges leaving every set of size at most $v/2$, and any odd-total public charge. At each vertex there is one port per tuple of incident binary addresses. A raw positive has the single matching tuple per vertex for some global address assignment. A raw negative enables just the tuples at which the corresponding entries in a global assignment of two-bit edge tables sum to the charge modulo two. Accept every word above a raw positive and reject every word below a raw negative. Both sets are nonempty and disjoint by parity. Write $`P=\sum_w 2^{d_w}`$.

Count physical binary AND and OR and unary NOT gates once, including input negations and all producers. Constants, wires, inputs, fan-out and depth are free. For constants $`c,C\gt0`$ depending only on $`\alpha,\Delta`$, any separator with at most $k$ NOT gates has size $s$ satisfying

```math
D=\frac{v}{2^k\log_2 v}\ge C
\quad\Longrightarrow\quad
s\ge 2^{cD}.\qquad (1)
```

Here $`v\ge2`$. For the four-regular control with one charged vertex, $P=16v$. Even one arbitrary shared NOT leaves $`2^{\Omega(P/\log P)}`$ gates necessary. For size at most $`P^a`$ with fixed $`a\gt0`$, necessarily $`k\ge\log_2 P-2\log_2\log_2 P-O_{\alpha,\Delta,a}(1)`$. Indeed $`P=\Theta_\Delta(v)`$, and either $`D\lt C`$ or $`cD\le a\log_2 P`$.

**Stronger forcing criterion.** Order the NOTs topologically. For each NOT, count the binary gates upstream of its input, stopping at other NOT outputs. If every such count is below the monotone leaf cost $M$ defined below, a **single** constant-and-wire substitution makes every NOT constant on the whole remaining leaf cube. It sends that leaf's two legal sets into the original legal sets. This requires no bound on the size of the final monotone computation. A shared gate may enter several tests. We never sum their prices. An unlimited additional set of NOTs with small common support is allowed by the preliminary restriction at the end.

## Two-sided promises and the first NOT

For each leaf take the same pair of sets of raw generators $A,B$ on an independent block of bits. Let $M$ be the minimum binary monotone separator size on this pair. Its closures give the same monotone minimum. For a read-once binary formula compose generator pairs by the following rules, using whole zero or one words of the indicated child length.

| Gate | Positive generators | Negative generators |
|---|---|---|
| AND | $`A_1\times A_2`$ | $`(B_1\times\{\mathbf1\})\cup(\{\mathbf1\}\times B_2)`$ |
| OR | $`(A_1\times\{\mathbf0\})\cup(\{\mathbf0\}\times A_2)`$ | $`B_1\times B_2`$ |

Take upward and downward closures at the output. At AND the closed positive condition is both children positive and the negative condition is either child negative. At OR the dual conditions hold. In particular an unused child can be an arbitrary off-promise word. Every subtree accepts its top and rejects its bottom.

Take $`T_0`$ to be a leaf and the following recursion, with $Z$ a fresh leaf. The symbols denote the preceding operations on promises.

```math
T_{j+1}=(T_j(X)\land Z)\lor T_j(Y),
\qquad L_j=2^{j+1}-1
```

where $`L_j`$ counts leaves. Suppose the host port promise receives $`T_k`$ by a positive projection, meaning that each host bit is a constant or a single uncomplemented source input bit, and legal words of each sign map to legal words of that sign. We construct this projection next.

Precompose the circuit with it. The first remaining NOT input $g$ is increasing on the full cube. At a step with $`T_{j+1}`$ remaining, test $`z\mapsto g(\mathbf1,z,\mathbf0)`$ in block order $X,Z,Y$. If that test separates the raw leaf generators its cone already uses at least $M$ binary gates. Otherwise one of the following holds.

1. For some $`z\in A`$ the test gives zero. Fix this $z$ and $`Y=\mathbf0`$. On **every** $X$ the producer stays zero by monotonicity. Each legal sign of $`T_j(X)`$ gives that same sign at the parent.
2. For some $`z\in B`$ the test gives one. Fix this $z$ and $`X=\mathbf1`$. On **every** $Y$ the producer stays one. Each legal sign of $`T_j(Y)`$ gives that same sign at the parent.

Replace the NOT by its constant at all uses. Every earlier replacement remains correct since the substitutions are nested. With spare levels just retain the first branch using any positive $z$ and zero $Y$. Thus either one tested cone costs at least $M$ or all NOTs are simultaneously fixed and the remaining circuit separates a leaf monotonically. In either case $`s\ge M`$. No gate is duplicated. This argument adapts [Kardeş, v1, Lemma 2.1 and Remark 2.2](https://arxiv.org/pdf/2612.00464v1#page=4) to partial promises. The asymmetric connective is already in that remark.

## The projection into two-address ports

Use as leaf a connected simple cubic graph on $t$ vertices with one edge subdivided once. Give the new degree-two vertex $r$ charge one, all others zero. Use $q$ addresses per edge, full $q$-bit tables, and the same raw vertex port definitions as above. Its $`m=tq^3+q^2`$ ports will each control exactly one host coordinate. The following construction works for any read-once binary AND/OR tree with $L$ such leaves.

**A subcubic guest.** Root the formula at a new source vertex of degree one, charged one. It has one edge to the top gate or leaf. Every gate has its parent edge and two child edges. All other vertices, including the following leaf gadgets, have charge zero.

* In each copy, make a center for every leaf port $i=(w,u)$, with $u$ an address tuple at $w$. For each old edge $e$ and address $h$, build two separate full binary trees, one per endpoint. Their respective leaves correspond to the centers at that endpoint with $`u_e=h`$. Link each such tree leaf to its center and join the two roots by an edge. All edges in this assembly, including the links, belong to the data for $(e,h)$.
* At $r$ build one further tree with a leaf linked to each of its centers. Its root receives the formula's incoming edge for this copy. This replaces the fixed charged root in the [earlier tuple construction](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md). A one-leaf tree may consist of a single vertex.

There are three links per center, hence $3m$ tree leaves per copy and at most $7m$ vertices per copy including centers. The formula contributes $L-1$ gates and one source. The simple guest has maximum degree three and vertices plus edges at most $`(5/2)L(7m+1)\le20Lm`$.

**Separate encodings of generators.** A positive generator specifies a subtree, active on both children at AND and one child at OR, together with raw addresses on each active leaf. A negative generator specifies both children at OR and one at AND, with raw tables on each active leaf. Fix any such witnesses independently on the two sides. Let $a$ denote Alice's activation flag on an edge and $b$ Bob's. The source edge starts with both flags one. Inactive flags stay zero below them. Use address $a$ and table $(0,b)$ on formula edges so the value is $ab$. At each gate the incoming product is the sum of the two outgoing products, even over the integers. The source receives one. Thus for any pair only one leaf has both flags set.

Inside each leaf use the following choices.

* Alice with flag zero sends address zero throughout. With flag one she selects one center per old vertex, using her old addresses. For each old edge $e$ the two selected endpoints agree on its address $h$. Use address one along the path through the two trees for $(e,h)$ between those centers. Also use one from the extra tree root to the selected center at $r$, including the final link. Use zero elsewhere.
* Bob with flag zero gives all-zero tables inside. With flag one he uses $`(0,b_e[h])`$ on **every** data edge for $(e,h)$ and $(0,1)$ throughout the extra tree and its links. This is independent of which paths Alice chose.

Every internal tree vertex sees either zero throughout or the same bit twice, including at the root with its incoming edge. A center sees the all-one address tuple exactly when its leaf is active for Alice and its tuple is selected. Otherwise it sees the all-zero tuple and has zero incident values. At the all-one tuple, Bob's incident parity is zero if his leaf is inactive. If active it is the old incident parity plus the old charge at that vertex. Thus this port is satisfied exactly when the negative generator bit at that leaf coordinate is one, including the inactive all-one block. This calculation uses the table at the specified tuple regardless of Alice's actual selection.

**Transport to the host.** Suppose this guest is a minor of a connected host. Choose one host link per guest edge. In a tree spanning each branch set join its at most three attachments to one representative by arms disjoint except there. For three use their tree median, for two either attachment, for one that attachment. A repeated attachment can be the representative, with zero-length arms there. This yields internally disjoint paths, and distinct first edges at a representative. Copy the guest address and table down each corresponding path. Give unused edges address and table zero. Pull the guest charge to the representatives, zero elsewhere. The difference from the required host charge has even total, so pair its ones by paths and sum the path indicators modulo two to obtain a public mask with that boundary. Add each mask bit to **both** entries of its host table. This changes neither addresses nor any discrepancy from the respective charges. These statements also hold on unused edges and vertices, across bridges and at internal path vertices, where a copied value occurs twice.

**A single coordinate map.** For the host representative of each tuple center designate the port with address one on all three first edges and zero on all unused incident edges. Send the corresponding source bit to that port. At every other port put a constant one if it is reached by **some** positive generator encoding, zero otherwise. These are fixed wiring choices, with no computation by the circuit.

For every positive generator its raw host word lies below the projected word. At a designated port that it reaches the matching source bit was one. For every negative generator the projected word lies below its raw host word. Indeed the local all-one calculation handles designated ports. At a constant one choose a witnessing positive generator. Against this same negative generator its reached port must be satisfied, since defects can occur only at designated ports. The witness may vary by port because Bob's table word is fixed independently. This last check covers all intermediate and unused vertices. Positive projection preserves order, giving both inclusions on the entire closed promises. Only this use of the two closures licenses the padding by constants and the recursive restrictions.

## Quantitative inputs and scope

**Large-alphabet leaf.** Use the [reviewed source calculation](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md#check-of-the-pinned-argument) for every sufficiently large multiple of six $t$. A simple connected cubic graph exists such that after subdivision every middle shore (size between one third and two thirds of the order, inclusive) has boundary at least $`\beta t`$, $`\beta=1/4096`$. Use $`q=2^{32784}`$. The external inputs are McGuire's 26 December 2026 release at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`, [PCAll.lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) with the witness in its proof, and [tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83). I take these as external preprint results, without rebuilding them.

For the full product of independent private inputs, a rectangle DAG with $R$ physical vertices, including sinks reporting any defective vertex, gives rational polynomial calculus degree at most $`256\lceil\log_2(2R)\rceil`$. The connected obstruction excludes degree $d-1$ for $`d=\lceil\beta t/3\rceil`$ since $`3(d-1)\lt\beta t`$. A monotone leaf separator gives such a DAG. For each reachable binary gate or input take the rectangle of rows giving one and columns giving zero. The root is full. At OR the row picks a one child and at AND the column picks a zero child. A reached input gives a defective vertex. Empty rectangles can be discarded and single-child steps bypassed. Sharing, overlap and enlargement are allowed. Counting operands gives at most $2M+1$ vertices including the output. Thus

```math
\beta t/3\le d\le256\lceil\log_2(2(2M+1))\rceil,
\qquad M\ge 2^{\Omega(t)}
```

for sufficiently large $t$.

**One minor for all levels.** By [Chuzhoy and Nimavat, Large Minors in Expanders, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3), use the existence of every simple guest of size at most $`\gamma v/\log_2 v`$ in vertices plus edges, where $`\gamma\gt0`$ depends only on $`\Delta`$ and $`\min(\alpha,1/2)`$. I use this external theorem only for existence. With $`L=L_k`$, take

```math
t=6\left\lfloor\frac{\gamma v}{240 L q^3\log_2 v}\right\rfloor .
```

Then $`20Lm\le40Ltq^3\le\gamma v/\log_2 v`$. Since $`2^k\le L\lt2^{k+1}`$, increasing $C$ ensures $t$ exceeds the leaf threshold and $`t\ge\gamma D/(160q^3)`$. This proves (1). The huge fixed alphabet affects the threshold. The restriction test itself uses no hardness premise apart from the monotone leaf cost.

## Pruning audit and a strict extension

Start optionally with the set $X$ of [CONTROL.md](https://github.com/amcnamara/research-complexity/blob/a2a6b660ca90a9db67585173b0baaceae44d5789/programs/complexity-transfer/sprints/beyond-monotone/CONTROL.md). Assume $`|X|\le\alpha v/(16\Delta)`$. Delete it, then repeatedly delete nonempty sets of at most half the current graph with boundary there below $`\alpha/2`$ times their order. Write $R$ for the union deleted after $X$. Its original boundary is at most $`\Delta |X|+\alpha |R|/2`$ by counting edges to $X$ separately and every surviving boundary edge at its removal step. Whenever $`|R|\le v/2`$, expansion gives $`|R|\le v/8`$. At a first crossing of half, with prior total $r$, the new total is at most $`r+(v-|X|-r)/2\le9v/16`$. Expansion of the complement would give boundary at least $`7\alpha v/16`$ while the upper bound gives at most $`11\alpha v/32`$. Thus a first crossing is impossible. The final induced graph $H$ is connected, with $`h\ge13v/16`$ vertices, degree at most $`\Delta`$ and expansion at least $`\alpha/2`$.

Each exterior component has an edge into $H$ by connectivity of $G$. Root a spanning tree there and assign edge bits from leaves up to meet the exterior charges, using the edge into $H$ last. All other edges outside the induced graph take zero. Use constant two-entry tables on fixed edges. Absorb the cut-edge bits into the charges on $H$. Their sum equals the exterior charge sum, since internal edges occur twice. Thus the adjusted charges have odd total, even when the original charged vertex was removed.

Fix any common addresses on the fixed edges. At exterior vertices Bob has every port enabled. Clamp each such block to **any** word containing Alice's selected tuple. At a surviving vertex send its $H$ port to the tuple extending by the fixed addresses and set all other ports zero. A raw positive maps above its extension and a raw negative below its extension, by the charge adjustment. These inclusions extend to the closures. It is essential that the selected tuples agree on every shared fixed edge. Two singleton blocks imposing opposite addresses on their shared edge cannot both occur above a raw positive.

Replace by constants any collection of NOTs constant on this projection of the whole $H$ cube. This includes every NOT output determined by the common support $X$, even if it depends syntactically on other NOTs. The replacement is sound by induction in gate order. Apply the formula restriction on $H$ to the remaining at most $k$ NOTs. Use the minor theorem at $`\min(\alpha/2,1/2)`$ and the leaf-size formula with $h$ in place of $v$. Since $`h/\log_2 h\ge (13/16)v/\log_2 v`$, (1) holds with adjusted constants regardless of the number replaced. The small producer criterion uses the cones after replacement and this new leaf size. For $k=0$ this also checks the opening bound using the reduced expansion.

**Strictness on the four-regular control.** Let the one NOT negate the test for at least $8v$ enabled ports. Every port is essential on the full cube, by fixing exactly $8v-1$ other ones. No exterior clamp fixing at most $3v/16$ whole blocks suffices on the unrestricted remaining cube. A binary monotone producer uses $`O(P^2)`$ gates by tracking all counts up to the threshold on successive prefixes, updating a test by OR with the AND of the next bit and the previous lower test. This is below the leaf cost eventually. The producer varies even on each legal side. Compare a raw positive with the all-one word, and the zero word with the raw negative from all-zero tables and a single charged vertex. The latter negative has $16(v-1)$ ones.

For an actual separator using both polarities, let $f$ be the monotone OR of the conjunctions of selected ports over all raw positives. Let $w$ be that high-weight negative, $p$ the conjunction of its enabled ports and $g$ the threshold. Use $`(g\land f)\lor(\neg g\land(f\lor p))`$. Since $p$ implies $g$, this computes $f$. Replacing the NOT alone by zero loses a raw positive, and replacing it by one accepts $w$. The restriction fixes it while preserving the hard leaf. This example only separates the criteria. The conclusion for arbitrary producers follows from the price dichotomy.

## Attribution and boundaries

The restriction step has direct precedents in [Kardeş, November 2026 preprint](https://arxiv.org/abs/2612.00464v1), the [matching restriction](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/shared-negation-lower-bounds-for-ordinary-bipartite-perfect-matching.md) and the [dual asymmetric composition](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/near-logarithmic-negations-for-proper-affine-sat-decision.md). The earlier [host argument](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md) supplies the data trees, path correction and hard leaf. The contribution proposed here is the projection for arbitrary read-once formulas into the **same two-address closed promise**, in one minor. It connects the two arguments without assuming a total extension computed by the given circuit.

The [earlier deletion comparison](https://github.com/amcnamara/research-complexity/blob/e10ceee89ea2b9c6fbcb4f1840b2114fda75cb2f/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-041346-closeout.md) concerns total increasing functions and arbitrary redesign. Here the residual problem changes, so the proof gives neither same-input monotone simulation nor a lower bound with unbounded negations. It requires both closures. The size loss from embedding an arbitrary guest remains. Independent review of the new projection, including all off-branch port settings, and priority are open.
