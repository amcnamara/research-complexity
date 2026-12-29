# A smaller disagreement on the same raw ports

CERT · circuit · candidate

Use the [fixed experiment and gate model](repair.md) and write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Keep the actual [two predicates](../l3-projected-budget/budget.md#two-outputs-for-the-whole-list) reviewed at [`e19221c`](../l3-review-projections/review.md). Use the physical neighborhood list including singletons. Write $Z$ for the raw set with $`(F_-,F_+)=(0,1)`$. A solution on $Z$ need only decide $`U\cap Z`$ against $`V\cap Z`$. It gets no flags.

**Result.** There are two monotone maps $`D,H`$ of the raw ports with $`D(x)\subseteq x\subseteq H(x)`$. Put

```math
 A(x)=F_-(H(x)),\qquad B(x)=F_+(D(x)),\qquad Z'=\{x:A(x)=0,\ B(x)=1\}.
 \qquad (1)
```

Then $`A|_V=0`$, $`B|_U=1`$ and $`Z'\subseteq Z`$. A single implementation at every sufficiently large order has $`O(P^7)`$ total gates and $`\ell-L+O(1)`$ NOTs. Either wire decides both signs on the closure family below. In particular **all** placements and lengths of [the mixed locked and free paths](../l3-residual-cost/paths.md) at `992f5944f00a80ac3c6e9b817d899dab97179261`, with arbitrary permission vectors, are covered together. This includes whole hard products inside $Z$. The graphs, charges and tables stay unchanged.

## Two positive computations

Use a variable at each physical vertex taking one of sixteen stars, with equality of the bits on each common edge. We need two different local domains.

* For the first, a star must be enabled. For the second, a star $b$ is allowed at $u$ if $`b\cdot(s+t)=0`$ over the binary field for every pair of enabled stars $`s,t`$ there. In the second system $b$ describes **slopes**, with the same bit at both ends of each edge. If common tables cover $x$, their slopes are a solution. Indeed the entries at an edge are $`a_e`$ and $`a_e+b_e`$, and the parity check has the same value on both stars.
* Take $`r=3`$. Initially keep all locally valid assignments to sets of at most $r$ vertices, including the empty assignment. In each parallel round require that an assignment is still present, all restrictions are present and for each one additional vertex there is a locally valid extension with **every** restriction to at most $r$ vertices present. Stop after as many rounds as there are entries. Any change removes an entry. The projections of every global solution survive by induction.
* In the first system compute presence. In the second compute **absence**. Initial absence at a vertex is an OR of pairs of enabled bits with nonzero tested dot product. Inconsistent internal values are known statically. For the second update, exchange AND and OR in the presence rule and use the corresponding absence bits including initial invalidity. All gates in both computations are positive. Each domain has constant size. There are $`O(P^r)`$ entries, $`O(P)`$ work per entry per round and $`O(P^r)`$ rounds, for $`O(P^{2r+1})`$ physical binary gates including all copies.

Let $`D(x)`$ be the surviving singletons of the first system. Every coherent row inside $x$ survives. In the second system flag edge $e$ if at either endpoint every singleton with $`b_e=1`$ is absent. Take $`H(x)`$ to contain each enabled star and every star obtained from it by flipping any subset of its flagged edges. This is another $`O(P)`$ monotone gates since the degree is four. **Every table covering the input covers the result**. Its slope on any flipped edge has to be zero. Thus (1) has the asserted validity even on arbitrarily modified inputs of the two closures. The inclusion follows from monotonicity of both reviewed predicates.

### What a surviving entry certifies locally

Suppose we inspect a subset of the variables and only a subset of the equality edges between them. Keep the same unary constraints or relax them. If the inspected graph has a tree decomposition with bags of size at most $`r+1`$, any surviving singleton there extends to a solution of this smaller system. Root at a bag containing the singleton. Merge identical adjacent bags. Fill the bag starting at the singleton, using the extension rule and keeping the partial assignment while its size is at most $r$. For the last vertex of a full bag the rule gives all needed restrictions and local validity. Pass each child just its intersection, of size at most $r$, which is present. Repeat. The running intersection property ensures agreement and every tested edge is covered. This is the standard [consistency argument](https://doi.org/10.1007/978-3-540-73420-8_26) applied to consequences on a subgraph. We never assume bounded treewidth of the host.

## Which inputs disappear from the disagreement?

Use any disjoint direct pieces in the [reviewed range](../l3-projected-budget/budget.md) with any permission vectors. An ordinary anchor has its tree bit $`u_i=1`$. A bypassed one has $`u_i+d_i=1`$ on this bit and one outgoing edge into the auxiliary network. Allow both choices. All other anchor incidences are zero.

On a disjoint set of auxiliary vertices choose **any** graph of used internal edges of treewidth at most three, plus the incoming edges $`d_i`$. In particular chords may be unused. At each auxiliary vertex allow any binary linear subspace of stars zero on unused incidences. All remaining vertices have just zero. Keep the original fixed physical graph throughout. Require that projecting the solutions of the auxiliary system onto its incoming bits gives a coordinate subspace. Equivalently, every incoming bit which can be one can also be one **alone**. Call these bits free and all others locked. Count ordinary anchors as locked. No decomposition, labels, layout, or status bits are provided to the circuit.

A piece succeeds if it has a solution with $`u_i=1`$. The decision on this family is the conjunction of locked successes. Indeed any coherent row requires them. Conversely take the sum of the auxiliary unit witnesses to set all free incoming bits to one. Take zeros inside the free pieces, use the locked solutions, and respect all unused incidences. If there is no solution, all lists being affine, the contradictory linear combination gives actual common slopes and odd total right side. Offsets on a spanning tree correct to the first-core singleton as in [the direct map](../l3-product/product.md#the-map-and-constants). This is an element of $V$.

**Failed lock.** At an incident auxiliary vertex the first system has no surviving singleton with that incoming bit one, by the local consequence just proved. The same holds at the anchor by extension across that edge. Thus the hull of $D$ there either is empty or forces $`u_i=1`$. At every other vertex in the failed piece the hull is contained in its original affine list. A free-boundary test on any region containing this piece now fails. That test is a conjunct of $B$. In particular this works when a long unused route would let every original test pass.

**All locks succeed.** At a free incoming edge suppose a singleton of the slope system survives at its auxiliary vertex with slope one there. Extend it through the used auxiliary graph by the local consequence. At each vertex take its dot product with the star of the auxiliary solution advertising just this one incoming bit. It gives zero because that star and zero are both enabled. Summing over auxiliary vertices cancels each internal edge twice. The one incoming slope must be zero, a contradiction. Hence that edge is flagged. Flipping it in the anchor choice $`(0,1)`$ supplies the zero star at the free anchor in $H$. Every vertex now has zero except possibly the locked anchors. For a locked anchor take the successful local solution, with all crossing incidences zero. It is a response on any containing region. At every other vertex of its piece it is a direction because zero is present. Outside the piece use the zero direction, available even at anchors missing the zero star. A zero star elsewhere gives its own response. Thus $`A=1`$.

The conclusions extend to the **union** of all supersets of successes and all subsets of failures by monotonicity. One may include an isolated extra choice between zero and a nonzero star if a neighboring incidence used by the latter is forced to zero on the other side. This cannot supply a solution on failure, and neither proof needs the extra star. In particular one may add the [marker](residual.md#one-raw-repair-inside-the-original-disagreement) used below. For this variant keep the marker off the pieces and auxiliary graph, with its used edges leading only to unused incidences. The lock proof inspects only the piece and the auxiliary graph. The additional star and zero form a linear space.

Independence of the incoming bits is used twice. For the relation $`d_1=d_2`$ neither bit is locked individually but the dual can support the pair of slopes $`(1,1)`$. One cannot just fill both zero stars by this proof. No conclusion about all interacting bypasses follows.

## Joint physical price

After the two positive computations regard $`D,H`$ as a list of $`2P`$ feature wires including repetitions. Implement the [reviewed unary correction](../l3-review-projections/review.md#paying-for-the-two-outputs-together) on formal independent inputs, then substitute these wires. Local support size remains at most $`C_1\ell`$ for a fixed constant $`C_1`$, since each local predicate reads its own copy of the specified ports. Append the other feature inputs in the unary correction once per test. The common rank is

```math
 R=\left\lfloor (|D|+|H|)/\lfloor c\ell\rfloor\right\rfloor,\quad
 k'_0=\left\lceil\log_2(1+\lfloor 2P/\lfloor c\ell\rfloor\rfloor)\right\rceil
```

for the sufficiently small fixed $c$ in that proof. Computing the rank thresholds and the two answers from the flags costs $`O(P^{7/2})`$ binary gates. Producing the flags takes $`k'_0`$ NOTs and $`O(P^2)`$ further binary gates. This uses no independent-bit assumption after substitution. For forests one can take $`r=1`$ throughout, for price $`O(P^{7/2})`$ including preprocessing. The general exponent seven is fixed even if the networks have order linear in $P$.

In particular a raw $G$ required **only on** $`Z'`$ gives a full decision $`A\lor(B\land G)`$. For $u$ binary gates, $`k\le\lceil\ell\rceil`$ NOTs in $G$, $`h=\max(k,k'_0)`$ and $`d=\lceil\log_2(h+1)\rceil`$, pay

```math
 h+3\ \text{NOTs},\qquad (2d+3)u+O(P^7)\ \text{total}. \qquad (2)
```

Use [the reviewed merge](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1`. Its additive rank is used through positive thresholds and its range. Both hold here. Use raw inputs for $G$ and substitute the features only for the rank and the two local networks. Their production is shared once, with no replication in binary layers of $G$. The two final binary gates are included. Hence $`u+k=o(P^8/L)`$ suffices at the literal cap and $`u+k\le P^8`$ suffices at any fixed degree above eight. Neither estimate presumes a solution on $`Z'`$.

The monotone pruning side overlaps [Lift2 affine support](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/affine.md) and [tree messages](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md). The consistency theorem is classical. The additional use here is to propagate **the absence of possible slopes** to enlarge the positive lists while retaining every covering table, then run both tests and one residual call at a common price. The new application has no independent review.
