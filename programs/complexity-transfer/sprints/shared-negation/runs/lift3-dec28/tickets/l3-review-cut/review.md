# Interleaved paths with simultaneous affine scores

**Confirmed for the assigned statement.** I checked [equation (2)](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/ranks.md#a-class-of-permitted-observations) with the [interleaved path condition](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/bypasses.md#interleaved-gates-and-actual-variations) of `l3-active-fraction` at `94143a0ad0f82e54083bf673324c23503ee436b6`, including its [result](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-active-fraction.json). For all sufficiently large orders,

```math
  \lambda 2^k + \ell L \ge cP,\qquad L=\sum_j (r_j+1)2^{u_j}.
```

The constant and threshold are uniform over circuits, partitions, marks and integer $`1\le\lambda\le\ell`$ for fixed family and fixed $`d,B`$. The key point is to count a change of a marked signal against the boundary of a grid. Only surviving alternating pairs use up distinct physical NOT words.

Fix the [labelled Lift2 ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), including constants, split trees, requests, matching and the single charge on the first core vertex, before all circuit choices. Assume [induced packing, full Index lifting at the fixed alphabet and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). Write $`q=2^{32784}`$, $`P=16v`$ and $`\ell=\log_2 P`$. Accept every superset of a coherent binary edge row and reject every subset of a word allowed by common two-entry binary edge tables with the given local parities. Call these closures $U,V$. Behavior elsewhere is free. The deterministic nonuniform decision has at most $`P^8`$ physical binary AND, binary OR and unary NOT gates in total, counting input complements and every shared producer once. There are $k$ NOTs. Constants, inputs, wires, fan-out and depth are free.

Use the [fixed logarithmic catalogue](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#two-outputs-for-the-whole-list). On $Z$, each region separately admits simultaneous star hull feasibility with free boundary, but some vertex has no response in any containing region. A response uses only internal edges, gives the vertex a point in its enabled affine hull and gives each other regional vertex a hull direction, zero for an empty list. Thus $`F_+=1,F_-=0`$. Put $`X=U\cap Z`$ and $`Y=V\cap Z`$. Use raw weight and the $d$ sums of binary affine dimensions of extendible crossing lists as $`S=(W,R_1,\ldots,R_d)`$. Extension uses actual enabled stars with internal edges consistent. An empty list contributes zero. Vertex groups in each partition have size at most $B$. Fix the partitions after seeing the circuit if desired.

Every raw path must meet at least one of the following signals. No labels or scores are supplied.

* A positive signal ordered on opposite signs in $X,Y$, in either order, when **all** coordinates of $S$ rise by at least $`\lambda`$.
* A positive filter rejecting all $Y$ or accepting all $X$. Positive here and above means no NOT in the cone, including the signal.
* One of the $`r_j`$ marks in some group $j$, or either tap of a NOT in $`U_j`$. This set of $`u_j`$ NOTs is closed under NOT ancestry and includes the NOTs computing the marks, including any marked NOT itself. Polynomially many such groups may overlap.

My frozen test targeted flat or dependent ranks, a path escaping through a shared gate, and a possible factor $`2^k`$ on the marked term. I had reviewed related regional, projection, weight, read, law and affine questions, and seen historical and search material. The frozen review record gives the pre-inspection disclosure. I used a different order for the physical count and a deterministic choice of each new row.

## Count the union first

We can suppose $`L\lt P`$. For each group let $`p_j`$ encode its actual NOT **inputs** in a fixed topological order, earliest most significant. Form a vector $E$ with one $`p_j`$ per group and one $`2p_j+C`$ per ordinary mark $C$ in that group. Its coordinate sum $H$ lies in the interval from zero to

```math
 m=\sum_j\big((2^{u_j}-1)+r_j(2^{u_j+1}-1)\big)\le 2L.
```

A comparison of one coordinate to a fixed lower threshold is positive. Substitute the complements of the proposed NOT-input digits for all those NOT outputs. Compare the exposed inputs, with the mark last when present, to the proposal. Fold backwards from true, taking OR with a value at a proposed zero, AND at a proposed one. Up to and including the first difference all tested values are correct by ancestry. In a complete tie the appended mark is also correct. This includes zero NOTs and marked complements. Each comparison costs at most $`P^8+O(\ell+1)`$ gates since $`u_j\le\ell`$. Hence $E$ is increasing on raw words. These comparisons are used only in the proof.

Let $`A=\bigcup_j U_j`$ and $`u=|A|`$. All the listed signals can be evaluated using just these NOTs because $A$ is ancestor-closed. Trace backwards from the output, stopping at the first listed signal on each path. Constants may remain. No raw input survives except as a listed signal. Every NOT of $A$ has an output tap, so the remaining decoder has at most $`k-u`$ NOTs. This cut works even if a marked signal feeds another mark or occurs at the answer. Shared positive gates may be viewed on both sides for this argument.

Let $b'$ be the word of the decoder NOT inputs, in topological order padded with constant zeros to $`k-u`$ bits. On links with $E$ and both positive classes weakly increasing, consider

```math
 K=2^{k-u}\sum_j p_j+b'.
```

If any group word rises, $K$ rises. Otherwise all union taps agree and every ordinary mark increases weakly by its appended digit. The decoder now sees ordered boundary bits. Its first differing NOT input must rise, since all earlier NOT outputs agree and the intervening gates are positive. In a complete tie the answer cannot fall. Thus $K$ never falls and strictly rises on every positive to negative link. Its range may have gaps, but it is a function of just $u$ physical digits and $`k-u`$ further digits. There are at most $`2^k`$ distinct values. An alternating list of $s$ pairs therefore has $`s+1\le 2^k`$ by counting the positive points and the final negative. This is [the physical count](Physical.lean).

The [parent](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/bypasses.md#interleaved-gates-and-actual-variations) instead keeps the original order and uses each tap's or mark's own ancestors. At a first differing NOT outside the union, an uncut path into it cannot encounter its first cut downstream, by positivity or ancestor closure. A preceding input tap of a later NOT still has only earlier ancestors on the path into this gate. The tapped value is the last digit of its comparison, so cannot fall. Within a group the $i$-th NOT uses at most $i$ digits, so the tap ranges sum to at most $`2\cdot2^{u_j}`$. This validates that approach. Mixing whole-group words with the original order can fail, as the finite test below illustrates.

## Make the increments available on the fixed host

Fix a physical port $a$ for a nonzero star. Its neighborhood $`H_a`$ consists of its vertex and every vertex grouped with it in any partition. Each set has size at most $`1+dB`$. Each vertex belongs to at most $`15(1+dB)`$ such sets, by reversing the same relation. Fix a constant $`C_*`$ bounding both this count and the number of sets meeting one set, with multiplicities. Nonlocal partitions obey the same bounds.

With zero stars present throughout $`H_a`$, record **every possible** increment of $S$ from turning $a$ on. Only these vertices matter. Extension lists grow by inclusion and each affected group has at most $`4B`$ crossing incidences, so increments belong to $`\{1\}\times\{0,\ldots,4B\}^d`$, including when a list starts empty. Call an increment common if realizable at $`\epsilon P`$ or more distinct ports, for a small fixed $`\epsilon\gt0`$. Write $`\mathcal C`$ for the common types. Then

```math
 V_*=\sum_{z\in\mathcal C}z\ge\mathbf1.
```

Indeed, for each partition at least $`v/B`$ groups have a crossing incidence by connectivity and bounded size at large orders. Start with only zero stars. A single one on such an incidence creates a second extendible pattern, raising that rank by one. Distinct incidences give distinct ports, and there are at most $`(4B+1)^d`$ types. For $`d=0`$ all nonzero ports give the same increment. Repeated partitions present no problem.

In the skeleton of order $`n_0=\Theta(P)`$, mark an owner if any of its tuple vertices has a port admitting any rare increment. At most $`(4B+1)^d\epsilon P`$ owners are marked. Write $`\sigma,\Delta,\rho`$ for packing expansion, degree bound and covered fraction. Choose $`\eta\lt1/4`$ with $`\Delta\eta\lt3\sigma/32`$, then $`\epsilon`$ small enough also to mark fewer than $`\eta\rho n_0/2`$ owners. Take $`T=\lceil C\ell\rceil`$ with $C$ sufficiently large and fixed. At least half the disjoint packed sets have at most $`\eta T`$ marks.

Delete their marks and iteratively prune a nonempty shore of at most half the remaining set with relative edge boundary below $`\sigma/4`$. If the union of pruned shores first reaches $`T/4`$, it has size at most $`5T/8`$. Its original boundary is bounded by $`\Delta\eta T+5\sigma T/32\lt \sigma T/4`$, impossible. At least $`T/2`$ owners remain per piece with expansion at least $`\sigma/4`$. On their $t$ cycles keep all cycle edges and just internal links. A middle-third cut of size $f$ splits at most $`f/2`$ cycles. Rounding each to a representative leaves at least $`t/3-f/2`$ cycles on either side and gives

```math
 (\sigma/4)(t/3-f/2)\le f+\Delta f/2.
```

Thus the connected socket graph has middle boundary $`\Omega(T)`$.

### Which permissions are hard

Use the [direct map](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants). At each socket give each tuple of incident $q$-ary labels one permission. Over the binary field choose coefficients supported on permitted tuples, with equal sums on the two ends for each edge and label, and total one at one chosen reserved socket. Call feasibility success. All socket totals then equal one. Coherent address rows succeed. A column from any binary table of length $q$ per edge, permitting tuples with table parity equal to the indicator of the chosen socket, fails. Summing these parities weighted by the coefficients gives zero by cancellation and one by the prescribed total.

A positive separator of those rows from those columns with $g$ gates induces a rectangle DAG. Use accepting rows times rejecting tables at each gate, starting at the full product. OR children cover by the row side, AND children by the table side, and a reached permission names a defective socket. Constants contribute empty rectangles. Counting wires bounds the connected cone by $`2g+1`$ nodes including leaves, regardless of sharing. The two proof premises force some middle cut of size at most $`768\lceil\log_2(4g+2)\rceil`$. Fix $C$ large enough to exclude $`g\le P^{20}`$ on every retained piece.

Pad omitted link coordinates with zero. At each chosen tuple vertex enable the zero star and use its permission for the star with ones at all retained cell incidences and, at the chosen socket, its unit-tree incidence. Keep unused tuples zero. On retained trees impose even parity internally, including the two halves and join for a split link. Summation and elimination towards the root give exactly even leaf sum. Equate the selected anchor's unit edge to its matched request. A demand of one gives the task above, and zero always has the all-zero solution. Pin unused incidences of all active vertices to zero. Include all tuple vertices of the retained owners in this count. Each piece uses $`O(T)`$ vertices and at most $`b_*=O(\ell)`$ permissions. This changes no physical matching or charge.

## Put the tests on one residual cube

For this verdict even the two controls may have logarithmic size. Here are details to check the [core placement](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) with simultaneous scores.

Keep two disjoint pools of $`\Theta(P/\ell)`$ pruned pieces each. Use sufficiently small fixed fractions after choosing $`\epsilon`$ so that, including the core choices below, fewer than $`\epsilon P/(4C_*)`$ physical vertices are active. In the first pool choose one reserved socket per piece, and in the second keep the option of any retained owner's reserved socket. Each possible demand has a distinct matched core vertex. Thus the second pool has linearly many possible marks.

In the cubic expanding core, divide a doubled spanning tree walk into runs of at most $`\lfloor\tau P\rfloor`$ positions. For small fixed $`\tau\gt0`$ one run meets $`\Theta(P/\ell)`$ distinct first-pool marks. Use a tree on its visited vertices for the left branch, serving a control $`C_L`$ and the rest as data. After deleting this tree one component contains all but $`O(\tau P)`$ core vertices. Indeed, if all components were at most half the original order, expansion summed over them would exceed the incident edges of the deleted set. Apply the same sum to those outside the largest. For small enough $`\tau`$, pick a second-pool mark there for $`C_R`$. A shortest connection from this mark to first contact with the tree has length $`O(\ell)`$ by core ball growth.

After also deleting that connection a giant component remains by the same bound, and has a neighbor on the connection outside the tree by previous connectivity. Run depth first search in the remainder, restarting as needed, until one third of the original core order has finished, rounded down. Every edge out of the finished set goes to a deletion or the stack. Expansion and bounded degree force a linear stack for sufficiently small $`\tau`$. It must be in the giant since all other components together are smaller. Connect the neighbor on the right path to first contact with this stack inside the giant and extend along the longer arm. Trim the far end to leave a sufficiently small fixed linear length. This stem meets the branches only at its junction.

Demand one at the far source and propagate it by equality. At the junction impose that the left and right bits sum to the incoming bit in the binary field. Copy each bit along its branch and to its requests, using the right request directly if the junction is its core mark. Unused active incidences remain zero. Thus for **every** permission setting joint feasibility is

```math
 C_R\lor\left(C_L\land\bigwedge_t D_t\right),
```

where $`D_t`$ are data successes. All active lists are affine and all except the source contain zero. Fix to top and omit from the sweep any data task with a permission neighborhood containing the source. This loses at most $`C_*`$ tasks. Write $`h=\Theta(P/\ell)`$ for the remaining count.

Enable zero stars throughout the exterior with arbitrary additional stars. Success gives a coherent row, using zero elsewhere. Failure persists even if the entire exterior is free. Sum a subset of the inconsistent active equations giving $`0=1`$ by linear separation. Local sums have equal slopes on each edge and right sides of odd total. Their difference from the fixed charge is even, hence realized by edge offsets on a spanning tree. Together the slopes and offsets give one common covering table per edge. This proves membership in $V$ even with the exterior additions. For each region omit an interior stem equality outside it, using ones up to the break and zeros beyond. This proves free-boundary feasibility. A source response on internal edges would need to carry one by equality directions through the first missing stem vertex, which requires a noninternal edge. No region contains the stem. Thus **all** these inputs belong to $Z$.

For each common type choose $`N=\lfloor\delta P\rfloor`$ realizing sites with neighborhoods disjoint across all choices and avoiding all active vertices. Active vertices exclude fewer than $`\epsilon P/4`$ sites. Taking $`C_*(4B+1)^d\delta\lt\epsilon/4`$ leaves enough sites by greedy selection. At each install one realizing context with zero stars, retaining just the indicated switch. Elsewhere in the exterior use zero stars alone. A separate nested prefix per type then contributes its length times that vector, additively and independently of all data settings. No group containing a switch vertex contains any changed active vertex. Context vertices are fixed. Every data permission change now has a common increment or its negative, since all zero stars in its neighborhood are present and rare possibilities were removed in advance.

### Fix the filters before the sweep

Combine all filters rejecting $Y$ by OR. For each fixed right failing column set data and prefix switches to top. This positive test on the left rejects all failing columns. Start with the left coherent rows. Whenever some such test accepts at least a third of the remainder delete those accepted rows. Exhaustion takes at most $`O(P)`$ tests since there are at most $`2^P`$ distinct words. Their OR would separate at size below $`P^{20}`$ since each test uses $`O(P^8+P)`$ gates with sharing. A nonempty remainder survives.

Dually combine filters accepting $X$ by AND. Fix any left row and put data and switches at bottom. The test on the right accepts every coherent row. Delete at least a third of remaining right failing columns whenever some such test rejects them. Exhaustion would separate by AND at the same price. For independent uniform draws from the two remainders, each unwanted event has probability below a third even after fixing the opposite draw. The union bound gives a simultaneous choice. Fix it. Monotonicity keeps every first filter zero and every second filter one throughout, so the sign is now just conjunction of the data successes.

The pinned [three-piece version](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep) keeps a carrier at a coherent row. It can reserve three small linear pieces first, delete the much smaller total of selected data owners from them and apply the same pruning estimate. The two extra left connections cost only $`O(\ell)`$ by core expansion. The right mark and stem argument above still applies. Its stronger control laws use the same deletion argument with exponentially small fractions paid for by the linear pieces. Fixed fractions may all be chosen after the type threshold.

## One common sweep and the additive bound

Start with all data at top. At each step replace a fresh task by a coherent row. Write $`x(t,i)`$ for the successful word after $t$ steps with all prefixes at length $i$, from zero through $N$. We need the following implication simultaneously at every prefix. When $E$ ties across a step, a failing column on that task must preserve the same $E$.

Before choosing the row, for each $i$ conjoin the comparisons of every coordinate to its pre-step value at $i$, leaving only the fresh task free. There are at most $L$ comparisons per prefix. OR together those conjunctions that reject **all** failing columns. This is a nonuniform proof choice on finite sets, independent of the new row. The OR costs less than $`P^{12}`$ for large $P$. It rejects all columns, so misses some coherent row. Choose that row. At a tie the row passes the conjunction, so it was excluded from the OR and some failing column passes it too. That column is below top, forcing equality. This argument can be repeated for every past.

The [pinned sweep](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/bypasses.md#hard-data-and-a-compensating-prefix) uses a probability bound instead. Its own-ancestor version has at most $`O(P)`$ coordinates when $`L\lt P`$. A test rejecting failures cannot repeatedly remove a $`P^{-5}`$ fraction of coherent rows until exhaustion, since the OR of $`O(P^6)`$ such tests of size $`O(P^9)`$ would contradict the same price. The uniform remainder for all those tests works conditional on the past. A union bound over $`h(N+1)`$ prefixed steps suffices.

Set $`b=b_*+\lambda`$. At step $`t+1`$ a center $`b\le i\le N-b`$ is good if

```math
 H(x(t,i+b))=H(x(t+1,i-b)).
```

The second word is below the first on the raw cube. Equality of the sums forces equality of $E$ throughout the interval, in particular at the left pre-step word. Use the simultaneous implication there. Replace the fresh row by that failing column. Switch the differing permissions one at a time. Their total score change is $`\sum_{z\in\mathcal C}c_z z`$ with $`\sum_z |c_z|\le b_*`$, by recording each addition or reversed addition in its actual context. The change is independent of prefix lengths. Use the lengths

```math
 i_z=i+\lambda-c_z\in[i-b,i+b].
```

The resulting negative $`y_i`$ lies between the same failure at the left prefix and the pre-step top task at the right prefix. Thus its $E$ equals that of $`x_i=x(t+1,i)`$. The corrected scores satisfy

```math
 S(y_i)-S(x_i)=\lambda V_*,\qquad
 S(x_j)-S(y_i)=(j-i-\lambda)V_*\quad(j\ge i+2\lambda).
```

No basis or inverse for the increments is needed. Within each residue class modulo $`2\lambda`$, order the good centers and alternate their positives and negatives. Both rises meet the assigned lag in every coordinate. The positive signals are ordered, filters fixed, and $E$ ties within pairs and increases weakly between pairs by nesting of the positives. The physical count gives at most $`2^k-1`$ pairs per residue, including zero when $`k=0`$.

Let $`F(t,i)=H(x(t,i))`$, $`n=N-2b+1`$ and $`r=2b`$. There are $n$ candidate centers per step. A bad center with left endpoint $i$ pays at least one in the sum of corner differences. By [telescoping both directions](Corners.lean),

```math
\begin{aligned}
 \sum_{t\lt h}\sum_{i\lt n}\big(F(t,r+i)-F(t+1,i)\big)
 &=\sum_{t\lt h}\sum_{j\lt r}\big(F(t,n+j)-F(t,j)\big)\\[0pt]
 &\quad+\sum_{i\lt n}\big(F(0,i)-F(h,i)\big)\\[0pt]
 &\le (hr+n)m.
\end{aligned}
```

Only indices from zero to $`N=n+r-1`$ occur. Combining the two counts gives

```math
 n\le 2\lambda(2^k-1)+(2b+n/h)m.
```

Here $`n=\Theta(P)`$, $`n/h=O(\ell)`$, $`b=O(\ell)`$ and $`m\le2L`$. This proves the asserted inequality with no factor depending on $k$ in the cost of lost centers. The choices of constants use only the fixed premises, degree cap and partition bounds.

## What was checked

Run `python3 -B verify.py` in this directory from the checkout with its Lean toolchain and adjacent math workspace. The driver checks the pinned hashes from the published result, compiles both independent files and replays [Bypass.lean](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/Bypass.lean) and [Ranks.lean](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/Ranks.lean) from Git. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed at trust zero with warnings fatal. The five independent and ten pinned axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. [Physical.lean](Physical.lean) starts from the abstract link implications. [Corners.lean](Corners.lean) starts from the box, order and equal-corner count. Extend the finite grid by zero elsewhere. The DAG interpretation, graph construction, filter choice, row selection, uniform constants and application of the three premises are hand arguments.

[Independent controls](check.py) exhaust a five-input circuit with two overlapping groups and a marked complement. All 704 threshold tests and 399 ordered links passed. On 40 of those links the answer and the original NOT word both fell. In seven falls the group words tied. On the four-regular complete graph of order five I enumerated 1,024 settings with two switches per vertex and checked empty and inconsistent lists separately. The runs for zero through three partitions include flat increments and a repeated partition. All 12,288 pairs had both corrected rises. These use formal copies of the observed increments for padding. Existence of disjoint physical sites is the argument above. The pinned [rank test](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/ranks.py) reproduced 16,384 compensated links. The relevant [path tests](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/bypass.py) reproduced 3,861 corner checks, 276,500 weight adjustments and 225,075 ordered links on 1,400 cuts, including a separate check of a later tap. The selection construction was excluded.

### Prior work and limits

The classical ingredient is decrease on ordered observations. See Fischer's [1996 revision, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) for Markov's characterization and the full inversion allowance. Blais et al. give a [parity decomposition, Theorem 1.1](https://arxiv.org/pdf/1410.8420#page=5) for bounded alternation ([conference record](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX-RANDOM.2015.512)). Amireddy, Jayasurya and Sarma give monotone decision tree height at most $`k+1`$ from $k$ negations in [v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17). Here the alternating sequence must be built on opposite residual signs that may be incomparable on the raw cube, with all the specified scores rising together and the actual marked groups charged once in the grid bound.

After freezing I searched the local program and historical indexes lexically and semantically for ancestor-closed NOT transcripts, rank compensation and ordered chains. The [single-rank argument](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-grid-order/height.md) and [cut laws](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries/game.md) overlap with the ingredients. I checked the partial S2AG CS snapshot of 10 November 2026, arXiv metadata through 25 December and Crossref to arXiv coverage from July, including both citation directions for Markov's DOI, the two preprints and the conference identifiers. Coverage of citing years before 2020 is limited. The Blais conference DOI lacked a local match. I used Fischer for Markov and checked the preprint statements without establishing equivalence across editions. Priority remains open.

This verdict is confined to the displayed path bound. The parent’s empirical, matching, law and other score claims are separate. For an unrestricted decision the missing step is a reason that one common cut has small lag and marked term. Marking the answer alone is legal and gives only the inherited scale. No unrestricted improvement follows here.
