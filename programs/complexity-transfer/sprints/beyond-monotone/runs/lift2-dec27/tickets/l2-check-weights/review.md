# CHECK · Weighted comparisons in one parallel layer

**Pure case confirmed under the two external statements below.** With $`r=0`$, every separator in the question of size at most $`P^a`$ has $`k\ge C P/\log_2 P`$. The pure case uses one hard instance at a time and a whole projected cube on which all comparisons are constant.

**Mixed case confirmed under the same statements.** There are $`c,C\gt0`$ depending only on $`\alpha,a`$ such that

```math
r\le c\,v^{1/10}/\log_2 v\quad\Longrightarrow\quad k\ge C P/\log_2 P.
```

Here $`P=16v`$. Both conclusions hold on **every** sufficiently large simple four-regular graph of edge expansion at least $`\alpha`$ and for **every** odd-total public charge. A single arbitrary exceptional test can change on every candidate interval. The mixed case charges each exceptional test at most once along a descending chain **inside** each interval.

I checked [l2-parallel](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/evidence.md) at `903493fe28eaaf5d42519021a790070c2471d130`, the revision linked in the [supervisor report](https://github.com/amcnamara/research-complexity/blob/35338ab1d7cf78642c1c3697e93c3f23f6d0488a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-154842-hour-one.md#L74) read after freezing. [The review record](../../results/l2-check-weights.json) preserves the 16:28:48 UTC freeze and 16:33:29 pin on 27 December 2026. All ten default hashes matched. I previously checked the historical search, GLOBAL, ESCAPE and uniform HOST results. I knew the projections, path counts, earlier threshold examples, and had seen mentions of support distributions. The averaging check and finite tests here were made after reading the pinned proof.

The circuit is exact on both closures, arbitrary elsewhere, with full independent addresses and tables. All binary AND and OR gates and unary NOTs count once, including shared producers and input complements. Wires, constants and inputs are free with unrestricted depth and fan-out subject to at most one NOT per path. The $k$ specified inputs to NOTs agree on the entire cube with individual nonnegative linear comparisons using $`\ge`$, without a precision bound. The other $r$ producers are increasing by the path condition.

## The two imported statements and the hard instance

I inspected the statements at McGuire's external Lean release `1c9f5388130f439e65dc1f7cbf900ff4863ad0df` without rebuilding it. I take both as premises.

1. [PCAll.lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19), with [explicit witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L29), fixes $`q=2^{32784}`$ before choosing the length. A size $D$ [Index DAG](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) implies a rational polynomial calculus derivation of one of degree at most $`d=256\lceil\log_2(2D)\rceil`$. The [definitions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) use a full Cartesian root, binary covers permitting overlap, enlargement and reuse, and sinks naming any defective vertex.
2. [tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes this degree on a connected source of order at least four if every shore in the inclusive middle third has boundary greater than $`3d`$. The [parity cut](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) is the usual edge cut here.

I checked the [leaf input](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md#quantitative-inputs-and-scope) against the [cubic count](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#independent-size-check) and the [simplicity correction](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md#check-of-the-pinned-argument). For large multiples of six $t$, use a fixed matching and a random Hamilton cycle. With $`\beta=1/4096`$, put $`A=\sum_{j\le\beta t}\binom tj\lt2^{t/100}`$ by weighting the sum with $`256^{-j}`$. At most $`2^{t/2}A`$ sets cut few matching edges. A fixed middle set has at most $`2A`$ low-transition membership strings among at least $`3^{t/3}`$ equally likely strings. The union bound tends to zero. Inclusion-exclusion through triples of coincident edges gives simplicity probability at least $`1/3-o(1)`$. Subdividing an edge once preserves this middle-cut lower bound, since removing the new vertex from a middle shore leaves between $`t/3`$ and $`2t/3`$ original vertices.

Charge the new vertex alone. The leaf has $`e=3t/2+1`$ edges, $`e\log_2 q`$ address bits, $`eq`$ table bits and $`m=tq^3+q^2`$ ports. An $M$-gate monotone separator gives the product of the one-rows and zero-columns at each reachable node. The children cover by the row at OR and the column at AND. Each nonempty input rectangle names a defective vertex. Constants give empty rectangles. The connected cone has at most $`M+1`$ inputs and constants by wire count, giving $`D\le2M+1`$. The premises force $`\beta t\le3d`$, hence $`\log_2 D\gt\beta t/768-2`$. In particular $`M\ge2^{\gamma t}`$ for large $t$ with $`\gamma=\beta/1536`$. No general minor theorem is required.

## Can the graph support all the alternatives?

I checked the [regions argument](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/regions.md) including the total cost of discarded attachments. Write $`\Delta=4`$ and assume $`\alpha\le4`$, since larger expansion is impossible. For expansion $b$ on $n$ vertices, delete $X$ of size at most $`bn/(16\Delta)`$ and iteratively remove sets of at most half the remainder violating expansion $`b/2`$. For any prefix $Y$ of the further deletions, its initial boundary is at most $`\Delta|X|+b|Y|/2`$. Up to half the order this forces $`|Y|\le n/8`$. A first crossing ends at most at $`9n/16`$, giving a lower boundary $`7bn/16`$ against at most $`11bn/32`$. Consequently the remaining graph $H$ expands, and

```math
|Y|\le2\Delta|X|/b,\qquad e(X,H)\ge b(|X|+|Y|)-b|Y|/2\ge b|X|.
```

Here the second bound subtracts just the boundary from $Y$ to $H$. All later pruning during path selection starts anew from the same $H$.

Put $`d_0=\lceil v^{1/3}\rceil`$. The bottom-up cuts of a spanning tree in the proof give $`N=\lfloor\alpha v/(32\Delta^2d_0)\rfloor`$ disjoint connected tiles of sizes between $`d_0`$ and $`\Delta d_0`$. They fit the deletion bound with room to spare. After deleting their union $X$, mark each neighbor in $H$ once and assign it one incident tile. At least $`\alpha Nd_0/\Delta`$ marks exist. Dropping tiles with fewer than $`\alpha d_0/(2\Delta)`$ marks loses at most half this lower bound. No tile accounts for more than $`\Delta^2d_0`$ marks.

Split retained tiles into three classes, each still having linearly many marks. Even after a sufficiently small constant fraction of vertices is deleted and pruning is reapplied with $`b=\alpha/2`$, each class retains positive density. Its bounded-radius neighborhood reaches over two thirds of the remainder by geometric growth to half and then geometric shrinkage of the complement. Their common intersection supplies a bounded tree through three distinct marks, one per class. Repeating with the vertices already used deleted gives linearly many disjoint trees. Attach the three designated tile endpoints. They are distinct leaves, so their minimal connecting subtree branches at a unique vertex of $H$. Thin to pairwise nonadjacent branch vertices in the original graph at cost at most a factor five **before** assigning labels.

For $`3\le R\le v^{1/10}`$ give each tile an independent uniform region label. For a given triple of labels the count has mean $`\mu=\Theta(v/R^3)`$. Each tree shares a tile with only $`O(d_0)`$ trees, so summing covariances gives variance $`O(d_0\mu)`$. The total probability that any triple falls below half its mean is $`O(R^6 d_0/v)=O(v^{-1/15})`$.

Join same-label components by fresh paths through surviving marks as long as possible. The cumulative path vertices $D$ in $H$ satisfy

```math
|D|=O(N\log v),\qquad |D|R^3/v=O(v^{-1/30}\log v)=o(1).
```

Indeed at each merger the re-pruned graph has logarithmic diameter, and this cumulative bound keeps subsequent deletions admissible. At termination every tile with a surviving mark is in its label's unique surviving component. Tiles without such a mark have collectively lost $`\Omega(d_0)`$ marks per tile to $D$ and its final pruning, so there are $`O(|D|/d_0)`$ such tiles. Discarding their incident trees loses $`O(|D|)`$ trees. Discarding trees touching $D$ in $H$ loses at most another $`|D|`$. Even if **all** losses are on one triple, every triple retains $`\eta v/R^3`$ centers for some fixed $`\eta\gt0`$. This also ensures that each label has a surviving component.

## Allocation and the two promise witnesses

For $L$ leaves per alternative use $`R=L(1+qe)`$ connected regions. Designate $L$ special ones. Within each alternative independently permute the special labels and the ordinary leaf, edge and address labels onto their respective regions. A port requests the three incident labels, using its special label as the third at the subdividing vertex. Each unordered triple occurs at most once in an alternative. The labels identify a leaf and its incident edges, and distinct cubic vertices cannot share those three edges in a simple graph.

For $`J=\lfloor\kappa v/(Lm)\rfloor`$ alternatives, the expected demands for a triple with zero or one special label are respectively

```math
\frac{JLtq^3}{\binom{R-L}{3}},\qquad\frac{JLq^2}{L\binom{R-L}{2}}.
```

The second denominator accounts for the random assignment of the unique special label. Both are $`O(\kappa v/R^3)`$ since $`R-L=\Theta(R)`$ and $`Rq^2=O(Lm)`$. Triples with more special labels have no demand. Choose $`\kappa`$ small enough for mean demand below half capacity. Across alternatives the indicators are independent, so variance is at most the mean. Chebyshev and the union bound cost $`O(R^6/v)=o(1)`$. Allocate distinct centers globally.

At noncenters the common permitted tuples have unused edges zero and selected-edge parity one exactly at one chosen vertex per special region. The selected edges are the region trees and the attached arms. At each allocated center the first three addresses are arm addresses. Allow $0000$ always, $0001$ as optional padding and $1110$ controlled by the source port. Only one alternative has live variables.

* For all positive leaves, send address one down all three arms at each selected source tuple. Every ordinary region receives an even number, and each special region receives one. These are precisely the conditions for completion on each tree by solving towards its root. This works also for multiple arms ending at the same vertex and for even $L$.
* For any one negative leaf put the source table cells on its ordinary regions as slopes, one on its special region and zero on all other regions. The two-entry table on an edge of slope $u$ starts as $`(0,u)`$. All allowed noncenter tuples then have sum zero except for the selected vertex in this **one** special region. Other special vertices demand odd address sums but see zero slopes. At centers the mandatory and optional tuples contribute zero. At $1110$ the bad leaf contributes precisely its source defect, zero on enabled ports. All other leaves may be arbitrary. A common mask added to both table entries on each edge changes the temporary single charge to the desired odd-total charge by pairing the even difference along paths. This witness can depend on the bad leaf. The projection stays fixed.

Thus the same constant-and-wire substitution supports both closures. Nonadjacency lets all four incident addresses at each center of a chosen alternative flip together. Consistent swaps at the opposite endpoints and of the table entries preserve both witnesses. This exchanges the variable and padding positions and moves the mandatory tuple to $1111$. The rest of the fixed word can depend on the flips.

## From the weighted test to the two verdicts

I checked both forms of the pinned counting step. A test hits an interval when it is zero at the common base and one upon adding all variable ports of that alternative. For the [continuous experiment](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/thresholds.md#counting-weighted-comparisons-even-with-concentrated-weights), condition on the density $p$ in $`[0,1/2]`$. In the fixed order of decreasing paired maxima, the independent events of a maximizing padding orientation left unselected have probabilities at least $`1/4`$. Given any deficit, every hit lies in the prefix of maxima at least the deficit, and each such event in the prefix supplies an unselected pivotal padding set. The maximum of prefix length minus eight times the event count has mean at most eight. Indeed the increments are one or minus seven, and $`3(9/8)/4+(9/8)^{-7}/4\le1`$ bounds the chance of reaching level $d$ by $`(8/9)^d`$. This covers a deficit chosen after all flips and selections.

For fixed flips, differentiating the product expectation $`f(p)`$ separately at each coordinate gives expected unselected pivots $`(1-p)f'(p)`$. Averaging over the density gives at most two. The resulting bound of 24 uses no independence between the chosen prefix and the events counted in it. For the [finite experiment](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/mixed.md#a-finite-version-of-the-averaging-step), conditional on just the inserted set at a fixed time and the flips, all uninserted indices are exchangeable for the next visit. Its insertion coin is fresh. Conditioning on individual past visits as well would invalidate that exchangeability. My [separate proof](count.md) counts by the rank of the inserted set and uses a second moment for the prefix maximum. It gives 19, so the claimed 24 also suffices.

By summing expectations fix **one** outcome with at most $`24k`$ total hits. The following comparisons use $`s\lt2^{\gamma t}`$.

* **No exceptions.** Use $`L=1`$. If $`24k\lt J`$ there is an interval with no hits. Every producer is constant between the two endpoints by monotonicity. Cutting all its NOT outputs at all uses leaves a monotone separator on a whole leaf with at most $s$ binary gates, impossible. Thus $`24k\ge J`$.
* **Mixed layer.** For each interval separately, descend from the top by replacing one fresh leaf at a time with a positive row. If every positive replacement preserved the current NOT outputs, fixing them would accept all these rows. On any negative replacement the true NOT bits can only increase from their top values. The cut output is increasing in the replacement constants, so it still rejects. Other leaf words and all padding are identical on both sides. This would give the same forbidden leaf separator. Consequently one can choose a positive replacement changing at least one NOT at every step. Each physical NOT changes at most once on a descending chain. Inside this interval only the weighted tests hitting it and the $r$ exceptions can change. Summing gives $`24k+rJ\ge LJ`$. No cost is multiplied by fan-out or by the number of choices tried.

Choose $t$ by rounding $`(a+1)\log_2 P/\gamma`$ upwards to a multiple of six. Then $`s\le P^a\lt2^{\gamma t}`$ and eventually $`t\le K\log_2 v`$ for a fixed $K$. Set $`L=2r+1`$, including the pure case. Since $`R\le3qLt`$, choosing $`c\le1/(12qK)`$ leaves room for the additive one in $L$ for all sufficiently large $v$. This ensures $`R\le v^{1/10}`$. Also $`Lm=O(v^{1/10})`$ so the floor in $J$ costs at most a factor two. Thus

```math
24k\ge (L-r)J\ge LJ/2\ge\kappa v/(4m).
```

Using $`m\le2q^3K\log_2 v`$ and $`P=16v`$ gives, for example, $`C=\kappa/(3072q^3K)`$. Only the fixed expansion and size exponent affect the constants beyond the universal source parameters. No charge, gate precision or exceptional count enters them.

## Adverse cases and replication

My frozen concern was a staircase of total-weight cuts spaced densely enough to intersect every large free cube. A fixed interval of free bits spanning an entire routed model would be vulnerable. Here only the $m$ ports per leaf vary. Routing uses the same constant word in all alternatives, and optional padding is always common to the two signs. Heavy weights, shared supports, exact ties and near ties are handled without bounding any numerical gap. The [stress tests](count.md#checks-and-replay) include a failure if a test were allowed to adapt to the padding, and an arbitrary monotone producer that detects every interval. Neither defeats the mixed count.

I replayed the pinned `replay.py` and `Prefix.lean` from Git objects. Results matched 393,216 positives, 786,432 negatives, 737,280 permutation cases and 7,680 integral terms. Both printed prefix declarations used `propext` and `Quot.sound`. The independent [count checks](count.md) include four more Lean declarations. Formal coverage stops at the indicated local implications.

I also ran [stars.py](stars.py) with Python 3.14.0. It uses the complete bipartite graph with three vertices per side and one edge subdivided, with two addresses. Each of two alternatives uses the same regions, with **two direct arms at each region vertex**. Two unused fourth edges from different centers meet at a common completion vertex. The temporary unit sites lie at region roots. For the row check, each selected center supplies the sum modulo two of paths to the three roots. The program verifies the exact boundary for every source address assignment leaf by leaf and disjoint edge support between leaves of an alternative. This proves that these rows combine. For the column check one formal coefficient per table bit and one per independent charge bit represent all columns and all odd charges on each fixture. The charge at vertex zero, a center, is one plus the parity of all other charges. The program compares the physical tuple defect with the expected affine form under all four flip patterns, including full optional padding and all variables of other live leaves.

| Leaves | Host order | Shared endpoints | Individual leaf rows | Port identities |
|---|---|---|---|---|
| 1 | 312 | 156 | 2,048 | 11,136 |
| 2 | 624 | 312 | 4,096 | 44,544 |
| 3 | 936 | 468 | 6,144 | 100,224 |

These fixtures check incidence and charge transport. They establish neither expansion of an infinite family nor source hardness. Run the following from the repository root, plus the commands in [the count record](count.md#checks-and-replay).

```sh
(
set -eu
p=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets
rev=903493fe28eaaf5d42519021a790070c2471d130
python3 -B "$p/l2-check-weights/stars.py"
git show "$rev:$p/l2-parallel/replay.py" | python3 -B -
git show "$rev:$p/l2-parallel/Prefix.lean" |
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
)
```

## Scope and prior work

The [earlier conjunction restriction](https://github.com/amcnamara/research-complexity/blob/6deaff91df3926bfde60f5a72becebff2ea52d1a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) and [layer count](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md) explain why dropping one leaf at a time works. The extra factor here comes from many alternatives sharing connected regions with a bound on weighted hits. [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) uses a disjunction of disjoint copies. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives a monotone simulation on a band of Hamming weights at a width-dependent cost. The derivative calculation in the pinned proof is the [Russo–Margulis identity](https://www.cs.cmu.edu/~odonnell/boolean-analysis/lecture24.pdf#page=1).

I checked local program and public semantic matches, academic references and citations including the arXiv and DOI records for Kardeş, expander minors and earlier negation-limited circuits. The S2AG CS snapshot of 10 November 2026, July Crossref to arXiv mapping, arXiv through 25 December and selected OpenAlex updates on 26 December have gaps. Some semantic vectors were stale, recent identifiers had unresolved citation records and the direct Cruz PDF was intermittently unavailable. Priority remains open.

**Decision.** No missing implication found for either assigned lower bound under the two premises. The verdict excludes serial NOTs, general joint descriptions, global window equivalences, scattered layers and upper bounds. It leaves open sublinear counts of order $`P/\log P`$ and the corresponding stronger lower bound for unrestricted parallel producers.
