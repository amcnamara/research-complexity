# One shared child, changing parity responses

**TRANSFER · adverse test for rank and counting.** We realize the full word and count data of [equation (2)](slices.md) at primary active cost $`O(u^2/\log u)`$, using **one copy** of a supplied child pair. Thus even the exponential rank of the low-bit responses will not suffice. We give the exact failure on the first missing price.

Take an arbitrary fixed $`A=K+B`$ as in [the price test](slices.md), with $`K=C_d`$, $d=m-r$, and lifts of sizes $`l_A,l_B`$. Allow affine projections, free equations, unbounded fibers and no restrictions on the negative optimizers. The constructed pair of polytopes $R,Q$ uses at most

```math
     l_A+l_B+O(u^{5/2}/\log u+u\log^2 u)                       \qquad (6)
```

printed inequalities combined. At **every primary** for $`a\in\{0,1\}^u`$, including the boundary and origin, the whole optimizing preimages have at most $`O(u^2/\log u)`$ active rows combined after converting globally tight rows to equations. In particular the construction fits the cubic cap when the supplied costs leave the stated room. The primary values agree. The secondary identity holds

* for arbitrary retained $v$ at $t=0$,
* for every price on the retained singles with arbitrary $t$ on any **one** register-retained pair, and
* also with arbitrary interactions on the remaining labels disjoint from the selected inputs, the tested retained bit and the nonzero output indices of the primary.

This is one common pair for all those tests. A simpler variant handles **all** $v,t$ at all strict-penalty unit queries. These are relaxations of the physical pair law. The Boolean construction fails at a single added interaction. No assertion of global containment is needed.

## Selecting an entire graph inside one primary face

Here is a common lifting device. In each lift introduce hidden parameters $`0\le\alpha_i\le1`$ for the $u$ input indices. We arrange a primary reward making $`\alpha=a`$ mandatory. For now suppose there is a bounded collection of variables in a polyhedral system with the following outputs.

* $T$ is the retained point. Read its coordinates as a symmetric table, using singles on the diagonal.
* $`Z_{kb}`$ is the proposed value of register bit $k$ times any retained bit $b$.
* The scalar $L$ and vector $f$ specify a residual price $`-\tau L+z^\top f\le0`$ for every allowed price and every feasible point, including fractional parameters. For every binary $a$, points with $`\alpha=a`$ and zero residual exist.

The eventual system may have unbounded lift variables. Only the indicated outputs must be bounded. We show how to read out the specified **individual** pairs under the actual primary prices, using fixed linear maps and extra inequalities independent of the query.

### Selecting linear combinations in blocks

Group input indices in blocks $I$ of at most $`g=\lfloor(\log_2 u)/2\rfloor`$ positions. For each retained label $b$ and every block make a variable $`D_{Ib}`$. For each binary pattern $h$ on the block impose the two rows

```math
 \left|D_{Ib}-\sum_{i\in I}h_i T_{x_i b}\right|\space
       \le C_1 \sum_{i\in I}|\alpha_i-h_i|.
```

The right side is affine since $h$ is binary. Let $`V_b=\sum_I D_{Ib}`$. Apply the same block construction to $`(V_{x_i})_i`$, with a constant $`C_2`$, summing the outputs to give $D$. Take $`C_1`$ strictly larger than a uniform bound on $`|T_{x_i b}|`$. This gives bounded $V$ by the rows even for fractional parameters. Then choose $`C_2`$ strictly above the corresponding bound on $`|V_{x_i}|`$.

At a binary parameter exactly the two rows of the matching pattern bind in each block computation. All other patterns have strict slack by the strict choice of constants and the triangle inequality. In particular

```math
 V_b=\sum_i a_i T_{x_i b},\qquad D=\sum_i a_i V_{x_i}.
```

For arbitrary parameters compare to the rows with $h$ given by $a$. Writing $`e=\sum_i|\alpha_i-a_i|`$, each first equality has error at most $`C_1 e`$ and the second at most $`C_2 e`$ using the actual $V$. Each side prints $`O(u^{5/2}/\log u)`$ inequalities and pays $`O(u^2/\log u)`$ active rows here.

### A box with an aggregate constraint

Set $`F_b=f_j`$ on $`b=y_j`$ and zero otherwise. Introduce entries $`Y_{kb}`$ with

```math
  \sum_k 2^k Y_{kb}=V_b-F_b,\qquad\space
  |2^k(Y_{kb}-Z_{kb})|\le H.                                   \qquad (7)
```

Use the **same** $H$ on both sides, larger than the absolute discrepancies $`|V_b-F_b-\sum_k 2^k Z_{kb}|`$ everywhere. Every individual interval is available in full. After choosing one entry even at an endpoint, the remaining discrepancy has magnitude less than $2H$. Divide it evenly among the other $`r-1\ge2`$ weighted entries. Different labels have independent equations. Splitting the initial discrepancy evenly makes every interval strict. No simultaneous independent choice of endpoints for one label is asserted.

