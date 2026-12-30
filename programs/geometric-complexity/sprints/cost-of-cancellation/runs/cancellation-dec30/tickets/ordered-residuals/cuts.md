# A quadratic product of scalar work and rank across cuts

**Author theorem for the signed obligation.** Let $`G`$ count physical binary maxima in a real signed affine graph for the scalar support of $`C_n`$ in dimension $`D=n(n+1)/2`$. Allow arbitrary fan-out, depth, affine operations and raw prices entering at any time, and any fixed finite absolute error on all real prices. In **any** topological order normalize as in [the two-slot calculation](residuals.md) so the gap vector satisfies $`s=Lw+Nh`$, $`h=[s]_+`$, with $`N`$ strictly lower triangular. Put

```math
 r_k=\mathop{\mathrm{rank}}N_{\{k+1,\ldots,G\},\{1,\ldots,k\}},
 \qquad w_*=\max_{0\le k\lt G}r_k .
```

Then

```math
 \sum_{k=0}^{G-1} r_k=\Omega(D^2),\qquad G w_*=\Omega(D^2).                \qquad (7)
```

The rank is over the reals. The stronger statement below witnesses the sum using forward signals on a **single continuation** when $`G`$ is polynomial, with independent backward responses at the selected tied gates. Each order can use a different test. Even choosing a binary tree of groups after seeing the graph gives $`G\tau=\Omega(D^2)`$, where $`\tau`$ bounds the sum of the two crossing ranks at each tree edge. For circuit treewidth $`b`$ after deleting raw inputs,

```math
 G(b+1)=\Omega(D^2).                                                     \qquad (8)
```

These are priced classes. A bound $`o(D/\log D)`$ on any of the three width parameters gives $`G=\omega(D\log D)`$ in that class. At width $`O(\sqrt D\log^a D)`$ for fixed $`a\ge0`$ one gets $`G=\Omega(D^{3/2}/\log^a D)`$. At unrestricted width the product by itself gives only a linear gate bound.

## A repeated array with extra right data

