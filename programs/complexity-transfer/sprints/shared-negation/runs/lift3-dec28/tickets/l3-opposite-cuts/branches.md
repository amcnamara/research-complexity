# One decision on unknown placements

Use the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). The ordered four-regular host, labels, split trees, matching, requests and singleton first-core charge are fixed before any circuit. There are $v$ vertices and $P=16v$ ports. An enabled port supplies a binary tuple on the incident edges. Accept all supersets $U$ of coherent assignments of the edges, and reject all subwords $V$ of the common two-entry edge table columns satisfying the prescribed local parity equations. Put $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Pay for every binary AND, binary OR and unary NOT once including complements and all observations. Wires, fan-out, depth, constants and raw inputs are free. Use deterministic nonuniform circuits with zero error.

**Claim.** On every sufficiently large order one circuit on both full closures uses $`O(P^6)`$ gates and at most $`\lceil\ell\rceil-17`$ NOTs. Its actual NOT inputs followed by its answer change just $`O(P/\ell)`$ times on **any one comparable chain of promised words** from the union of the two classes below. In particular, the output itself can be the only ordinary tap in an ancestor-closed cut. The earlier NOT inputs and outputs can all be given as well. All these bounds hold simultaneously, with the classes chosen before inspecting the circuit and the individual layouts, openings, donors, locations and orders chosen afterwards. No report is required beyond the decision.

