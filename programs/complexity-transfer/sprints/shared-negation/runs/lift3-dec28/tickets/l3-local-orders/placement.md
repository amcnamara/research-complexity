# Ordered observations on two actual residual ranks

**PRODUCT · circuit · candidate.** There are laws on the fixed host defeating adaptive comparisons through a nearly sharp tradeoff. Use $k$ arbitrary one-sided replies and, at every ordinary query, up to $F$ formula leaves of global comparisons. Roughly, increasing $k$ by one halves the tolerable formula size. The law can be fixed first. All choices, including which side to ask, can depend on both earlier replies. A different coupling may be needed for each protocol.

This gives the **restricted obstruction** alternative to the [mean test (1)](orders.md#budget-and-target). The full price parameter on these laws equals one. They expose exactly why replacing it by a family of rank and low-degree measurements can fail. An application to all positive producers of size $`P^5`$ would be unsound.

## What is installed

Use [the fixed host, costs and closures](orders.md#budget-and-target) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The [all-owner installation](../l3-mean-gap/hidden.md#a-single-connected-installation) at `5bf60450c1c773a2e03d280c593bd7930de101fa` takes all cycles and links of the socket graph, with the full alphabet $`q=2^{32784}`$, one chosen unit tree and a long core path. The [cycle expansion calculation](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) at the family pin gives fixed positive edge expansion for this graph of $`\Theta(P)`$ sockets of degree two or three. This is where the whole-set case of induced packing enters. Keep full Index lifting and connected rational degree in the baseline lower comparison. No new lifting premise is needed.

Here are details ensuring the two decisions refer to the physical residual.

* The [tuple construction](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a` uses a distinct physical port for each tuple permission, beside the fixed zero choice. At a tuple vertex, selecting that port means setting its coefficient to one. Its retained cell incidences and the extra incidence if on the chosen unit tree all carry the coefficient. Parity at tree interiors enforces equality of the two label marginals on each socket edge, separately for each label, over the binary field. The selected unit tree requires unit total. Tree elimination proves the converse. Summing marginal equations over the labels propagates odd total to every socket by connectivity.
* Use [the path and anchor](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428` with the single marked core vertex for this anchor. There is a simple path of linear length starting there. Indeed in the bounded-degree expanding core, depth first search from the mark with a third of the vertices finished has all edges from the finished set to its complement incident on the search stack. The stack is a path from the mark of linear length. Use a prefix still linear leaving at least half the core unused. Force one at the far end, equality through the path and mark to the anchor request and then to the chosen unit tree. Other incidences there are zero. Outside the installation enable the zero star, reserving unused core vertices for constant padding. One may additionally enable any $g$ spare physical ports there, $`1\le g\le cP`$ for a sufficiently small fixed $`c\gt0`$.
* Feasibility gives a coherent word below the physical mask. On failure even freeing all padding vertices leaves the affine system inconsistent. The tuple and selected tree constraints themselves force failure given the source. A sum of local equations equal to $`0=1`$ gives equal slopes at both ends of each edge and local right sides summing to one. Their difference from the **original** first-core charge is even, so use a spanning tree to express it as incident sums of edge offsets. The common two-entry tables with these offsets and slopes cover all enabled ports. This proves membership in $U$ or $V$ respectively, including after padding.
* For each reviewed region, remove one interior equality outside it, carry one from the source up to that vertex and use zero thereafter. This proves local feasibility everywhere, even if no permissions are enabled. Zero is a response at every possible center except the source. A response there would have to carry one internally all along the path, by the equality direction spaces. The path is longer than any logarithmic region. Thus **every** final regional answer of [the reviewed pair](../l3-projected-budget/budget.md#two-outputs-for-the-whole-list) at `812d6c58bf954295bbc902deddfc45780f44b82a` is fixed, and $`(F_-,F_+)=(0,1)`$. The flag for any specified weight is constant on each rank. This does not grant free access to intermediate signed producers.

### A computation with one permission per predecessor

Use depth first search again, now on the **socket** graph. Obtain a simple path of at least $`\gamma P`$ sockets for a fixed $`\gamma\gt0`$. Let $`d\ge2`$ and $`M\ge1`$ be integers with $`Md=o(P)`$ and use

```math
 n=\left\lfloor\frac{\gamma P}{2Md}\right\rfloor
```

rows in each of $M$ pieces. Cut the path into $M$ disjoint segments of $`nd+2`$ sockets. Only edges successive within a segment carry state labels. All other incidences, including chords and edges between different segments, use label zero. Sockets outside the segments have just the all-zero tuple permitted. This zero **label** on socket edges is separate from the physical coefficient zero at a tuple vertex.

Use four labels for states $`(p,u)\in\{0,1\}^2`$. The first socket has one tuple with outgoing state $`(0,1)`$. The last has one tuple with incoming state $`(0,1)`$. The inner sockets process a binary array $z$ in row order. Given incoming $`(p,u)`$ and data bit $`z_{ij}`$, set $`a=u z_{ij}`$ and send

```math
 (p,a)\quad\text{if } j\lt d,\qquad
 (p\oplus a,1)\quad\text{if }j=d.
```

Enable exactly one tuple per predecessor, also for predecessors that will never be reached. Where the successors for the two data bits coincide, this uses one constant permission. Otherwise use the two distinct permissions with values $`z_{ij}`$ and $`1-z_{ij}`$. In particular the predecessor $`(0,1)`$ supplies both raw literal positions for every bit. These positions are actual values in a distribution on physical words. No circuit is supplied a free negation of a raw input.

There are exactly four enabled permissions per inner socket, irrespective of the data. At the first socket odd total forces its unique coefficient to one. Matching the incoming marginal at the next socket fixes **each** coefficient, since there is just one enabled tuple per possible predecessor in use and none for other labels. The outgoing marginal is therefore the unit mass on the new state. Inductively no spurious affine mixture can change the computation. At the end the unique allowed label requires even parity of the row products. Conversely these deterministic runs give the required coefficients on every passing segment, and every unused edge matches at label zero by odd total. Thus the entire answer is one if and only if every segment has $`\chi=+1`$ in [the notation of (12)](cylinders.md#a-cancellation-bound).

Choose a pool of $`A=\Theta(P)`$ distinct spare nonzero ports at the unused core vertices, with $`g\le A/2`$ by reducing $c$. Use a common permutation of this pool. Let $`x(z)`$ be the full physical mask with the first $`\lfloor A/3\rfloor`$ ports additionally enabled, and $`y(z)`$ the same mask with the next $g$ ports enabled as well. For **every** collection of arrays and every common permutation,

```math
 x(z)\le y(z),\qquad |x(z)|=R,\quad |y(z)|=R+g \qquad (14)
```

for one fixed $R$. This comparison on the same hypothetical data will be used at a public measurement. The actual laws use different data.

## Laws with one hidden failure

First sample the padding permutation uniformly and independently, or fix it once. Draw $I$ uniformly from the $M$ segments. Conditional on $I$, choose the data on all other segments by any **joint** law supported on simultaneous success, the same on both sides. For example all may repeat the same random passing matrix. Independently draw the array on segment $I$ uniformly conditioned on $`\chi=+1`$ for the row, $`\chi=-1`$ for the column. Present $x$ for the row and $y$ for the column. The resulting $`\mu,\nu`$ have supports in $`X=U\cap Z`$ and $`Y=V\cap Z`$. There is exactly one failed piece on each negative. Taking independent uniform passing arrays elsewhere makes the positive law independent of $I$. Mixtures over arbitrary common choices of the outside law work as well.

For any fixed protocol, match the permutation, the index $I$ and the outside arrays identically. This is allowed even if the protocol knows all three common choices. Once fixed, the varying physical positions are literals and the pinned positions are constants on the exceptional array. All one-sided questions reduce to one-sided questions on that array. At a public increasing bit $H$, use the common record

```math
 (H(x(z)),H(y(z))).
```

Matching the two copies of the record implies ordered actual replies by (14), and the actual replies then determine the intended continuation. Equality of records is tested only in the matching proof. On matching histories there is no need to tell either input which answer its hypothetical counterpart would have given. Apply [the adaptive estimate](formulas.md#conditional-selection) to the remaining array and average the resulting couplings. In particular the protocol may freely condition on both counts.

One can even give both sides a common view of any prescribed half of the exceptional rows, except for a small failed mass. Fix the set before drawing the array. Relative to the unconditioned uniform law of the exposed rows, each conditional density has form $`(1\pm\chi_{\rm seen}\beta_{\rm rest})/(1\pm\beta)`$, with $`\beta`$ the total sign mean and $`\beta_{\rm rest}`$ the remaining sign mean. If at least $`n/2`$ rows remain then (12) bounds both biases by $`\delta'=\exp(-n/4^d)`$. For large orders with $`\delta'\le1/2`$, match the exposed rows losing probability at most $`4\delta'`$ by total variation. On matched values use the conditional laws on the rest, swapping the sign convention when needed. Equation (12) still holds with $`\delta'`$. A set chosen from common outside data is allowed. The coupling can be chosen after that set and the subsequent protocol are fixed. There is no simultaneous claim over choices of the exposed half.
