# A single true witness and many locally possible labels

Use the [fixed host, charge, and budgets](price.md) throughout. We construct increasing chains of negative words. At each step the actual witness stays the same, even its vertex right sides. Yet a specified locally supported label disappears. There are $`\Omega(P/(\log_2\ell)^2)`$ such steps. The initial ambiguity persists on $`\Theta(P)`$ sites of **one** connected odd component even after all the steps. Here $`\ell=\log_2 P`$.

The vertex tests include arbitrary regions of order $`O(\ell)`$ with any fixed constant, even simultaneous restriction and extension on all such domains. On the address side we also handle [the earlier fixed masks, crossing templates and regional messages](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/limit.md). On the label side we will allow [many different predetermined filters](barrier.md). The estimates concern actual inputs on the pinned host.

## Placement

Take $H$ to be the entire original subcubic guest before filler. Its order $N$ is $`\Theta(P)`$ and its edge expansion is at least a fixed $`\delta\gt0`$ by the [zone count](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/nets.md#coverage-of-the-given-pieces). The underlying skeleton has order $`\Theta(P)`$ too. Use the simultaneous packing at order

```math
L=\lceil\ell^3\rceil .
```

Keep $`t=\lfloor\epsilon P/L\rfloor`$ disjoint induced skeleton pieces, with $`\epsilon\gt0`$ sufficiently small and fixed. In each, take one [regular list](blocks.md) with

```math
n=\lfloor c L/(\log_2 L)^2\rfloor
```

variables, choosing a sufficiently small fixed $`c\gt0`$. Its simple subcubic graph has size $O(n)$ counting vertices and edges. Realize a subdivision inside the skeleton piece by the [elementary walk and local lemma argument](https://github.com/amcnamara/research-complexity/blob/fbeae88f113c556000cfca2f6170ee53e00ff0aa/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#elementary-routing-bound-used-in-1). As in [its skeleton application](https://github.com/amcnamara/research-complexity/blob/fbeae88f113c556000cfca2f6170ee53e00ff0aa/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/simultaneous.md#attach-the-span-predicate-with-all-multiplicities-paid), for maximum degree $`\Delta`$ use transition probability $`1/(2\Delta)`$ on each incident edge. The gap bound is the square of the piece expansion divided by $`4\Delta^2`$, by the superlevel calculation there. Thus mixing takes $`O(\log L)`$ steps. Each forbidden overlap has probability $`O((\log L)^2/L)`$ and meets $O(n)$ other events in the independent random seeds since the graph being embedded is subcubic. This uses no additional minor theorem.

We detail an extra detour to make the number of ambiguous sites linear. At one occurrence of the reserved mark of each piece, lengthen a cycle wire by a round trip along a simple skeleton path of length $`\Omega(L)`$ from that occurrence. Such a path exists. Depth-first search when $`\lfloor L/3\rfloor`$ vertices have finished exposes a linear stack by expansion, since every edge leaving the finished set goes to that stack. Connect the desired starting point to the stack path by a shortest route, then take the longer half from that first meeting. The outgoing and returning traversals use separate physical wires.

### Realize the detour and subdivision in the host

Use the [original cells, sockets and tuples](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set). A skeleton link carries at most three traversals, one from the old subdivision and two for the detour. Give them distinct cell indices on the link. Inside each skeleton vertex the necessary connections are disjoint groups of two or three ends. The original subdivision calls for at most one group. The outward and return passages call for at most two more. At the start replace the selected cycle incidence of the trivalent group by the outbound wire and join the return to the old cycle incidence separately. At the far end join outbound to return.

Give each group a distinct cycle index. Use tuples having this index in both cycle positions and, when a link end is needed, the specified traversal index in the link position. A group can use several different tuples at the same socket since their link indices differ. Use an arbitrary tuple of that cycle index at every other socket. All required tuple vertices of this group are connected through the cell trees of the chosen index around the socket cycle, using only the specified leaves. Retain a minimal tree spanning just the two or three ends. It is a path or a three-arm tree, allowing one terminal to be the branching point. Different groups have disjoint trees and distinct tuple vertices. Connect the two ends of each traversal in its link cell tree. This uses only existing edges, with distinct interiors and ample indices. Suppressing degree-two sites now gives the desired trivalent graph. In particular no unintended constraint is imposed by other edges of the host.

Write $R$ for the union of these physical subdivisions. At each piece its edge and vertex counts are $O(L)$ by the [fixed size bound](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/layout.md#fixed-choices-and-sizes), and the designated variable cycle has length $`\Omega(L)`$. Choose $`\epsilon`$ small enough that $`|E(R)|\le\delta N/16`$. The total number of marks other than the reserved ones satisfies

```math
M=\Theta(tn)=\Theta(P/(\log_2\ell)^2).
```

## The words

Choose any even edge set $F$ of $H$ avoiding $E(R)$. Later we choose one against the prescribed address-side tests. All other edges of the host, apart from $F$ and $E(R)$, are called primary. Their spanning graph $`G_0`$ is connected with fixed positive edge expansion $`\delta_0`$. It contains the untouched cubic core and every request. Indeed on the side of a cut with at most half the core, of total size $s$ with $i$ core vertices, the boundary is at least $`\max(\delta_c i,s-2i)`$ where $`\delta_c`$ is the core expansion. This is at least $`\delta_c s/(2+\delta_c)`$. Every vertex has primary degree at least one.

Fix $p$ on $R$ satisfying [equation (1)](blocks.md#a-second-selection-of-edges) in every piece. Let $b$ be the global vector which is one on primary edges, $p$ on $R$, and zero on $F$. Let $`c_u`$ be the prescribed charge. For an arbitrary set $A$ of the $M$ ordinary marks, pin the residual variable of each mark in $A$ to zero at a single fixed occurrence by shrinking the allowed homogeneous space $`L_u`$ there to zero. Write $`L_u(A)`$ for these spaces, zero also off $R$.

At vertex $u$ use precisely these labels, in slope and right-side order, writing $`b_u`$ for the incident vector.

```math
(\lambda b_u+w,\ \lambda c_u),\qquad
\lambda\in\mathbb F_2,\quad w\in L_u(A).
\qquad (2)
```

Enable **all** address tuples satisfying the corresponding equations. This defines the word $`x_A`$. The labels in (2) form exactly the space of equations valid on its star. The star is nonempty since a primary edge can absorb its charge when other bits are zero. The linear parts in (2) determine their right sides by that same primary coordinate, and taking all solutions gives precisely the row space back. Pinning a new mark drops one dimension at its occurrence and strictly **increases** the word.

For matched labels $`\lambda`$ must agree everywhere by the primary graph. Subtract the common multiple of $b$. The residual members of $`L_u(A)`$ agree on edges, so they are all zero. Conversely either common multiple works locally. Only $`\lambda=1`$ gives odd total. Thus **every** $`x_A`$ has exactly one witness $(b,c)$, with all primary edges present. All its vertices belong to one odd component.

## No sound supported-label deletion on small regions can recover the witness

Use the following precise test. On each vertex set of size at most $`w_0`$ keep local assignments satisfying the stars' label conditions and agreeing on every shared edge in the set. One can even specify the full right-side string $c$ and demand one on all primary edges. Iteratively require every smaller restriction and an extension to **every** larger allowed set, with all choices from surviving families. Stop at any fixed point obtained by these deletions from the full lists. Equivalently take the greatest closed family. Any stable subfamily survives by induction. Allow

```math
w_0=\lfloor \alpha n/20\rfloor .
```

This is eventually larger than any fixed multiple of $`\ell`$. The strategy works also when a bounded number of such logarithmic regions are tested together, including disconnected ones.

Use $`\lambda=1`$ throughout. Take any one unpinned mark, assign its residual bit one and all other marks zero. In its piece use the [partial families](blocks.md#independent-marks-that-remain-locally-free) and the wire rules. Everywhere else use the true assignment. A set of $`w_0`$ physical vertices needs at most $`5w_0`$ variables, within the proved bound. This family restricts and extends and obeys (2) including all pins. It exhibits a second nonidle label at **every** occurrence of this mark and all along its cycle. The true assignment itself also persists. Taking the union of these strategies, one per unpinned mark, retains all these possibilities at once. Every choice still has a common primary edge with the true label at each such vertex. In particular this is ambiguity for a query already specifying an incident one.

The reserved cycles give $`\Omega(tL)=\Omega(P)`$ such sites. Consequently $`T=\Omega(P)`$ for the [component charge](price.md#a-free-allowance-in-each-component), since the primary edges connect them and the pair calculation retains at least these choices. For the [ordered charge](price.md#one-charge-for-many-correlated-labels), every further pin strictly shrinks one singleton and cannot enlarge any. Thus

```math
Q(x_A)\ \ge\ M-|A|+1 .
```

The last unit uses the surviving true direction. In particular at all prefixes through half the pins **both** charges exceed any fixed $`CP/\ell`$. These conclusions still hold for any strengthened linear consistency calculation with the same projection and nesting properties that retains the displayed strategies.

## Why the address tests do not find these words

The stars are affine already. A [single-output parity mask](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/affine.md#optional-long-parity-checks) could force an address only if each selected form were constant on its star. This would give labels of (2) with a mismatch on exactly one edge. Such a mismatch is impossible.

* No slope is supported on $F$.
* For a mismatch on $R$ we again have common $`\lambda`$ and the [single discrepancy impossibility](blocks.md#a-graph-of-binary-edge-labels) for the residual. Restricting some copies to zero cannot create a discrepancy.
* For a primary mismatch let $`\lambda_u`$ be the local bits. Sum the incidences of the chosen slopes on $`D_0`$ across all pieces. They cancel by agreement. Each residual contributes zero there, so [the coset equations](blocks.md#a-second-selection-of-edges) give $`\sum_u\lambda_u\deg_R(u)=0`$. The host has even degrees and $F$ is even, so the same sum with primary degrees is zero. A single primary disagreement would make it one.

In particular every individual address coordinate has both values, since zero labels elsewhere would turn a forced coordinate into a single mismatch. Matching and even all one-output checks have no effect.

We can avoid $`2^{\gamma P}`$ prescribed zero-output masks and crossing templates in total, for small fixed $`\gamma\gt0`$. Use parts of size at most $`\zeta P`$ with $`\zeta\gt0`$ sufficiently small. Indeed by the [centroid calculation](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/limit.md#exponentially-many-patterns-across-every-small-block-partition), the cycle space of $H$ projects to dimension at least $`\delta N/8`$ on its edges crossing any such partition. Contract within-part components, take a weighted tree centroid in the quotient, and collect branches of total weight between a quarter and three quarters. At least $`\delta N/4`$ edges cross, with at most $`3\zeta P`$ tree edges since $H$ is subcubic. The nontree count gives the projection dimension since any even quotient set lifts through the contracted trees. Restricting $F$ to vanish on $R$ loses at most $`|E(R)|\le\delta N/16`$ dimensions. For uniform $F$ in this restricted space, on crossing edges outside $R$ the witness is the complement of $F$. A template can match with probability at most $`2^{-\delta N/16}`$, independent of $p$. No part has a local contradiction, since that would yield a witness supported on that part. Use the [template criterion](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/masks.md#exact-rejection-criterion). A rejecting zero-output mask itself specifies a witness, so the singleton partition handles it. Fix a single $F$ avoiding all these tests by a union bound. The choice works for all chains and $p$ simultaneously. The earlier preprocessing $`A(\cdot)`$ therefore leaves each word unchanged, where this operator is distinct from the set of pins.

### Partial addresses

There is also a strategy for common addresses on all domains of at most $`7\zeta P`$ edges. Decrease $`\zeta`$ to have $`14\zeta P\lt \delta_0 v`$. Deleting the queried primary edges leaves a unique component larger than half the order, since otherwise the sum of original component boundaries exceeds twice the number deleted. Its vertex set decreases under domain enlargement. Use zero on every nonprimary edge. Satisfy all primary charge equations except at a single vertex in the large component by toggling a path from the charged vertex. Project these assignments to the queried domain.

The exception has an unqueried incident primary edge. Move it to the new large component along an unqueried path in the old one when enlarging the domain. Restriction works by nesting. This proves survival, including for the [message tests](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md#what-one-decision-enforces) using any regions and interfaces of size at most $`\zeta P`$. The three interfaces and all incident edges of the region together have size at most $`7\zeta P`$. Thus the empty state survives any number of rounds. In particular these negatives are outside the previous translated union, which that network rejects.

One can also **delete individual tuples** unsupported by these partial-address tests before reading off local label possibilities. The negative witnesses still satisfy the remaining stars. At an occurrence where we have just made an additional pin, there remains a tuple invalidating every alternative in (2) with $`\lambda=1`$ and that mark flipped. Here are the details.

Form a matrix of the address equations, choosing at each site the primary row $`b_u`$ and an independent basis of its current $`L_u(A)`$, before the additional pin. A row dependence is exactly a choice of matching slopes, since local row coefficients give each allowed slope uniquely. There is just one nonzero dependence, selecting the primary rows. In particular the residual row at the trivalent copy about to be pinned is independent of all other rows. In the **homogeneous** system after dropping it, there is a global address vector violating just that dropped equation. Otherwise the row would be in the span of the others. Translate the moving-exception strategy by this vector, preserving every equation still imposed on all fully read stars. At the pinned occurrence the original strategy has zero on $R$, so the translated one violates the dropped equation while satisfying the primary row. Its full star survives. This argument applies to each already pinned occurrence by undoing just its own pin first. Intersecting the old labels with extra restrictions on proposed witnesses is a separate operation addressed in [the filter argument](barrier.md).

Thus even if one uses the largest consistent partial-address families to prune the word, the old alternatives still have their exhibited local support at every unpinned mark, and a pin still destroys the indicated alternative. The global **uniqueness** assertion is about the original words. Additional pruning need not preserve the number of witnesses.
