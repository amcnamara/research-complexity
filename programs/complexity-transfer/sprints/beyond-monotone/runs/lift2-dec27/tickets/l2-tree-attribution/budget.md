# Consequences at the physical size cap

Fix any one instance of the [simultaneous four-regular family](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) at every sufficiently large order $v$. Fix all construction choices including its first-core singleton charge before choosing budgets. At each vertex the sixteen ports correspond to incident address tuples. Accept every word above an indicator of one globally consistent address word and reject every word below a table vector marking the tuples with correct local parity. The product of raw addresses and tables is full. Answers on the gap are free. There are $`P=16v`$ ports. Charge every physical binary AND or OR and unary NOT gate once, including input complements, with free wires, constants, fan-out and input bits. Use deterministic exact separators, allowing redesign at every budget.

Let $s$ count gates and $k$ count NOTs. Grant [the nonnegative rank claim](https://github.com/amcnamara/research-complexity/blob/bdae17961e2c0e51cb507b8e11dd6fe251a4ddc0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-003342-binary-tree.md#claim-and-scope) on all bounded-degree expanders under consideration. The **formula** consequence on this family is

```math
 \log_2(2s+2)=\Omega\left(\log_2 P+\frac{P}{k+1}\right),
 \qquad s\le P^8\ \Longrightarrow k=\Omega(P/\log_2 P).
 \qquad (1)
```

For a **shared circuit** let $d$ be total gate depth and let $Q$ be one plus the number of nonempty directed paths among consecutive NOTs, counting singleton paths. Draw one arc for each ordered pair joined by a wire path with no internal NOT. Then the direct depth consequence is

```math
 d=\Omega\left(\log_2 P+\frac{P}{Q}\right),\qquad Q\le 2^k .
 \qquad (2)
```

The physical size cap alone allows depth up to $`P^8`$. The rank premise here has no direct step replacing $d$ by log size in (2). The [separate checked circuit bound](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) uses external DAG lifting and implies $`K_8(P)\ge\log_2 P-\log_2\log_2 P-O(1)`$. These comparisons leave the growing-saving question on shared gates open.

## Which packed pieces qualify

Use the [induced packing](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#graph-and-lifting-premises) of a skeleton of size $`n=\Theta(v)`$ with fixed degree bound, expansion and coverage $`\rho\gt0`$. Its disjoint sets of order $t$ for $`\lceil\log_2 n\rceil\le t\le n`$ induce expanders. The socket cycles on one set give a bounded-degree expander of order $`Lt`$ by the [rounding estimate](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). For the rank grant we need actual expanding subgraphs in the host.

Use the full induced piece $`U_S`$ of the socket construction. Its alphabet and degrees are fixed independently of the order and budget.

For every retained socket take its all-zero tuple as center. For each socket edge use the unique path in the zero-cell tree between its two centers. These paths have pairwise disjoint interiors and bounded length. They form a subdivision. Divide their interiors between the two centers by consecutive segments. Each other tuple can reach its own center in bounded distance by changing one coordinate at a time and using a shared retained cycle coordinate's tree at each change. Every tree interior or anchor is within bounded distance of a tuple. Grow the partition from the subdivision by assigning each remaining vertex, in distance order, to a group containing a neighbor one step closer. The resulting groups are connected and have a common constant order bound $B$ by bounded degree. Each socket edge still has a distinct representative edge between its groups.

With socket expansion $`\eta\gt0`$, any cut of boundary $r$ splits at most $r$ groups. A cut of the centers can cross only via a physical boundary edge or a split group, accounting for at most $`r+3r`$ socket crossings. Thus the side with fewer centers contains at most $`B(r+4r/\eta)`$ vertices. This proves uniform positive expansion of the pieces, including all unused tuples. Disjoint sets give vertex-disjoint pieces. By the rank grant each piece with **any** odd adjusted charge requires rank sum at least $`2^{\alpha t}`$ for a fixed $`\alpha\gt0`$ eventually. Alternatively the [public sixteen-address specialization](sources.md#positive-specializations-with-the-costs-included) gives this even with signs on these pieces, without the all-expander grant. Neither path changes the host.

## Descending restrictions

Take $q$ disjoint pieces. At the current piece leave its internal address and table product entirely free. On each exterior component fix addresses, using the previously saved addresses on earlier pieces and zero elsewhere. Put equal entries on each exterior and crossing table. Solve all exterior equations from leaves towards a chosen crossing edge of a spanning tree with one exit. Absorb the crossing constants into the active charges. The adjusted total is odd by summing the exterior equations. They are fixed before the active pair is chosen.

At earlier vertices use the saved tuple indicators on both sides. At later and unused exterior vertices use all ones on both sides. These changes are legal since exterior Bob vectors were all ones and the promises are closed in the required directions. On the active piece use the raw ports, with crossing addresses zero. Every port one on the positive and zero on the negative therefore decodes to a defective active vertex. The two maps are separate in the private inputs. At a later step **both** images lie below every saved positive, starting with the all-one word. This is the [saved-row argument](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate).

Any monotone formula distinguishing the resulting images gives a binary protocol tree. At OR Alice chooses a true child. At AND Bob chooses a false child. Resolve ties deterministically. A surviving leaf is a directed port difference. Its rectangle belongs to a disjoint partition because transcripts are unique. Thus the number of leaves is at least the required rank sum. In particular the zero-NOT formula lower bound is exponential. A linear deterministic depth lower bound alone would suffice here too. To balance a monotone formula with $N$ leaves, follow a larger child down to a subtree $u$ with between $`N/3`$ and $`2N/3`$ leaves. The remaining context satisfies $`C(u)=C(0)\lor(C(1)\land u)`$. Simplify constants and recurse on the three smaller formulas, each of at most $`2N/3`$ variable leaves. This gives logarithmic depth, hence a protocol of logarithmic depth, without any balancing hypothesis on a disjoint partition.

## A linear number of monotone tests for a formula

[Guo and Komargodski, Theorem 3, p. 856](https://drops.dagstuhl.de/storage/00lipics/lipics-vol040-approx-random2015/LIPIcs.APPROX-RANDOM.2015.850/LIPIcs.APPROX-RANDOM.2015.850.pdf#page=7) give a read-once outer formula of at most $`15(k+1)`$ monotone tests with total leaf count at most twice the original. Here is a direct count for this use. A formula of binary size $b$ and unary size $k$ has $`b+1`$ leaves. Constants can be simplified. For $`k\ge1`$ keep the NOTs and all their ancestors. In this rooted tree there are $l$ bottom NOTs and $`l-1`$ binary forks, with $`1\le l\le k`$. Mark the $k$ NOTs and the forks. The intervening paths, including the path above the top mark, give at most $`k+l-1`$ contexts. Each has one hole $u$, only positive gates away from the hole and monotone side subtrees. For such a context use

```math
 C(u)=C(0)\lor(C(1)\land u).
```

This uses the hole just once. Each bottom NOT takes one further monotone input. The outer expression therefore reads each named test once, with at most $`2(k+l-1)+l\le5k`$ tests. Distinct occurrences are named separately. Every old raw leaf occurs in at most two of the tests. Constants introduced by substitution simplify away or give a constant test. The use of complements in this analysis describes polarities of a read-once expression and grants no free hardware.

Move the outer NOTs down to its tests by De Morgan. Along the saved positives each test is nonincreasing. At a piece, if any **negatively occurring** test drops on some current positive compared with the last saved positive, save that row and continue. There are at most $`5k`$ such steps. On success freeze those tests to their saved values. All positives retain their values. Every negative is below the saved word, so freezing can only decrease each complemented test there. The resulting monotone formula distinguishes the active images with at most $`2(b+1)`$ raw leaves after simplification. For $`k=0`$ just use the original formula. This proves the needed leaf comparison with $`q=5k+1`$.

For either (1) or (2) put $`t=\lfloor\rho n/q\rfloor`$. If it meets the logarithmic threshold then there are at least $q$ pieces and $`t=\Omega(v/q)`$. Otherwise $`v/q=O(\log v)`$. Every port matters even in the latter case. Extend its tuple to a coherent address. Put the sole defect there by fixed edge values with the required even boundary and repeat each in both table entries. Removing that port from the positive makes a negative. A binary and unary cone depending on $P$ ports has at least $`P-1`$ binary gates by counting wires and has depth at least $`\log_2 P`$. This proves (1).

The order in (1) at polynomial size is also a consequence of [Guo and Komargodski, Theorem 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol040-approx-random2015/LIPIcs.APPROX-RANDOM.2015.850/LIPIcs.APPROX-RANDOM.2015.850.pdf#page=10) and the separate checked circuit bound. The transformation uses $`\log_2 k+O(1)`$ NOTs and polynomial size at most $`P^9`$ eventually here. Use the checked lower estimate at exponent **nine** in this alternate inference. The direct argument above uses the original cap and only the rank or partition input on the pieces.

## Where the cost changes with sharing

Use $`q=Q`$ pieces. In topological order the vector of NOT outputs is nondecreasing lexicographically on descending inputs. At the first mismatch a producer can only decrease. Along such a chain each NOT rises at most once plus the sum of the rise counts at its direct NOT predecessors, since intervening falls need predecessor rises. Thus the number of changes of the vector is at most $`Q-1`$ by the path recursion, and a path is specified by a nonempty subset in topological order. This is the [layer argument](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md#count-changes-of-the-not-outputs). Save any positive changing the vector. At success every positive agrees with the saved vector $a$ and every negative has vector at least $a$ in lexicographic order.

Cut all NOTs to $a$. Start with the cut output and process the cut producers in reverse order, taking OR for a saved one and AND for a saved zero. At equality the guards pass. On a larger vector the first differing true NOT output is one in place of zero, so the cut producer is zero and its AND forces rejection. This makes a monotone separator with at most $s$ physical binary gates, including at most $k$ new guards. Unfolding each cut producer and the cut output separately gives at most $`(k+1)2^d`$ leaves in the assembled comparison. Here discard unreachable gates first. Since $`k\le2^{d+1}-1`$ in the original output cone, the log of this leaf bound is at most $`2d+1`$. The same packing calculation proves (2).

A shared gate may be reached on many transcripts. Its one rectangle of directed differences can contain pairs that never reach it. Adding such rectangles over all sinks need not give one on a pair. The missing implication for a size bound from this route is an affordable assignment of normalized nonnegative weights to the successful comparison, for example with total rank polynomial in **physical** size. Even that price with $`Q=2^k`$ would recover the scale of the checked inequality and still lose a $`\log_2\log_2 P`$ term at the cap.

## A concrete normalization cost

The defect rectangles obtained by fixing the incident addresses and asking for wrong parity cover the product with at most $`v2^\Delta`$ rectangles. A pair is covered once per defect. The most direct equal split gives

```math
 A_w(x,y)=\frac{\mathbf 1[w\text{ defective}]}{\#\{\text{defective vertices}\}} .
```

Even on the exact fixed graph this can cost exponential rank **without any hardness premise**. Fix $w$ and an odd set of $D$ vertices containing it, omitting at most one vertex. Choose a matching of $`r=\Omega(v)`$ edges inside the set avoiding $w$. Removing at most two vertices loses at most $`2\Delta`$ edges and greedily selecting one edge rules out at most $`2\Delta-1`$. Fix baseline edge bits giving precisely this defect set by the even boundary rule. Hold all other addresses fixed with constant tables. On matching edge $i$ of baseline value $`t_i`$, use address $`a_i`$ and table $`(t_i,t_i\oplus b_i)`$. Each simultaneous one erases two defects. On this subrectangle inside a single $w$ rectangle the entries are

```math
 f(|A\cap B|),\qquad f(j)=1/(D-2j),
 \quad A=\{i:a_i=1\},\quad B=\{i:b_i=1\}.
```

The matrix factors as $`Z\Lambda Z^{\mathsf T}`$, where $`Z_{A,S}=\mathbf 1[S\subseteq A]`$ is unit triangular by cardinality. By binomial inversion the diagonal at $S$ of size $j$ is

```math
 \Lambda_{S,S}=\Delta_{\mathrm{diff}}^j f(0)
 =\frac{2^j j!}{\prod_{i=0}^j(D-2i)}\gt0 .
```

Here $`\Delta_{\mathrm{diff}}`$ denotes forward difference. Subtracting consecutive shifted fractions proves the formula by induction, and $`D\ge2r+1`$. The rank is $`2^r`$. This excludes treating division by multiplicity as a rank-preserving step. It tests this normalization only.

For an independent warning about general conversions, the [reviewed bare pyramid](https://github.com/amcnamara/research-complexity/blob/37631a3e7288d598cfc456054addb20299c83361/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-bare/review.md) admits a quadratic overlapping DAG in side length but needs exponentially many signed rank-one terms. Its local conditions involve at most three sites. Splitting each answer matrix into at most eight row sections by those addresses gives supported rank-one decompositions as in [the comparison](sources.md#which-object-could-imply-the-statement), so even $`R_\pm`$ there is exponential up to a constant factor. This example concerns a different relation. It precludes a universal polynomial conversion without further structure.