Map the retained entries to $T$, the register products with retained bits to $`Y_{kb}`$ plus the marker $`M\alpha_i`$ at $`k=0,b=x_i`$, and the low register single to $`D+L+M\sum_i\alpha_i`$. Set all other native coordinates to zero. Before the marker, the primary value equals

```math
 -\tau L+z^\top f\space
 +\tau(-D+2a^\top V_x-a^\top T_{xx}a)\space
 +z^\top(T_{xy}^\top a-V_y).
```

Here $`V_x,V_y`$ denote the corresponding bank subvectors. The last two terms have total magnitude at most $`\tau(C_2+(u+1)C_1)e`$, by the block error bounds and $`\|z\|_1\le\tau`$. The marker contributes exactly $`\tau M(|a|-e)`$. Take $M$ larger than both sides' error constants. At every nonzero primary the full maximizing preimage thus requires and suffices to have $`\alpha=a`$ and zero residual. The support is $`\tau M|a|`$ on both sides.

On that face a single tested register product contributes its proposed value, the same fixed marker on both sides and an independent interval $`[-H2^{-k},H2^{-k}]`$. The marker and interval support cancel for either sign. At the origin the selection argument disappears. We check that case separately.

## Unit queries with arbitrary interactions

For $`a=e_i`$ and $`\tau\gt\|z\|_1`$ use $T$ from $A$ or $B$ respectively, and zero residual. Restrict $`\sum_i\alpha_i=1`$. Use $`Z_{kb}=0`$ for $`k\gt0`$ and enforce $`Z_{0b}=T_{x_i b}`$ when $`\alpha_i=1`$ by two rows with tolerance $`C(1-\alpha_i)`$ for each $i,b$. Take $C$ strictly above all entry differences in either polytope. The indicated entries are bounded, and only the selected index needs tight rows. Thus at that primary the secondary difference is

```math
    h_A(v+t e_{x_i b})-h_B(v+t e_{x_i b})\space
       = h_K(v+t e_{x_i b})
```

for the low bit. For higher bits drop $t$ on the right and inside both child terms. This works across all $i,b$ with $`x_i=b`$ interpreted by diagonal reduction. The lift uses the given pair once, with (6) and the stated active rate. The choice of child witness may change freely. The unit rule alone misses the extra boundary completions. [The three-slice and guard construction](slices.md) covers every unit tie at a constant copy charge.

## Boolean queries with a parity response

Let $J$ inject the $d$ singles into the retained display, putting zero in every pair coordinate. On the negative side take $`T=B'+J\xi`$, $`B'\in B`$, $`\xi\in[0,1]^d`$, with $Z,L,f$ zero. On the positive side take $`T=A'+J\xi`$, $`A'\in A`$. All constraints on the additional variables below are independent of the chosen child point.

### Prescribe the possible counts

