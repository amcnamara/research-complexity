# How many hard copies survive the first cuts?

**PRODUCT · candidate for circuit.** Fix the [ordered split family](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) and [comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. All local references to earlier work below are at this revision. The lower guarantee uses the three premises there. The obstruction uses the supplied host and elementary linear algebra. Priority and independent review are open.

## Result for a single product

Write $`P=16v`$, $`\ell=\log_2 P`$. Consider nonuniform deterministic separators of size $`s\le P^8`$ with $k$ actual NOT gates. Count binary AND, binary OR and unary NOT once per physical gate, including input complements and shared producers. Inputs, constants, wires, fan-out and depth are free. The graph, labelled ports, split trees, request ordering, matching and singleton charge at the first core vertex are fixed before all circuit choices. Accept above every coherent binary address row and reject below every common two-entry table word satisfying the local charge equations. Require zero error on both closures. Other answers are free.

A product uses disjoint logical blocks. Block $i$ has positives $`R_i`$ containing its all-ones word and negatives $`D_i`$. Assume every monotone binary separator for each individual block needs more than $`P^8`$ gates. One map assigns each physical port a constant or one uncomplemented logical wire. Repetition is allowed. Every all-positive completion must map into the positive closure. Any one negative with the others positive must map into the negative closure. Our forward map permits even arbitrary other words there. The upper obstruction permits different block tasks and already works with the weaker requirement.

* **Guarantee.** For every such separator, topological NOT order and $`0\le j\le k`$, one map retains $`m\ge\lfloor M/2^j\rfloor`$ blocks with one common prefix of length $j$ of actual NOT **inputs** on the entire positive product. Here $`M\ge\rho n/T_0=\Omega(P/\ell)`$ with constants below. The map can depend on the circuit and $j$. Every completion uses that same map.
* **Limit.** There is a correct $`O(P^6)`$ separator with $`k_*\le\lceil\ell\rceil-16`$ for which **every** such product with a common positive prefix satisfies

```math
 m\le\left\lfloor\frac{2^{k_*-j}-1}{b}\right\rfloor,
 \qquad b=\left\lfloor\frac{\lfloor5\ell\rfloor+1}{4}\right\rfloor .
```

Thus the uniform order is $`P/(2^j\ell)`$ up to constants and integer rounding. In particular the guarantee can be zero late in the transcript. The limit even holds for agreement just on the [selected sequence](../../../../CONTROL.md). With no agreement assumption, every nonnegative prefix score of maximum depth $J$ and positive uniform mean $W$ on that sequence satisfies

```math
 \frac{\alpha(m+1)}W\ \le\ 2^J+\frac{2^{k_*}}b ,
 \qquad 0\le J\le k_* ,
 \qquad (1)
```

where $`\alpha`$ is the sequence average or any lower bound on it. Hence when $`2^J=O(P/\ell)`$ even an after-the-fact choice of map, order of blocks, minimizing ties and weights cannot guarantee a growing factor over $`P/\ell`$ across the whole class. This includes $`J=O(\log\ell)`$. This does **not** exclude an argument conditioned on a growing saving in the proposed separator, a different selection rule or the use of long prefixes.

## The map and constants

Use the [reviewed construction and lifting inputs](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) with skeleton degree bound $`\Delta\ge3`$, expansion $h$ and packing fraction $`\rho`$. Put

```math
\begin{aligned}
q&=2^{32784},\quad L=\Delta+1,\quad A=(4L+2)q^3,\quad
 n=\lfloor v/(10A)\rfloor,\\[0pt]
\lambda&=\frac{h}{3(1+(\Delta+h)/2)},\quad
 B_P=768\lceil\log_2(4P^8+2)\rceil,\\[0pt]
T_0&=\max\{4,\lceil\log_2 n\rceil,1+\lfloor B_P/\lambda\rfloor\}.
\end{aligned}
```

At any integer $`T_0\le T\le n`$, the induced packing premise supplies $`M\ge\lceil\rho n/T\rceil`$ disjoint sets of $T$ owners in the same skeleton. Use $`T=T_0`$ for the guarantee, eventually in range. The socket graph of each set retains both cycle edges of each socket and all internal links. Its inclusive middle-third boundary is at least $`\lambda T`$ by [cycle rounding, (3)](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once).

Here is a direct **total** block on each such socket graph. At each socket $u$ give each tuple $z$ of incident $q$-ary cells one permission bit. Over $`\mathbb F_2`$ choose coefficients $`a_{u,z}`$ supported on the permitted tuples. Impose equality of the two cell sums at every edge $e=uw$ and value $r$,

```math
  \sum_{z:z_e=r} a_{u,z}=\sum_{z:z_e=r} a_{w,z},
  \qquad \sum_z a_{u_0,z}=1
```

with the last equation at one chosen reserved socket. Feasibility defines the positive set. Every socket then has odd sum by connectivity. Every coherent address row works by selecting its tuples. A column from independent $q$-entry edge tables permitting exactly those tuples of parity $`[u=u_0]`$ fails. Weight the local parities by the coefficients and sum. Cell sums cancel in pairs but the right side gives one.

For hardness, a monotone separator with $`g\le P^8`$ gates yields a full-root rectangle DAG on all address rows times all tables. At each gate take rows yielding one times tables yielding zero. Children cover at AND by the table side, at OR by the row side. A reached permission identifies a defective socket and constants give empty rectangles. A connected cone has at most $`2g+1`$ nodes including sinks by counting wires. The fixed-alphabet rational Index lifting and connected rational Tseitin degree exclusion at [the recorded release](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) require middle boundary at most $`768\lceil\log_2(2(2g+1))\rceil\le B_P`$, a contradiction. This remains true using just coherent rows and top against those columns.

**Physical installation.** Use the existing [tuple vertices and cell trees](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set). Pad omitted link labels by zero to choose one physical tuple vertex per logical tuple. Its retained cell incidences and, only at $`u_0`$, the extra unit-tree incidence all carry the same coefficient. Enable the all-zero port and enable the port with exactly those incidences one by the permission wire. There are at least two such incidences. Use even parity at the retained cell-tree interiors and at the chosen unit-tree interiors. Pin that tree's anchor edge to one at the anchor. Pin all unused incidences to zero, including all other incidences of anchors. On a retained tree a leaf edge at an unused tuple has value zero at the tuple end. Interior parity includes that edge. Each tree admits the required edge filling exactly for even leaf sum by summing and by elimination towards a root. This realizes the equations above, including the odd sum via the anchor.

No ordered match is requested by this installation. Every guest-to-core address, filler address and core address is zero. If a link joins two different packed sets, omit **both** halves and the joining edge for every value. No tuple or tree interior serves two blocks. In particular requests adjacent in one core cycle create no conflict. The physical charge stays in the core.

For every vector of permissions, all local allowed sets are affine, including the singleton from a disabled coefficient. Joint feasibility gives one host row. If even one block fails, the full affine system is inconsistent. As in [Lift2's affine projection](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md), select equations summing to $`0=1`$ by separating the right side from the column space. Summing locally gives equal slopes at the two ends of each physical edge, since each total coefficient vanishes. The local right sides sum to one. Add the physical charge vector to them and realize this even vector by edge offsets on a spanning tree of the connected host. Tables with those offsets and slopes cover every enabled port, also on shared boundaries. Only the witnesses may depend on the completion. The map costs zero gates. Unlike a generic subdivision, it uses the existing parity trees directly.

## What the first cuts can keep

Use [Lift2's halving test](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#eliminate-one-shared-not-on-half-the-blocks) on the actual circuit. Condition on the prefix already fixed on positives. Freeze all uses of the corresponding NOT outputs to its complemented bits for deciding the next input. That next test is monotone on the remaining wires with these constants. Split remaining blocks as evenly as possible. If a positive assignment on the left makes the test zero with the right at top, save that left choice. All right positives give zero. Otherwise save the right at top. All left positives give one. Both choices retain at least half rounded down. Composition gives a single projection and the asserted count, including $j=0$. Negative completions are still legal even if earlier NOT inputs disagree there.

For CERT one may instead use any compatible positive fixing that forces the successive tests on the remaining positives. For PREFIX take the resulting **same** projection and circuit. Starting at top, vary one fresh block, retaining a minimizing positive and leaving future blocks at top. With $`a_i`$ the minimum transcript and $`c_i`$ the maximum negative transcript at that step, $`a_i\lt c_i\le a_{i-1}`$. Lexicographic monotonicity follows at the first different bit. If the strict inequality failed, [the comparison at the minimum](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) would separate the block. Cut every NOT output to the complemented guess, sweep the cut producers backwards from the output with OR for guessed zero and AND for guessed one. Earlier matches pass the tail and the first mismatch decides. This costs $`(s-k)+k=s`$ or less. No shared producer is duplicated. Full agreement gives $`\alpha=1`$, $`W=2^{-j}`$, hence $`2^k\ge(m+1)2^j`$. The general guarantee by itself recovers only order $`P/\ell`$.

## A circuit limiting every projection

Use the [reviewed 32-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#count-whole-runs-of-core-cycles) and [width-four selector](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets). Each group has fixed bounded size. The ordered matching is important **here**. A run matched entirely to one owner joins it. An owner has at most two partial runs because its requests are consecutive. Each such run has at most $`32(1000\Delta+3)`$ positions. The split link trees cross owners once per cell. Counting core links and filler boundary losses as in the cited grouping gives total crossing incidences $`D\le0.0009v`$ eventually.

At physical word $x$ list all crossing strings per group extendible internally using enabled tuples. Use their binary affine hulls $`H_g(x)`$, empty for an empty list. Let $`Z(x)`$ be the set of common crossing assignments in all these hulls. A positive supplies a point. A covering column imposes one affine parity equation on each list by adding the group's equations, since every two-entry table is affine. These equations hold on the hulls and sum to a contradiction. Thus $`Z(x)`$ is empty on negatives. Write $`R(x)=\sum_g\dim H_g(x)`$ with empty contribution zero.

The selector's actual input word in binary is $`p(x)=\lfloor R(x)/4\rfloor`$. Indeed split the interval indices in the padded binary tree by the upper-half threshold. At each depth the unique active flag selects the actual comparison by an OR of ANDs. Its one complement routes the lower half. There are $`k_*=\lceil\log_2\lceil(D+1)/4\rceil\rceil\le\lceil\ell\rceil-16`$ NOTs, ordered by dependence. They select the shared start of the final computation. The reviewed monotone recursion intersects one local list with a hyperplane per call to supply each missing sign. It uses $`O(P)`$ children per level, $`O(P^3)`$ gates per internal call and $`O(P^2)`$ per leaf, with four levels and no separate charge per start. Including the shared selector the cost is $`O(P^6)\le P^8`$ eventually. No auxiliary transcript output is required.

### Hitting the positive solution sets

Fix any legal product and any step. Let $y$ be the preceding physical positive with this block at top. Every current positive has image $`x\le y`$, so $`H_g(x)\subseteq H_g(y)`$. Each inclusion costs exactly the dimension difference in additional affine equations inside the larger hull. Pull these equations back to the global crossing coordinates. They may be dependent, and different groups may use the same edge. Since $`Z(x)`$ is nonempty,

```math
 \frac{|Z(x)|}{|Z(y)|}\ge 2^{-(R(y)-R(x))}.
```

Suppose all these positives drop rank sum by at most $`d=\lfloor5\ell\rfloor`$. Draw $`(P+1)2^d`$ independent uniform points of $`Z(y)`$. Missing a particular $`Z(x)`$ has probability at most $`e^{-(P+1)}`$. There are at most $`2^P`$ physical images irrespective of the number of logical variables. Hence one fixed list hits them all.

For each listed point test membership at every group and take the AND. Each local test is a monotone function of constantly many ports, including rejection for an empty list. It can be implemented by enumerating its minimal true sets at constant cost. OR over points. This gives a deterministic monotone circuit accepting all the chosen positives and rejecting **all host negatives**. After the same wire substitution with exterior fixed it separates the block at cost $`O(P^2 2^d)=O(P^7)\le P^8`$ eventually. This contradicts the stipulated block hardness. The list was chosen for one step to contradict hardness. No list or random gate is added to the actual separator.

Thus some positive loses at least $`d+1`$ dimensions in the sum. Minimizing the actual transcript, even with arbitrary ties in its rank interval, decreases its integer by at least $`b=\lfloor(d+1)/4\rfloor`$. Repeat with the **new** exterior. No condition on the order in which blocks are chosen was used.

### Prefix capacity

A prefix of length $j$ occupies $`2^{k_*-j}`$ consecutive integers. Any such interval receives at most $`1+\lfloor(2^{k_*-j}-1)/b\rfloor`$ selected words including the initial word. This proves the common-prefix limit. Multiply these visit bounds by the respective nonnegative weights and sum. The unit terms sum to at most $`2^J W`$ and the width terms sum to at most $`2^{k_*}W/b`$. This gives (1), with overlaps fully charged.

The comparison is for blocks hard at the **specified cap**. The same hitting argument requires the competing monotone circuit to fit the block hardness threshold. A block known hard only at a smaller size requires a fresh choice of $d$. This obstruction concerns one actual correct implementation allowed by the scope. It gives no lower bound on the minimum number of NOTs beyond the existing comparison.

## Attribution

The forward ingredients are the cited Lift2 proofs. Compare [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) on disjoint OR, [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) on directed discrimination and [Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) on adaptive monotone queries. The width dependence of ordinary weight windows is explicit in [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). Sampling points to hit binary affine subspaces is classical, see [Blocking sets, minimal codes and trifferent codes, Section 3](https://arxiv.org/pdf/2301.09457#page=10). Here only the solution sets induced below one physical word need hitting. The proposed deductions are the direct total realization, and the conversion of local dimension loss into spacing on **every** projected minimizing sequence of the reviewed selector. No new sampling theorem, selector construction or external priority is claimed.
