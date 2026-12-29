# Paying for simultaneous parity cancellations

Use [the same graph, singleton charge and full closures](repair.md). Keep [both strengthened tests](interfaces.md), with $`r=3`$. There is a larger positive class including coupled releases. Even testing equality of every pair of vertex contributions leaves a [new hard product](reservoir.md).

## Relations sound without assuming inconsistency

For a raw input let $`\mathcal L`$ consist of all assignments of an edge bit $`b_e`$ to each edge and a bit $`t_i`$ to each vertex satisfying

```math
 t_i=\sum_{e\ni i} b_e s_e\pmod 2
 \quad\text{for each enabled star }s\text{ at }i . \qquad (19)
```

With no enabled star, $`t_i`$ is free. This is a homogeneous system. Every collection of common two-entry edge tables covering a word induces such an assignment with **odd** total of the $`t_i`$. Use their slopes for $b$. The fixed charge differs from the resulting $t$ by the edge offsets counted at each incident vertex. This is why it suffices to force even total. Keep the odd-total test **out** of (19).

A unit test certifying $`t_i=0`$ is [the local response](bypass.md#which-inputs-disappear-from-the-disagreement) at $i$ on the enlarged input $H$. Write $`L_i`$ for the OR of its successful region tests. Every member of $`\mathcal L`$ remains valid on $H$ because its slopes satisfy all the local difference equations, even at empty lists. A response gives an odd sum of enabled stars at $i$ and even sums elsewhere with all edge coordinates cancelling. Applying (19) gives the assertion. These tests already enter $`A=\bigwedge_i L_i`$.

We also compute positive implications **without using any rank flags**. Model (19) by a variable with at most 32 states at each physical vertex giving its incident slopes and $`t_i`$. Use binary equality of shared slopes. Initial absence of a state is an OR of its violating ports. Use [the absence iteration](bypass.md#two-positive-computations) through three vertices with one further extension. Join $i$ to a special vertex $0$ if all its singleton states with $`t_i=1`$ are absent. Join $`i,j`$ if every state pair with unequal contribution bits is absent. The special vertex represents zero. All joins are increasing in the ports and cost $`O(P^7)`$ in total. Surviving projections of every true solution of (19) imply that these edges certify equality throughout $`\mathcal L`$. Sound additional edges with positive circuits are allowed with their actual price.

## A short rank even with many active vertices

Fix an integer $`1\le b\le v`$ of order $`P/\ell`$. Number the physical vertices from one through $v$, with the special vertex first. Let $`C_{ij}`$ denote connectivity in the resulting graph, including self-connections, and $c$ the number of components missing zero. Take

```math
 a_i=\bigvee_{j\lt i} C_{ij},\quad
 n=\sum_{i=1}^v a_i=v-c,\qquad
 \rho=\max(0,n-v+b+1)\in[0,b+1] .
 \qquad (20)
```

This counts every vertex except the first in each component. Compute the connectivity by positive transitive closure in $`O(v^3)`$ binary gates and thresholds of $n$ and $`\rho`$ by unary counting. When $`\rho\gt0`$, $n$ is known exactly from $`\rho`$. For each $i$ recover $`[a_i=0]`$ by testing whether the sum omitting $i$ reaches this $n$. All omitted sums cost $`O(v^3)`$, including selection by the rank flags. Vertex zero is always first in its component.

For each vertex $j$ the bits $`C_{ij}\land[a_i=0]`$, including the corresponding bit at zero, now indicate its unique representative. Obtain the complement of each bit by OR of the others. For every representative compute parity of its class by a binary sum modulo two with both rails at each step. This costs $`O(v^3)`$ even allowing the separate complement ORs. We need the test

* $`\rho\gt0`$, and for every nonzero representative **either** its class has even size **or** one member satisfies $`L_i`$.

Use an OR of gated membership bits against the unit answers, and conjoin the class tests, ignoring a nonrepresentative by the bit $`a_i`$. Never charge a free negated input. Outside the positive rank range the test is gated off. Call the result $E$. It certifies even total on (19) since a whole class has one contribution value, forced to zero whenever a member is known zero. The zero component contributes zero. It follows that $`A^\dagger=A\lor E`$ rejects every negative. It is increasing on the full cube. Upon adding ports, components only merge and each already witnessed zero remains witnessed. Merging even classes preserves even size and absorbing any certified zero certifies the whole union. The active range $`c\le b`$ is also preserved.

### Shared selector

Use $`R_0`$ for the rank of [the earlier joint construction](bypass.md#joint-physical-price). Buy just one selector for $`R=R_0+\rho`$. Its thresholds are positive by OR over all splits of the desired threshold into nonnegative summands, costing $`O(P^2)`$ overall. Decode the exact pair $`(i,j)`$ by conjoining the flag at $`i+j`$ with $`[R_0\ge i]`$ and $`[\rho\ge j]`$. Sum equality makes these exact. This is why all edge predicates in (20) precede the original flags. The signed-response tests $`L_i`$ only enter **after** decoding. Use $`B_*`$ unchanged. All added work other than the selector is positive in raw inputs and its flags. The graph computation need never be copied at a different guessed rank.

With $`m=1+\max R_0+b+1=O(P/\ell)`$, using any valid upper bound of the same order for $`\max R_0`$, we have at most $`\lceil\log_2 m\rceil=\ell-L+O(1)`$ NOTs and $`O(P^7)`$ total. More generally $`b=\Theta(P/\sqrt{\ell})`$ gives the midpoint with the same fixed degree. Use [the joint receiver](receiver.md) or [the reviewed price with the added network charged once](interfaces.md#consequences-for-the-two-decisions) for a full decision with raw call only on

```math
 Z^\dagger=\{x:A^\dagger(x)=0,\ B_*(x)=1\}\subseteq Z .
```

The representative count is ordinary graphic rank. This use on certified equalities of the slope equations is distinct from bounding graphic nullity on a supplied edge problem as in [the earlier EVEN test](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md). Shared decoding follows the [joint total principle](../l3-merge/merge.md#recover-the-sum-and-pay-once-for-each-physical-gate).

## Many unknown correlated releases

Take [the hidden layouts](bypass.md#which-inputs-disappear-from-the-disagreement) with auxiliary graph of treewidth at most two. Drop independence of the incoming bits. Suppose their attainable subspace is generated by vectors of weight at most two. This allows an arbitrary system of disjoint groups with even parity required in each, as well as free and locked coordinates. No pairing, decomposition, location or grouping is supplied.

Every non-anchor has the zero star. Only $`O(P/\ell)`$ anchors are possible by the minimum piece size, so choose the fixed constant in $b$ to cover them. A successful piece gives $`L_i=1`$ at its anchor by using the solution with tree bit one and incoming bit zero, regardless of the other anchors. For a generator on just one or two coordinates consider the corresponding anchor or pair in the absence test.

If a violating assignment survives, extend it to the auxiliary graph with just the corresponding anchor leaves attached. Other incoming bits at the auxiliary vertices are free boundary coordinates here. The singleton or pair is contained in a root bag. Indeed attach leaf bags to a decomposition of width two and insert the first anchor in all bags if a pair needs a common bag. This has width at most three. [The extension proof](bypass.md#what-a-surviving-entry-certifies-locally) applies starting with either the singleton or the pair. Dot the auxiliary stars realizing that generator with the extended slopes. Their sums vanish since zero is also enabled. The internal edges cancel. Each incoming slope on the generator equals the contribution at its anchor by the allowed bypass choice. Thus a singleton forces zero or a pair forces equality. This contradicts the surviving assignment, so the corresponding edge to zero or between anchors is present.

On a success of the whole system take the incoming vector of the solution. It is one at every failed piece. In each nonzero class with no successful anchor its sum is zero modulo two by the generators just analyzed. All members of that class are failed anchors, so the class is even. This gives $`E=1`$. On a failed system $`B_*=0`$ by [the interface proof](interfaces.md#consequences-for-the-two-decisions). The increasing guarantees extend to complete upward and downward closures. The same argument needs only that a successful incoming vector be generated by such small vectors in the attainable space. The whole subspace need not admit that generating set.

Thus one decision at the restricted upper endpoint covers **all negatives** against this union of positives, as well as the reverse one-sided coverage by $`B_*`$. The [absolute minimum argument](residual.md#order-of-choices-and-the-midpoint) applies separately to either enlarged restricted obligation. An adversary using only those required signs cannot force a growing improvement from minimizing the decision. The [remaining product](reservoir.md) tests where this argument stops.