We use the cardinality-indicating polytope, the hull of a binary vector and a unit vector indicating its number of ones. A restriction to any allowed count set uses the same system, with excluded coordinates fixed to zero. For clarity, sort the binary vector by a fixed sorting network. At the sorted end take a mixture of the sorted zero-one strings of allowed counts, retaining their count weights. At each comparator, writing the later values as $`p\le q`$, permit either earlier entry in $`[p,q]`$ and preserve their sum. These reverse steps give exactly the hull. For a given later vector the earlier pair is a convex combination of the unchanged and swapped pairs. Reversing one comparator therefore preserves membership in the full symmetric hull with the count weights. Conversely each binary input sorts correctly. This uses $`O(u\log u)`$ inequalities with logarithmic-depth sorting networks. See [Pashkovich, p. 28](https://pure.mpg.de/rest/items/item_2520121_2/component/file_2520193/content#page=34) and [Kaibel and Pashkovich, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8). Scale by any nonnegative mass by scaling the sorted-end weights. At zero mass every wire is zero.

Use four branches with nonnegative masses $`m_\delta`$ for $`\delta\in\{-1,0,1\}`$ and $`m_*`$ for a guard. They sum to one. Each has a vector of singleton masses $`\xi^\delta,\xi^*`$ in the box from zero to its branch mass, summing over branches to $`\xi`$. Set

```math
       L=m_{-1}+m_1+m_*,\qquad\space
       f_j=\xi^1_{y_j}-\xi^{-1}_{y_j}.
```

The residual is at most $`-\tau m_*`$ for every parameter. For a nonzero primary the guard vanishes at equality. Each signed branch of positive mass must attain equality individually.

For each ordinary branch $`\delta`$ and each register bit $k$, split its mass and singleton vector into two nonnegative parts indexed by $`s\in\{0,1\}`$. In each part, denoting its mass by $p$ and singleton vector by $g$, impose $`0\le g_b\le p`$ and form a selected-input vector $l$ by

```math
        0\le l_i\le g_{x_i},\qquad l_i\le\alpha_i,\qquad\space
        g_{x_i}-l_i\le 1-\alpha_i .
```

Use the cardinality system of mass $p$ for $l$ on $u$ positions with allowed counts $j$ satisfying

```math
       0\le j-\delta\lt 2^r,\qquad\space
       \mathrm{bit}_k(j-\delta)=s .
```

An empty count set forces zero mass. Let $`Z_{kb}`$ be the sum of the entries $`g_b`$ of all parts with this $k$ and $s=1$, plus an independent guard entry between zero and $`\xi^*_b`$. In particular $`0\le Z_{kb}\le\xi_b`$ always. The extra rows use $`O(ru\log u)=O(u\log^2 u)`$ positions, including any that become tight because a branch has zero mass.

### Exact projections of the selected system

At a binary parameter the vector $l$ is exactly $g$ on selected inputs and zero elsewhere. A realizing distribution of the selected bits may be extended to all other bits with the prescribed singleton masses by independent choices within that part. Zero means force the omitted positions in the cardinality system to be zero before this extension. For the resulting words use $`U=a^\top x-\delta`$. Hence the part is a mixture of words with the designated value of register bit $k$. On a nonzero primary, zero residual implies every word used with positive probability wins. Indeed the average of their nonpositive scores is zero.

For a fixed $k$, this gives exactly the required joint projection on all singles and all products of that bit with retained bits. Conversely any distribution on true winning words gives feasible parts for **all** $k$ at once by sorting them into the indicated classes. The extra systems at other $k$ therefore do not shrink this projection. There is no claim of joint realizability of all their separate distributions. In particular all retained singleton vectors in the cube occur using discrepancy zero. The proof includes signed $z$, zero outputs, zero query and additional boundary ties.

Write $s$ for the singleton subvector of $v$ and $`H_w(s,t)`$ for support on the true primary face at singleton price $s$ and the one tested register price $t$. On a nonzero primary the difference produced by the lifts for **any** $v,t$ is exactly

```math
       h_K(v)+H_w(s,t)-h_{[0,1]^d}(s).                         \qquad (8)
```

The child contributions subtract by their identity. The other contributions follow from the projections just proved and the common shifts in (7). At the origin use only the guard on the positive side to realize either endpoint $`0,\xi_b`$ for every desired singleton vector. The universal bounds on $Z$ prevent improvement. Both sides can maximize the marker independently by choosing the same binary parameter, as it now contributes only the tested coordinate. Formula (8) holds because the true interval at the origin is exactly the hull of those choices.

Formula (8) proves the stated tests. For the interaction extension let the relevant labels be the selected inputs, $b$ and the $y$ indices with $`z_j\ne0`$. The completion condition and the extra product depend only on these. With all pair interactions among the other labels, their optimization separates as a common term. The assertion at zero holds by the same separation. At an arbitrary secondary price the active charge in the displayed lifts is at most the $`O(u^2\log^{-1}u)`$ active overhead plus the child rows tight throughout the preimages at $v$. Indeed all child optimizer preimages occur since the extra choices are independent of the child and (7) permits every tested endpoint. The block witnesses have the same off-pattern slack. At the origin choose a binary parameter and the guard as above. All cardinality rows may be charged. At primary level the child directions are zero, so globally tight child rows suffice and these may be converted to equations.

**One interaction breaks (8).** Take two selected inputs, a spare bit $b$, $z=0$, $`\tau=1`$ and price one on $`U_0 b`$. Set the retained score to $`-2x_2-2x_1 b`$ with selected inputs $`x_1,x_2`$. The true best value is zero. A positive reward with $`x_2=0`$ would require $`x_1 b=1`$. Yet the retained optimum and the singleton-only optimum are both zero, while the singleton test with the register reward scores one. Hence (8) returns one. This separates an arbitrary simultaneous retained perturbation from testing all word responses via exposing singleton prices.

## Why a high-rank collection of endpoints is insufficient

Fix the strict penalty one and zero output. Fix one spare bit $b$. For each binary input $x$ take the word with these inputs, $b=1$ and all remaining bits zero. Use just singleton prices $`s_x`$ with signs exposing that word in the cube. For each Boolean query $a$ look inside the primary optimizer face, then inside the $`s_x`$ face. Let $`R^+_{a,x},Q^+_{a,x}`$ be the largest values of the displayed coordinate $`U_0 b`$ there. This definition permits entirely different negative optimizers for every entry. In any pair passing the singleton tests, the one-sided derivative at $t=0$ gives

```math
 R^+_{a,x}-Q^+_{a,x}=a^\top x\bmod 2,\qquad
 W_{a,x}=1-2(R^+_{a,x}-Q^+_{a,x})=(-1)^{a^\top x}.
```

The same holds with minima. The rows of $W$ are orthogonal since flipping a differing input bit pairs opposite products in every cross sum. Its rank is $`2^u`$, so the two endpoint tables have ranks summing to at least $`2^u-1`$. In particular a reuse rule that reads each endpoint from a fixed data vector per word by an affine functional depending only on the query requires exponentially many data coordinates on at least one side. Even summing several such fixed linear readings only adds their dimensions. The construction above pays for one actual child and polynomial overhead while realizing this matrix exactly. There is no control of endpoint rank by the *additional* printed rows alone. The maximization over the other variables is essential. A rank argument aimed at general lifts must use compatibility with interacting prices beyond just the values on exposed words.
