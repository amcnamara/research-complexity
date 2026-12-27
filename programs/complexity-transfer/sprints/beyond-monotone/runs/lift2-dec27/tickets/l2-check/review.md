# Independent check of fixed gadgets on all expanding hosts

| Version | Verdict for the historical statement | External inputs |
|---|---|---|
| One address bit, two Bob cells | **Confirmed** | McGuire's fixed-alphabet lifting and rational Tseitin degree results, plus one expander minor theorem |
| Inner product on two bits per party | **Confirmed** | The same three inputs. A local restriction suffices. |

For fixed $`\Delta\ge3`$ and $`\alpha\gt0`$ the lower bound is $`2^{cv/\log_2 v}`$ physical nodes, including sinks. It applies to every sufficiently large simple undirected host on $v$ vertices with maximum degree at most $`\Delta`$, at least $`\alpha |S|`$ edges leaving every set $S$ of size at most $v/2$, and every public charge of odd total. Each party has its whole input, the domain is the full product and the answer is any one defective vertex. There is no error or distributional allowance. The constant $`c\gt0`$ and the size threshold can be chosen uniformly in the host and charge.

**Scope.** `lift2-dec27/l2-check` is linked to `l2-host`. I reviewed only [the specified historical file](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md) at `b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3`, SHA-256 `9c3ee5a894a7910b0f833e65b9131a6da3625daa4d45ea038b5321412a8e59a1`. I checked the [source comparison](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#L70-L78), [degree convention](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md#L9-L31) and [construction and recovery](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md#L38-L72) at their cited revisions, using `git show`. This gives no verdict on the current HOST work.

Before the freeze I knew the isolated statement and general background on lifting and Tseitin, with no prior exposure to this proof. I froze a test of merging histories using cut parity, plus a unit-vector restriction. The [cut test](parity.md) rules out a cheap XOR shortcut for these gadgets. It also gives a valid DAG where every node leaves both parities possible for every cut larger than twice the maximum degree. The lower bound below uses neither the existence of a cut certificate nor a tree unfolding.

## External inputs and the physical size parameter

I checked the statements and definitions in [the December 26, 2026 Lean release](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/audit.txt) at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`. I treat these as external results with a public proof artifact. The upstream axiom report includes `PCAll.lifting`, `PCAll.all_degrees` and `PCL.tseitin_polynomial_calculus`. I did not rebuild that project or establish peer review.

1. [PCAll.lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) gives a single alphabet **before** the relation, field and node count are chosen. [The direct witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) uses $`q=2\cdot32768\cdot2^{32768}=2^{32784}`$. A size $s$ [Index DAG](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) gives a [polynomial calculus](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L57-L68) derivation of one over the rationals of degree at most $`D=256\lceil\log_2(2s)\rceil`$. All literal products of subcubes with a common answer, subject to the degree cap, are admissible axioms. [The DAG and relation](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) allow arbitrary row and column sets, two lower-numbered covering children, and a single vertex name at a sink. Reverse topological numbering suffices. A unary step, if allowed, may repeat a child.
2. [PCL.tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes such a derivation at degree $D$ on a connected graph of order at least four if **every** shore containing at least one third and at most two thirds of the vertices has more than $3D$ crossing edges. Indeed its [cut](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) counts edge coordinates with odd incidence in the shore. This applies directly to the same vertex relation, without a clause pattern at the sink.
3. [Chuzhoy and Nimavat, Large Minors in Expanders, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) gives every simple guest of **vertices plus edges** at most $`\gamma v/\log_2 v`$ as a minor. Use $`\min(\alpha,1/2)`$ and $`\Delta`$ in the theorem, so $`\gamma\gt0`$ depends only on the two bounds. I use existence from the [January 29, 2019 preprint revision](https://arxiv.org/abs/1901.09349v2). Alternatively [Krivelevich, Corollary 8.3](https://www.claymath.org/wp-content/uploads/2022/03/Krivelevich-Clay-Lecture.pdf#page=19) suffices since outside neighbors number at least the crossing count divided by $`\Delta`$. Only one of these minor results is needed.

## Checking the source and the scale

I checked the [count in the companion note](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#independent-size-check) and the simplicity adjustment in the pinned review. Write $t$ for a sufficiently large multiple of six and $`\beta=1/4096`$. Superpose a fixed perfect matching on a uniform Hamilton cycle. Put $`L=\sum_{j\le\beta t}\binom tj`$. Weighting subsets by $`256^{-j}`$ gives $`\log_2 L\le (8/4096+2/256)t\lt t/100`$.

At most $`2^{t/2}L`$ shores split at most $`\beta t`$ pairs, by specifying one bit per pair and which pairs split. A fixed middle shore has at least $`3^{t/3}`$ equiprobable membership strings in random cyclic order with a marked start, by unimodality and selecting one per triple at size $t/3$. At most $2L$ strings have at most $`\beta t`$ transitions. The probability of a middle shore small on both counts is at most $`2^{1+t/2} L^2/3^{t/3}`$, which tends to zero since $`3^{25}\gt2^{39}`$. To check that the graph can be simple, contract $j$ prescribed matching edges and allow both orientations on each. The sum of the probabilities for all such subsets of size $j$ is $`\binom{t/2}j\,2^j(t-j-1)!/(t-1)!`$, tending to $1/j!$ for fixed $j$. The Bonferroni inequality through $j=3$ thus gives a limiting lower bound of $1/3$ for no repeated edge. Both requirements can hold for every sufficiently large allowed $t$.

Subdivide one edge, put the sole source charge there and call the graph $K$. Rounding the middle-shore endpoints for $t+1$ leaves between $t/3$ and $2t/3$ old vertices in each such shore. An old crossing still contributes at least one crossing. Connectivity follows from the cycle. Therefore $`3D\ge\beta t`$ for the lifted source, since otherwise the two external degree statements contradict each other. This gives $`\log_2 s\gt\beta t/768-2`$.

The [tuple construction](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md#L38-L44) has $`C=tq^3+q^2`$ centers. Count a data leaf for each tuple incidence and an extra charge leaf at each subdivision tuple, giving $3C$ leaves. The disjoint full binary trees together use at most $6C$ vertices. For each incidence and possible address, one tree links its leaves to just the tuples with that entry. Pair the two roots for the same edge and address by a link. The charge tree links its leaves to all subdivision tuples. No link adds a vertex. Each center has three incident links, and each tree vertex has degree at most three. Distinct endpoints of attachments and separate trees make the guest simple. Thus vertices plus edges cost at most $`35C/2\le35tq^3`$.

```math
t=6\left\lfloor\frac{\gamma v}{210q^3\log_2 v}\right\rfloor,\qquad
c=\frac{\beta\gamma}{107520q^3}.
```

This choice fits the budget and eventually $`t\ge\gamma v/(70q^3\log_2 v)`$. Once $`\beta t\ge3072`$, the source log bound exceeds $`\beta t/1536`$. These thresholds depend only on the fixed parameters. The very large $q$ is confined to this auxiliary source.

## Independent test of the reduction

Fix the minor and select one edge between the branch sets for each guest edge. In each branch set take a tree through the at most three attachment points. For three attachments use the common point of their three pairwise paths. Repeated attachments force that point to be the repeated vertex. For one or two attachments choose one of them. The arms, some of length zero, share no edges. This makes each guest link a path with its own host wires. No host wire needs a combination of different Bob cells.

Let $r$ be the host representative of the guest charge root. The public host mask $m$ needs incidence boundary $`\partial m=\sigma-\mathbf{1}_r`$ for host charge $`\sigma`$. Root a spanning tree at $r$ and place the sum of the desired boundary in each child subtree on the edge to its parent. Use zero off the tree. At the root the equality follows from even total boundary. Expansion ensures connectivity. This argument allows a mask on any path, including a forced bridge.

All parity calculations are in $`\mathbb F_2`$. For each host wire $f$, Bob offers $`(m_f,m_f+b_f)`$. On either incidence tree for edge $e$ and address $j$, including the root and leaf links, set $`b_f=y_{e,j}`$. Use $`b_f=1`$ on the charge tree and unused wires. Unused wires always select the first entry. Alice's row $x$ designates exactly one incident-address tuple per vertex of $K$. Let $`w_x(u)`$ be the host representative of that tuple at $u$. Alice selects the second entry on the path joining the designated tuples for each source edge and on the path from $r$ to the designated subdivision tuple. She selects the first entry elsewhere. The vertex decoder maps **every** tuple representative to its source vertex and all other names to an arbitrary fixed vertex of $K$.

I checked the defect vector by varying **one Bob cell at a time**. For every fixed row and each host vertex, both the actual defect and its predicted value are affine functions of Bob's entire table. The prediction at $`w_x(u)`$ is the defect of $u$ on the source word $`(y_{e,x_e})_e`$ and elsewhere it is zero.

* At the zero table the mask and host charge leave a unit at $r$. The enabled charge path has endpoints $r$ and the selected subdivision tuple, so only that tuple is defective.
* Change just the cell $(e,j)$. If $`x_e\ne j`$, no enabled wire has that label. Otherwise the changed wires are exactly one path between the two selected endpoint tuples. At each incidence, the enabled path uses the leaf of the unique selected tuple in the tree for $j$. Shared prefixes of alternative paths have the same cell label. The two trees join at their root link. Subdivision in the host preserves these endpoints. Only their defects toggle, exactly as in the source.

Hence the prediction holds for every column. In particular no unused vertex, unselected tuple, internal path point or charge root can become an extra legal answer. A public mask on a data wire cancels from every cell difference.

**Index verdict.** Pull back an arbitrary host solver by these two separate maps. At each physical node take the preimage of each side of its rectangle. The root remains full, and the inverse image of a union is the union of inverse images, even for overlapping or enlarged children. Every legal sink name decodes on its entire preimage. Empty rectangles may stay. The same node indices and edges work regardless of how many parents share a child. For host $G$, writing $`s_q(K)`$ and $`s_{\mathrm{Ind}}(G,\sigma)`$ for the two minima, we obtain $`s_q(K)\le s_{\mathrm{Ind}}(G,\sigma)`$.

**Inner product verdict.** Given any host inner-product solver, map address zero to $(1,0)$ and address one to $(0,1)$ independently on each edge. Keep Bob's table and the sink name unchanged. All selected values agree. The same pullback gives $`s_{\mathrm{Ind}}(G,\sigma)\le s_{\mathrm{IP}}(G,\sigma)`$. Combining the inequalities proves both claims, with each physical node counted once in each pullback.

## Verification record

[Columns.lean](Columns.lean) checks the affine extension for the actual forms of the two maps (`allColumns`) and the fixed decoder implication (`validOutput`). The first uses `propext`, `Classical.choice` and `Quot.sound`. The second uses `propext` and `Quot.sound`. The two basis hypotheses for arbitrary graphs are the hand argument above. Neither graph existence nor asymptotics are formalized here.

[columns.py](columns.py) builds the binary trees on a subdivided $`K_{3,3}`$, subdivides every guest link again, adds an unused chord and places the sole host charge at a new pendant tip. A fixed path for the correction crosses a data wire and the bridge. One integer bit per Alice row checks all vertices, labels and both gadgets on the zero and single-cell columns. These finite source alphabets test the maps. The degree theorem is invoked only at its own fixed alphabet.

| Addresses | Guest vertices + edges | Host vertices + edges | Rows | Columns tested |
|---|---|---|---|---|
| 2 | 323 + 406 | 730 + 814 | 1,024 | 21 |
| 3 | 1,136 + 1,447 | 2,584 + 2,896 | 59,049 | 31 |

Omitting the bridge mask creates an illegal extra witness on every row. Mislabeling one half of the first leaf link passes the zero test but creates a false midpoint defect on the corresponding single-cell test. It affects exactly the rows selecting that entire tuple. This distinguishes a leaf link from a root link.

Reproduce from the repository root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check
python3 -B "$d/parity.py"
python3 -B "$d/columns.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Columns.lean")
```

I also compared the pinned [companion files](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#adverse-tests-and-formal-coverage) with the checkout and replayed `host.py`, `comb.py` and `Transport.lean` successfully. Those tests use different small graphs and a chain construction. Their Lean pullback uses no axioms. Their other printed declarations use at most the three axioms above.

## Attribution and remaining test

The [four-regular benchmark](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11) is covered at the requested asymptotic scale. ChihweiLHBird's [December 24 notes, especially the entry beginning 889cae20](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) already describe related subcubic routing, charge correction and pullback. The historical argument combines a fixed alphabet with trees for incident-address tuples. I make no priority claim. The public listing was marked stale. Local program and semantic searches for Tseitin rectangle DAG lifting included an older McGuire artifact. I checked the newer release above directly. The partial academic index used S2AG CS of November 10, 2026, arXiv through December 25 and Crossref from July. Searches on arXiv 1901.09349 and its DOI found citations but no local outgoing references. No exhaustive search for later variants is implied.

**Decision for `gadget`.** I found no unsupported step after the named external inputs. Use the bound for the two stated exact relations. A linear exponent on every host would need a stronger argument than this minor budget supplies. The [separate inner-product question](https://opengoat.com/c/pnp/t/8d1167644949691498eb2871ea4c3875150b574268aa63dea3dd9df68ccc2afc) also requests finite instances. This check establishes no finite lower bound at those orders, no general width lifting and no claim about circuits with negations.
