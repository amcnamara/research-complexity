# Two restricted upper bounds on cubic hosts

Here the product inputs themselves are restricted. These are genuine upper bounds on the indicated restrictions, distinct from [the subdivision obstruction](obstruction.md). They test what a proposed transfer to the [WIDTH graph](receivers.md) under dense charge would have to use.

Let $H$ be simple cubic on $N$ vertices, with $m=3N/2$ edges. Fix an odd charge vector $c$ with $k$ zeros. The named example for this test has $k=1$. Alice and Bob give edge masks $X,Y$. The actual edge set is $`X\cap Y`$. The answer may be any defective vertex, and a wrong pattern can be recovered by constant additional work. For a mask $X$ let $`n_j(X)`$ count vertices of degree $j$ in it.

Take any $`b\ge0`$. On **all** rows with $`n_3(X)\le b`$ or $`n_2(X)\le b`$, against arbitrary columns, the exact binary rectangle DAG needs at most

```math
O\!\left(N^4\sum_{i=0}^{\min\{N,k+b\}}\binom Ni 2^{6i}\right)
```

physical vertices. The $`n_3`$ test alone works with $b$ in place of $k+b$ for **all** charges. The symmetric bounds hold exchanging the players. Only local functions of the inputs and deterministic binary tests are used.

## Few active vertices of degree three

Alice specifies the set $F$ of her degree-three vertices and all her bits on edges incident to $F$. Bob specifies his bits there too. These are at most six bits per named vertex. The tests at $F$ are now known. If all pass, remove those vertices and add the contributions of the fixed crossing products to the neighboring charges. The remaining charge has odd sum, by summing the checks on $F$. Its graph of Alice-active edges has maximum degree two. Alice selects a path, isolated vertex or cycle component of odd remaining charge. All remaining live edges carry Bob bits, as Alice's bits there are one.

Order this component consecutively. For a cycle cut the order at one edge and use that edge as both external boundaries. Use a dummy bit zero for any missing path boundary. The charge of the whole interval differs from the sum of its two boundary bits. Split a nonsingleton interval in half. Alice names the separating edge and the charge of the left interval. Bob's edge bit determines a half still having the mismatch. At a singleton the vertex is defective.

For precision about sharing, for each fixed disclosure at $F$ use states indexed by the interval length, two exterior edge names (or the dummy) and their two values. The row set says that a qualifying interval exists in Alice's chosen order with these names and the required charge difference from the recorded values. The column set specifies the exterior bits. A row with several such intervals may use any canonical one. Initialize by recording the two names and values for the whole component. Each state has $O(N)$ further nodes to implement the possible edge and charge names and Bob's one bit, or the choice of a singleton vertex. Each resulting case maps into the corresponding strictly shorter interval state. The number of states is at most $`4N(m+1)^2`$. The whole-component initialization takes $`O(N^3)`$ nodes by name and length enumeration. Thus $`O(N^4)`$ nodes per disclosure suffice. This also shows why a perfect matching or its complement on Alice's side yields a polynomial-size DAG.

## Few active vertices of degree two

If Alice has degree zero at any vertex charged one, she can immediately report such a vertex. Otherwise let $P$ and $Q$ be the edges absent from $X$ and $Y$ respectively. The required parity for their union at a vertex $v$ is $`\beta_v=1\oplus c_v`$ since $H$ is cubic. This vector has odd total because $N$ is even. Define

```math
R=Q\setminus P,\qquad \gamma=\beta\oplus\partial P.
```

The target condition is $`\partial R=\gamma`$. Let $F$ contain the $k$ exceptional charge-zero vertices and all vertices of degree two in $X$. It contains the support of $`\gamma`$ since elsewhere $P$ has degree zero or two and $`\beta`$ vanishes.

Alice gives $F$ and her bits on its incident edges. Bob tests $F$ and reports a defect there if found. If all pass, an odd number of edges of $R$ cross from $F$ to its complement by summing $`\gamma`$ on $F$. Bob knows these crossing edges. In the graph of $Q$ on the remaining vertices choose a component with an odd number of such outgoing $R$ links. Keep track of all outgoing $Q$ links at this component, including those also in $P$.