We want separated variation and an additional property. The directions of the tied vertex differences must avoid the raw rows of entire groups of gates. The ordinary right labels by themselves can concentrate in a fixed group of input coordinates. The following **second price family** supplies the same repeated matrix test inside the original $`C_n`$. It uses binary data on both sides as in [the earlier simultaneous execution](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff`. We give the needed packing proof here.

For large $`n`$ put $`m=\lfloor n/3\rfloor`$, $`t=q=\lfloor m/64\rfloor`$, $`d=tq`$, $`H=\lfloor m^2/4\rfloor`$. Both $`d,H`$ are $`\Theta(D)`$. Use selector bits $`y`$ of length $`t`$, right flag bits $`z`$ of length $`q`$ and two length-$`m`$ data banks $`\xi,\eta`$. The remaining bits are spare. Take binary matrices $`A\in\{0,1\}^{t\times m}`$ and $`C\in\{0,1\}^{q\times m}`$ with rows denoted by transposes of column vectors $`a_i,c_j`$. Impose the nonnegative integral penalty

```math
 \Psi=(\mathbf1^\top y-1)^2+(\mathbf1^\top z)(\mathbf1^\top z-1)
       +\|\xi-A^\top y\|_2^2+\|\eta-C^\top z\|_2^2
       +\sum_{\rm spare} x_l .
```

Here $`x_l`$ denotes a spare bit and the sum runs over all spare labels. With $`X`$ varying in an open positive $`m`$ by $`m`$ box of total weight less than $`P`$, take the score

```math
 P(1-\Psi)+\xi^\top X\eta-y^\top A X C^\top z .                          \qquad (9)
```

There is no constant after expansion. Squared bits reduce to singles, so this is a valid correlation price. Invalid words score strictly below $`P`$, since the positive reward is less than $`P`$ and the last term is nonpositive. The winners all score $`P`$. They are precisely selector $`i`$ alone with its data $`a_i`$ and no flag, or the same selector with flag $`j`$ and additional data $`c_j`$. Denote the corresponding vertices by $`p_{i0},p_{ij}`$ with the array understood. Their selector singles and selector-flag pairs give affine independence. The face is a simplex, so each of the $`d`$ indicated pairs is adjacent. We keep all its winners.

At the price for $`A`$, subtract the scores for $`p_{ij}`$ from those for $`p_{i0}`$ of another array $`B`$ with the **same** $`C`$. The penalty now contributes a constant independent of $`X`$. The variation of the subtraction is exactly $`((A-B)X C^\top)_{ij}`$ on a weight increment $`X`$. Hence [the residual proof](residuals.md) applies unchanged, with maps $`X\mapsto AXC^\top`$. When $`C`$ has row rank $`q`$, restrict the increments to $`X=Z R`$ with $`R C^\top=I_q`$. This gives $`Z\mapsto AZ`$ for **every** binary array $`A`$ and the full right-direction test (6). For the proof of (7) keep the entire $`m^2`$-dimensional open box.

## Avoid the raw spans

Fix a list of at most $`2^{m/10}`$ subsets $`I`$ of the $`G`$ gates, each of size at most $`H`$. For each, let $`R_I`$ be the span of the rows $`L_i`$ for $`i\in I`$ after projection to the $`m^2`$ cross-data coordinates $`\xi_a\eta_b`$. Include the zero space. The following property holds for a single full-row-rank $`C`$ and all but $`2^{-\Omega(m)}`$ of the $`2^{tm}`$ arrays $`A`$,

```math
 \mathcal P=\mathop{\mathrm{span}}\{a_i c_j^\top:1\le i\le t,\ 1\le j\le q\},
 \qquad \dim\mathcal P=d,\qquad
 \mathcal P\cap R_I=\{0\}\quad\text{for every listed }I.                  \qquad (10)
```

To see this take independent fair bits for $`A,C`$. Work first modulo any one $`R_I`$. Before drawing $`a_i`$ quotient further by all matrices $`a_h v^\top`$ for $`h\lt i`$ and arbitrary $`v\in\mathbb R^m`$. The total dimension removed is at most $`H+tm`$, so the remaining space has dimension at least $`m^2/2`$. Write $`T(u,v)`$ for the image of $`uv^\top`$ in it.

The vectors $`u`$ for which $`T(u,\cdot)`$ has rank less than $`m/4`$ span a space of dimension at most $`2m/3`$. Indeed extend a basis of $`b`$ such vectors to a basis of the first input. The full output span then has dimension at most $`bm/4+(m-b)m`$. A real subspace of dimension $`b`$ contains at most $`2^b`$ binary vectors by projection on pivot coordinates. Thus except with probability $`2^{-m/3}`$ at each step the rank is at least $`m/4`$. Do this for every listed space.

Now expose $`c_j`$ in order. For every $`i`$ in its corresponding quotient require $`T(a_i,c_j)`$ independent of the preceding images there. The conditional bad set is a subspace of codimension at least $`m/4-q`$, so its probability is at most $`2^{q-m/4}`$. A union bound over all steps and spaces gives failure probability $`2^{-\Omega(m)}`$. Taking the largest first index in a proposed dependence proves independence of the products modulo each space. Averaging fixes $`C`$ with the asserted fraction of successful $`A`$. Any success implies full row rank of $`C`$. This proof permits the list to follow the graph. No data direction is chosen after seeing a continuation.

## Common forward and backward witnesses

Use an array satisfying (10). Choose its open row subbox and the $`2d`$ endpoint continuations as in [the order proof](residuals.md). Let $`Q`$ be the $`G`$ by $`d`$ matrix of differences of their $`\delta`$ vectors in the order $`p_{ij}`$ minus $`p_{i0}`$. The same continuation may be reused for $`p_{i0}`$. Use $`L_E`$ for the restriction of $`L`$ to the cross-data columns.

Take **one** compatible binary word $`\sigma`$ at the center. For example take the continuation of one of these vertices into an actual open cell. It is also possible to set all ties to zero for a formal calculation using only strict suppliers. Write $`\Sigma=\mathop{\mathrm{diag}}(\sigma)`$ and form

```math
 F=(I_G-N\Sigma)^{-1}L_E,\qquad
 J=(I_G-\Sigma N^\top)Q,\qquad
 F^\top J=L_E^\top Q=[\,a_i c_j^\top\,]_{ij}.                            \qquad (11)
```

The last matrix has one vectorized product per column, because these are precisely the cross-data changes of the true vertices. Here $`F`$ differentiates the substituted comparison gaps in **free ambient data coordinates**. It differs from differentiating on the price family, which also adjusts the selector-flag prices. This distinction is essential.

At a strict gate $`l`$ both endpoint words in each difference agree with $`\sigma_l`$, hence $`Q_l=\sigma_l(N^\top Q)_l`$ and $`J_l=0`$. At any tied gate the substituted gap vanishes on the whole subbox. Varying $`X`$ in (9) shows that its raw-data slope after substitution equals $`A^\top Y C`$ for its matrix $`Y`$ of substituted slopes on selector-flag prices. Thus every tied row of $`F`$ lies in $`\mathcal P`$. This uses every weight direction and works with redundant ties and any compatible word.

The product in (11) has rank $`d`$. In a nonzero minor of order $`d`$, expand by Cauchy–Binet through the common gate indices. There must be one set $`S`$ of $`d`$ gates for which both $`F_S`$ and $`J_S`$ have row rank $`d`$. All are tied and their projected slopes form a basis of $`\mathcal P`$. For bit zero $`J_l`$ is exactly the second backward slot of (3), and for bit one it is minus the first. In each nonzero row of $`J`$ some endpoint pair has a nonzero difference in this slot. At least one of its two continuations uses the bit opposite to $`\sigma_l`$ with nonzero coefficient. The two endpoints may both use that other bit. We count a difference of backward slot coefficients, without claiming an isolated scalar kink at the gate. The chosen gates, the forward word and the entire family of endpoint columns stay fixed across all listed subsets.

## A block of gates

For any listed subset $`I`$, with complement $`I^c`$, define its incoming rank on the chosen word by

```math
 \rho(I)=\mathop{\mathrm{rank}}\big(N_{I,I^c}\Sigma_{I^c} F_{I^c}\big)
          \ \le\ \mathop{\mathrm{rank}}N_{I,I^c},
```

where a subscript on $`\Sigma`$ takes the principal block. The claim is

```math
 |S\cap I|\le \rho(I).                                                   \qquad (12)
```

Indeed $`F_I=L_{E,I}+N_{I,I}\Sigma_I F_I+N_{I,I^c}\Sigma_{I^c}F_{I^c}`$ with $`L_{E,I}`$ the rows in $`I`$ of $`L_E`$. Internal dependencies are strictly triangular in the inherited order. Hence every row in $`F_I`$ belongs to the sum of $`R_I`$ and the incoming row space. The selected rows in $`I`$ have independent images modulo $`R_I`$ by (10). This proves (12). In particular the incoming rank uses only active earlier hinge outputs along the chosen forward word and measures independent contributions after summing all signed coefficients. It does not require nonzero reverse sensitivity at every intermediate supplier on that word.

Use all windows $`I_k=\{k+1,\ldots,\min(G,k+H)\}`$ for $`0\le k\lt G`$. Incoming columns are from the first $`k`$ gates alone, so $`\rho(I_k)\le r_k`$. The first window has zero incoming rank, hence no selected gate. Every selected gate belongs to exactly $`H`$ windows, including at the right boundary. Thus

```math
 Hd=\sum_{k=0}^{G-1}|I_k\cap S|\le\sum_{k=0}^{G-1}\rho(I_k)
    \le\sum_{k=0}^{G-1}r_k\le G w_* .                                    \qquad (13)
```

For polynomial $`G`$ all these windows fit the list. Within this range one can choose a single full-rank $`C`$ first. For all but a $`2^{-\Omega(m)}`$ fraction of $`A`$ both (13) and the cubic bound (6) hold using the same row regions and continuations, taking for example $`b=\lfloor tm/2\rfloor`$ in (6). Indeed (5) applies to every fixed choice of regions and continuations once $`C`$ is fixed, and (10) has the stated exceptional set. These are different tests of the graph. Their charges are never added.

### No size restriction for the static sum

Write $`s_*=\sum_k r_k`$. If $`s_*\ge D^2`$ we are done. Otherwise call a gate isolated if its row and column in $`N`$ both vanish. There are at most $`2s_*`$ nonisolated gates. A nonzero row $`i`$ requires positive cut rank just before $`i`$, and a nonzero column requires positive cut rank just after it.

Use the auxiliary odd part $`f(w)-f(-w)`$ of the exact homogeneous support. The contribution of each isolated hinge becomes linear by $`[x]_+-[-x]_+=x`$. Hence the odd part has a graph with at most $`4s_*`$ gates, consisting of two serially listed copies of the nonisolated subgraph and a linear readout. Its static cut rank sum is at most $`2s_*`$. Each internal cut of one copy is a submatrix of the original crossing block just after the corresponding retained index, and the cut between copies is zero. This comparison brings every extra copy into the budget.

On (9) choose one spare bit $`u`$ and further subtract

```math
 K u\left(1+\sum_{l\ne u}x_l\right)
```

where the sum includes all other bits. Take $`K`$ larger than twice a uniform bound for the absolute original scores in the box. The winners are unchanged since all have $`u=0`$. The all-ones word uniquely minimizes, since the new penalty there exceeds every other penalty of this added form by at least $`K`$. The odd part equals support plus minimum, so near each center it agrees with support plus the **same linear form**. This local agreement suffices for (11). Every gradient difference is unchanged, as are all data and compensation directions on the box. Apply (10)–(13) to the polynomial-size auxiliary graph and the modified prices to obtain $`2s_*\ge Hd`$. This proves (7) for arbitrary size. The argument claims the single-word bound (13) on the original graph when its own windows fit the list.

## Arbitrary groups, orientation and wiring

For a subcubic tree whose leaves are the physical maxima, deleting an edge gives a partition $`I,I^c`$. Give it weight

```math
 \mathop{\mathrm{rank}}N_{I,I^c}+\mathop{\mathrm{rank}}N_{I^c,I}.
```

Let $`\tau`$ be the maximum edge weight. We may minimize over all trees. The matrix is real and need not be symmetric. Use binary branching by rooting at a subdivided edge and suppressing degree-two vertices before rooting. Suppose first $`G\le D^2`$. We have $`G\ge D`$ since the raw rows span all gradient differences by (2) and the zero, singletons and pairs give full affine dimension.

Partition the tree by deleting fewer than or equal to $`2G/H`$ edges. As long as the remaining rooted tree has more than $`H`$ original leaves, descend to a lowest node having more than $`H/2`$ original leaves below it and detach that subtree. Its two children each have at most $`H/2`$, hence it contains at most $`H`$. Count only original leaves throughout. Finish with the remainder. Use the sets of labels in these components as the list in (10). By (12), the sum of their incoming ranks is at least $`d`$. For a component, the outside labels are covered by the far sides of its incident deleted edges. Splitting the incoming block by those columns bounds its rank by the sum of the corresponding incoming ranks of those cuts. Each deleted edge is used in its two directions just once. Thus

```math
 d\le\sum_{\rm components}\mathop{\mathrm{rank}}N_{I,I^c}
    \le (2G/H)\tau,\qquad G\tau\ge Hd/2.                              \qquad (14)
```

For $`G\gt D^2`$, (7) forces some nonzero entry of $`N`$ and hence $`\tau\ge1`$. This suffices for the asymptotic product. No small rank bound is assumed in proving (14).

**Orientation.** Even individual static crossing ranks are unchanged by swapping hinge slots. If $`P_0`$ is the diagonal indicator of the flipped set, the new hinge variables are $`h'=h-P_0s`$, and the new dependency matrix is $`(I_G-2P_0)V`$ with $`V=(I_G-NP_0)^{-1}N`$. For any partition $`I,J`$,

```math
 (I_{|I|}-N_{I,I}(P_0)_I)V_{I,J}
       =N_{I,J}(I_{|J|}+(P_0)_J V_{J,J}).
```

Both parenthesized factors are unit triangular in inherited order. The sign change on the left is also invertible. The chosen word and active signal ranks can depend on the orientation.

**Circuit treewidth.** Take the undirected wiring graph on internal affine gates and maxima, deleting raw inputs and constants. Assume its treewidth is $`b`$, meaning it admits a tree of bags of size at most $`b+1`$, covering vertices and edges, with the bags for each vertex connected. Keep affine fan-in and fan-out free. Replacing a maximum by an affine gap, one positive part and an affine sum multiplies bag sizes by at most three, by placing all three vertices wherever the maximum occurred. Affine constants and fresh direct price wires supply no paths between hinges.

Attach one leaf per hinge to a bag containing it. Split high-degree bags into trees of identical copies, prune branches with no designated leaves and suppress degree-two vertices. Each edge of the resulting subcubic tree separates its two classes of hinges by a set of at most $`3(b+1)`$ internal circuit vertices, allowing endpoints in that set. Indeed an edge of the bag tree has its intersection as a separator by connectedness and edge coverage. At a copied bag its entire bag suffices, and at a single new leaf the hinge itself suffices. An edge replacing a suppressed path has the same leaf partition as any edge on that path.

Each entry of $`N`$ is the signed sum of path products from a hinge output to a later hinge's input, with only affine internal vertices, by linear collection. In either crossing direction group the paths by their first separator vertex. At an affine separator the factors are a sum over prefixes avoiding the separator until arrival and a sum over all allowed suffixes. Acyclicity makes concatenation valid. A hinge separator can only be an endpoint. For that vertex use separate groups for its role as source and as destination, each supported on a single column or row. This gives rank at most twice the separator size in each direction and $`\tau\le12(b+1)`$. Combining with (14) proves (8). The estimate includes affine sharing and repeated reads of every raw coordinate.

**Scope.** The ordinary ordered width $`w_*`$ also bounds the required independent linear summaries of earlier formal hinge outputs for later gaps, with at most one extra scalar for the readout. At a cut retain a basis of those rows applied to past outputs. At the next cut, restricted to old coordinates, the required rows were already in the old span, so they can be updated by adding the new output with its coefficients. Conversely any such representation by $`w`$ linear summaries on formal outputs factors the crossing block through $`w`$ coordinates. No claim concerns general bit memory or nonlinear re-encoding of the state. The hypotheses impose no price precision or uniform construction bound.

[Windows.lean](Windows.lean) proves the triangular span step and dimension inequality in (12) given the disjointness and selected span, and the double-count inequality in (13) from the stated capacities and occurrences. Lean 4.19.0 with trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The realization, packing, choice of minors, tree argument and arbitrary-size reduction are hand proofs. No independence of conditioned gate choices, no sum of losses over layers and no bound on arbitrary lift factors are used.
