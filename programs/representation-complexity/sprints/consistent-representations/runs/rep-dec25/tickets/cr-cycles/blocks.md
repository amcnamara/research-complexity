# Odd marked clusters across overlapping cycles

DEPEND · `cr-cycles` · 26 December 2026 UTC · Hand proof for `reuse`. Extends [the forest result](../cr-reuse/forest.md), pinned with [the clipping bound](../cr-reuse/reuse.md) at `b0f7337e9629223424ad051c0fd9e5ed9b0be214`. Independent review and priority open.

## Claim

Consider any finite simple graph whose blocks have cycle rank at most a fixed $k$. Blocks here are maximal biconnected pieces, with bridges treated as single-edge blocks. Cycle rank in a connected piece is $`|E|-|V|+1`$. There is **no bound** on the number of blocks, total cycle rank, degree, edge strengths or length of a cycle. This includes arbitrary cacti and, for $`k\ge2`$, arbitrarily many theta graphs with paths of arbitrary lengths glued at vertices. A single growing block with unbounded cycle rank requires a separate argument.

Let $A$ be the zero-field ferromagnetic law on visible signs $x$ proportional to $`\exp(\sum_{ij}J_{ij}x_ix_j)`$, one finite $`J_{ij}\ge0`$ per edge. Mark any set $M$ of vertices. Use $`\chi=\prod_{i\in M} x_i=(-1)^T`$ with $T$ the number of negative marked spins. Take

```math
 P=A\frac{1+\rho\chi}{1+\rho\mu},\qquad
 0\lt\rho\lt1,\quad\mu=\mathbb E_A\chi.
```

For a known source, choose a list in advance. One global random label $L$ selects a normalized quadratic Gibbs law on these same spins. Each component may use different arbitrary pair interactions and fields on the complete graph. We charge the number $`K_\epsilon`$ of labels or separately the Shannon entropy in bits, at total variation at most $`\epsilon`$ on the entire configuration. No auxiliary sites or free shared random choice of a partition. Precision, normalization, private sampling and computation are free. Bounds hold both with and without component limits.

In the **actual** Edwards–Sokal bond marginal, let $F$ be the number of open clusters containing an odd number of marks, and $`R=\mathbb E F`$. For fixed $`0\lt\epsilon\lt\rho/2`$,

```math
 K_\epsilon=\Theta_{k,\rho,\epsilon}(\sqrt{1+R}),\qquad
 \inf H_2(L)=(\rho-2\epsilon)\log_2\sqrt{1+R}+O_{k,\rho,\epsilon}(1). \qquad (1)
```

