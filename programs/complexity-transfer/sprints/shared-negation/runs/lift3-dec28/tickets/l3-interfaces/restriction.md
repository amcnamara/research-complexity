# What a giant group must reveal with the exterior fixed

**STRESS · candidate for circuit.** Keep the [brief](../../../../SPRINT.md) and [ordered split graph](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. This is a conditional lower bound. It charges the information used to decide even if the circuit discards every prescribed list entry.

## The test

Write $`P=16v`$ and take logs to base two. The labelled four-regular expander, split link trees, request order, matching and charge one at just the first core vertex are fixed before circuits. A positive enables at least the tuples of a coherent binary edge assignment. A negative enables only tuples satisfying the local parity test with the given charge for one common pair of table entries per edge. Require both full closures, deterministically, with no error. Other outputs are free. Count each physical binary AND, binary OR and unary NOT once, including input complements and shared producers. Wires, inputs, constants, fan-out and depth are free. The reference cap is $`P^8`$.

Partition vertices, with $`D=o(P)`$ crossing incidences in total. There is a group $G$ of order $`v-o(v)`$. Otherwise, if every group has size at most half, summing edge expansion gives $`D\ge\alpha v`$ for the fixed host expansion $`\alpha\gt0`$. Once a group exceeds half, its complement has at most $`D/\alpha`$ vertices. Write $b$ for the number of edges leaving $G$. The **extension set** is the set of strings on these edges which extend to a coherent assignment satisfying all enabled-set constraints in $G$.

Fix **any** crossing string $z$, and any exterior word admitting a coherent assignment with that string. Fix also any face $F$ of the $b$-cube containing $z$, including the singleton or the whole cube. Choose a baseline assignment extending the exterior witness. At each inner endpoint of a crossing edge, require the internal addresses of the baseline and allow precisely the choices of $F$ on the crossing coordinates. These are pins of whole port vectors. They realize $F$ on the boundary independently of the interior. One may pin any further $`o(P)`$ interior vertices to the baseline singleton. Keep all these choices on **both** sides of the test, throughout both sequences below.

Let $H$ be any vector of gate or wire values from a nonuniform circuit of size $s$ with $k$ NOTs. It can even use the fixed exterior. A deterministic continuation sees $H$ and the exterior and may additionally read raw giant ports adaptively, including choices depending on $H$. Require correctness on the promised completions after these pins. Allow unlimited computation in the continuation for this lower bound. Require that it inspect ports at only $`o(P)`$ distinct giant vertices per input. For each of the two conclusions separately this probe budget is needed only on the indicated sign. All giant information bypassing $H$ must be accounted for in these probes.

For $`s\le P^8`$, and likewise at any fixed polynomial size, there exist

* a descending chain of positive physical words with **the same extension set** $F$,
* an ascending chain of negatives with **the same empty extension set**.

Each has $`\Omega(P/\log P)`$ points with distinct pairs consisting of the actual NOT-input word in topological order and $H$. On the positive chain the first coordinate decreases weakly in lexicographic order. Within a tie, $H$ decreases strictly in the coordinatewise order. Both directions reverse on the negative chain. The two chains can use different internal wirings of the test. They use the same observer, decoder, exterior and boundary pins.

In particular a monotone $H$ must itself change $`\Omega(P/\log P)`$ times on **each** sign. The conclusion holds even when no output of $H$ is designated to answer any particular query. For instance, an arbitrary function of the exact extension set supplemented by $`o(P/\log P)`$ other monotone bits cannot be a polynomial monotone observation sufficient for this decoder. More generally, bound the number of distinct $H$ values on any one such chain with a common NOT word by $u$. Then $`2^k u=\Omega(P/\log P)`$. Taking just the actual decision for $H$ forces this many distinct transcripts on **each** answer. The argument does not add the two counts.

## Scales and premises

Use the [direct installation](../l3-product/product.md#the-map-and-constants) and [socket deletion argument](../l3-product/pins.md#keep-a-large-middle-boundary) at `cb9cb2c48173da348bcd6f33c150d992ad24941a`. Here a physical probe may hit an interior of a tree. Delete whole owners in the auxiliary source, ensuring that every surviving owner retains its reserved socket. No physical vertex or charge is removed.

Let $`\Delta\ge3,h,\rho`$ be the maximum degree bound, edge expansion and packing fraction from the [induced packing premise](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md). Put

```math
\begin{aligned}
q&=2^{32784},\qquad L=\Delta+1,\qquad A=(4L+2)q^3,\qquad n=\lfloor v/(10A)\rfloor,\\[0pt]
\lambda&=\frac{h}{3(1+(\Delta+h)/2)},\qquad \eta=\frac{\lambda}{18L},\qquad
B(s)=768\lceil\log_2(8s+4P+6)\rceil .
\end{aligned}
```

For **every** integer $`\lceil\log n\rceil\le T\le n`$ with $`\lambda T/2\gt B(s)`$, each chain admits at least

```math
1+\lceil M/2\rceil\quad\text{points},\qquad M\ge\lceil\rho n/T\rceil .\qquad (1)
```

Here $M$ is the number of packed disjoint induced expanders on $T$ owners at this scale. In particular take $`T=\max\{\lceil\log n\rceil,1+\lfloor 2B(s)/\lambda\rfloor\}`$ if in range. For polynomial $s$ this is $`\Theta(\log P)`$. Conversely, for any sufficient monotone observer with at most $u$ distinct values along chains of either specified sign,

```math
 u\log(P+s+2)=\Omega(P).\qquad (2)
```

Indeed the displayed choice of $T$ is $`O(\log(P+s+2))`$, and if it exceeds $n$ the bound already holds for $`u\ge1`$. In particular a constant observation on even **one** of these two types of chain forces $`s=2^{\Omega(P)}`$. A constant on each chain may differ between incomparable chains.

### Reselect an untouched source

Every guest tuple, anchor, unit-tree interior, cycle-tree interior and half of a split link tree belongs to its owner. Remove the pinned and exterior core vertices from consideration, leaving the physical edges in place. The cubic core has order $`\Theta(P)`$ and fixed expansion by the [core construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge) with the specified larger cycle parameter. A connected component $C_0$ of the remaining core misses only $`o(P)`$ core vertices. Indeed the sum of the boundaries of all components of size at most half the original is at most three times the number removed. Apply expansion and use that the removed count is sublinear.

Mark every owner with a pinned or exterior guest vertex. Also mark any owner whose reserved anchor lacks a request to $`C_0`$. Each anchor has three requests and the matching is injective, so altogether only $`o(P)`$ owners are marked. Choose and fix one such request into $`C_0`$ per unmarked owner. At an individual step also mark owners of guest vertices probed on the **current** input. Probes of core and filler vertices cost no owners because those words will remain fixed throughout that chain. Eventually fewer than $`\rho\eta n/2`$ owners are marked altogether, since $`n=\Theta(P)`$. This explicit inequality suffices in place of the little-oh hypotheses on the marks.

Fewer than half the packed sets have more than $`\eta T`$ marks. Before $`\lceil M/2\rceil`$ steps have been taken, one can always use a fresh set with at most $`\eta T`$ marks. Spend that set for this step. Temporary marks from prior probes can be forgotten. Only the inputs of this step need to agree with the current probe path.

The socket graph on this packed set has $`N=LT`$ vertices, maximum degree three and expansion at least $`g=3\lambda/L`$ by [cycle rounding](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). Delete the cycles of marked owners. At most $`L\eta T`$ sockets disappear, with incident edge count at most $`3L\eta T=\lambda T/6`$. Some remaining component $C$ has more than $`2N/3`$ sockets. Otherwise choose a remaining component in the inclusive middle third or accumulate smaller ones until first reaching $`N/3`$. Enough remain since $`g\le3`$. The original boundary would be at most $`\lambda T/6`$, contradicting expansion. For any inclusive middle-third cut of $C$, its smaller part has at least $`|C|/3`$ vertices and at most $`N/2`$. Thus its boundary within $C$ exceeds

```math
 \frac{2gN}{9}-\frac{\lambda T}{6}=\frac{\lambda T}{2}.
```

Whole cycles remain together. Every reserved socket in $C$ is usable.

### Individual hard test

At each socket $w$ of $C$ put one permission bit for each tuple $a$ of incident $q$-ary cells. A feasible word admits binary coefficients supported on permitted tuples, with equal sums at the two ends for each edge and each cell separately, and odd total at one chosen reserved socket. All sums here are modulo two. Connectivity makes all socket totals odd. Coherent rows are feasible. For any common unrestricted $q$-cell tables, permitting precisely the tuples with parity equal to the singleton charge at the chosen socket is infeasible. Multiply those equations by the coefficients and sum. All cell contributions cancel but the right side is one.

Every monotone separator of these rows from these columns needs more than $`2s+P+1`$ gates. Indeed $j$ binary gates in the output cone give at most $`2j+1`$ rectangle nodes including sources by counting wires. At a gate take the rows yielding one times the tables yielding zero. OR children cover on rows, AND children on tables, with reuse and overlap allowed. The root is full. A permission sink names a defective socket on its rectangle, and constant rectangles are empty. On the full address and table product, use McGuire's [Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) at the [explicit alphabet](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and [connected Tseitin degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) over the rationals. At $`j\le2s+P+1`$ the first gives degree at most $`256\lceil\log(2(2j+1))\rceil`$, the second excludes it since the middle boundary exceeds $`B(s)`$. The source is simple, connected, of order at least four, with one charge. These two statements and the packing are the three lower inputs.

## One fresh test on either side

Describe all physical addresses relative to the baseline, by flipping the indicated bit at both ends of each edge. This is a permutation of port labels in the substitution, free of gates. A request, tree edge or other incidence said to be zero below uses its baseline address. Work over the binary field.

Use only the guest tuples of $C$, their retained cell trees including both halves of each internal link, and one unit tree and anchor at the chosen reserved socket. Pad omitted link labels by cell zero. At each corresponding tuple vertex allow the zero tuple and, under its permission bit, the tuple whose ones are exactly the retained cell-tree incidences and the unit-tree incidence if selected. Each has at least the two cycle incidences. Unused tuple vertices take the zero tuple alone. Impose even parity at the retained tree interiors on their tree edges. Fix unused incidences at the installed vertices to zero. An omitted link uses neither half of its tree. Every leaf on a used tree has been accounted for, including unused tuples constrained to zero. At the anchor let the unit-tree leaf carry an activation bit. A binary tree with even internal sums admits precisely the even leaf assignments, by eliminating from leaves towards a root. Thus activation one is possible exactly for feasible permissions. Activation zero is always possible with all coefficients zero. All port settings are constants or positive permission wires. The physical installation has zero gate cost.

**Descending.** Start with all unpinned giant vertices fully enabled. For a fresh test install the preceding constraints with the activation forced to one at the anchor and every other anchor incidence zero. Each tested word lies below the current word. Earlier installations have feasible permissions and remain unchanged. Feasibility of the new test gives a coherent row by combining the installations, the baseline elsewhere and the exterior witness. Any string of $F$ may replace the crossing coordinates on the giant side alone, so the giant extension set is exactly $F$. Infeasibility makes the giant inconsistent, independently of every other choice. Distinct installations use disjoint guest vertices. Even between packed sets every unused edge incident with an installation can take zero.

**Ascending.** Start with zero singletons on unpinned giant vertices outside $`C_0`$. At $`C_0`$ allow the edges within that component and **all** the preselected anchor requests. Set other incidences there to zero. Impose local parity zero on the allowed incidences except for one vertex of parity one. These are constraints on enabled tuples, independent of the public charge. The core words never change. The possible request assignments are precisely those of odd total, by summing and by eliminating on a spanning tree of $`C_0`$. Initially all requests are zero at the anchors. For the fresh test let the anchor equate activation to its chosen request, with all other incidences zero. This and every other new local set contain the previous zero tuple. Earlier installations are infeasible at activation one, so their requests are still forced to zero. A feasible fresh test supplies the one needed request and yields a row and extension set $F$. An infeasible one leaves all requests forced to zero and the extension set empty. The construction uses the already matched anchor edges and a **single** parity condition on their sum. It requires no disjoint routes through the core.

**Legal negatives.** In either case infeasibility is already witnessed by an inconsistent affine subsystem inside the giant, with no equation needed from the exterior. A sum of its equations gives $`0=1`$ by linear separation of the right side from the column space. Group this sum by physical vertex. The slopes at the ends of each edge coincide, and the right sides sum to one. Where no equation was used take zero slopes and right side zero. Return to the original addresses, preserving the odd sum since each translation contributes twice. Add the public singleton charge to the local right sides. This even vector is the incidence sum of edge offsets on the connected host, by spanning-tree elimination. Tables with those offsets and the common slopes cover every enabled tuple, including arbitrary exterior supersets. This proves membership in the original negative closure. The offsets are witnesses, never inputs to the substitution. The inconsistent system need not involve the physically charged vertex.

## Why a change is forced

At current physical word $y$ record the continuation's actual path of raw probes. The fresh substitution avoids changing any of them. On all substituted words having the same $H$ as $y$ the continuation therefore follows that path and gives the same answer, by determinism.

First suppose $`k=0`$. In the descending test, AND the output coordinates true at $y$. Since every test word is below $y$, this accepts exactly equality of observations on the test. It rejects every infeasible word. If every feasible word kept the same observation it would separate the hard block. Dually on the ascending test OR the coordinates false at $y$. It accepts every feasible word. If every infeasible word kept the observation this too would separate. Empty AND and OR have their usual constant values.

For $`k\gt0`$ let $a$ be the actual word of NOT **inputs** at $y$. Cut all uses of the NOT outputs to the complementary constants. On the resulting monotone circuit form the indicated AND or OR of the guessed observation. Sweep the cut producers backwards, attaching their cut inputs by OR at a guessed zero and AND at a guessed one. Matching guesses pass the tail. The first mismatch determines the result, accepting exactly for a lexicographically greater actual word off equality. At equality the tail is correct. Actual words are lexicographically monotone on comparable inputs by examining the first difference. Hence the descending probe tests equality of the pair, and the ascending probe tests inequality of the pair on the respective substitutions. This uses the [Lift2 comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) with a different final predicate.

There are at most $`s+P+2`$ distinct outputs to aggregate even with unlimited repeated wires. The shared cut circuit, sweep and aggregation together cost at most

```math
 (s-k)+k+(s+P+1)=2s+P+1 .
```

Only one comparison for one step would be needed to contradict hardness. Thus in the descending case retain a feasible word with a strictly changed pair. In the ascending case retain an infeasible one with such a change. Proceed with the new current input, choosing the next set after observing its own path. Monotonicity on transcript ties gives the claimed strict orders and distinctness. This proves (1) and (2). The argument works for every correct decision on the free gap because the fresh tests never evaluate a gap input.
