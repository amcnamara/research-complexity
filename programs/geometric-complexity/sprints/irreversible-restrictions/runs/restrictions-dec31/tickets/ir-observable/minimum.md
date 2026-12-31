# One fixed cut of a minimum can retain every obstruction

**Scope.** A minimum alone cannot force the [scalar obstructions](fibers.md#exact-obstructions-to-the-linear-test) at a specified cut to disappear, even if the exposure can depend on the cut. The following test uses only free changes to the final linear map of the parent. It leaves the choice of a *better* cut open.

Fix $`C\gt0`$ and $`0\le\rho\lt1/4`$. Start with **any** homogeneous exact parent for $`h_m`$, in particular a true minimum. At no additional maximum cost, write its scalar as a raw linear form plus a sum of $l$ linear readings of its physical maximum outputs, where one can take

```math
 l\ \ge\ (1/4-\rho-o(1))m^2\log_2 m .                              \qquad (11)
```

The readings are fixed **before** all the following choices. Include the parent itself and every legal exposure and projection in the [brief](../../../../SPRINT.md) with $`1\le k\le C\log_2 m`$. Use the derivative with strict choices only. In every case **no nonzero linear combination of the readings** is an affine function plus a function of at most $`r=\lfloor\rho m^2\rfloor`$ linear statistics of the raw prices. The statistics and function may depend on the combination, exposure and projection.

Consequently no reading can be omitted while reproducing the scalar by linear mixing of the other readings, raw inputs and outputs of any new circuit on **raw inputs** with at most $r$ maxima. Indeed write each new maximum as one slot plus the positive part of the gap. Inductively each gap is a raw affine form plus a combination of earlier positive parts. The entire repair, apart from affine terms, depends only on the at most $r$ raw linear parts of those gaps. An omission would express a combination with coefficient one on the missing reading in this forbidden form. This argument allows any number of outputs of that same repair. A new nonlinear operation on *retained readings* need not have this property.

For this sum suffix $`\beta=(1,\ldots,1,1)`$ in (3)–(4). The normalized obstruction matrices are exactly

```math
 H=\beta y^\top,\qquad \sum_i y_i=1 .                               \qquad (12)
```

Indeed the readings are independent modulo all the supplied features. For any such $y$, a functional on their joint function span can therefore kill the features and assign the values $`y_i`$ to the readings. Evaluations span the dual in finite dimension because a function vanishing everywhere is zero. Take a finite signed combination of evaluations for the functional, giving (12). The reverse inclusion follows from (4). Thus **every singleton obstruction persists**, and even the whole normalized slice stays the same, despite strict loss of raw directions in (7). This holds with any allowed raw repair in the parent or child.

## A translate with many maximizing sets

We first strengthen the [reviewed order count, parts 1 and 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. The [source argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) is at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`.

For $n$ labels put $`t=\lfloor n/2\rfloor`$, $`p=n-t`$, $`d=D_n`$. Given **any** subspace $W$ of dimension at most $b$ in the space of price gradients, there is a translate of $`W^\perp`$ on which the number of distinct sets of maximizing words is at least

```math
                  (p!)^t p^{-b}.                                 \qquad (13)
```

The translate may depend on $W$. The assertion with the translate required to pass through zero is not needed.

Use the first $t$ bits as selectors and the last $p$ as payload. With $u$ active selectors, $v$ active payload bits and $`B=p^2+1`$, use the score

```math
 B-B(u-1)^2+v^2+\sum_{i,j} a_{ij} x_i x_{t+j}.
```

This is a price on the given singles and pairs by reducing bit squares. Vary only the selector by payload entries $`a_{ij}`$. Restrict a basis of the equations from $W$ to these entries. Choose pivot columns spanning the column space, at most $b$ of them. Let row $i$ have $`e_i`$ pivots. Give its other entries any permutation of $`-1,-3,\ldots,-(2(p-e_i)-1)`$, with the empty list allowed.

For each choice of orders solve for the pivot entries so this varying block contributes zero to every equation. Solvability holds by construction. Now add the **same** sufficiently negative constant to all pivot entries in every solution, so all are below $-B$. This is possible for the finitely many orders, even for ill-conditioned real constraints. The equations have the same right side for all orders after the shift. The other price entries were fixed throughout. This supplies one affine translate.

If $`u\ne1`$, the score is at most $`p^2\lt B`$. With one selector $i$, using any of its pivot payloads also scores less than $B$. For a subset of $v$ other payloads the sum of the first $v$ odd positive integers is $`v^2`$. Thus exactly the prefixes of that row's order achieve $B$, including the empty prefix. The set of maximizing words recovers every row's order, giving $`\prod_i(p-e_i)!\ge(p!)^t p^{-b}`$. Large offsets cost no gates under the all-real hypothesis.

## From the translate to a dimension bound

Suppose a circuit computes $`h_n`$ on that translate. Restrict each maximum output to the translate and take the dimension $R$ of their span modulo affine functions there. Traversing gates in order, keep a gate if its output increases this dimension. Otherwise use its affine expression in previous retained gates and prices. This computes the scalar on the entire translate with $R$ maxima. Exact equality just on a finite set of sample points would not justify the following count.

A binary resolution gives one affine comparison per gate on the translate. Record the indices of a basis of those comparison forms vanishing at a point. Their span recovers the whole tie set. There are at most $d$ basis indices since affine functions vanishing at one point have dimension at most $d$. On the part with that resolution and those ties, all remaining comparisons have fixed strict signs. Between any two such points the joining line extends slightly past either point within the same part. The output is affine there and dominates every word score. Each word attaining equality at one point must attain it at the other by this extension. So the codes recover the maximizing sets, even when some word scores coincide on the translate. We get

```math
 2^R \sum_{j=0}^{\min(d,R)}\binom Rj\ \ge\ (p!)^t p^{-b}.            \qquad (14)
```

Write $`n=m-k`$, $`c=D_m-D_n`$ and use $`b=c+r`$. Uniformly for the allowed $k$, the base-two log on the right is at least $`(1/4-\rho-o(1))m^2\log_2 m`$ by summing logs, since $`c=O(m\log m)`$. If $`R\le m^2\log_2 m`$ the log of the binomial sum is $`O(m^2\log\log m)`$, using $`2^d`$ for $`R\lt d`$ and $`(eR/d)^d`$ otherwise. Larger $R$ already suffices. This proves the rank needed for (11) on **one suitable translate for each** $W$.

## One choice for a continuum of projections

Index all $M$ parent maxima by topological order and let $`\lambda\in\mathbb R^M`$ mix their outputs. In a derivative keep linear placeholders for strict gates. A resolution on an open child price region picks one slot at each physical gate, including strict substitutions. Break identically tied slots there by a fixed convention. Subdivide by all formal linear sign walls in child prices, omitting identically zero forms. On each resulting open chamber the vector of gate outputs has the form $`A_sP^\top u`$. The ambient matrix $`A_s`$ is obtained by linear substitution in the original graph for that resolution $s$. Boundary values follow by continuity.

Group the choices by $k$ and the set of resolutions realized on those open chambers. There are finitely many groups. For the parent take $k=0$ and the identity. Choose a representative $`P_0`$ with its exposure and subdivision for each nonempty group. The actual choices within a group may have different chamber geometry. All we transfer from the list is the span

```math
 L_\lambda=\mathop{\mathrm{span}}\nolimits
   \{(A_s-A_{s'})^\top\lambda:s,s'\ \text{in this list}\}.
```

If a combination at any $P$ in the group is affine plus a function of $r$ linear statistics, its gradients on open pieces agree on the common kernel of those statistics after subtracting the affine term. Test small displacements in that kernel inside each piece. Consequently $`\dim P L_\lambda\le r`$. Since $P$ has rank $d$ by full dimensionality of the child,

```math
          \dim P_0 L_\lambda\le\dim L_\lambda\le c+r.               \qquad (15)
```

Here $`P_0 L_\lambda`$ is exactly the span of gradient differences for the corresponding combination at the representative. **Only finitely many such spans occur there**, even as $`\lambda`$ varies. Indeed the chamber adjacency graph of the finite hyperplane arrangement is connected, by joining generic interior points across one wall at a time. Across adjacent chambers a continuous linear-piece function has a gradient jump parallel to the common wall normal, possibly zero. All differences telescope along adjacent chambers. The span therefore comes from a subset of a fixed finite list of normals. The list may include irrelevant walls, which only give zero jumps.

For each representative and each such possible span $W$ of dimension at most $`c+r`$, choose the translate from (13). Let $`K_W\subseteq\mathbb R^M`$ consist of combinations affine on that translate at the representative, using separate indices for different representatives. Whenever (15) holds with $`W=P_0 L_\lambda`$, we have $`\lambda\in K_W`$. In fact after subtracting one linear piece, all pieces have slopes in $W$. Each is constant on the translate, and continuity on a connected set forces a single constant. This works also if the entire translate lies on walls.

By (14) each $`K_W`$ has codimension at least the bound in (11). In each case the coefficient vector $`\lambda_*`$ of the original scalar modulo its direct raw term is outside $`K_W`$ for sufficiently large $m$. The derivative still computes $`h_n`$, and (13) gives distinct maximizing sets on the translate. An affine scalar there would give just one set by line extension.

Choose a subspace $U$ starting with the span of $`\lambda_*`$ and meeting every $`K_W`$ trivially. Until reaching the least of their codimensions choose another vector outside all $`U+K_W`$. Each sum is proper, and a finite union of proper real subspaces cannot fill the space. For example, from a point avoiding the preceding spaces move along a line toward a point outside the next space. Each space excludes at most one parameter unless the initial point already works and no move is needed. The enlarged $U$ still meets every exception space trivially.

Take a basis of $U$ summing to $`\lambda_*`$. One can start with a basis beginning with $`\lambda_*`$ and subtract all other basis vectors from the first. These linear readings give the claimed fixed display. A nonzero combination violating (11)'s stated property would belong to one of the avoided spaces by (15), a contradiction.

## Boundary of this obstruction

The scalar was already available as a single final reading. A designer can undo the free basis change and recut the graph. Thus even this uniform minimum example refutes only a proposed necessity **at a specified presentation of the cut**. It neither blocks a better choice of cut nor supplies a cheap descendant. It gives no protection against every redesign or against new nonlinear gates using retained readings. The translated face bound itself stays at the reviewed asymptotic scale.

[Mixed.lean](Mixed.lean) proves `changeProjection` for (15) given the actual small image, and `avoidFinite` and `nextReading` for the simultaneous extension step. [slice.py](slice.py) checks 288 different maximizing sets on one translate with three dense signed constraints, three selectors, four payload bits and pivot counts two, one and zero. The general translate argument, rank compression, transfer by wall normals and application to the fixed display are hand proofs pending review.
