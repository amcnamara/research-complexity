# One weight selector for all logarithmic direct products

**PRODUCT · candidate for the circuit obligation.** Fix the [comparison](../../../../SPRINT.md) and every Lift2 reference below at `c060812c806717c8acbca153a2de1d39121b3dfc`. Use the [direct installation](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a` and its [compatible pin restrictions](../l3-product/pins.md) at `cb9cb2c48173da348bcd6f33c150d992ad24941a`.

## Scope and answer

Take the fixed ordered split graph on $v$ vertices, with all its labels, split trees, requests and matching in place and the singleton charge at the first core vertex. Write $`P=16v`$, $`\ell=\log_2 P`$. Each port indicates an allowed four-bit star of incident binary edge addresses. Let $U$ be the upward closure of coherent rows, one star per vertex from a single edge assignment. Let $V$ be the downward closure of table words. A table gives two bits per edge, common to its ends. A port is kept if the XOR of the four entries it addresses equals the charge there. Require zero error. Only physical binary AND, binary OR and unary NOT gates cost, each once, including input complements. Inputs, constants, wires, fan-out and depth are free. All circuits below are nonuniform.

Fix any constant $C$ large enough to include $`2T_0/\ell`$ eventually, where $`T_0=\Theta(\ell)`$ is the threshold in the installation. Take **all** direct image cubes formed from disjoint induced expanding owner sets of sizes

```math
T_0\le T\le C\ell
```

in this same graph. Use the fixed positive expansion lower bound of the packing premise. Allow different sizes in a packing, any number of pieces, all choices of reserved sockets, arbitrary permissions on every block, every order, every setting of other blocks and all subfaces of these cubes. In particular this includes further wire projections into these cubes, repeated wires, positive pins followed by a new marginal substitution and saved completions. Let $Q$ be the union, $`U_*=\uparrow(Q\cap U)`$, $`V_*=\downarrow(Q\cap V)`$. Both closures are taken in the full physical cube. There is no bound on the number of layouts.

One circuit on the physical ports with two output wires simultaneously gives

| Selected wire | Accept | Reject |
|---|---|---|
| $`F_+`$ | $U$ | $`V_*`$ |
| $`F_-`$ | $`U_*`$ | $V$ |

It uses $`O(P^{7/2})`$ gates and $`\ell-\log_2\ell+O_C(1)`$ NOTs, shared across both wires and all maps for every sufficiently large order. Thus **either wire alone** decides all the projected demands, even after keeping the indicated full side. Under the three [Lift2 lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) this is the minimum NOT count up to an additive constant at $`P^8`$, already on one guaranteed packing at $`T_0`$ with just its two generated sides. The upper bound needs only the host and the stated geometry of the included pieces.

The upper bound for $`F_+`$ follows from Lift2. The additional construction here uses independent local affine solutions for $`F_-`$ with arbitrary overlap. Both use the same count. The [large-scale obstruction](#a-necessary-distinction-at-larger-scales) tests the selector and all the local answers together. We do not conclude an upper improvement for full $`(U,V)`$.

## Start with one projection

An owner set $S$ uses the [physical region](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) $`U_S`$ of all tuple vertices and anchors on its cycles, their unit-tree interiors and the cell-tree interiors for the cycle edges and internal links only. We use the following facts of the direct map.

* Each tuple coefficient uses zero and, if permitted, one nonzero star. The selected incidences of that star are its retained cells and also its unit-tree edge at the marked socket. Omitted link coordinates are padded as in the installation. Each logical permission changes exactly one physical port. Cell trees impose even sums and the selected unit tree imposes odd total at its socket via its one anchor. Every local list is affine and nonempty.
* Only that anchor lacks the zero star in this piece. Unused incidences are zero. All edges leaving a piece have address zero there. Unused vertices allow just zero. The different pieces have disjoint vertices even when some skeleton links join them.
* A piece works exactly when supported binary tuple coefficients have matching cell sums across every logical edge and odd total at the marked socket. Then every socket has odd total by connectivity. Success gives a coherent assignment supported on internal edges of the piece. All pieces working gives $U$. Any failed piece gives $V$ even with arbitrary other permissions, by the affine inconsistency certificate of the installation. In particular every image point has exactly one of the two labels.

At a vertex $u$ of any physical input $x$ write $`A_u`$ for the affine hull over $`\mathbb F_2`$ of its enabled list, with empty hull empty. A common edge assignment in these hulls suffices to exclude $V$. Indeed write each table as $`p_e+s_e j`$ on address $j$. Its equations on the stars have incident coefficients $`s_e`$ and right sides $`c_u+\sum_{e\ni u}p_e`$ for charge $c$. They hold on the hulls, but their sum is $`0=1`$.

For one packing take the partition into these regions and the remaining singleton vertices. Test each part for a common edge assignment satisfying its hulls, leaving boundary addresses free. The conjunction accepts all $U$. It rejects every downward change of a failed image because the hulls in the failed piece are contained in its original affine lists, which already force zero boundary and are inconsistent. Alternatively fix all boundary addresses to zero in every part. The conjunction still accepts the upward changes of successful images. Now the local assignments glue to exclude all $V$. Both constructions are instances of the [two Lift2 local tests](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#local-boolean-functions), with the same price below. Fixing boundary values after taking the hull suffices here.

## Cover all regions without determining the partition

Use the [Lift2 net lemma](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/nets.md) with $`\eta=1/4`$. A fixed family $`\mathcal B`$ of at most $`P^{5/4}`$ sets, each using at most $`H\ell`$ ports for a constant $H$, contains a superset of every $`U_S`$. Include singletons. For clarity the geometry and count are as follows.

Group vertices by owner, assigning each internal link tree's interior to one endpoint. There is a constant upper bound $D$ on group size. The two cycle coordinates connect the tuple vertices by changing one coordinate at a time. The unit and assigned tree interiors attach to these connected groups. Each skeleton edge has a distinct intergroup edge. If a cut with smaller side $a$ cuts $d$ physical edges, at most $d$ groups split. Rounding each group to its representative leaves at least $`a/D-d`$ representatives on either side and cuts at most $`(1+\Delta)d`$ skeleton edges for maximum degree $`\Delta`$. Skeleton expansion $h$ gives physical expansion at least $`h'=h/(D(1+\Delta+h))`$.

Inside such a region take a maximal set of centers more than $`2r`$ apart for a fixed integer $r$. Disjoint radius-$r$ balls each grow to size at least $`(1+h'/4)^r`$ except possibly one that passes half the region. Every vertex is within $`2r`$ of a center. By assigning to centers and joining along a spanning tree of the resulting connected quotient, paths of lengths at most $`4r+1`$ connect the centers in a set of size at most

```math
1+(4r+1)DC\ell/(1+h'/4)^r.
```

Fix $`0\lt\delta\lt 1/16`$ and then $r$ large enough that this is at most $`\delta\ell`$ eventually. List the ambient radius-$`2r`$ neighborhoods of all connected sets of size at most $`\lfloor\delta\ell\rfloor`$. Doubling a spanning tree gives at most $`v4^{2(j-1)}`$ choices at size $j$, leaving slack for singletons. Bounded degree gives the port bound. The list is wired before seeing the input. No location, scale, center, active socket or label is supplied.

## Two outputs for the whole list

For $`B\in\mathcal B`$ let $`f_B`$ ask for simultaneous membership in the hulls at all its vertices, with free boundary as above. Put $`F_+=\bigwedge_B f_B`$. On a failed image take any $B$ containing the failed piece. Even with extra vertices, restriction of a solution to the piece would solve its inconsistent lists. This proves the first line of the table, including all downward changes. Compare [Lift2's stronger treatment of unknown regions](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md).

For the other line let $`D_u`$ be the span of all differences of two enabled stars at $u$, with the span of the empty set equal to zero. For nonempty lists this is the direction space of $`A_u`$. Both sets grow under adding ports. For $`a\in B`$ define $`g_{B,a}`$ by the existence of one binary edge vector $z$, zero off edges internal to $B$, whose stars satisfy

```math
z|_a\in A_a,\qquad z|_u\in D_u\quad(u\in B,\ u\ne a).
```

Call this a response at $a$. Every vertex is eligible. Use

```math
 F_-=\bigwedge_a\ \bigvee_{B\ni a} g_{B,a}.
```

On a successful direct image, zero itself works for each vertex with the zero port. At a selected anchor use any containing set of its piece. Extend that piece's coherent assignment by zero. Every other vertex in the piece has zero enabled, so its chosen star belongs to its direction space. Outside the piece even a different selected anchor has zero **in its direction space**, which is all this individual response requires. Adding ports preserves the responses.

Conversely choose one successful response per vertex whenever $`F_-=1`$. Extend each by zero and add them over the binary field. At $u$ its own response supplies a point of $`A_u`$, so the list is nonempty. Every other summand contributes a direction in $`D_u`$, including zero from outside. The sum meets $`A_u`$ everywhere, independently of overlap. This excludes all $V$. The choices are for the proof only. The circuit produces no assignments and never has to make the regions disjoint or select a common layout. The [Lean proof](Responses.lean) at `13250636180a4b028f5ae5a63bdd9055bc0a9ba6` checks this addition and the contradiction with a covering table given cancellation and odd total right side.

This use of directions matters. A set containing one whole piece and just an isolated selected anchor of another would fail a zero-boundary test enforcing actual lists throughout it. Conversely if the other stars could change arbitrarily there would be no reason the sum satisfied their equations.

## Physical circuit cost

Take the upper bound $`N=(1+H\ell)P^{5/4}\le P^{3/2}`$ on the number of local predicates eventually. Let $`h_0=\lceil H\ell\rceil`$. A predicate on $t$ ports has a signed Boolean circuit of size $`O((t+1)^3)`$. At each star there are constantly many possible affine equations. Use fixed truth tables to test which equations hold on all its enabled tuples. Impose them for a hull test, including the contradiction on an empty list. For directions, impose just the homogeneous versions. This works also on empty lists, where all linear functionals are then imposed with right side zero. The characterization follows by extending a basis of the difference space to separate a point outside a coset. Set the required boundary constants and use one variable per remaining edge. Binary elimination on linearly many rows and columns uses quadratic size per column by prefix selection of an unused pivot, broadcasting the row, updating other unused rows and finally testing zero rows for contradiction. Each bit operation costs constantly many signed gates.

Use the [shared restrictions and weight shift](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#the-shift-by-a-whole-interval) based on [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). We give the cost with individual output bits as in [Lift2's regional implementation](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md). Choose fixed $`0\lt c\lt H/2`$ so small that $`c\log_2(eH/c)\lt1/2`$. Put

```math
 w=\lfloor c\ell\rfloor,\qquad R(x)=\lfloor |x|/w\rfloor,\qquad m=1+\lfloor P/w\rfloor .
```

For a local predicate $f$ on the ports $I$ compute all unary cuts of $`|x_I|+wf(x_I)`$ by positive gates. Cut $j$ is zero below weight $`j-w`$, equals $f$ through weight $`j-1`$ and is one above. At a set of $d$ cleared inputs count only the remaining ones, retain the lower end $`j-w`$ and reduce the upper end to $`j-1-d`$. At $`d=w`$ use just the lower threshold. Otherwise guard the signed computation below and above the interval by those thresholds. Push signs to the inputs by keeping both polarities of each ordinary gate with De Morgan's laws. Cleared signs are constants. Replace each live negative literal by the recursive result clearing its bit.

Within the interval a true negative literal on a true input clears an absent bit and returns one, possibly by the shortened upper guard. A false negative literal on a false input clears a present bit. The predicate remains false by monotonicity and the weight is at most the shortened upper endpoint, so this returns zero. Thus on true inputs the supplied signs dominate the correct signs and on false inputs they are dominated by them. The simulation is monotone in the signs. This proves the recursion with the outside guards, also for intervals crossing zero or the top. If all bits clear early only constants remain.

For a fixed cut share the computation by cleared set. The number of sets is bounded eventually by

```math
\sum_{d=0}^{w}\binom{h_0}{d}
\le (eh_0/w)^w\le P^{1/2}.
```

All cuts together cost $`O((h_0+w+1)(h_0+1)^3 P^{1/2})`$ binary gates per predicate including the threshold tables. No physical NOT has been used yet. Append each outside port once to the local unary bits. A triangular threshold table on this list costs $`O((P+w)^2)`$ gates by updating every count with OR and AND. Its cut at $`(r+1)w`$ is exactly $f$ on rank $`R(x)=r`$, since the count is $`|x|+wf(x_I)`$. In particular the **same** rank is valid independently of which supports intersect or how many placements use a port.

Compute the raw weight cuts once for $`O(P^2)`$ binary gates. Route a single initial flag down a padded binary tree on $m$ indices. At each depth OR all conjunctions of a node's flag with the raw threshold for entering its upper half. With a unique active node this is its true comparison. One physical NOT complements this bit for the lower branches. ANDing the corresponding bit with each parent flag produces the next flags. Unattainable thresholds are constants. This takes $`O(m)`$ gates including exactly $`k=\lceil\log_2 m\rceil`$ NOTs. Their input word is the binary expansion of $`R(x)`$ in this order. For each local answer OR its cuts gated by the corresponding final flags. The two outer formulas cost $`O(N)`$ more gates.

Thus the network simultaneously returns all local answers and both output bits with

```math
 O(P^2+N(P+w)^2+Nm+N(h_0+w+1)(h_0+1)^3P^{1/2})
 =O(P^{7/2})\le P^8
```

eventually. All signs, crossings and choices are charged. Neither an oracle identifying the map nor an extra stock of negations per region is needed.

## Matching lower comparison

Take the guaranteed one packing at $`T=T_0`$ with $`M\ge \rho n/T_0=\Omega(P/\ell)`$ pieces. Here $n$ is the skeleton order. The [direct hardness proof](../l3-product/product.md#the-map-and-constants) uses the induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree inputs. Each block separately requires more than $`P^8`$ monotone gates. For any circuit of size $`s\le P^8`$ correct even just on that packing, all-positive completions must be accepted and one negative block with any other positives must be rejected.

Read its NOT inputs in topological order. Their word is lexicographically increasing in the weak sense, since until a first difference earlier NOT outputs agree and the next input is monotone with those outputs fixed. Start at top. At each step take the minimum word on positives of a fresh block, holding the previous positive choices fixed and later blocks at top, and keep a minimizing choice. The word must decrease strictly. Indeed if no decrease occurs, all these positives have the previous top word, and every negative has word at most that top word. Cut all NOT outputs to complements of the top guess. Starting with the cut output, sweep the guessed inputs backwards, using OR with the cut producer at a guessed zero and AND at a guessed one. On a match the tail passes, on a smaller first mismatch the answer is zero. This separates the block monotonically with at most $`(s-k)+k=s`$ physical gates, a contradiction. This is the [Lift2 comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md). Hence $`2^k\ge M+1`$. The upper and lower estimates compare decisions on exactly the same fixed family.

## A necessary distinction at larger scales

The direct maps also exist at $`T`$ much larger than $`\ell`$. Here is a test for any extension to all scales. Pick one connected piece on $`LT`$ sockets, with $L$ the cycle length. Fix any other pieces at successful words. For each vector $`b\in\{0,1\}^{LT}`$ enable at socket $u$ precisely the tuples for which the XOR of the first bits of the incident cell labels is $`b_u`$. Each alphabet is the fixed power of two of the installation. Exactly half the tuples at **each** socket are enabled. Therefore the whole vector of per-socket permission weights, the physical weight, the exterior and the layout are fixed. Nevertheless the answer is

```math
 \left[\sum_u b_u=0\ \text{in }\mathbb F_2\right].
```

For even total, choose edge bits with these incident parities on a spanning tree and extend to cell labels. The coherent tuples give feasible coefficients. For odd total, multiply the prescribed parities by supported coefficients and sum. Each socket has odd coefficient total, while matching cell sums cancel all edge terms. This is impossible. In particular varying a single socket flips the answer.

Every test that reads permissions at fewer than $`LT`$ sockets, even given this fixed profile, and is constant on one required side of this slice is constant on the entire slice. Every observation extends to either parity by changing an untouched socket. Thus **any** continuation receiving only this profile and such individually one-sided tests fails, regardless of the number of tests or the cost of their final combination. The same conclusion holds for adaptive probes with fewer than $`LT`$ distinct sockets on every path. This is a necessary compatibility condition for that form of pooling. On this slice unrestricted partial tests can read both signs of each bit from complementary tuple choices and combine them by parity. The condition gives no general lower bound on arbitrary circuits.

In fact with a single such piece and $`LT\gt H\ell`$ the two sides collide on **all** the local outputs above, even those without an individual one-sided guarantee. Every $`f_B`$ accepts, since the observed ports agree with a successful image after changing an untouched socket if necessary. Every response at a vertex other than the chosen anchor can be zero. At that anchor a response would have to solve the entire piece, because all other lists are linear, the selected anchor's list is fixed and the extension outside $B$ is zero. Odd total at every socket then requires a nonzero tuple at each, impossible inside $B$. Thus every response test at the selected anchor fails. Both answers produce $`(F_-,F_+)=(0,1)`$ with identical NOT inputs and identical local flags. This also witnesses the gap to the full host promise under the packing premise. A different use of the raw ports remains possible.