* [Sparse active data](#sparse-active-data) include every basic routed placement of the [previous opposite families](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-chosen-ranks/opposite.md) with any number of openings, all earlier histories and arbitrary allowed exterior padding. The same circuit works when the active locations change between steps.
* [Trees with small attached regions](#trees-with-small-attached-regions) include a linear number of potential pair positions and a product of order $`P/\ell`$ separate hard tasks. No bound on the size of the tree is needed. The structure may vary between words. This part uses the available [logarithmic regions](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#how-many-regions-are-needed) and also works with any fixed catalogue of the indicated size.

We build two bits $A,B$. On the promise, $A=1$ certifies acceptance and $B=0$ certifies rejection. On the specified classes they agree. Only the coarse indices described below are needed to compute both with positive gates. All implementations use the fact that consistency of the **row affine hulls** is sufficient for acceptance on the promise. Any coherent row supplies consistency. Every local equation of a covering column is affine and holds throughout the corresponding hull. On a consistent choice the edge contributions would cancel in pairs, contradicting odd total charge. Retain an empty list as an empty hull.

## Sparse active data

Call a vertex a source if its zero tuple is absent. Write $z$ for the number of sources. Mark an edge if each endpoint offers some tuple taking value one on that edge. Let $T$ contain all sources and all vertices reachable from them by marked edges, and put

```math
 a(x)=\sum_{i\in T}\sum_b x_{ib}.
```

Choose bounds $Z,W$ such that $`(Z+1)(W+1)=O(P/\ell)`$. Take for example $`Z=\lfloor P^{12/25}\rfloor`$ and $W=16Z$. We will be exact whenever $`z\le Z`$ and $`a(x)\le W`$. Reject any empty row by a separate positive guard.

At such an input restrict the affine consistency test to the rows of $T$, setting every edge leaving $T$ to zero. No coherent witness can put a one on a crossing edge. Conversely every solution of the restricted system extends by zero, since every other vertex offers zero. Thus these rows and their names suffice, even if the omitted exterior contains a dense system. The [basic routes](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-chosen-ranks/forced.md#constancy-on-the-directed-tests) use $`O(v^{7/16}(\log v)^{O(1)})`$ vertices. Every source is on a route, and unused incidences on the routed side are fixed zero. So $T$ fits the bounds regardless of the number of openings, even if arbitrary menus are used on the routed coordinates and the padding varies at each step.

### Positive cuts for the active data

Let $b=v-z$. At each guess $`v-Z\le j\le v`$ gate by $`[b\ge j]`$. At equality, for each vertex test for at least $j$ zero ports among the other vertices. This supplies exactly the missing sign of its zero port. Use these signs as the source bits in a positive reachability calculation with the raw marked edges. Denote the computed reached flags by $`T_j`$. Compute $`a_j`$ by counting raw ports gated by those flags. Use the maximum $s$ of zero and all enabled candidates

```math
 1+(W+2)(j-v+Z)+\min(W+1,a_j).
```

All unary cuts are positive. Each earlier guess loses even at its clipped maximum. A larger guess is disabled. Thus $s=0$ if $`z\gt Z`$, and otherwise $s$ gives both $b$ and $`\min(W+1,a(x))`$. In particular the range has $`O(P/\ell)`$ values. No ordering of the reachable sets between different guesses is needed.

At the exact index use separate flags for the matching guess and the count. In the unclipped case recover both signs of every reached port $`x_{ib}[i\in T]`$ by testing whether the other reached ports reach $a(x)$. Nonempty rows then give membership in $T$ in both signs. The unrestricted upper and lower bits for this branch can be set equal to the restricted consistency result. In the two overflow cases use zero and one respectively. On an empty row set both bits to zero. This is exact wherever promised above and safe on the entire input. All decisions about clipping use flags of the actual index.

Positive reachability uses at most $v$ rounds of propagation along a bounded-degree graph. Quadratic threshold tables per guess and all omitted counts cost at most $`O(P^4)`$ gates even with separate copies per guess. Once flags are matched, only one affine computation is needed at $`O(P^3)`$ by [binary row insertion](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#direct-gate-check-for-the-projection), using both supplied signs and De Morgan duals. The two caps can be asymmetric. In particular one may have many sources with few reachable ports or a single source in a much larger active set.

## Trees with small attached regions

Here is a different way to certify both signs at one coarse index. Use a prescribed family of at most $`P^{5/4}`$ sets of at most $`H\ell`$ ports apiece, for fixed $H$. Include single vertices. A boundary edge of a set of vertices has just one endpoint in the set. At every vertex use its list hull and its difference space, the span of differences of enabled tuples. Empty rows can again be rejected separately. For each set and each boundary edge $e$ ask two questions.

1. Do the difference spaces permit internal agreement with $e$ one and every other boundary edge zero?
2. Do the row hulls permit internal agreement with $e$ one, leaving all other boundary edges free?

Both tests are increasing in the raw ports. Both have ordinary signed circuits of size $`O((1+H\ell)^3)`$ by elimination. Use the [shared weight shift](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) for both families. Briefly, choose $`w=\lfloor c\ell\rfloor`$ for sufficiently small fixed $c$. A unary cut of the local weight plus $w$ times the test agrees with that test through a width-$w$ interval. In its two-rail implementation replace each missing input sign by the same guarded calculation with the bit cleared and the upper endpoint reduced by one. A true absent literal on a true instance preserves the input or triggers the upper guard. Clearing a present bit on a false instance preserves falsity and stays below the new upper guard. Share by cleared subsets through size $w$. There are at most $`P^{1/2}`$ such subsets for small enough $c$. Append the outside ports once to these unary bits and count. At the flag of $`R=\lfloor |x|/w\rfloor`$ the cut at $(R+1)w$ gives the exact answer. With at most $`P^{3/2}`$ outputs this costs $`O(P^{7/2})`$ gates, including the counts. The [independently checked calculation](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#paying-for-the-two-outputs-together) uses the same bounds. In particular the flag is common to all regions and both signs. The additional tests are paid internal work.

### Lower certificate by adding directions

Use one coordinate per physical edge. Regard every local difference as a vector supported on its incident edges. Start a list of derived unit vectors with the yes answers to question 1. Each is in the span of all embedded differences since summing the internal solution cancels every internal edge. At any vertex derive the unit on an incidence if some local difference has a one there and all its other ones are already derived units. The invariant follows by addition modulo two. Iterate for $2v$ rounds, sufficient for closure.

Try every vertex $o$ as a source. Require the zero tuple everywhere else and one offered tuple at $o$ all of whose ones are derived units. Accept if any such test passes. Indeed this initial selection of tuples has a discrepancy vector equal to a sum of local differences. Add a realizing combination at each vertex. This leaves the modified tuples in their affine hulls and eliminates the discrepancies on **all** edges. This test therefore never accepts a negative. It allows repeated use of a direction through different derivations. There is no need to recover consistent choices of the derivations themselves.

### Upper certificate by removing unsupported values

Start with both values on every edge. Retain a one only if every test of question 2 there passes. In parallel retain each value only if each endpoint has an enabled tuple with that value and with retained values at its other incidences. Intersect with the previous flags. Iterate for $4v$ rounds, sufficient for closure. Require nonempty value lists and an enabled tuple at every vertex consistent with the resulting lists. This is positive and never rejects a coherent row, since those choices survive every round. The circuits for the two propagation procedures cost $`O(P^2)`$ gates beyond the shared regional answers, using constant row size and all possible sources.

### Exactness without the layout

Take any tree of physical edges with one source at a leaf requiring one on its tree edge. Other used vertices have linear lists containing zero on their used edges. Pin their unused incidences to zero. In place of any terminal subtree one may attach a connected piece by one edge. Its rows have linear lists, with unused incidences pinned to zero. It must lie inside a catalogue set leaving the attaching edge on its boundary. Extra vertices in that set must offer zero. Outside the construction each vertex offers zero with arbitrary padding. Extra host edges are harmless when pinned on the active side.

An attachment can always take zero. If it can take one, it supplies the unit of question 1 by extension with zeros on the rest of its catalogue set. If it cannot, the test of question 2 on that set fails. Indeed agreement inside the attachment is required and all other exits are pinned. The two tests can use different sets. For the direct permission tasks use the [net of guest regions](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#cover-all-regions-without-determining-the-partition) intersected with the guest before taking tests. This keeps the whole installed piece, leaves its single core request exposed and excludes the source. All connected expanding owner sets of the specified fixed logarithmic size bound are covered, independently of the chosen packing.

If the upper certificate passes, start with the source and follow supported tuples down the tree. There are no conflicts between different descendants. Any one entering an attachment is feasible there by question 2, and zero always works. This gives a coherent choice with zero outside. Conversely on a coherent choice derive every unit used towards the source, from the leaves inwards. A used attachment gives its unit as above. At a nonsource vertex with parent edge one the chosen tuple is a difference from zero. Its child edges with ones already have their units, so the parent unit follows. In particular the required source unit is derived. Thus the lower certificate passes as well. This proof works when the tree is the whole active object, with no attachments at all. It also works on a long hidden tree with many attachments, and does not charge a guessed tree, its location or the list of active edges.

## One physical search and a full fallback

Take the OR of all lower certificates and AND of all upper ones, using the empty-row guard. Write $A,B$ for the results. They satisfy $`A\le\text{answer}\le B`$ on both closures and agree there on the stated union. The two coarse indices $s,R$ have positive cuts. Their sum $Y$ has $`M=O(P/\ell)`$ slots including zero. At flags for a sum, AND of lower thresholds at complementary summands gives exact split flags. Thus the two certificates use only positive computations once the sum is known.

Use [coarse and fine selection](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-switches/transcript.md#suppress-the-fine-search) with the [reviewed width-seven circuit](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#application-with-the-graph-fixed). Its raw nondecreasing index $u$ has $`N\le v/8400+1`$ slots, with positive unary cuts and positive postprocessing given the correct index. Choose a power of two $`t=\Theta(\ell)`$ with a sufficiently small fixed multiplier. First search

```math
 S=Y+\lfloor u/t\rfloor .
```

Recover both summands by the split flags. For the low digits of $u$, search the thresholds, for $`1\le i\lt t`$,

```math
 A\lor\left(B\land\bigvee_{j=0}^{\lceil N/t\rceil-1}
   ([\lfloor u/t\rfloor=j]\land[u\ge jt+i])\right).
```

If $A=B$ the result is zero or $t-1$ according to that bit. Otherwise on a promised word one recovers the true remainder. Reassemble the index with positive flags, drop invalid slots, and return $`A\lor(B\land G)`$ for the reviewed positive answer $G$ at that index. Either search uses one shared NOT per depth by bisecting the range, ORing active flags ANDed with the selected halfway thresholds and complementing once. The NOT inputs give the actual digits. The number of slots satisfies

```math
 t(M+\lceil N/t\rceil)\le t(M+1)+N
 \le v/8192\le 2^{\lceil\ell\rceil-17}
```

eventually by the choice of multiplier. Thus the claimed NOT count holds, including ceilings. The costs above and $`O(P^3)`$ extra gates for sums, routing and flags are absorbed by the reviewed $`O(P^6)`$ bound. In particular the price is below $`P^8`$ eventually. The two certificates alone at index $Y$ cost $`O(P^4)`$ with $`\ell-L+O(1)`$ NOTs and decide the restriction, with both one-sided guarantees elsewhere.

On a comparable chain in the stated union the answer can rise at most once. The early digits give an increasing index of range $`O(P/\ell)`$ and the late digits depend just on the answer. This proves the claim even if membership in the two classes alternates along the chain. No bound better than linear is claimed for that circuit on arbitrary chains outside the union.

## Every split of the cut budget

Let $k$ be the actual number of NOTs above, $p$ the integer of their inputs, first gate most significant, and $D$ the answer. The unary cuts of $2p+D$ are positive with $`O(P^6)`$ gates **per cut**. Indeed at a proposed comparison word fix the NOT outputs to the complements of its first $k$ digits, then compare the resulting positive signals including the final answer to the proposal. The first mismatch before the answer is authoritative. At a matched prefix the next actual signal is exactly the computed one. Comparison to a constant is a fold with AND and OR. This is the [ordered comparison](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-ordered-signs.md). All the cuts together cost $`O(P^7)`$.

For any $`0\le u'\le k`$ use the first $u'$ NOTs to select a block of $`l=2^{k-u'}`$ consecutive indices of $p$ by its unary thresholds. Besides the signed inputs and outputs, export for each $`1\le i\lt 2l`$ the bit

```math
 \bigvee_j\left([\text{selected block }j]\land[2p+D\ge 2lj+i]\right).
```

This [within-block coding](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/bypasses.md#what-the-matching-decisions-have-to-do) allows the decoder to select the remaining digits with $k-u'$ NOTs using even thresholds and then to return the chosen odd threshold. The gate price stays $`O(P^7)`$ for all splits. At $u'=0$ even the entire cut is positive. The actual inputs of the selector NOTs, exported bits and final answer are functions of $2p+D$. Hence the same upper bound on changes holds for all the ordered cut coordinates, at every split. This holds even if each mark uses only its own ancestor NOTs in the comparison. The capacity $`(r+1)2^{u'}`$ here is of order $P$. The statement concerns the actual joint changes on the tests.

## What counts as a consistency observation

The constructions need **no designated input** giving the answer to a fixed simultaneous query on the whole raw word as in [the query model](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-chosen-ranks/opposite.md#allowed-tests-and-charge). They use the allowed raw computational paths. In particular an elimination on selected data with supplied signs is charged actual gates. One can even prevent any wire from computing such a Boolean query on the full cube, including accidentally. This distinction matters if the observation is identified by its truth table.

A nontrivial query in that model accepts every coherent singleton row and rejects the empty input. On concatenations with exactly one tuple at every vertex it tests vanishing of its forms. A decision agreeing there with a query forces the common kernel to be exactly the coherent subspace. Indeed if the two ends of an edge disagree, unit slope on that edge gives odd total and the spanning-tree offsets give a covering column. A query with that kernel on the full cube therefore tests either actual coherence or agreement of the affine hulls.

At one root choose two disjoint triples of nonzero tuples, each consisting of two independent unit vectors and their sum, using the first two and the last two coordinates respectively. Let $`g_1,g_2`$ have these respective lists and only zero elsewhere. Both are gap words. No tuple at the root can be extended, and both root hulls contain zero. Let $I$ be the OR of containing $`g_1`$ and containing the all-zero coherent row. Put $`J=[x\not\subseteq g_2]`$ and let $K$ require some enabled nonzero tuple anywhere. All three are positive. Set $`M=J\land K`$.

Mask every input and every constant one of the computation by $M$, and AND each NOT output with $M$ before any use. Return $I$ OR the masked result. On promised masks above $`g_1`$ the answer must be positive, and below $`g_2`$ it must be negative. If $K=0$ any coherent word must use all zeros. This proves correctness. The answer at $`g_1`$ is one and at $`g_2`$ zero, ruling out both possible full kernels as decision queries. Every masked ordinary signal is zero at the all-zero coherent row. Each naked NOT output is one on the empty input. Raw inputs, constants and the subcomputations of $I$ fail at a coherent row or accept the empty input. Nonempty ORs building $J,K$ accept some one-port word with another row empty, impossible for either query convention. The mask itself fails on the all-zero coherent row. This verifies the assertion for the entire circuit, including the version with the within-block exports. There is no new NOT and only $O(P+k)$ extra gates. The input mask switches at most once on a chain. The final OR can be implemented behind a cut by exporting $I$ as one extra bit, or one may tap the final answer directly.

This last test is about exact query functions. It says nothing against a convention that charges any **local simulation**, arbitrary substitution into equations or any computation agreeing with a test just on the promise as a high-rank primitive. On singleton rows the promise itself already forces the full equality answer. On the two full closures both complete consistency conventions give a valid answer, irrespective of the implementation.
