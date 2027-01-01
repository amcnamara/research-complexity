# Short dependencies in one lift of the addition

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author proof for the [direct model](../../../../../objective-mixtures/MODEL.md). The argument uses the [one-round restriction](rounds.md#2-one-round) and [exact support extraction](selection.md).

**Physical consequence.** Let the designer use an arbitrary affine image of a capacitated flow polytope, with polynomially many arcs and $v$ nodes. Include both bounds, hidden arcs, arbitrary real balances and arbitrary linear readings of the flows. If $`v=o(n^2/\log^2 n)`$, the independent maps attain a price above every polynomial. In particular this holds at $`O(D\log D)`$ inequalities for dense transportation and assignment lifts on $`O(n\sqrt{\log n})`$ nodes. For $`v=O(n^{2-\epsilon})`$ the price is at least $`\exp(\Omega_\epsilon(n^{1/32}))`$ with the polynomial arc bound fixed. A separate summand resolved by a constant number of polynomial-size affine comparison rounds is allowed in both statements. The test uses actual losses at one fixed vertex of the sum.

## 1. A necessary condition on every presentation

Write the physical addition as

```math
 Q=\pi\{x:Ax=b,\ x_e\in I_e,\ 1\le e\le p\},
```

an affine image with linear part $`\pi_0`$. The intervals may have one or both finite endpoints, closed where finite. The image is a nonempty polytope. A finite upper and a finite lower inequality are charged separately. Every extension with $a$ inequalities gives such a presentation with $`p=a`$ by taking the slacks. The slack image of the affine equation space is affine. The projection is constant in directions leaving every slack unchanged, by boundedness of the image on feasible points. Thus it descends to an affine map on the slacks. This argument also allows unbounded fibers.

For a set $J$ of indices let $`A_J`$ have those columns. Define

```math
 G_\ell(A)=\max\{|J|-\mathrm{rank}(A_J):\ \text{every at most }\ell\text{ columns in }J\text{ are independent}\}.
```

Fix $`p\le n^C`$ and $`2\le\ell\le n^{1/3}`$. There is a surviving subset table on $`q\ge c_C n/\ell`$ labels for which the dimension of the span of winning-list reading differences is at most $`G_\ell(A)`$. Here the list consists of actual vertices and attains the support on the whole retained hull. Thus for any fixed $`\delta\gt0`$, **escape** from all $`(3/2)^{m/t}\ge n^{2+\delta}`$ tests on $`m=\lfloor n/12\rfloor`$ bits requires

```math
 G_\ell(A)\ \ge\ 1+q+\binom q2-O_\delta(\log^{64} n)
 \qquad\text{for each such }\ell .
```

In fact this many dimensions must remain distinguishable on the retained prices in a single restriction with those column independences. A different table and restriction may be used for each length. There is no addition of their prices.

**Freeze the short directions.** A minimal dependent set of columns supports a unique kernel direction up to scaling. Choose one representative $w$ per such set of size at most $`\ell`$. Before choosing any winners, apply one round to the affine comparisons $`\langle u_\lambda,\pi_0w\rangle`$ on the [initial price cube](rounds.md#1-price-cubes), with $`u_\lambda`$ the original mixture price. There are at most $`(1+p)^\ell`$ comparisons. For instance take $`s=\lceil(C+3)\ell\rceil`$ and $`q=\lfloor(r-1)/(2s)\rfloor`$, $`r=\lfloor n/12\rfloor`$. For large $n$ this gives $`q\ge\sqrt n`$ and $`q^{2s-1}\gt(1+p)^\ell`$. The round supplies a generic base law on its tight rows. Any listed direction with zero reading at the base has zero reading on the entire retained cube, including all moving rows.

**Keep the face.** Let $F$ be the maximizing face of $Q$ at the base and take its entire preimage in the feasible set. Choose the common positive mixing fraction of the round small enough that every vertex outside $F$ still loses throughout the new hull. This uses only finitely many strict inequalities on actual vertices. Every maximizer on the new hull belongs to $F$. On the preimage let $J$ be the coordinates for which no endpoint equality holds identically. There is one point simultaneously strict on these bounds, by averaging finitely many witnesses. Any vector in $`\ker A_J`$ extended by zeros allows small feasible motion of either sign at that point. Therefore its reading at the base is zero. Also every difference between two preimages from this face belongs to this space.

**Preserve readings while deleting coordinates.** Map $`\ker A_J`$ to the vector of readings on the new list of rows using $`\pi_0`$. Every short circuit still supported in $J$ is in the kernel of this map. While any nonzero vector of zero readings exists, choose one of its nonzero coordinates and delete that coordinate from $J$. Subtracting a multiple of the vector sets the coordinate to zero in any other direction while preserving all its readings. This is only linear algebra on differences. No altered point has to be feasible. At termination the map on the remaining space is injective and there are no short dependencies left. Its dimension bounds all differences on $F$, proving the assertion.

For an additional summand whose support is affine after a constant number of polynomial-size rounds, first apply those rounds. The incoming size is still linear and the constants above may change. Its entire maximizing face at the mean of the incoming laws wins throughout their hull. For any new law, maximize on the sum and break ties by the price at that mean. Take a vertex of this last face. Maximizing and then breaking ties separates on the summands, so its additional component wins throughout the incoming hull, and its interval component lies in $F$. Use the list of all such vertices over the new hull. The additional components give identical readings there. This avoids treating arbitrary sums of vertices as vertices. An initial restriction making another support affine, such as setting the [folded interval's](rounds.md#4-why-charging-these-rounds-to-a-lift-fails) pair to zero by using two unused labels, also costs no further dimension.

## 2. Capacity constraints and the size of the graph

For an oriented incidence matrix every loop, pair of parallel edges in either orientation, or simple undirected cycle gives a dependency, by tracing around it with signs. After the deletions for $`\ell=2k`$ the graph is simple of girth greater than $2k$. With $e$ remaining edges and $v$ original nodes,

```math
 G_{2k}(A)\le v(1+v^{1/k}).
```

Indeed in any such graph with $`e\gt0`$ peel vertices of current degree less than $`e/v`$ until a nonempty subgraph remains. Removing all would remove strictly fewer than $e$ edges. For $`e/v\gt1`$, all nonbacktracking paths of length $k$ from a fixed root in that subgraph are simple with distinct endpoints, since a failure gives a cycle of length at most $2k$. Hence $`v\ge(e/v-1)^k`$. The other case needs no argument. The nullity is bounded by the edge count.

For $`v=o(n^2/\log^2 n)`$ take $`k=\lceil\log n\rceil`$. This gives $`G_{2k}(A)=o(q^2)`$. For $`v=O(n^{2-\epsilon})`$ choose fixed $`k\ge2`$ with $`(2-\epsilon)(1+1/k)\lt2`$ for $`0\lt\epsilon\lt2`$. Then $`q=\Omega(n)`$. In both cases the missing dimension is $`\Omega(q^2)`$. The [selection theorem](selection.md) now applies to $`b=\lfloor c q^{1/32}\rfloor`$ logical bits for a sufficiently small constant $`c\gt0`$, since $`(64(1+b+\binom b2))^{32}=O(b^{64})`$. The [conversion](spans.md) produces an exact test. Divide the $m$ bits into $`t=\lceil m/b\rceil`$ groups with zero padding. The maps in each group use its own row input and its own column input separately, with the same vertex. The product is positive on disjoint inputs and zero on a single hit in any group. Thus $`(3/2)^{m/t}\ge (3/2)^{b/2}`$. The [support bound](../../../../TRANSFER.md#6-coordinated-recovery) charges this to one factorization of the actual $`S_Q`$. No ties, losing columns or laws have been discarded from that factorization.

## 3. Stress tests and scope

* For the complete bipartite graph with $`\lceil n\sqrt{\log n}\rceil`$ vertices per side even $`k=2`$ works. Row and column totals are equations. Arbitrary finite capacities in addition to nonnegativity cost at most twice the arc count. The same argument covers disjoint unions with the stated total sizes. One may add $`O(n^2\log n)`$ arbitrary segments using a product lift and one comparison per segment, and the depth example above on an unused pair. This is a joint affordable design with a large number of potential bases.
* Large $`G_\ell`$ does **not** suffice for escape. For $`d=\lceil D\log D\rceil`$ intersect $`[-1,1]^{2d}`$ with the kernel of the $`d\times 2d`$ matrix of powers $`0,\ldots,d-1`$ at distinct real points. Every $d$ columns are independent by polynomial interpolation. Thus $`G_\ell=d`$ for $`\ell\le d`$ at a cost of $4d$. For a generic linear image into the price space, a fixed pure price has a unique winning vertex, since equality on any two of the finitely many original vertices excludes a proper hyperplane of maps. Use that mask as background, take one of its labels in every word and vary on $`r-1`$ fresh labels. Take moving masks using the requested fresh labels, padded to $r$ by unused labels outside the background and fresh set. The background hits once and moving masks give the full subset table. Sufficiently small common dilution preserves the vertex. Even a full-dimensional image when the target dimension permits it can therefore admit exponential price.
* With unrestricted projection and arbitrary dense equations the independence condition alone gives no contradiction at $`a=O(D\log D)`$. Nor is the graph bound for $`v=\Theta(n^2\log n)`$ adequate. The result lower bounds the joint price on the indicated class of **additions**. It leaves the minimum $B$ over all additions, and hence any improvement by this route for $V$, unresolved.
