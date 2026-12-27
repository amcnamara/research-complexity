# Two-address Index and two-bit inner product on every host

**Verdict — confirmed for both versions under the external results below.** Fix an integer $\Delta\ge3$ and $\alpha\gt0$. For some $c\gt0$ and $N_0\ge2$ depending only on these bounds, every simple undirected graph on $N\ge N_0$ vertices of maximum degree at most $\Delta$ and edge expansion at least $\alpha$, with any public odd-total charge, requires at least $`2^{cN/\log_2 N}`$ physical nodes in either exact rectangle DAG. A sink need only name a vertex of wrong incident parity. The two versions use one address bit and a two-cell table per edge, or two bits **per party** per edge with inner product modulo two.

## Scope and prior exposure

I checked [the two-address passage, lines 70–78](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#L70-L78), its [degree input](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md#L9-L13) and [shore condition](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md#L29-L31) at `412e90d8004438097c85b921a4df031c72dffaf4`. All eight files in the default pin matched their digests. The [startup construction](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md#L38-L44) and [recovery](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md#L60-L72) are from `5818c8aaf823d0ac52c7f7093bc221a891c0adf4`, file SHA-256 `b7652a1bc8ca51e7aef4cf2e226fc5f3f966c51d0d620f1c33158fecb1eaa20d`. I used `git show` at those revisions. This verdict is confined to the two vertex-output statements.

**Prior exposure.** Before the 04:35:50 UTC freeze I had reviewed TRACE and SIGNED and seen a launch excerpt describing tree selection, parity and charge routing, the subdivided four-vertex example and the expander minor lead. I had also seen related commit subjects. I knew the strategy when I chose the adverse test. I had yet to see the parent proof. The [independent checks](check.md) preceded inspection of the pinned argument.

## External premises

* I used [McGuire's fixed-alphabet theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) and [connected rational degree obstruction](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83). I checked the statements and definitions in this external Lean release, without rebuilding it. The same single-vertex relation and the same polynomial calculus with all common-answer subcube axioms occur on both sides.
* I used the existence conclusion of [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3). Taking $\min(\alpha,1/2)$ gives a budget $\gamma N/\log_2 N$ for **vertices plus edges** in a simple guest, with $\gamma\gt0$ fixed by $\alpha,\Delta$. [Krivelevich, Corollary 8.3](https://www.claymath.org/wp-content/uploads/2022/03/Krivelevich-Clay-Lecture.pdf#page=19) also suffices since each outside neighbor accounts for at most $\Delta$ crossing edges. Only one minor theorem is needed. I checked their applicability and take the theorems as external.
* The startup invokes cubic expander existence. The following direct count supplies all the source properties used here.

## Check of the pinned argument

**Source and rounding.** In the notation here let $t$ be the number of vertices before subdivision, a sufficiently large multiple of six. The [matching and cycle count](check.md#independent-size-check) with $\beta=1/4096$ makes the probability of any middle cut of size at most $\beta t$ tend to zero. We can also insist on simplicity. Contracting $j$ specified matching edges and choosing their orientations gives probability $`2^j(t-j-1)!/(t-1)!`$ that all occur in the uniform cycle. Inclusion-exclusion through three terms after the constant gives

```math
\Pr[\text{no matching edge in the cycle}]
\ \ge\ \sum_{j=0}^3(-1)^j\binom{t/2}{j}\frac{2^j(t-j-1)!}{(t-1)!}
\ \longrightarrow\ 1-1+\tfrac12-\tfrac16=\tfrac13 .
```

Both properties therefore hold together for some connected simple cubic graph at every such $t$. Subdivide one edge and charge only the new vertex. Each middle shore now leaves between $t/3$ and $2t/3$ old vertices. An old crossing still contributes at least one crossing. For minimum middle boundary $b\ge\beta t$ put $d=\lceil b/3\rceil$. Then $3(d-1)\lt b$. A shore of empty boundary is empty or full, so the connected theorem excludes derivation of one in degree $d-1$. The fixed alphabet is $`q=2\cdot32768\cdot2^{32768}=2^{32784}`$, independent of $t$. A size $s$ DAG on this source must satisfy

```math
d\le256\lceil\log_2(2s)\rceil\lt256(\log_2 s+2).
```

This argument starts directly with vertex outputs. A lower bound requiring sinks to report an incident pattern would by itself be insufficient.

**Tree size and labels.** In the pinned construction there are $C=tq^3+q^2$ tuple centers. The data trees have $3tq^3+2q^2$ leaves in total. The charge tree has $q^2$ more. A full binary tree uses at most twice its leaf count in vertices, so the guest has at most $7C$ vertices. Each tuple center has three links including the extra link at a subdivision tuple. Each data root has at most two children and a root link, and each leaf has its tuple link. A one-leaf tree also fits. The separate trees, distinct leaf attachments and single links between paired roots make a simple subcubic guest. Thus vertices plus edges are at most $35C/2\le35tq^3$.

Alice selects the incident address tuple at each vertex. For an old edge $e$ with address $j$, the two selected tuples both have entry $j$. Alice chooses the second cell exactly along the path through the corresponding two trees and their root link, and likewise on the active charge path. Only one path per old edge is active on a row. Even where alternative paths share a prefix, the edge and address are fixed throughout that tree. Bob can therefore offer $(0,b_e[j])$ independently of the row. Paths for distinct old edges use disjoint wires. Each internal vertex of an active path sees its bit twice. The extra tree sends a one to the selected subdivision tuple, satisfying its charged root and implementing the old charge at that tuple. Every unselected tuple sees only zeros. Exactly the selected copies of defective old vertices are defective.

**All host outputs.** Fix one minor model of this guest $H$ in the host $G$ and one connecting edge per guest edge. Inside each branch set choose a tree joining at most three attachment points. A median gives disjoint arms except at the center, using either endpoint for two attachments. If two attachments coincide, that point can be the center and the corresponding arms have length zero. Distinct branch sets are disjoint. Each host wire then has at most one guest owner. Use $P$ for copying along these paths with zero elsewhere and $J$ for injection at the centers. Write $\sigma$ for the host charge and $\tau$ for the guest charge. Connectivity of $G$ follows from expansion. Pairing the support of $\sigma-J\tau$ and summing paths modulo two gives a public mask $m$ with that boundary, since both charges have odd total. For every guest word $z$,

```math
\partial_G(m+Pz)-\sigma=J(\partial_H z-\tau).
```

This identity holds also at unused vertices and across bridges. An uncorrected wire with value $p(x)b(y)$ becomes the entry at $p(x)$ of $(m_f,m_f\oplus b(y))$ on wire $f$, allowing constants. For inner product Alice takes the corresponding unit vector and Bob keeps the table. Both restrictions are separate maps on the two input sides. The full Cartesian domain of the host DAG contains their image, even though paths repeat cells and addresses.

Every possible defective host name now decodes by its center and tuple to a fixed old vertex. All other names have empty preimage as valid outputs, so assign them an arbitrary old vertex. Taking inverse images on each side of each rectangle preserves the full root and every binary cover with overlap and enlargement. Retain all nodes, including empty rectangles, sinks and reused children. This gives the source DAG with exactly the host node count, without assumptions on depth, distribution or uniformity.

**Quantifiers.** Choose

```math
t=6\left\lfloor\frac{\gamma N}{210q^3\log_2 N}\right\rfloor .
```

The guest fits the minor budget. For all sufficiently large $N$, $t\ge\gamma N/(70q^3\log_2 N)$ and $\log_2 s\gt\beta t/768-2\ge\beta t/1536$. Thus $c=\beta\gamma/(107520q^3)$ works for both versions simultaneously, uniformly in the host and charge.

## Verification and attribution

The [replay notes](check.md#adverse-tests-and-formal-coverage) distinguish the separate chain construction tested before disclosure from the binary trees counted above. The charged-bridge test detects an extra sink if one omits the bridge correction. Local Lean checks cover parity transport, correction, local gadget evaluation, decoding and preservation of node count under the stated path hypotheses. The graph construction and asymptotic bounds are hand arguments.

The [pinned comparison](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#L68) credits ChihweiLHBird's [earlier discussion](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) for related routing and charge arguments. Priority remains open. No other result of the parent is assessed.
