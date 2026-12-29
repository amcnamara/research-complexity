# One law for two independently balanced cuts

**Confirmed for both assigned assertions under the three stated premises.** Write $`E=\{A=1,B=0\}`$. At each sufficiently large order one law $`\mu`$ on $X$ and one set of $`\Theta(P)`$ raw ports work for all the allowed choices. There are fixed $`c,\epsilon\gt0`$ such that

```math
 \Pr_\mu[E,\ (D_A,D_B)=r]\le 2^{-cP}
```

for every joint record. If $`\Pr_\mu[E]\ge 2^{-cP/2}`$, one of the two members has conditional Shannon entropy at least $`cP/4`$ bits in its record on $E$ **at every balanced cut**. The choice of member can precede the choice of cuts.

**Scope.** I checked [the two-cut argument](https://github.com/amcnamara/research-complexity/blob/8d8a750226817b69b0b768512032ad8463870270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries/game.md#quantified-consequence) of `l3-boundary-queries` at `8d8a750226817b69b0b768512032ad8463870270`. The default pin matches 19 files and the [result](https://github.com/amcnamara/research-complexity/blob/8d8a750226817b69b0b768512032ad8463870270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-boundary-queries.json). Only the joint atom and entropy statements are under review. The [overview](https://github.com/amcnamara/research-complexity/blob/8d8a750226817b69b0b768512032ad8463870270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries/decision.md#decision-and-scale) mentions polynomial banks. The proof below checks the exponential bounds in the assignment and in `game.md`.

I had reviewed sharing, bands, projections, proof reads, residual replay, recoding and sparse controls and seen related summaries, index matches and part of a communication argument. My frozen test challenged incompatible cut orientations, omitted values varying away from their guaranteed side, and the quantifier over entropy witnesses. I found a direct check by tracing both possible crosses and a second sampling argument using a fixed number of paths.

Keep the [labelled ordered split host](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), including constants, split trees, requests, matching and first-core singleton charge, with $`P=16v`$. Write $`X=U\cap Z`$ and $`Y=V\cap Z`$ for the upward closure of coherent binary address rows and the downward closure of common two-entry table words satisfying the charge parities, respectively, restricted to the [regional condition](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#two-outputs-for-the-whole-list) $`Z=\{F_-=0,F_+=1\}`$. Use increasing $A,B$ with $`B\le A`$ everywhere and $`A=B`$ on $Y$. The proof of uniqueness uses the exclusion of $E$ on $Y$.

Each implementation is a deterministic nonuniform DAG of arbitrary size with one input vertex per raw port. Count binary AND and OR and unary NOT gates including complements and shared producers once. Inputs, constants, wires, depth and fan-out are free. Record distinct crossing sources in both directions once per cut, including raw bypasses. Per cut allow at most $`2^{\epsilon P}`$ fixed positive circuits on raw ports of binary size at most $`2^{\epsilon P}`$ each to omit their final bits if they accept all $X$ or reject all $Y$. Other crossing sources inside them stay recorded and gate charges remain intact. The implementations may share gates. Choose their cuts independently, with each side holding between $`4/9`$ and $`5/9`$ of the marked vertices. All cuts and omissions are fixed before sampling.

## Where the two crossed words lie

**Geometry before either cut.** With skeleton order $`n=\Theta(P)`$ and packing fraction $`\rho`$, take $`T=\lfloor\rho n/3\rfloor`$. The packing covers at least $`\rho n`$ owners at this admissible scale, enough for three disjoint connected induced expanding sets. Use the [physical pieces](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) with all cycles and just internal links. Each is connected since tuples differing in one coordinate retain a common cycle coordinate, hence a common cell tree. Interior trees are private to their pieces. Each anchor has one guest edge and three requests with distinct core endpoints, also distinct across anchors.

Fix a root anchor per piece. Connect one request endpoint from each by a trimmed tree in the cubic core. It has logarithmic size because expansion gives logarithmic diameter. Include the three requests to make the roots its three leaves. For a regional size limit $`H\log_2 P`$, attach a path with more than that many internal vertices while reserving only $`O(\log P)`$ core vertices overall. Indeed after excluding the tree, run depth-first search until a third of the original core has finished. All boundary edges of the finished set end on the excluded vertices or on the stack. Expansion and degree three give a linear stack. Connect a segment of $`2\lceil H\log_2 P\rceil+6`$ vertices to the tree by a shortest connection and use the longer arm. Pin the far end to one and copy its bit $w$ by equality.

At the attachment impose $`u+t=w`$ over the binary field. If inside a leg, send $u$ to its unique leaf and copy $t$ to the other two leaves through the branch. At the branch itself choose one leaf for $u$ and enforce equality of the two $t$ incidences there. This last case can occur only if one of the three tree edges there is a request, leaving a core edge available. Roles are now fixed for all cuts.

**Three pieces.** Use the [direct permission equations](https://github.com/amcnamara/research-complexity/blob/742a003ff80d4894f57b6ccc0c96526086a40e6a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) on the first two pieces, with unit bits $u,t$ and predicates $`J_1(z),J_2(z')`$ at unit one. A permitted tuple carries a coefficient on its retained cell edges, also on its unit incidence at the chosen socket. Absent links are padded with label zero and other physical leaves fixed to zero. Even parity at trivalent interiors realizes exactly even leaf sum by elimination. This matches both marginal sums for every label at each edge and enforces the unit sum at the root socket. Each permission changes one port. At unit zero the zero choice works.

Copy $t$ along a spanning tree in the third piece to its $`m=T-1`$ nonroot anchors, leaves of that tree. The balance set consists of all $`8m`$ raw ports with tree bit one at these anchors. Each encodes one of eight request patterns. Discard anchors touching reserved core vertices from candidate **selection** only, losing $`O(\log P)`$ of them.

A comparison joins two terminals by a simple unreserved core path between one request endpoint of each. At each terminal choose two active ports differing on that request, ordered by its bit. Enable zero and the active port indexed by the corresponding label. The other two requests are free at their core ends even if those vertices are on a comparison path. Path equality uses only the specified incidences. A layout uses disjoint terminal pairs and vertex-disjoint paths. At other terminals allow either tree bit with zero requests. Pin unused incidences to zero.

For endpoint label vectors $x,y$ the sign is exactly

```math
 J_1(z)\ \lor\ (J_2(z')\land [x=y]).
```

With $`u=1`$ the terminals can all use zero. With $`t=1`$ each selected pair must agree and the second unit must be realized. Either successful choice gives a coherent address row. On failure the affine constraints are inconsistent. A combination of equations giving zero left side and right side one supplies common slopes on the two ends of each edge and local demands of odd total. Their sum with the fixed charge has even total and is realized as the incidence sum of edge offsets by spanning tree elimination. Offset plus slope times address defines covering two-entry tables. This checks the signs on the full closures.

Every listed region misses some internal vertex of the pinned path. Use ones up to that vertex from the source and zero beyond, with everything else zero. Only the omitted star can fail. Conversely a source response must carry one across the first edge leaving the region, since internal directions propagate equality. This contradicts internal support. All lists here are nonempty. Thus **all** choices lie in $Z$, including both mismatch orientations. For $`J_1=0,J_2=1`$ every diagonal lies in $X$ and every off-diagonal in $Y$, as required by [the installation](https://github.com/amcnamara/research-complexity/blob/8d8a750226817b69b0b768512032ad8463870270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries/residual.md#full-signs-and-the-regional-checks).

## Common paths under one distribution

Color each marked raw vertex by its two cut sides. A side in either partition contains between $`32m/9`$ and $`40m/9`$ marked vertices. For either pair of opposite cells the absolute size difference is at most $`8m/9`$. Indeed for marginal counts $a,b$ the two differences are $`a+b-8m`$ and $`a-b`$. Take the opposite pair with sum at least $`4m`$. Both sizes are at least $`14m/9`$, strengthening the parent's $`10m/9`$. A cell with $a$ anchors contributing at least two ports has at most $`m+7a`$ ports. Hence each chosen cell has at least $`5m/63`$ qualifying anchors. Even if the two lists coincide, take a small linear subset of the first and then as many unused anchors from the second, avoiding the reserved vertices.

Each pair of ports in that cell at such an anchor differs on some request. These requests yield two disjoint linear endpoint sets. Deleting a sufficiently small linear number $s$ of core vertices, including reservations, leaves both sets represented in one component. Indeed with order $r$ and expansion $`\sigma`$, if all components have size at most half, summing boundaries gives $`\sigma(r-s)\le3s`$. Otherwise at most $`3s/\sigma`$ surviving vertices are outside the largest component. Thus even separators allowed to remove endpoints need linear size. Splitting vertices into unit-capacity arcs and augmenting integral flow gives linearly many disjoint paths. At least half have bounded length by their total vertex count.

Use a uniform constant length limit covering this bound. The catalogue of all such candidates, including endpoint choices, has size at most $`CP`$ and constant conflict degree at most $M$ by bounded degree and the fixed length. Conflicts mean shared anchors or core path vertices. For **every** fixed pair of cuts at least $`\lambda P`$ candidates join the chosen opposite cells, for uniform $`\lambda\gt0`$. Call them good. Neither the catalogue nor either sampling rule below needs to know which are good.

**Pinned law.** Mark candidates independently with probability $p$ and retain isolated marks. If the number marked exceeds $`\eta P`$, use the empty layout. The overflow probability is at most $`\exp((Cp-\eta\ln 2)P)`$ by the moment of two to the number marked. Choose $`0\lt p\lt\min(1,\eta\ln 2/(2C))`$. Among good candidates greedily keep $`N\ge\lambda P/(1+M^2)`$ with disjoint closed neighborhoods, since each choice removes at most that denominator. Before the overflow rule their survival indicators are independent with success probabilities at least $`\alpha=p(1-p)^M`$. For their sum $S$,

```math
 \Pr[S\le\alpha N/2]\le 2^{\alpha N/2}\mathbb E[2^{-S}]
 \le \exp(-(1-\ln 2)\alpha N/2).
```

This gives linearly many good comparisons except with exponentially small probability for the fixed cuts. There is no union bound over cuts.

**Independent check.** Choose exactly $`d=\lfloor\zeta P\rfloor`$ candidates successively, uniformly among those still available, deleting each chosen candidate and its neighbors. Use $`0\lt\zeta\lt\min(\eta,\lambda/(2(M+1)))`$. After any history there remain at least $`\lambda P/2`$ good choices. At each draw the conditional probability of a good candidate is at least $`\lambda/(2C)`$. For $G$ the running count of good draws, the factor $`2^{-G}`$ therefore halves with at least that probability and otherwise stays fixed. Hence $`\mathbb E[2^{-G}]\le(1-\lambda/(4C))^d`$. Discard the sampling order and orient paths by any fixed rule. This check needs no concentration estimate or independence of successive draws.

## Two checks of the omitted bits

**Audit of the pinned permissions.** The three premises suffice for a fixed $`\gamma\gt0`$ giving monotone size at least $`2^{\gamma P}`$ for each $`J_i`$. Indeed the socket graph has middle-third boundary $`\Omega(T)`$ by [cycle rounding](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) on the induced packing. Coherent full-alphabet address rows pass. Every table word with prescribed local parities of odd total fails since equal label sums cancel while the totals at every socket must be odd. A positive circuit with $g$ gates gives at most $`2g+1`$ rectangle nodes by connectedness of its output cone, taking rows giving one times tables giving zero at each node. OR covers on rows, AND on tables, and any reached permission gives a violation. The [fixed Index and connected rational Tseitin premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at $`q=2^{32784}`$ bound this boundary by $`768\lceil\log_2(4g+2)\rceil`$.

Let $`\theta=2^{-\gamma P/4}`$. From failures of $`J_1`$ repeatedly remove the set rejected by any positive circuit of size at most $`2^{\gamma P/3}`$ accepting all successes, whenever it covers at least fraction $`\theta`$ of what remains. With at most $`2^P`$ starting words, at most $`1+\lceil P\ln 2/\theta\rceil`$ steps are possible. Exhaustion would compute $`J_1`$ by AND at cost $`O(P2^{7\gamma P/12})`$, impossible eventually. The uniform law on the remainder works for every such circuit. Dually remove accepted successes of $`J_2`$ using tests rejecting all failures and OR. Draw $`z,z'`$ independently from the two remaining sets.

Take $`\eta`$ so small that the number of layouts of size at most $`\eta P`$ including all pairs of endpoint labels is at most

```math
 \sum_{j\le\eta P}\binom{\lceil CP\rceil}{j}4^j
 \le 2^{\gamma P/8}.
```

This follows from $`\binom{n}{j}\le(en/j)^j`$ for $`j\ge1`$ and $`\eta\log(1/\eta)\to0`$. This counts unordered layouts even for the second law. Set $`\epsilon=\gamma/32`$.

* For fixed $`z'`$, AND one omitted test accepting all $X$ over those entries, keeping $z$ free. Every success of $`J_1`$ forces acceptance.
* For fixed failed $z$, OR one omitted test rejecting all $Y$ over the entries, keeping $`z'`$ free. Every failure of $`J_2`$ forces rejection.

All substitutions on the free permissions are positive wires and constants. Each combined size is at most $`2^{\gamma P/8}(2^{\epsilon P}+1)\le 2^{\gamma P/3}`$ eventually. Independence permits averaging the two conditional estimates. The probability that any omitted answer varies from its promised value anywhere in the catalogue is at most $`2\cdot2^{\epsilon P}\theta`$ for the two banks. The proof chooses the laws before the tests. Only this exceptional event depends on the selected banks. Copies for this contradiction are absent from the measured implementations.

**One joint record.** Independently draw the layout and fair matched bits on all its paths. This completes the law on $X$. Fix both cuts. Condition on successful suppression, the permissions, the layout and all labels outside the good comparisons. The $G$ remaining bits are still independent and fair. Suppose two different strings are hits with identical joint record. Take the terminals in one chosen cell from the first string and their partners from the second. Take the reverse cross as well. For either partition, the varying ports at each terminal belong to a single side. The two chosen cells are opposite in both cuts, so these are the **same two physical words** for both circuits after renaming sides. Orientation by anchor index can reverse from path to path. The common cell determines the splice, independently of that indexing. At least one comparison fails on both crosses and both words lie in $Y$.

All recorded sources agree on the diagonals and the suppressed bits are constant. Induction in gate order therefore reproduces the corresponding diagonal computation on each side, through any number of returns. Both outputs would retain their hit values on a negative. This contradicts agreement.

**Direct adverse check for physical wires.** I also traced both crosses without assuming suppression. Induct on the topological order, keeping both orientations. Raw inputs on a side take their own diagonal values by construction. Once a source has these values on both crosses, consider any crossing use.

1. A recorded source agrees on the diagonals by the collision. An omitted source accepting all $X$ agrees there as well.
2. An omitted source rejecting all $Y$ agrees on the two crosses. The induction at that source has just reproduced its two diagonal values, one on each cross. Thus those diagonal values agree too.

In either case every consumer receives its own reference value. Local deterministic operations preserve it. This argument needs the actual internal crossings accounted for and applies separately even to shared gates with different placements. It never assigns an arbitrary off-promise value to an omitted answer. [Crosses.lean](Crosses.lean) verifies the induction and contradiction from the local evaluation rule and those two possible wire equalities.

Thus a given record accounts for at most one hit in each conditioned cube, at most $`2^{-G}`$ mass. For the pinned law this gives the explicit bound

```math
 \Pr_\mu[E,(D_A,D_B)=r]\le
 2^{1+\epsilon P}\theta+\exp((Cp-\eta\ln 2)P)
 +\exp(-(1-\ln 2)\alpha N/2)+2^{-\alpha N/2}.
```

For the sequential law replace the last three terms by $`(1-\lambda/(4C))^d`$. All terms are exponentially small in $P$ with uniform constants, yielding the claimed $c$ after decreasing it. This reasoning does not require a single realized layout to work for every cut.

## Conditional entropy and verification

Let $`t=cP`$. Dividing by the hit probability at least $`2^{-t/2}`$ bounds each conditional joint atom by $`2^{-t/2}`$. The joint Shannon entropy on hits is at least $`t/2`$ bits. By subadditivity the two conditional marginal entropies sum to at least this much. If neither member met $`t/4`$ for every allowed cut, select one strict violation for each. The same hit event and law apply to this pair of cuts, a contradiction.

[Entropy.lean](Entropy.lean) checks conditioning, the sum bound directly from the atoms, and this quantifier step. For joint mass $p$ and its two marginal masses $a,b$, the proof sums

```math
 p(1+(t/2)\ln 2)\le ab-p\ln a-p\ln b .
```

For $`p\gt0`$ use $`\ln(ab/p)\le ab/p-1`$ and the atom bound. Zero masses contribute zero to entropy. The Shannon conclusion matters. A uniform law on the sixteen pairs $`(i,0),(0,i)`$ for $`1\le i\le8`$ has four bits of joint min-entropy and only one bit of marginal min-entropy on each side.

**Replay.** Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-cuts/verify.py`. The [runner](verify.py) uses the pinned [game checks](https://github.com/amcnamara/research-complexity/blob/8d8a750226817b69b0b768512032ad8463870270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries/game.py) and [Lean source](https://github.com/amcnamara/research-complexity/blob/8d8a750226817b69b0b768512032ad8463870270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries/Game.lean). It checks all digests when the result record is present.

* Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with trust zero and warnings fatal. The two crossing declarations report `propext` and `Quot.sound`. The four entropy declarations additionally report `Classical.choice`. The five pinned declarations use subsets of the same three axioms.
* [Independent controls](check.py) checked 516 wire and local truth-table cases, 165,916 terminal color choices, 2,432 two-cut splices, all 495 designated good sets on a 12-cycle with 112 sampled layouts, and 15,624 nonzero weighted joint tables. Omitting an unconstrained raw bypass breaks the wire argument. The pinned script reproduced 30,979,088 balanced profiles, 36,864 terminal cases, 331,776 agreement matrices with 442,368 hits and 37,448 sampling draws. The host realization, graph expansion, lifting application, sampling estimates and filter counting remain hand proofs.

**Prior methods and scope.** [Hromkovič et al., Definition 2.1 and Theorem 2.4](https://istina.msu.ru/media/publications/articles/e0f/617/3238652/LowerBoundsOnTheAreaComplexity.pdf#page=3) balance a selected input subset and relate edge separation to layout area. [Bova et al., Theorem 6](https://ijcai.org/proceedings/2016/147) obtain balanced rectangle covers from decomposable negation normal forms. Here one residual law tests two independently chosen partitions with actual source values and omitted final bits. The earlier [review of regional predicates](https://github.com/amcnamara/research-complexity/blob/742a003ff80d4894f57b6ccc0c96526086a40e6a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) supplies the meaning of $Z$.

I checked lexical and semantic matches across programs and history, and academic titles, citations and references including DOI 10.1016/0304-3975(92)90079-U, the IJCAI title, DOI 10.1016/j.ic.2004.05.002, arXiv 1709.06188 and DOI 10.4230/LIPIcs.ICDT.2018.6. Local history was flagged stale. The S2AG CS snapshot of 10 November 2026 covers citing years from 2020, Crossref to arXiv dates to July and arXiv metadata to 25 December. Indexed reference lists were empty for these searches and I could only check the [multi-partition journal abstract](https://www.sciencedirect.com/science/article/pii/S0890540104000999). Priority remains open.

The next decision would require a reason that both members admit low-information cuts. A large record can consist of raw wires alone. These assertions by themselves give no stronger unrestricted NOT bound. No verdict on conversions, width, adaptive probes or the other parent claims is implied.
