# Certified intervals on a joint rank grid

**PREFIX · circuit · conditional alternative.** A comparison in just the direction from a negative to a positive suffices. If one short weight band of one sparse binary span instance is monotone-hard, a controlled bypass into the NOT gates forces many disjoint hard intervals of the **actual** order. Otherwise a positive circuit for one such band can give a single decision on both full closures at a specified price. The geometric construction puts the entire test inside the reviewed residual.

## Fixed decision and quantifiers

Use [the sprint](../../../../SPRINT.md) with comparison at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the labelled Lift2 ordered split host including both skeletons, all trees, requests, matching and first-core singleton charge before any circuit. With $P=16v$ ports let $U$ be all supersets of coherent binary edge-address rows, $V$ all subsets of common two-entry table words satisfying the charged equations. A separator accepts $U$ and rejects $V$ with zero error. Other answers are free. Count each physical binary AND, OR and unary NOT once, including complements of inputs and arbitrary shared producers. Inputs, wires, constants, depth and fan-out are free. Circuits are deterministic and nonuniform. Retain the [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) for the lower comparison. No narrow-band hardness is presumed to follow from them.

Use $`X=U\cap Z,Y=V\cap Z`$ for the [reviewed pair](../l3-review-projections/review.md) on its disagreement $Z$, with the logarithmic catalogue. Results forcing intervals there hold on $U,V$ as well. Take one separator with $k$ NOTs and $`s\le B_0=P^8`$ gates. Fix one topological order, with $p$ the integer of its actual NOT inputs, first most significant. Use $`\ell=\log_2P`$ and $`L=\log_2\ell`$. Write $`\mu`$ for minimum positive binary gate count and $D$ for the maximum number of disjoint integer intervals $(l,h]$ satisfying

```math
  0\le l\le h\lt 2^k,\qquad
  \mu(X_{p\ge l},Y_{p\le h})\gt B_0 .                           \qquad (1)
```