The fixed address cost is $`\lceil\log_2 K_\epsilon\rceil`$. In fact the proof gives the [forest bounds (11)](../cr-reuse/forest.md#a-linear-time-statistic) uniformly above any fixed positive error floor, with constants also depending on $k$. The dominating-reference extension in that statement still works. This is a representation result. There is no inference that a sampler or learner must enumerate the labels.

## Two sufficient estimates

For a bond law $`\nu`$ write $`d_\nu(i,j)=\Pr_\nu(i\not\leftrightarrow j)`$. A join selects pairs of arbitrary vertices and singleton vertices so that each vertex has incidence parity $`{\bf1}_{i\in M}`$. A pair costs $`2d_\nu(i,j)`$ and a singleton costs one. Write $`W_\nu(M)`$ for the minimum sum. Repetitions can be canceled. For the Edwards–Sokal marginal $`\phi`$ we prove

```math
 \mathrm{Var}_\phi F\le 4(k+1)2^k R,\qquad
 W_\phi(M)\le C_k R. \qquad (2)
```

Here and below every constant depends only on the indicated parameters. The argument prices one **prechosen** statistic. In fact for $`m_i={\bf1}_{i\in M}`$,

```math
 R\ \le\ \min_{a_i\in\mathbb Z,\ a_i\equiv m_i\bmod 2}
 \mathbb E_A\left(\sum_i a_i x_i\right)^2\ \le\ W_\phi(M).
```

The first inequality follows by coloring each cluster independently with a fair sign and summing its squared coefficient sum. For the second, add the forms $`x_i-x_j`$ for selected pairs and $`x_i`$ for singletons with independent random signs. Their individual mean squares are the prices by the coloring identity. Some fixed choice of signs has mean square at most their sum.

To see that (2) implies (1), condition in the reference on the bonds and colors of even clusters. A quadratic threshold in the spins restricts to a quadratic threshold on $F$ fair signs, with $`\chi`$ equal to their parity. The [classical threshold bound and clipping argument (3)–(5)](../cr-reuse/reuse.md#a-converse-that-allows-a-label-to-span-every-level) apply with discrepancy at most

```math
 \mathbb E_\phi\left[2^{-F}\binom F{\lfloor F/2\rfloor}\right]
 =O_k\big((1+R)^{-1/2}\big).
```

For $`R\ge1`$ use Chebyshev at $`R/2`$ and the central binomial estimate. In particular $`|\mu|\le\Pr(F=0)`$. For $`P\le BA`$ with fixed $B$, the clipped signed mass of each weighted term is bounded by the smaller of its weight and $B$ times this discrepancy. The loss in contrast is at most twice the whole-law TV. Thus the sum of the capped weights must be at least $`\rho-2\epsilon-O_k((1+R)^{-1/2})`$, giving both lower bounds by the entropy polygon in the cited proof.

For the upper bound, freeze the statistic $`Y=\sum_i a_i x_i`$ above. Its value determines parity via $`(\sum_i a_i-Y)/2`$ modulo two. One quadratic penalty on $`Y=j`$ realizes each conditional law in closure. Truncation by the second moment gives the label count. For entropy use [the same selected-level construction](../cr-reuse/forest.md#from-the-statistic-to-one-list). It keeps the reference as one component and uses weight $`\rho-2\epsilon+O_{k,\rho,\epsilon}((1+R)^{-1/2})`$ on selected even-parity levels for large $R$. It pays for finite penalties out of the slack. The two estimates in (2) are the only replacements needed for the forest proof.

## Bond law and block accounting

Write $`t_e=\tanh J_e,\ q_e=1-t_e`$. Let $`\pi`$ open bonds independently with probabilities $`t_e`$. For any open set $D$ let $`b(D)=|D|-|V|+\#\mathrm{components}(V,D)`$. Then

```math
 \phi(D)=\frac{2^{b(D)}\pi(D)}{\mathbb E_\pi 2^{b(D)}}. \qquad (3)
```

Indeed the [Edwards–Sokal weight](https://doi.org/10.1103/PhysRevD.38.2009) is proportional to two to the number of clusters times the product of $`e^{2J_e}-1=2t_e/q_e`$ over open edges. This follows also by expanding each spin weight as $`e^{-J_e}(1+(e^{2J_e}-1){\bf1}_{x_i=x_j})`$. All cycles are contained in individual blocks, so $b$ adds over blocks, giving independent block draws in both laws. On each block the density ratio in (3) has maximum divided by minimum at most $`2^k`$ on the common support. We never multiply these losses across blocks.

Root the block and vertex incidence tree of each connected component at a vertex. Each block has one vertex toward the root, called its parent vertex. Compute marks upward. At each vertex take the xor of its original mark and the bits sent by its child blocks. Within a block put these marks at the nonparent vertices, temporarily leaving the parent vertex unmarked. Send up the parity of the open component containing the parent vertex. Let $`F_B^\circ`$ count the odd open components of block $B$ away from the parent vertex. These are the clusters that finish there. Therefore

```math
 F=\sum_B F_B^\circ+\sum_{\text{roots }v} \text{final bit at }v. \qquad (4)
```

In particular the incoming marks are independent of the draw inside the receiving block. The quantities in (4) can themselves be strongly dependent.

### Variance despite dependence

Use the [Efron–Stein variance inequality](https://doi.org/10.1214/aos/1176349952) over independent **blocks**. Fix every draw outside one block. The variable part of $F$ is the odd count inside the block, now with one additional bit at the parent vertex for its entire exterior cluster. Indeed, after the block edges are removed, outside paths cannot connect two different block vertices. The count away from the parent is still $`F_B^\circ`$.

First use the product law $`\pi`$ inside the block and apply Efron–Stein there over individual edges. Switching one edge changes the count by two precisely when its endpoints, with that edge closed, are in distinct odd components. Each expected conditional variance is thus at most four times the probability that the edge is **closed** and its endpoints are in distinct odd components, since $`q_et_e\le q_e`$.

Contract all open components. The multigraph of closed edges between distinct odd vertices has cycle rank at most $k$ by contraction and deletion. If it has an edge, it has at most the number of odd vertices minus one plus $k$ edges, counting multiplicities. This is at most $`F_B^\circ+k\le(k+1)F_B^\circ`$ since an edge requires at least one nonparent odd vertex. Hence the conditional variance under $`\pi`$ is at most $`4(k+1)\mathbb E_\pi F_B^\circ`$. Change to the true block marginal by bounding variance about the old mean with the maximum density ratio and bounding the old expectation by the reciprocal minimum ratio times the new expectation. The cost is at most $`2^k`$. Sum using (4) to obtain (2). No independence of the cluster counts was used.

### Combining joins without paying for depth

For any independent block laws suppose the local join cost for **even total** marks on a block is at most $C$ times its expected number of odd components, using that block's disconnection distances. Then the full graph, including odd total marks, satisfies

```math
 W_\nu(M)\le(2C+1)\mathbb E_\nu F. \qquad (5)
```

In the upward procedure give the parent vertex the xor of the other input bits to form an even local instance, before drawing the block. Its odd count is at most $`2F_B^\circ`$ pointwise since a parent odd component would require another odd component. Buy a local join. Correct its prescribed parent bit to the bit actually sent by adding one singleton there if needed. A correction is needed only when $`F_B^\circ`$ is odd. Add the final root singletons. Now all incidences have the prescribed parities by cancellation of the bits passed between blocks. Distances between vertices within a block are unaffected by the rest of the graph. Thus the expected price is bounded by (5). **Fix one outcome** of this construction with price no greater than its expectation. The chosen join does not depend on the bonds coloring the word being represented.

## Product law on a block of bounded cycle rank

We prove by induction on $k$ that for every block of rank at most $k$, every even marking admits a join of cost at most $`A_k\mathbb E_\pi F`$ for the product distances. A bridge with both endpoints marked uses its edge for $`2q_e=\mathbb E_\pi F`$. Set $`A_0=1`$. Throughout this section write $`R_0=\mathbb E_\pi F`$ on the block.

For $`k\ge1`$ suppress degree-two vertices to obtain a core. The block has minimum degree two. For a simple cycle retain two arbitrary distinct vertices, giving two parallel paths. Otherwise retain the degree-at-least-three vertices. There are at most $`b_k=\max(2,2k-2)`$ retained vertices since the sum of degree excesses over two is $`2k-2`$ for rank $k$. The maximal paths between them have disjoint interiors and there are at most $`b_k+k-1`$ paths. A path cannot return to the same endpoint unless there is an articulation or the block is a cycle. Let $`s_P=\sum_{e\in P} q_e`$ on such a path.

### A path with substantial probability of failure

Suppose $`s_P\ge1/2`$. Let $`R_e`$ be the expected odd count with edge $e$ forced closed. For a product draw,

```math
 \sum_{e\in P}q_e(R_e-R_0)
 =2\sum_{e\in P}q_e t_e\Pr_{\pi_{-e}}(\text{two distinct odd endpoint components with }e\text{ absent})
 \le 2R_0. \qquad (6)
```

Indeed on a fixed realization at most two closed edges along this path can be incident with any one open component while joining it to another. An internal segment has at most two ends, and only the two extreme segments can be connected from outside. Count the two odd incidences per eligible closed edge and sum.

Take $e$ with $`R_e\le5R_0`$. Deleting $e$ leaves a connected graph of rank at most $`k-1`$. Apply the induction hypothesis and (5) on the remaining blocks for the product law. Disconnection prices can only increase under deletion. Thus a join of price at most $`5(2A_{k-1}+1) R_0`$ works in the original block.

### Every path has small failure mass

Now suppose $`s_P\lt1/2`$ for every path. Treat each path separately with the **original** marks. Traverse from left to right, grouping edges into two classes by the parity of interior marks strictly before crossing the edge. Put $`s_0,s_1`$ equal to the two sums of $q_e$, and let $`s_*=\min(s_0,s_1)`$. Select all edges of the cheaper class. This gives exactly the desired incidences at every interior vertex. Let $u$ be the probability that the endpoints of the path are disconnected using the other paths alone. The two vertices of edge $e$ are separated only if $e$ is closed and either another path edge is closed or the outside connection fails. Thus the selected edges cost at most

```math
 2s_*(s_P+u)\le4s_0s_1+2s_*u\le 8 R_0. \qquad (7)
```

To justify the last step, two closures in opposite classes and no other closure on the path isolate an odd interior segment. These disjoint events have total probability at least $`s_0s_1/2`$ since the product of the other opening probabilities is at least $`1-s_P`$. If the outside connection fails, condition on all outside edges. With precisely one path closure the endpoint components remain distinct. Moving the closure from one class to the other toggles both endpoint parities, so at least one class forces an odd component. These events have conditional probability at least $`s_*/2`$, also valid if a class is empty. They are disjoint from the two-closure events. Hence $`R_0\ge(s_0s_1+s_*u)/2`$.

Toggle the marks by all selected incidences, leaving an even marking solely on the core. Under each draw a selected pair changes the odd count by at most two when separated and by zero when connected. Its expected charge is its price. Thus the residual expected odd count is at most $`(1+B_k)R_0`$ where $`B_k=8(b_k+k-1)`$. The core connectivity law is independent bond percolation on the compressed paths with probabilities $`\prod_{e\in P}t_e`$, since the path edge sets are disjoint. Components disjoint from the core carry no residual marks.

### A bounded core with arbitrary reliabilities

In the compressed multigraph assign each edge with failure probability $f$ capacity $`-\log f`$. These are finite since the original couplings are finite. Parallel capacities add. Use the [Gomory–Hu cut tree](https://pages.stern.nyu.edu/~rgomory/academic_papers/11_flows.pdf) of this network. Each tree edge defines a fundamental cut of minimum capacity between its endpoints. Select precisely the tree edges with odd residual mark count on one side. These form a join by subtree parity. Their endpoints are allowed as pairs even if they are not adjacent in the original graph.

For a selected tree edge of capacity $c$, closure of all the bonds of its fundamental cut has probability $`e^{-c}`$ and forces at least two odd components. Every cut separating its endpoints has closure probability at most $`e^{-c}`$. The union bound over at most $`2^{b_k}`$ cuts bounds twice the disconnection probability by $`2^{b_k}`$ times the expected residual odd count. Summing over at most $`b_k-1`$ tree edges proves the induction with, for example,

```math
 A_k=\max\{5(2A_{k-1}+1),\, B_k+(b_k-1)2^{b_k}(1+B_k)\}.
```

Returning to the **actual** bond marginal on a block changes the price of this fixed product-law join by at most the maximum density ratio. The product expected odd count costs at most the reciprocal minimum ratio, again giving at most $`2^k`$ overall. Apply (5) once to these true local estimates. This proves (2) with $`C_k=2^{k+1}A_k+1`$.

The constants are coarse. The core union bound and the density comparison are the places that prevent this proof from covering arbitrary single blocks. A growing cycle rank in one block does not by itself refute (1).

## Computing the source statistic

Given the $`t_e`$, compute $R$ in $`O_k(|V|+|E|)`$ arithmetic operations with no bit-precision claim. In (4), incoming bits at distinct vertices of a block come from disjoint descendants. Their probabilities suffice. Xor of independent bits is computed by multiplying their expected signs. Accumulate the expected finished odd counts by linearity without any assumption that the finished count and outgoing bit in one subtree are independent.

Use the core above, additionally retaining the parent vertex even if it has degree two. Scan each path with the product measure. Keep whether it is intact, the parity of its interior marks attached to the left end and, once broken, the parity of the current segment since the last closure. A second and each later closure finishes the current segment and charges its parity to the count of odd components wholly inside the path. Keep the mass and the mass times the conditional expected finished count for each state. Each extension by one edge and its next interior bit branches into at most four outcomes and adds the charge before merging equal states. Exclude endpoint marks from this scan. An intact path returns one parity and connects the endpoints. A broken path returns two parities, one for each end.

Enumerate the bounded number of joint path states and core marks. Form core components using the intact paths and xor the returned parities with core marks in those components. The open cycle rank is exactly that of the intact core multigraph, since broken paths and partial segments contribute no cycles. Multiply by $`2^{b(D)}`$ and normalize as in (3), including this reweighting for the internal finished counts. This gives the expected nonparent count and parent bit probability for the block. Bridges need just their two states. At the root add the final bit probability. This computation uses the true bond measure. It does not draw a fresh statistic for each sample.
