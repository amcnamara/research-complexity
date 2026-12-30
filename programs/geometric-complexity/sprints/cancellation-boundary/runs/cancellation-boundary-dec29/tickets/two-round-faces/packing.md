# One face holding many independent score blocks

Let $`D_s=s(s+1)/2`$, $`C_s=\mathrm{conv}\{c(x):x\in\{0,1\}^s\}`$, with $`c(x)`$ the singles and distinct unordered pair products. A score has one coefficient per displayed coordinate. The [two-round test](fiber.md) uses a face on which the support is a **maximum** over separately variable correlation scores. It is important to pack nearly the whole remaining score dimension, even if it lies on a dense set of pairs with no large complete subgraph.

Use integers $`t\ge1`$, $`r=2^a`$ with $`a\ge1`$, and

```math
M(t)=256t\lceil\log_2(8t)\rceil,\quad
J=\lceil D_N/D_t\rceil,\quad u=6ar+J,\quad N-u\ge r,\qquad
A=N(u+1)+\left\lceil(1+64M(t))N^2/r\right\rceil .
```

**Packing lemma.** Let $K$ be any $c$-dimensional real space of scores on $`C_N`$ with $`c\gt A`$. There is a face $F$ of $`C_N`$ with $`j=\lceil(c-A)/D_t\rceil\le J`$ blocks of generators parametrized by $`x\in\{0,1\}^t`$, and a linear injection $I$ from $j$ score blocks into $K$ such that on every generator of block $i$ the score $`I(v)`$ gives exactly $`v_i\cdot c(x)`$. In particular

```math
 h_F(I(v))=\max_{1\le i\le j} h_{C_t}(v_i).
```

The exposing scores come from a finite list of integral quadratics with unit gap outside the face. For fixed parameters the operator norm of $I$ can be bounded independently of $K$.

## Independent sums including those inside one group

Let an unordered pair of distinct labels $`v,w`$ among $b$ labels carry a real vector $`z_{vw}=z_{wv}`$, and put $`z_{vv}=0`$. Define $`B(f,g)=\sum_{v,w} f_v g_w z_{vw}`$. If the vectors span dimension

```math
d_0\ge16b M(t),
```