As in [the minimum rule](../l3-packed-drops/packing.md#minimum-rule) at `50a42c4caf1485d356836a72687b89c0dc251c16`, this counts certified intervals. The positive guard at label $l$ accepts above it, rejects below it and returns the decision on ties. It costs at most $s$ by cutting all NOTs at constant guesses and folding back from the output, setting the answer by the first unequal digit. Thus a hard pair $`A\subseteq X,C\subseteq Y`$ gives (1) with $`l=\min p(A)\lt\max p(C)=h`$. In particular $`D+1\le 2^k`$. There is no charge for a drop to the preceding positive top.

Let $S$ include raw weight and **any collection** of sums of dimensions of binary affine boundary hulls of [bounded vertex groups](../l3-window/proof.md#model-and-consequence). Every partition has group sizes at most a fixed $b$. The proof even works for all such partitions simultaneously. Let $E$ be any increasing vector, in a partial order, taking at most $H$ distinct values on any nested chain of residual positives. For some integer $`\lambda\ge1`$ assume only

```math
 y\in Y,\ x\in X,\quad E(y)\le E(x),\quad
 S(y)+\lambda\mathbf 1\le S(x)\quad\Longrightarrow\quad p(y)\le p(x).
 \qquad (2)
```

The premise may be checked just on the constructed words. It costs no gates in the proof and gives no free inputs to the circuit. In particular a condition on actual NOT inputs allows raw bypasses to the final decision.

## Alternative at one finite order

There are positive constants $`c_1,c_2,c_3`$ uniform in $`H,k,\lambda,w`$ and the desired savings. Let $T$ be an integer at least $`\lceil\log_2 n_0\rceil`$ and at most the skeleton order $`n_0=\Theta(P)`$. Let $w$ count consecutive weights. Suppose

```math
 HT\le c_1 P,\qquad (n+m)\log_2^2(2T)\le c_2 T .
```

Take binary target span on $n$ independently enabled columns, with at most $m$ ones in the matrix. The target and matrix are arbitrary fixed data. One of the following holds.

1. On the given circuit $`D(\lambda+w-1)\ge c_3P`$.
2. **Every** such instance has a positive circuit of at most $`B_0`$ gates on **each** band of at most $w$ weights. The circuit can depend on both choices.

Both may hold. The second statement is about individual bands. In deriving it one can choose the instance and band adversarially after fixing the separator. The conclusion uses positivity and the gate cost of **any** separator of the bin tails. Its internal wires need not obey (2). This distinction permits a completely different proof of a label without changing the label.

## From a hard band to a packing

Assume an instance has a band of weights $[a,a+d-1]$, $`1\le d\le w`$, needing more than $`B_0`$ positive gates. Both answers occur. In particular the all-enabled setting succeeds. The placement below uses one fixed product of at least $H$ copies and a padding prefix with lengths $`0,\ldots,N`$ for $`N\ge c_3 P`$. Every completion has a required residual sign given by the conjunction of the copies. Each score has a fixed base plus the **same** sum of all copy weights and the prefix length. Signs and score identities hold on all these words, including the words with failures. Each copy may also use top as a positive. Adding top preserves the minimum positive label in a comparison since $p$ is increasing by the first differing digit.

Start with all copies at top and all prefix lengths remaining. Process the remaining lengths downwards with one fresh copy. With $u$ lengths left let $e$ be $E$ on the current top at prefix $u-1$. Take the longest final segment of $`0,\ldots,u-1`$ on which **every** success in the band in the fresh copy keeps $E=e$. At each length in this segment record its whole hard comparison of successes and failures in the band. All other settings remain fixed. No witness is selected by a circuit on this input.

If all lengths have been recorded, stop. Otherwise at the next lower length there is a successful setting giving $`E\lt e`$, since it lies below the top. Freeze that setting and keep this length and all shorter lengths for the next fresh copy. An empty segment still costs a strict decrease. Successive top words form one nested positive chain. A failure to finish with $H$ fresh copies would exhibit $H+1$ distinct values there, impossible.

Use lengths $`0,\lambda+d-1,2(\lambda+d-1),\ldots`$ through $N$. Consider **any** positive $x$ of the band at an earlier recorded length $i$ and **any** negative $y$ at a later length $`j\lt i`$. The top for $y$ is below the top for $x$, including when passing across empty segments. Thus $`E(y)\le E(x)`$. Within a stage, the weight of the fresh part could differ adversely by at most $d-1$. Across stages, the earlier copy may have been frozen at weight as large as $a+d-1$, but at $x$ the later fresh copy was at top. Its freezing and every intervening replacement can only help the comparison. Hence

```math
                    S(x)-S(y)\ge (i-j-d+1)\mathbf 1\ge\lambda\mathbf 1 .
```

By (2), $`\max p(C_j)\le\min p(A_i)`$ for the two comparisons. Each comparison still needs more than $`B_0`$ positive gates by substituting only constants and wires. It therefore gives a nonempty interval (1). The intervals are disjoint even with equal adjacent endpoints. Their number is $`1+\lfloor N/(\lambda+d-1)\rfloor`$. This proves the alternative. It uses no law, no conditioning, no repeated draw and no identification of a signed gate with an independently chosen positive filter.

The descending segment step extends [SPREAD's plateaus](../l3-grid-order/height.md#descend-through-the-padding). There a single negative matching an observation value suffices to witness a cell conflict. Here the **whole band** survives. No charge proportional to the copy size is lost at each change of segment. This is why the exact increments in all scores are useful.

## The simultaneous placement inside the residual

Write a nonconstant instance as $`Az=\tau`$ with $`z_i=1`$ permitted only if $`x_i=1`$. Delete dependent equations and keep their fixed right sides on the retained rows. Consistency with all inputs enabled justifies this, so at most $n$ equations remain. Introduce a single demand $u$ and replace the right sides by $`u\tau`$. Split variables and uses of $u$ by equality trees, and each row by binary sum trees imposing homogeneous parity. Use a leaf with one incidence for each permission, giving it a free other endpoint if its column is unused. Make one extra leaf for supplying $u$. There is at least one nonzero target bit after reduction. Subdivide to avoid loops or parallel edges and insert $b$ extra equality vertices on every permission path before any branch. The result is a simple subcubic network with $`O_b(n+m)`$ vertices plus edges. Zero demand admits zero. Demand one gives precisely the supplied instance.

Apply induced packing at size $T$. The physical guest on the selected owners of each piece is a bounded-degree expander of order $`\Theta(T)`$. Indeed [each owner](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#count-edges-leaving-the-groups) is connected through cycle cells and its unit tree. Each split half of a link tree attaches to its own tuples. Count just one joining edge per retained link. A cut of smaller side $s'$ and boundary $z'$ splits at most $z'$ owners. If $J$ bounds vertices per owner, rounding by representatives leaves a smaller owner count at least $s'/J-z'$, with at most $`(1+\Delta)z'`$ skeleton edges crossing for maximum skeleton degree $`\Delta`$. Apply the fixed expansion. Extra host incidences can always be pinned to zero.

Use the [elementary routing lemma](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#elementary-routing-bound-used-in-1) inside each piece, reducing $`c_2`$ as needed. It gives a subdivision for a simple subcubic network of the displayed size, using the bounded expansion and the squared logarithm. No minor theorem is needed. At each subdivision vertex copy the bit. Use the physical additional request at the demand leaf to equate its incoming bit to the demand. Such a request exists since the guest degree is at most three. Mark its matched core vertex. The marks are distinct. These trial choices are all made before any variable permissions.

Use the [core traversal and long stem](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. It needs just one mark per piece. A short segment of a doubled spanning-tree walk reaches $`\Omega(P/T)`$ marks. Outside that segment, core expansion leaves a linear depth-first stack. Attach its long arm by a shortest path, trimming the arm to a sufficiently small linear fraction. Retain $H$ marks, reducing $`c_1`$ for both mark supply and total usage. Force one at the far end of the stem and copy down the stem and tree to the selected requests. The used fraction of all vertices can be as small a fixed constant as needed, by choosing the traversal fraction first and $`c_1`$ afterwards. Unused incidences are pinned to zero.

All constraints are affine on the four address bits at a vertex. Each data bit controls just one additional star besides the zero star at its own leaf. A common assignment exists exactly on conjunction success. On failure, sum a contradictory combination of local equations. Each edge has the same slope at either endpoint and the resulting right sides have odd total. Realize their even difference from the singleton charge by offsets along a spanning tree. The common affine two-entry tables so obtained cover every enabled star. For each tested region omit one interior equality of the long stem outside it. The source sends one up to that omission and everything beyond can use zero, proving the local free-boundary test. A unit response at the source with zero boundary would have to propagate past the first missing vertex. This is impossible in every region. These are exactly [the two residual checks](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means). They apply to every completion, with no physical tester of membership supplied.

Reserve $`\Theta(P)`$ further disjoint simple paths on unused vertices, each of length $b+1$. For example in the connected physical graph greedily take centers at distance greater than $2b+2$, avoiding that radius around used vertices. Bounded degree and the small fixed used fraction leave a linear supply. Each center has a simple path of that length for sufficiently large order. Put one optional permission leaf at the start, equality inside and an unrestricted terminal bit at the end. These paths always admit zero. Enable their leaves in prefix order. Every other unused vertex needs only its zero star.

For **each** indicated partition, all lists have a feasible point when all leaves are enabled. In a group containing a permission leaf its path must first leave the group before reaching a branch or its free end. This initial segment contributes its own separate bit on the first crossing, since all other incident edges on it are fixed zero. Reentry uses a different incidence. Even for disconnected groups, overlapping tests or several simultaneous leaves, the boundary list factors by these independent bits. The other coordinates still extend using the all-enabled witness. Thus at every group the variable part of the dimension is exactly the number of enabled leaves starting there. This is the [delayed-leaf calculation](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#correctness-and-the-rank-calculation) now used on the padding too. It proves the simultaneous increments, including raw weight, without any bound on the number of partitions. The padding sites never depend on the observations.

## Interleaved observations

One sufficient hypothesis for (2) follows from [the interleaved cut](../l3-active-fraction/bypasses.md#interleaved-gates-and-actual-variations) and [its joint scores](../l3-active-fraction/ranks.md) at `94143a0ad0f82e54083bf673324c23503ee436b6`. Require the path condition **into the NOT inputs**. Allow positive observations ordered in the direction of (2) under the score gap alone. In particular this includes every positive filter that accepts all $X$ or rejects all $Y$. There is no need to silence any filters or even to have a bound on their number beyond the physical cost. Allow further ordinary marks in groups of $`r_j`$ outputs, with ancestor-closed sets of $`u_j`$ NOTs covering their NOT ancestors, including a marked NOT itself. Include all the taps of these sets.

More precisely, at a NOT outside these sets, every raw path to its input must either traverse a previous NOT output or meet an observation or mark, including a tap. Use as $E$ the actual input word at each tapped NOT on its own ancestors followed by itself, and $`2p_C+C`$ for each ordinary mark $C$ using its own NOT ancestor word $`p_C`$. Each coordinate is increasing by the first differing bit. A sufficient positive chain height is

```math
                   H=1+2\sum_j(r_j+1)2^{u_j} .
```

Indeed the successive tap words in a group can change at most $`2^i-1`$ times at position $i$, and each ordinary word at most $`2^{u_j+1}-1`$ times. One can instead use the actual joint height. At the first differing NOT input between $y$ and $x$, all preceding NOTs agree. A tapped gate must increase by its own word. At other gates trace through the intervening positive gates to the allowed sources. Earlier NOT outputs agree. Marks are ordered because their ancestors agree, and an input tap of a later NOT is ordered too whenever used, since its producer precedes the differing input. Thus $`p(y)\le p(x)`$. The path condition grants arbitrary use of raw inputs away from the NOT cones. A general gate on a path into the cones need not obey it.

At **one** actual reviewed order $`p=\lfloor R/7\rfloor`$, with $R$ the sum on the 64-cycle grouping, take $`H=1,\lambda=1`$. There is also a direct proof on this placement. Pick padding with step $d$, so all negatives of the lower band have rank at most that of every positive of the upper band. The circuit is [the reviewed decision](../l3-review-windows/review.md) of size $`O(P^6)`$, with its selector unchanged. Ordering alone does not prove band hardness.

## Single decision if the packing fails

Let $M$ be another allowed host length with $`12M\log_2^2(2T)\le c_2 T`$ and $`1\le w\le M`$. If $`D(\lambda+w-1)\lt c_3P`$, apply alternative 2 to one prescribed band on a **padded instance**. On the receiving host use the [sparse port matrix](../l3-short-bands/band.md#one-copy-back-on-the-whole-host) with column $`c_u e_*+\sum_{e\ni u}e_{e,z_e}`$ for port $z$ at vertex $u$, where $`c_u`$ is the charge. Use target $`e_*`$. A coherent row sums to that target. A covering table is a functional killing every enabled column and taking value one there. The matrix has at most $5M$ ones. Adjoin $2M$ zero columns, so $`n+m\le 8M`$. Take the single band $[2M,2M+w-1]$.

Set $`r=\lfloor |x|/w\rfloor`$, $`k'=\lceil\log_2(1+\lfloor M/w\rfloor)\rceil`$. All raw thresholds cost at most $M(M+1)$ positive gates by triangular counts. A padded binary flag tree on the ranks forms each next digit from the active flags and the thresholds, negates once per digit, and computes the child flags. This uses at most $`4(2^{k'}-1)`$ total gates, including NOTs. Feed $2M-rw$ high padding positions by ORs of flags testing each threshold of this count, using suffix or prefix accumulations in $O(M)$ gates. Then the supplying circuit sees weight $`2M+(|x|\bmod w)`$, including the last partial interval. Thus **one** copy, with its true positive price $B$, gives both full closures with

```math
                 k'\ \text{NOTs},\qquad
                 B+M(M+1)+4(2^{k'}-1)+O(M)\ \text{gates}.        \qquad (3)
```

This specializes the [reviewed padded receiver](../l3-review-band/review.md). The inverse implication here is from failure to pack **hard intervals of $p$**, allowing entirely new tail separators. There is no symmetry requirement on those separators. The term $O(M)$ can use just $2M+1$ gates by one prefix OR chain of the active leaves.

For $`H=O(P^\eta)`$ with fixed $`0\le\eta\lt1`$, take $`T=\Theta(P^{1-\eta})`$ and $`M=\Theta(T/\ell^2)`$ with small constants. The supplying budget $`B\le P^8`$ suffices at every fixed receiving exponent above $`8/(1-\eta)`$. At $H=O(1)$ a fixed supplying exponent below eight suffices at receiving degree eight. At the exact exponent check (3) itself. All-orders hypotheses give all sufficiently large receiving orders by choosing $P$ at the indicated inverse scale and taking a small enough receiving fraction. An infinite subsequence guarantees just a subsequence. For $`w\asymp\sqrt\ell`$ and $`\lambda=O(w)`$ the alternatives are a lower midpoint on the qualifying circuit or the upper midpoint at the indicated degree. For $`w\asymp\ell`$ the latter is the rival endpoint. For any $`w\to\infty`$ through $`\ell`$ it saves $`\log_2 w-O(1)`$. If $`\lambda+w=o(\ell)`$ the first alternative gives an unbounded gain of $`\log_2(\ell/(\lambda+w))-O(1)`$ above the inherited lower estimate. A hard fixed width at fixed lag would give the linear packing on this class.

The first missing premise for an unconditional improvement by this argument is hard span on a sufficiently short weight interval at the supplying price. Short fixed bands can actually be cheap. For example the [width-seven bound](../l3-review-windows/review.md) applies to one binary variable per enabled column with its zero point always present. Separately, high variation of raw bypasses can invalidate the height budget even if the band is hard. With $H$ near $`P/\ell`$ the test permits only $`T=O(\ell)`$, which cannot yield a fixed receiving degree in (3). The next test concerns precisely these many small trials.
