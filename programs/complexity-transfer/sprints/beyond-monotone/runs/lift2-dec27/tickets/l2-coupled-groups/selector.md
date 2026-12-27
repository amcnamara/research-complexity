# One rank on every tuple layout

**The cut test fails with the same physical producers.** There is a monotone count on host words alone. On the [fixed groups](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/layers.md) it counts the source ones plus a known constant. This holds for both projections, every choice of trees and subdivisions, and even for coincident or overlapping images. The count uses no group index. A shared network with $k$ NOTs can therefore distinguish ranks at the scale of a *single group*. It need not divide its ranks among the groups.

## Parameters and promise

Let $H$ be a sufficiently large simple connected graph of order $v$, degree at most a fixed $`\Delta`$, and one prescribed odd-total charge. Write $`P=\sum_w 2^{d_w}`$, in particular $P=16v$ in the four-regular application. At a vertex $w$ identify a binary tuple with the subset of incident edges assigned one. A raw row enables the single local tuple of a common edge assignment. A raw column enables the tuples on which the addressed edge table entries sum to the charge, modulo two. Positive means above some row and negative means below some one column, coordinatewise. The signs are disjoint by parity. Keep the graph, ports and charge unchanged across budgets. Only [these two signs](../../../../CONTROL.md#the-promise-matters) have prescribed answers.

Use $`\log=\log_2`$, $`g=\log v`$, $`r=2^k\asymp v/g^2`$ and $m=v/r$. For the main instance take $`b=2^{\lceil\log g\rceil}`$ equal groups of $h=r/b$ independent four-regular blocks of the same order $`n=\lfloor c m\rfloor`$. For small fixed $`c\gt0`$ these fit on **every** such host with fixed positive edge expansion under the [minor theorem](https://arxiv.org/pdf/1901.09349v2#page=3). For general $`\Delta`$ in the [placement argument](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/layers.md#protect-only-the-possible-outputs) reserve at most $`\alpha v/(8\Delta)`$ sites at expansion $`\alpha`$, so deleting incident edges still costs at most $`\alpha v/8`$. This only changes the allowed constant. The construction places a group at a time and does not require their subdivisions to be disjoint. The count below works for arbitrary placements, without the protection condition. We include all block inputs, even those in the gap.

Each map $`\pi`$ substitutes positive wires and constants. In OR it sends any tuple having a positive member to a positive and any tuple of negatives to a negative. In AND it sends all positives to a positive and any tuple with a negative member to a negative. For the source cost use copies of the [checked family](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) at order $n$, only under the indicated packing, lifting and degree premises. Its minimum zero-NOT size has logarithm $`\Omega(n)`$ at this order. Counting and failing a cut do not need these assumptions.

## Counting connections from triples

Use the exact [path rules](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md#projection-on-the-guest), including the unused incidences set to address zero. A source port $p$ at vertex $u$ gives a path of length $`a_p`$ **in vertices**, where $`a_p=d_u+\mathbf1_{u=z_i}`$ for the distinguished vertex of its block. For this calculation take any blocks with minimum degree three and bounded maximum degree. Let $M$ be the total number of source ports in the group and $`W=\sum_p a_p`$. For the main instance

```math
 M=16hn,\qquad W=h(64n+16).
```

For any host word $Z$, call a subset at a vertex enabled if the bit for **exactly** that subset is one. The following predicates are positive even though subset indices specify both zero and one addresses.

1. Start at each directed edge $`u\to w`$ whose edge belongs to some enabled triple at $u$. Count this direction at most once.
2. On arrival along $e$ at $w$, succeed if the singleton of $e$ is enabled or if there are two distinct enabled pairs containing $e$.
3. Otherwise one can continue on $`f\ne e`$ whenever the pair of $e,f$ is enabled at $w$. For a positive implementation allow this move also on success. Take reachability of success, with no credit for cycling forever. Let $T(Z)$ count successful starting directions.

Take the local success tests and propagate backwards through the allowed moves by OR of ANDs. With $`2|E(H)|`$ arrival states that many rounds suffice since a shortest successful walk need not repeat a state. Each state uses $`O_\Delta(1)`$ binary gates per round. Counting the final starting flags by prefix thresholds uses $`O_\Delta(v^2)`$ gates as well. In particular $T$ is nondecreasing on *all* words. On every layout under consideration,

```math
 T(\pi(x))=W-M+|x|. \qquad (1)
```

Here $`|x|`$ is the number of ones in all the group words. The proof uses neither the source charge nor any promise on $x$.

* The only triples are at the $`a_p-2`$ internal path sites. A direction from one of them to the next such site, possibly through subdivision points, cannot reach success. At an internal path site the triple itself supplies no pair or singleton.
* Each of the $`a_p-2`$ exterior directions goes along a chain of enabled pairs to a tree. At the first branch there are three even pairs, giving success. A degree-two data root just continues the chain. Data labels have at least four leaves, so a branch is reached. An AND unit root can intervene with two singleton choices, which also give success. In OR a unit root has its third link and gives the even pairs.
* Two more directions run to the ends of the path and then to trees. The last site always permits the required pair. The first permits it exactly when $`x_p=1`$. When it is absent the walk stops. Up to the indicated success or stop the continuation is unique. Even when $`a_p=3`$ these are distinct directions from the same triple. Unused incidences supply no moves. In AND the forced top links cannot affect the decision before the unit root.

Thus the contribution is $`a_p-1+x_p`$. In particular long routes which change the weight of the *host* word do not enlarge the range needed in (1).

## Realizing the actual NOT input vector

Fix any bound $`W_0`$ on $W$ for the maps being tested. In the application take $`W_0=h(64n+16)=O(v/g)`$. The same estimate holds for the rounded groups with $h$ replaced by $`\lceil r/b\rceil`$. Put

```math
 L=\left\lceil\frac{W_0+1}{r}\right\rceil,\qquad
 J(Z)=\min\{r-1,\lfloor T(Z)/L\rfloor\}.                 \qquad (2)
```

Here $L=O(g)$. Use one balanced binary search on the rank interval $`0,\ldots,r-1`$. The root flag is one. At each depth take the OR over parent flags ANDed with the comparison $`[T\ge jL]`$ for the first rank $j$ of their right child. Apply **one** physical NOT to this OR. AND each parent flag with its output for the left child and with its input for the right child. Only one parent is live at each depth. Therefore the actual NOT **inputs**, first most significant, spell $J$ on every host word. All levels use the same thresholds. These are the [shared flags](https://github.com/amcnamara/research-complexity/blob/cbd7efb2520e767995b9eb0a97c1aa3348e1530e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/counter.md#one-dag-saturates-all-prefix-depths) with a different statistic.

The physical price is $`O_\Delta(v^2)`$ binary gates for the statistic and thresholds, at most $4(r-1)$ binary gates to select and propagate, and exactly $k$ unary NOT gates. This includes all producers, with free wires, constants, fan-out and depth. There are no uncounted input complements. The flags allow a path from each NOT to the next. There is no independent prefix choice per map.

## The first loss

For a separator with $k$ NOTs let $J$ now denote its actual input rank in topological order. It is nondecreasing since at a first differing gate all earlier NOT outputs agree. The [guard comparison](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate) at rank $j$ returns one above $j$, zero below it and the true decision at equality. Fix the output of each NOT to the complement of its proposed digit. Working backwards, OR the current tail with the corresponding cut producer for digit zero, AND for digit one. A first mismatch forces the asserted result and earlier agreements pass it through. This costs at most the original separator size including the producers. For legally mapped positive rows $A$ and negative columns $B$ the test succeeds exactly when

```math
 \max_y J(B(y))\ \le\ j\ \le\ \min_x J(A(x)).              \qquad (3)
```

For (2), if $`T(A(x))\le W_0`$, (3) implies $`T(B(y))\le T(A(x))+L-1`$ for scores up to $`W_0`$. At the saturated rank this conclusion requires $`T(B(y))\le W_0`$ or another such upper bound. We will use the following version without a bound on $B$. Whenever $`D\le B(y)`$ and $`T(D)\le W_0`$, monotonicity gives $`J(D)\le J(A(x))`$ and hence

```math
 T(D)\le T(A(x))+L-1 .                                      \qquad (4)
```

On any group cube fix all but one block, in any way preserving its signs. A raw row of the remaining block has weight $n$. A legal negative of weight $16(n-1)$ is obtained by a column with one empty vertex and all other tables of tuples full. Flat edge tables achieve this by the even boundary correction on a spanning tree. The score gap is $`15n-16\gt L-1`$ for large $v$. Equations (1) and (4) exclude (3) for every block on every such slice. Even a prefix of $d$ NOTs has width only $`L2^{k-d}`$ on these scores. Passing (3) on a slice therefore requires $`L2^{k-d}\ge15n-15`$. At least $`\log g-O(1)`$ NOTs remain when a prefix can still pass. This matches the loss in using a single group, which offers only $`\log h=k-\lceil\log g\rceil`$ eliminations.

This is a test of the producers and a particular comparison. A full-size correct continuation may impose further constraints on those same producers. A literal cut can be made to have precisely these semantics by the [four-gate wrappers](https://github.com/amcnamara/research-complexity/blob/cbd7efb2520e767995b9eb0a97c1aa3348e1530e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/counter.md#even-a-literal-cut-can-enforce-the-comparison). They do nothing to a live complementary pair. The limitation of these cuts does not assert a limitation on arbitrary monotone redesign.