Two local facts are decisive at any vertex outside $F$.

1. If two incident $Q$ edges have different membership in $P$, the union has degree three. The vertex is defective.
2. If the $Q$ degree is odd and at least one incident $Q$ edge lies outside $P$, the union degree is odd. Indeed the $P$ degree is zero or two, giving respectively the original odd degree or three.

If two outgoing links differ in membership in $P$, Bob can join them by a chain of $Q$ edges with each consecutive meeting outside $F$. Otherwise all the outgoing links are outside $P$, since there is an odd number in $R$. In this case the number of outgoing $Q$ links is odd. Hence some vertex in the component has odd degree in $Q$, counting the outgoing links. Bob specifies one such vertex and one incident $Q$ edge. Alice checks whether the edge lies in $P$. If it does not, the second fact ends the search. Otherwise Bob joins that edge to any outgoing link. Again the ends of the chain differ in membership.

For a chain with opposite endpoint values of membership in $P$, find adjacent opposite values by bisection. Bob supplies the middle edge and Alice supplies its membership. At two edges the shared vertex is a true defect by the first fact. Use a chain with no repeated edge, of length at most $m$. For each fixed disclosure the graph can reuse states indexed by length and two ordered endpoints, the first outside $P$ and the other inside. The row side records these two memberships. The column side records existence of a chain with the specified end edges and length and all meetings outside $F$. For the initial query Bob can first choose a query edge and vertex in $O(N)$ cases by incidence, then name the initial chain by length and ends. This costs $`O(N^4)`$ nodes even without sharing the initialization. There are at most $`m^3`$ chain states. Each can choose a canonical witness at Bob's side, split on its middle edge in $O(m)$ nodes and use Alice's binary answer to enter a shorter state, reversing order if needed. Enlarging the rectangle at a merge preserves the stated invariant. Thus again $`O(N^4)`$ nodes suffice. All listed choices use binary trees with cost linear in their number of outcomes. The number of possible disclosures and the initial split by Alice give the claimed bound.

## Consequences for a proposed lift

From any full product of possible masks remove every row and column where at least one count is at most $b$. Search on the removed part costs at most twice the displayed estimate plus a constant by first asking Alice and then Bob whether the corresponding test applies. A DAG on the remaining product can then be used as is. Thus if separate maps with fixed decoding are to transfer an $`\exp(\Omega(t))`$ source bound with $`\log N=o(t)`$, and

```math
(k+b)\log(2N/(k+b))=o(t),\qquad 1\le k+b\le N,
```

the remaining product must itself cost $`\exp(\Omega(t))`$ vertices. In particular **each party** must have exponentially many distinct remaining masks, since one party can name a mask and the other then name a defect in $O(N)$ more nodes per mask. Pulling a search DAG back by the two maps and relabelling a fixed decoded output costs nothing extra. Complete wrong patterns can be obtained at a defect by revealing six original bits, a constant factor.

This also tests reference columns. If a column on which all rows are correct outside a fixed set $W$ omits $a$ edges, at every vertex outside $W$ and their endpoints the actual star equals Alice's star. Thus $`n_2(X)\le k+|W|+2a`$ on **every** row. For a connected full Index source, constant Bob tables can force a single defect at any chosen logical vertex. Under a fixed decoder at most the host labels for that vertex can be defective. Some logical vertex has at most $N/t$ such host vertices by averaging, or at most $4N/t$ if counting fixed wrong-pattern decoders. When $`t=\Theta(N/\log N)`$ and $k=1$, a reference column for any such small group cannot miss only $`o(N/(\log N\log\log N))`$ edges in a transfer of the full exponential source bound. This test leaves arbitrary separate maps open.

[Paths.lean](Paths.lean) checks the two local facts, the equation for the residual and the interval split. Run `(cd lean && ~/.elan/bin/lean ../programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/Paths.lean)`. Lean 4.19.0 reports only `propext` for the two local facts and no axioms for the last two declarations. The graph and counting arguments are by hand.
