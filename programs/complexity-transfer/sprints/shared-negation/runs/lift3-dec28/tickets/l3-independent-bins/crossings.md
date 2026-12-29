# Two independent sequences force simultaneous changes in the veto

**GUARD · reuse · candidate.** Here is a class obstruction and an escape with the same scaling. Both allow the tests to see all raw inputs, including the independent count variation. There is no communication assumption. The restriction is on **where the actual upper veto can be zero along two sequences of successful substitutions**. Changing the score or using a signed computation inside a chosen cell is allowed.

Use the [fixed experiment](dimensions.md#fixed-experiment), including both full closures, the physical price and all three lower premises. Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Choose any fixed $`a\ge8`$. Constants may depend on $a$. No exponent below depends on a proposed saving.

## Statement

For every sufficiently large order there are laws on the reviewed residual $X,Y$ with three independent large permission counts under each law. Each count has a consecutive range of linear length with maximum atom $`O(1/P)`$ and a common interior interval of linear length with mass $`\Theta(1/P)`$ per level. They require no compensation across systems. The positive draw is a uniform interior cell $`(i,j)\in[m]\times[n]`$ on a random grid $`x_{ij}`$, with

```math
             m,n=\Theta_a(P/\ell).
```

Include preceding states with either index zero. Increasing either index only deletes permissions. Both axes perform necessary tests in the left branch of [formula (1)](dimensions.md#fixed-experiment). One axis is the small systems and the other is **inside** the large data system. There is also a version with both axes inside different large expanding systems, at $`m=\Theta_a(P/\ell)`$, $`n=\Theta_a(P/\ell^2)`$. The cost of the second placement and the correction to independence are given [below](#two-different-large-systems).

For **every** whole-cube positive pair $`B\le A`$ of size at most $`P^a`$ per test put $`D=A-B`$, $`b_{ij}=B(x_{ij})`$. Let $C$ count interior hits at which both $`b_{i-1,j}=b_{i,j-1}=1`$. Write $`\epsilon=P^{-8}`$ and take $\delta$ zero in the first placement and $`O_a(\ell^2/P^2)`$ in the second. Then

```math
 \begin{aligned}
 \Phi=\mu D-2\nu D
   &\le 2\epsilon+2\delta+\frac{\mathbb E C}{mn},\\[0pt]
 C &\le \min\{m,n,R,(1+V_b)/2\},\\[0pt]
 V_b&=\sum_{i=1}^m\sum_{j=1}^n
 \left|b_{i-1,j-1}-b_{i-1,j}-b_{i,j-1}+b_{ij}\right|. \qquad (6)
 \end{aligned}
```

Here $R$ is the minimum number of products of index sets covering the hits, each contained in $`\{b=0\}`$ on this realized interior grid. Both the sets and their matching can be chosen **after** seeing the grid and tests. They can include nonhits. One can leave $e$ hit cells uncovered and replace $R$ by the price of that cover plus $e$. Only the veto and locations of actual hits matter. There are no restrictions on the internal signs, depth, overlapping inputs, precision of design calculations, or correlations used to choose the tests, subject to the physical bound and positivity of the compiled pair. The proof uses the price bound only for $A$. Each grid, including the preceding states, is selected before the test is evaluated.

**Sharp response to the budget on products.** For each $`1\le r\le\min(m,n)`$ a physical pair with $`O_a(P^3)`$ gates per test has $`R=C=r`$ on every grid and

```math
                 \Phi=r/(mn). \qquad (7)
```

It has zero negative hits on **all** $Y$. The same law therefore forces and permits a growing number of matched cells. In particular these laws give an unrestricted maximum of order $`\ell/P`$ even at $`P^6`$ per test.

## Why both drops are necessary

Use independent sequences of hard systems. Each starts with every permission on. At step $i$ replace system $i$ by an independent coherent row from its positive law. The negative experiment in this direction substitutes an independent failing column instead at that one step. Keep all preceding and exterior data, including the other sequence and its step. Future systems stay at the top. All choices of rows can be sampled before drawing the indices. Call the two negative laws $`\nu_1,\nu_2`$. They lie in $Y$ by the placements below. The actual $\nu$ is within total variation $\delta$ of their half mixture.

Each fresh system has positive and failure laws for which the acceptance difference of **any** positive circuit of size $`P^a`$ is at most $\epsilon$. This is the [single-piece argument](../../reports/2026-12-29-014629-two-laws.md#hard-laws-on-a-single-piece) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b`. Choose large enough fixed $c$ in the owner order $`T=\lceil c\ell\rceil`$, retaining at least half that order and fixed expansion after pruning. By [cycle rounding, Index lifting and connected degree](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a` the monotone price for rows versus columns exceeds $`P^{a+40}`$. Indeed, if the required laws failed, finite minimax would give a random test with minimum row acceptance more than $\epsilon$ above maximum column acceptance. Sample $`4(P+1)/\epsilon^2`$ times and threshold midway. Each error is at most $`\exp(-2(P+1))`$ by the Bernoulli bound. The union over at most $`2^P`$ words and the quadratic threshold cost give a deterministic positive separator below that price. This proves existence of the laws. Constants, single positive wires and independent exterior fixings preserve this test bound.

Fix a cell, the exterior and both histories apart from the fresh first-axis row. On $`b_{i-1,j}=0`$, **every** substitution at that step has veto zero because the preceding system is full. The event is independent of the new row and the failing substitute. Apply the single-piece bound to $A$ there. Integrating and discarding nonnegative terms on failures gives

```math
 \mathbb E_\mu [D(x_{ij})\,{\bf1}_{b_{i-1,j}=0}]
      \le \nu_1D+\epsilon .
```

The analogous inequality in the other direction costs $`\nu_2D+\epsilon`$. The union pays for every hit except the $C$ simultaneous drops. This proves the first line of (6). The coefficient two pays for **two different** tests of the same positive draw. One cannot charge an arbitrary number of fresh directions this way.

At a counted hit the previous state on either axis vetoes, so every earlier comparable cell distinct from it vetoes too. The counted cells are an antichain. Two such cells cannot lie in the same admissible product, since its earlier cross-cell would veto. This proves the first three bounds on $C$. Each mixed difference in (6) lies in $`\{-1,0,1\}`$, with value $`-1`$ at a double drop. Their signed sum telescopes to the mixed difference of the four extreme corners, of absolute value at most one. This proves the last bound.

## Which signed continuations this excludes

* Each selected test may choose arbitrary bins on the first sequence and arbitrary bins on the second and use any matching between them. On each of $r$ resulting products the veto must be off, with all hits covered. Even separate membership tests learned from the trajectories, arbitrary noncontiguous sets and an unbounded number of subdivisions for a signed continuation inside each product preserve $`C\le r`$. It is enough that each pair of covered hits in a part have both crossed cells free of veto. If the implementation uses more signals than this description suggests, the same test applies to its actual zeros.
* An arbitrary veto on two locally computed states has $`R\le r`$ if the first state takes at most $r$ values on the first sequence and the second is any function of the second sequence. For each first state, take all its indices times the indices for which it permits the hit. Both states can depend on every fixed exterior port. An OR of overflows of unrelated counts, each using only one changing axis, has one product of permitted cells. Arbitrary further **joint** postprocessing in $A$ remains allowed.
* More generally, suppose the realized veto has a real approximation $`f_{ij}`$ within $`\eta\lt1/4`$ at every cell of the grid including the boundary. Each counted cell requires mixed difference of absolute value at least $`1-4\eta`$ in this approximation. For $`f_{ij}=u_i+v_j+\sum_t c_t g_t(i)h_t(j)`$, its total mixed variation is at most $`\sum_t |c_t|\,{\rm Var}(g_t){\rm Var}(h_t)`$, where each variation sums absolute adjacent changes. This follows by multiplication and the triangle inequality. It allows signed cancellation, unrestricted side functions and many correlated terms of small total variation. A further arbitrary function of both axes with mixed variation $E$ adds only $E$ to this budget. This comparison is made on final veto **values**. A threshold applied to a sum can create large variation from zero.

In the equal-order placement, obtaining $`\Phi=\Omega(g/P)`$ for $`1\le g\le\ell`$ forces expected $C$ of order at least $`gP/\ell^2`$. In particular $`o(P/\ell^{3/2})`$ products exclude the upper midpoint, $`o(P/\ell)`$ exclude the upper endpoint and $`O(P/\ell^2)`$ exclude any growing gain. An expected budget $`O(P/\ell^{3/2})`$ caps the score at the lower midpoint scale. The same implications hold for variation in (6). For the unequal orders replace $`gP/\ell^2`$ by $`gP/\ell^3`$. Equation (7) meets these orders. These are restrictions on tests in a two-law argument. The unrestricted estimate in (6) is $`O_a(\ell/P)`$, insufficient to improve the inherited lower comparison.

## Putting the two directions in the reviewed residual

Take the [same joint installation](../l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep) at `f66132a6eb37430e34608bad61d558f500c8b1bb`. Use the following choices of its three expanding owner sets. This is a choice of permissions on the original physical graph. It changes no host edge, charge, request, order or region.

Let $`N=\Theta(P)`$ be skeleton order, $\Delta$ its maximum degree bound and $\rho$ the packing fraction. Use the packing at $`\lfloor\xi N\rfloor`$ for two sets for $`C_R,C_L`$ with fixed $\xi$ sufficiently small. Keep a much smaller fixed fraction of owners from the disjoint packing at scale $T$ as external small sets, deleting their vertices from both reserved sets. Prune both. To make $Q$, delete the two **original** reserved sets and the external sets from the entire expanding skeleton (use packing at $N$), and prune the remainder.

Here pruning after $e$ deletions in an expander of order $s$ and expansion $\sigma$ discards only $`O(e)`$ further vertices when $`e/s`$ is sufficiently small. Use the [shore deletion proof](../../reports/2026-12-29-014629-two-laws.md#fitting-two-scales-on-the-unchanged-graph). A union $D$ of discarded shores cannot first reach $`s/4`$, since then $`s/4\le |D|\le 5s/8`$ but initial boundary would be at most $`\Delta e+\sigma |D|/4\lt \sigma s/4`$. At termination the same bound and $`\sigma |D|`$ lower bound give $`|D|\le4\Delta e/(3\sigma)`$. The retained expansion is at least $`\sigma/4`$.

Consequently the complement of $Q$ has arbitrarily small fixed density. Since the original disjoint $T$-sets cover at least $`\rho N`$ vertices, at least half of them lose at most a sufficiently small fixed fraction on intersection with $Q$, by choosing $\xi$ small enough. Prune those intersections separately. This yields $`\Omega(P/\ell)`$ disjoint induced expanders of order between $`T/2`$ and $T$ inside $Q$. This averaging step avoids any assumption of nested packing in a prescribed subexpander.

Use a sufficiently small constant times $`P/\ell`$ such pieces for the second sequence. Each keeps its entire owner cycles and internal links. At each of its sockets allow the original local tuples extended by label zero on every missing link. On all other sockets of $Q$ enable the zero tuple and allow independent extra permissions. Odd total forced throughout $Q$ restricts a solution to one on each piece. Conversely solutions of the pieces extend by zero tuples elsewhere, since an outgoing label zero has marginal one there and every other outgoing label has marginal zero. Thus this is the conjunction on the **whole** subcube including inactive positions. Use a uniform prefix on a linear number of extra positions in $Q$, independent of all trials. By taking the number of pieces small enough, its length exceeds four times the entire variable active count.

Use the external small systems for the first sequence. As in the joint installation the short traversal segment retains $`\Theta(P/\ell)`$ of them. Only these retained systems are needed. The two additional left marks for $`C_L,Q`$ cost logarithmic paths. The right mark and long stem fit by taking the traversal fraction sufficiently small after the right set size has been fixed. The sum of used owner counts is at most $N$, so the [direct host bound](../l3-product/product.md#the-map-and-constants) of $`v/10`$ vertices for the owner gadgets still applies. Increasing $Q$ adds only one mark to the left tree. The same stem argument puts **all** settings in $Z$, and (1) gives their signs. In particular a missing internal equality outside a logarithmic region supplies local feasibility, and the source region cannot transmit a one through the first missing equality when exterior addresses are zero.

Take successful $`C_L`$ and failed $`C_R`$ independently with linear ranges of internal counts. For example use all zero tuples in the former and one empty socket in the latter with zero tuples elsewhere, independently adding uniform prefixes of extras away from the designated socket. For a stronger option, reserve a small fixed fraction of owners of each as inactive, prune the remainder, and run the same internal construction as for $Q$ with one linear pruned piece. Take coherent rows on the left and failing columns on the right from the [control removal argument](../l3-weak-guards/law.md#control-laws), applied to the exponential row-versus-column price. A fixed positive filter of sufficiently small exponential size sound against the opposite class accepts at most exponentially small row mass on the left, or rejects at most exponentially small column mass on the right in the dual case. Indeed the deletion procedure only needs the separator price on those two classes. For broad counts on the right one can restrict to a single column weight of maximum mass at a loss of at most a linear factor in that guarantee. Left rows already have fixed weight. Independent uniform prefixes on the reserved sockets supply the variation. No prefix length depends on the current active count.

In either version, the three large counts are independent under $\mu$ and also under $\nu$, since the two negative components change at most the distribution of the large count in $Q$. Convolution with a uniform prefix longer than the active range gives the claimed maximum atom, consecutive support and common interior. There is no observed interval index.

### Two different large systems

Keep the second sequence in $Q$, now of length $m$, and set any external systems to the top. Put $`n=\Theta_a(P/\ell^2)`$ logarithmic systems **inside** $`C_L`$, using a sufficiently small constant. Their direct systems have a block diagonal matrix of total size $`O(n\ell)`$ counting columns and nonzero entries, with concatenated target. Success is exactly simultaneous success. Here one column has at most four ones. Use the [reviewed sparse substitution](../l3-review-band/review.md#three-monotone-comparisons) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5` with the following space detail.

The unary coefficient permissions and split parity equations form a simple subcubic affine constraint graph of size $`O(n\ell)`$ after subdivision. The socket graph of $`C_L`$ is a fixed-degree expander of order $`J=\Theta(P)`$. Use [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) with fixed expansion below one and the actual degree bound. Here we only need to leave a constant fraction of sockets free. Apply the theorem to **four disjoint copies** of the guest with combined size at most the guaranteed constant times $`J/\log J`$. One copy uses at most $`J/4`$ sockets in its branch sets. Convert it to a subdivision by medians of the at most three incident attachments as in the [placement check](../l3-review-band/placement.md#first-check-by-disjoint-copies). This explains the logarithm saved relative to requiring vanishing occupied fraction in that check.

Use the original affine socket constraints with unused incidences pinned to zero. Each variable permission is one additional tuple at a unary test. Odd marginal sums extract every routed bit consistently at both ends and preserve every affine constraint. Conversely a satisfying assignment gives one tuple per socket. Inactive sockets may again add arbitrary tuples to the zero tuple. This gives the required full subcube with one free port per guest column. Nothing in this construction changes the alphabet or uses extra input signals. Use independent uniform prefixes on both large active systems, each on more than four times its active count range. Leave spare positions both below and above the chosen interval of prefix lengths by at least the total number of active ports. This fits for sufficiently small constants on both axes.

### Exact independence of the negative counts

For the two active systems let $`p,q`$ be the first count laws at a uniform positive step and at the failure substitution respectively, and $`u,v`$ the corresponding second count laws. The count law under the negative half mixture and the product of its marginals differ by

```math
  \frac{p+q}{2}\otimes\frac{u+v}{2}
     -\frac{q\otimes u+p\otimes v}{2}
       =\tfrac14(q-p)\otimes(v-u). \qquad (8)
```

Each marginal changes by $`O_a(\ell/P)`$ in total variation. Condition on the histories and fresh draws and couple the uniform prefix laws shifted by at most the number of permissions in one logarithmic system. The total variation in (8) is **half the product** of these marginal distances, hence $`O_a(\ell^2/P^2)`$. Keep the common count mass with its existing conditional law. For any missing desired counts use a fixed failing active setting and choose prefix lengths realizing those counts. This is possible by the spare positions. Keep the third system independent. This adjustment of the negative law alone costs at most the displayed variation, preserves membership in $Y$ and makes all three count marginals independent. It uses no external group to compensate a total. In particular it never assumes independence of both counts in the uncorrected negative mixture. The uncorrected mixture can still be used when exact decisions reject all $Y$.

## Diagonal escape on exactly these laws

Use just the raw permissions $z$ of the swept systems, excluding every optional inactive position. Each full-to-row change in system $t$ deletes a deterministic number $`d_t=\Theta_a(\ell)`$ of active ports. A coherent row permits exactly one tuple per socket. The sparse substitution uses one port per column. Let $`w=\lfloor d\ell\rfloor`$ be the [local clipping width](dimensions.md#a-score-computed-from-surviving-spaces) and choose $`D_*=\max\{w,\max_t d_t\}`$. For each system compute the AND $`H_t`$ of all its active permissions and form

```math
       W=|z|+\sum_t (D_*-d_t)H_t,\qquad
       W(x_{ij})=W(x_{00})-D_*(i+j). \qquad (9)
```

The zero-index active score is deterministic. Use a bin of width $w$ starting at $`b=W(x_{00})-D_*(r+1)`$. Its physical veto is $`[W\ge b+w]`$. The lower guard is $`[W\ge b]`$. To compute success of each swept system in this bin, form the positive cut $`W+wD_t\ge b+w`$ by the same local clipping rule as for (4), where $`D_t`$ denotes its success bit. Use the ordinary cubic direct circuit on logarithmically many permissions even in the routed version. The outside count omits just the local raw terms. It **keeps** the marker copies, including those depending on the local bits. At the actual input the sum of these two quantities is exactly the desired score. No marker is recomputed on a locally cleared word. The count length is $`O_a(P)`$, giving $`O_a(P^2)`$ gates per omitted table and $`O_a(P^3)`$ total including all local cuts.

AND the success tests and required pins into the lower guard. Include all fixed ones of the chosen subinstallation, in particular the inactive zero tuples and the fixed routed permissions. Omit variable padding. For a fixed successful left control require the zero witness there. For the optional hard left control, require the fixed outside zero tuples and one coherent row in the active subpiece. Test nonemptiness at each socket and agreement on every edge by an OR of matching pairs. Veto also if any socket there has two permitted tuples. This costs linear size at fixed alphabet. The extra veto is always zero on the positive grids. The right control is unnecessary for this acceptance test. Complete $A$ by OR with the veto $B$. Every hit supplies a successful left branch below the observed word, so there is no penalty on any negative.

Exactly the cells $`i+j=r+1`$ hit, all with both preceding vetoes on. Each such cell alone generates a product of its own and all later indices on both axes, entirely free of veto. Thus $`C=R=r`$ and (7) follows. This realizes a varying veto on matched cells with actual alternative raw access. It works even though **none of the three full counts is supplied or forced to a single interval**. The only nonuniform choices are made before seeing any word.

[Crossings.lean](Crossings.lean) checks the rectangular exclusion, the two charges with a shared error allowance, the product discrepancy and a related transcript bound. [crossings.py](crossings.py) checks 19,404 pairs of monotone functions on a grid including the boundary, 225 product corrections, 490 ordered word grids and 5,525 choices of diagonals. The probabilistic and graph arguments are hand proofs.