there are disjoint nonempty sets with indicators $`a_1,\ldots,a_t`$ such that **all** $`B(a_i,a_j)`$ for $`i\le j`$ are independent. The internal edge sum is half the corresponding diagonal. This strengthens the [earlier signed block argument](../face-transfer/rank.md#choosing-signed-blocks) at `5165194a19e0aab44348d9392703b0d0cb44509c` for this application. We may leave labels unused. We need ordinary indicators, and each group must provide its own singleton score.

Write $`M=M(t)`$ and $`p=1/(32t)`$. After $j$ groups let $U$ be the unused labels. Let $`H_i`$ be spanned by $`B(a_h,e_v)`$ for $`h\le i`$ and **all** labels $v$, including used ones. Let $d$ be the edge rank on $U$ modulo $`H_j`$. For each $`i\le j`$ let $`r_i`$ be the rank of $`B(a_i,e_v)`$ over $`v\in U`$ modulo $`H_{i-1}`$. Maintain $`d\ge d_0/2`$ and $`r_i\ge M`$.

Choose an anchor $v$ in $U$ whose incident edges have rank $`R\ge d/b\ge8M`$ modulo $`H_j`$, by summing the star ranks. Choose two further labels $`w,z`$ in $U$ whose edge is outside $`H_j`$ plus the whole anchor star. Such an edge exists since $`d\gt b`$. Take a random indicator $`\xi`$ on the remaining unused labels with independent inclusion probability $p$. Consider all eight candidates

```math
f=\xi+\alpha e_v+\beta e_w+\gamma e_z,\qquad
\alpha,\beta,\gamma\in\{0,1\}.
```

For the estimates discard the three special labels and the support of $`\xi`$, even if some special labels will stay unused.

* A basis of $d$ edges loses at most $`3b`$ to the special labels. The expected further loss is at most $`2pd`$. By Markov the probability of losing more than $`8pd`$ further edges is at most $`1/4`$.
* For each column basis witnessing $`r_i`$ or $R$, special deletions cost at most three. For a basis of size $q$ the random losses $X$ have $`\mathbb E 2^X\le(1+p)^q`$. Thus $`\Pr(X\gt8pq)\le e^{-4pq}`$, since $`8\log_e2-1\gt4`$.
* For each $`i\le j`$ and each candidate require

```math
 B(a_i,f)\notin H_{i-1}+\mathrm{span}\{B(a_i,a_h):i\le h\le j\}.
```

After the quotient and special deletions the columns still have rank at least $`r_i-t-3\ge M/2`$. Condition on all random coordinates outside a fixed independent sublist of that size. Failure specifies at most one tuple there, with probability at most $`(1-p)^{M/2}`$.

The total failure probability is at most $`1/4+t e^{-4pM}+8t e^{-pM/2}\lt1`$ since $`pM=8\lceil\log_2(8t)\rceil`$. Fix a successful $`\xi`$. Modulo $`H_j`$ and the anchor star, the mixed difference in $`\beta,\gamma`$ of $`B(f,f)`$ is $`2z_{wz}\ne0`$ and the value is independent of $`\alpha`$. Choose $`\beta,\gamma`$ making this diagonal nonzero there. The two remaining column maps as $`\alpha`$ varies differ by the anchor map. Modulo $`H_j`$ on surviving columns one therefore has rank at least $`((1-8p)R-3)/2\ge2M`$. Choose it. The diagonal guarantees a nonempty new group.

For each fixed first index $i$, the vectors with second index from $i$ onward are now independent modulo $`H_{i-1}`$. The new diagonal starts its own list. In any dependence take the **largest** first index occurring. Terms with smaller first index vanish modulo the preceding space, a contradiction. The update loses at most $b$ more edge dimensions in passing to $`H_{j+1}`$. Thus

```math
d'\ge(1-8p)d-4b,\qquad r_i'\ge(1-8p)r_i-3 .
```

Over at most $t$ updates these bounds give $`(1-8pt)d_0-4bt\ge d_0/2`$ and $`(1-8pt)2M-3t\ge M`$. This proves the assertion.

## Reusing physical labels

Reserve $u$ labels for control bits. Intersect $K$ with scores supported only on pairs of the $`N-u`$ data labels. This costs at most $`D_N-\binom{N-u}2\le N(u+1)`$ dimensions. Partition the data labels once into $r$ nearly equal buckets.

Each time we need another block, take the residual score space on these pairs annihilating all previously chosen readings. While its dimension exceeds $`(1+64M(t))N^2/r`$, choose a basis of its full dual from coordinate evaluations. At most $`N^2/r`$ of those edges are internal to buckets, since a bucket has at most $`\lceil N/r\rceil\le 2N/r`$ labels. Choose one uniform representative per bucket independently. Each edge across buckets survives with probability at least $`(r/(2N))^2`$. The expected surviving basis size exceeds $`16rM(t)`$. Fix representatives attaining at least this many.

Apply the preceding lemma on those $r$ labels, with vectors the coordinate evaluations on the residual space. The $t$ groups give $`D_t`$ independent readings. A bit shared by one group has singleton coefficient equal to its internal edge sum. Two bits have pair coefficient equal to the corresponding cross sum. All ungrouped data bits will be zero on this block. The readings stay independent together with the previous ones because they are independent on the previous kernel. Each step costs exactly $`D_t`$ dimensions. Before step $j$ the strict threshold holds by the ceiling in the statement. Different steps may reuse the same labels in entirely different groups.

## One exposed face with all the groupings

Use one flag bit per block with exactly one flag on. The flag chooses the active representatives and their grouping. We now realize this whole union with one quadratic score on bits. Every description of a bit as pinned, equal or routed below is a zero-penalty condition. We minimize total penalty, or expose by its negative.

For a one-hot flag vector any table of scalar coefficients depending on the flag is a linear form in the flags. In particular **unary** penalties can depend on the block. Products of two other variables must have fixed coefficients.

* Give each bucket a proxy bit $y$. If no label in it is active, pin $`y=0`$. For a data bit $x$ in that bucket let $d$ be its active indicator as a linear form in flags. Use $`x-2xy+dy+2(1-d)x`$. When active this is $`(x-y)^2`$. Otherwise it is $`x(3-2y)`$ and pins $`x=0`$ with no constraint on $y$. There is at most one active bit per bucket.
* A switchable equality between bits $`x,y`$ with enable flag sum $d$ uses a separate relay bit $z$. Charge
```math
d(x+y)+5z-3dz-2z(x+y).
```
  When enabled this is $`(x-z)^2+(y-z)^2`$. When disabled it is at least $z$ and vanishes exactly at $`z=0`$. Every term has degree at most two.
* Permute the proxies into an order in which every group is consecutive and all unused proxies follow. Use a fixed [Beneš network](https://doi.org/10.1002/j.1538-7305.1964.tb04102.x) on $`r=2^a`$ wires with $`2a-1`$ layers of two-by-two switches. Each switch enables the two selected equalities out of the four possible input-output links. For completeness, pair inputs and pair outputs. The requested permutation is a degree-two bipartite multigraph on these pairs. Color alternate edges on each even cycle by two colors. Send the two colors through separate half-size networks, with a first and last switch layer routing the colors. Recurse down to two wires. This proves the routing claim including parallel edges.
* Use switchable equalities also on consecutive output positions exactly within the active groups. All wire bits, including proxies, cost $`2ar`$ bits, the switch relays cost $`2r(2a-1)`$, and the output relays at most $`r-1`$. This fits $`6ar`$. Unused control bits are pinned to zero.

For each block all group assignments extend, and the data bits of any zero agree with just such an assignment. To enforce one-hot flags add $`(1-\sum_i f_i)^2`$ times one plus the sum of absolute coefficients of all other expanded penalties. This dominates possible negative values at invalid flags. Drop the constant from the final exposing score. Coefficients are integral, of polynomial magnitude in $N$, and the score uses at most $`D_N`$ entries. The flags and routing have no price variation since the residual scores are confined to data pairs. In particular all block origins have the same score zero. No optimization over unrestricted instances is used.

The combined reading map on the restricted score space is onto, so take a linear right inverse for $I$. To see uniformity, first take a subspace of the fixed dimension $`c-N(u+1)`$ in the data-pair intersection. There are finitely many possible readings $H$ and for any such subspace $V$ at least one is onto. The maximum over $H$ of the least eigenvalue of $`H P_V H^\top`$ is continuous and positive on the compact space of orthogonal projectors of this rank. Use a maximizing choice and the right inverse $`P_V H^\top(H P_V H^\top)^{-1}`$. This gives a finite norm bound for fixed parameters. No bound on its binary precision is implicit.
