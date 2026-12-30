# Alternating walks when both banks can change

**TENSOR · signed · author theorem.** Start from [the physical table (1)–(4)](crossed.md). This test grants a joint setting chosen after seeing both banks. Within each setting it also grants arbitrary separate functions of each bank at every gate. A setting need not correspond to a product of two lists, or even contain a single nontrivial rectangle. The cost below applies to any choice of the setting rule and any choices of actual continuations.

## Statement independent of a graph implementation

Flatten the binary banks to $`a\in\{0,1\}^r,c\in\{0,1\}^s`$. Up to a fixed permutation of entries the required matrix $`M_{A,C}`$ is $`ac^\top`$. Exchange the sides for this proof if necessary so $`r\le s`$. For a nonempty set $`\mathcal S`$ of pairs use the bipartite graph with those edges. Define

```math
 b=r+s-\log_2|\mathcal S|,\qquad
 \Phi(b)=(r-b-3)_+(s-b-3)_+ .
```

For any vector or matrix table $T$ on the edges let $`h(T)`$ be the real dimension of the span of the alternating sums of $T$ on **all closed walks**. Orient from left to right with plus sign and right to left with minus sign. Equivalently,

```math
 h(T)=\min_{f,g}\dim\mathop{\mathrm{span}}\nolimits
       \{T(a,c)-f(a)-g(c):(a,c)\in\mathcal S\}.                           \qquad (8)
```

One direction follows by summing around walks. Conversely match $`f(a)+g(c)`$ to $T$ along a spanning tree in each component by propagating from any root. Each remaining error is an alternating cycle sum. In particular constants cost nothing. The separate functions may be arbitrary, with no linearity, magnitude, uniformity or injectivity condition.

**Claim.** For every $`\mathcal S`$,

```math
 h(M)\ \ge\ k(r+s-2b-6-k)-r
 \quad(1\le k\le r-b-2,\ k\text{ integral}),\qquad
 h(M)\ \ge\ \Phi(b)-r-1 .                                                \qquad (9)
```

The dimension on a full product is exactly $rs$ by coordinate rectangles. At $`b\le(1-\epsilon)r`$ with fixed $`\epsilon\gt0`$ and $r$ large, (9) is $`\Omega_\epsilon(rs)`$. In particular a density $`2^{-o(r)}`$ suffices for $`(1-o(1))rs`$. No independence within the chosen set is assumed.

## Proof by counting path sums

Repeatedly remove left vertices of current degree below $`2^{s-b-2}`$ and right vertices of degree below $`2^{r-b-2}`$. At most $`2^r 2^{s-b-2}+2^s 2^{r-b-2}=|\mathcal S|/2`$ edges are lost. In the remainder fix a left vertex $`a_0`$ of positive degree. Consider walks of length $`2k`$,

```math
          a_0,c_1,a_1,\ldots,c_k,a_k .
```

For counting only, regard the binary labels also as vectors over the two-element field. Require the $`c_i`$ to be independent over this field and separately the differences $`a_{i-1}-a_i`$ to be independent. At right step $i$ at most $`2^{i-1}`$ choices lie in the forbidden span. At the next left step at most the same number lie in a forbidden affine translate. By the restriction on $k$ these exclusions take at most half the guaranteed degree on either side. Thus the number of walks is at least

```math
                      2^{k(r+s-2b-6)} .                                  \qquad (10)
```

Consider the integer matrix and its reduction modulo two

```math
                 Z=\sum_{i=1}^k(a_{i-1}-a_i)c_i^\top,\qquad \bar Z=Z\bmod 2 .
```

There are two bounds on multiplicity.

1. For any one endpoint $`a_k`$, differences of integer matrices $Z$ are alternating sums on closed walks, by following one walk and reversing another. Their rank as a list of vectorized matrices over the two-element field is at most $`h(M)`$, because a minor nonzero modulo two is nonzero over the reals. There are at most $`2^{r+h(M)}`$ possible reductions allowing all endpoints. Only the integer target matrices are reduced. No gate value or real potential in (8) is reduced.
2. For each $`\bar Z`$ there are at most $`2^{k^2}`$ of these walks. Indeed $`\bar Z=UV^\top`$ with the two lists of independent columns in $`U,V`$. Its row space has dimension $k$ and equals the span of the $`c_i`$. The ordered list of $k$ right words therefore has at most $`(2^k)^k`$ possibilities. Once this list is fixed, independence forces the left differences uniquely, hence all left vertices from the given start. The binary words themselves are uniquely specified by their reductions.

Comparing with (10) proves the first assertion of (9). If $`r-b\ge3`$ take $`k=\lfloor r-b-2\rfloor=r-b-3+\theta`$ with $`0\lt\theta\le1`$. The product before subtracting $r$ becomes $`\Phi(b)+\theta(s-r)-\theta^2`$. Otherwise the second bound is vacuous. This proves both claims.

The proof only needs closed walks of length at most $`4k`$ for the first inequality. Removing repetitions also expresses such a sum as a sum of simple cycle sums with signs. The minimum in (8) concerns all cycles.

## A common choice of surrounding maps

Let $`Z_*`$ be any finite joint setting, a deterministic function of the pair, and use independent uniform banks for the following average. For each nonempty cell compute $h$ there, allowing separate potentials anew on each cell. Its $b$ is minus the base-two logarithm of its probability. Since $`\Phi`$ is convex and nonincreasing on the nonnegative axis (a convex decreasing quadratic until it reaches zero, followed by zero), (9) gives

```math
          \mathbb E h(M)\ge \Phi(H_2(Z_*))-r-1,                            \qquad (11)
```

where $`H_2`$ denotes Shannon entropy in bits. If at most $`2^b`$ joint settings are used, one may use $b$ on the right. One also has (9) on **every** individual cell at its own size. The test applies to a shared low-entropy choice of wiring, basis, inverse, decomposition or comparison outcomes. A product of many low-entropy local choices can have high joint entropy.

This threshold is asymptotically necessary for this statistic. Revealing the smaller bank costs $r$ bits and leaves the target a function of the larger bank alone on each cell. Revealing $b$ specified bits of the smaller bank leaves exactly $`(r-b)s`$ dimensions, by the product calculation. At $`r=s`$, bounded residual dimension per cell implies entropy at least $`r-O(\sqrt r)`$ by (11).

**Why rectangles alone lose an exponent.** For $`r=s=2l`$ identify each side by a bijection with pairs over a field of size $`2^l`$. Label one side by nonvertical lines $`(u,v)`$ and the other by points $`(x,y)`$. Take $`y-ux-v`$ as the joint setting in this field. Every setting has density $`2^{-l}`$. Two different lines meet in at most one point for a fixed setting, so there is no rectangle. This is the [Berg–Vivas coloring, Theorem 3.14 and attribution above it](https://arxiv.org/pdf/1005.3750#page=21). The real mixed span on rectangles in each cell is zero. Yet (9) on walks gives at least $`(l-3)_+^2-2l-1`$ per cell. The tags need preserve no linear structure of the field. In particular the real observations are still ordinary binary products.

## Consequences on one signed graph

Use the simultaneous table of [the crossed proof](crossed.md) with $`d=tq`$, $`e=m^2`$, $`de=rs`$. The following charges allow every physical label to be used in every cell.

* Replace each rectangle in (5)–(7) there by a closed walk. The raw rows outside $E$ still vanish on summation, so all $`D-e`$ raw pivots can still be eliminated. On each cell define $`k_g`$ by (8) on row $g$ of the backward matrix $Q$. Define $`f_g,b_g`$ by the two disjoint slot tests there using (8) on each slot instead of the rectangle dimension. Use an arbitrary reference in that cell. On **the same cell**, all three sums of costs are at least $`h(M)`$ in (9), even allowing distinct minimizers in (8) on different rows. Hence each expected sum is at least (11). The $Q$ sum can be restricted to the nonzero rows left after the pivot elimination. No sum of gate counts over cells is taken.
* Take for $`Z_*`$ the records on any chosen set $J$ of physical maxima, possibly together with other choices. In both slot tests one can erase **all** of $J$ by the constant-sign observation following (7). This needs no common resolution across destinations at a persistent tie. For example if $`H_2(Z_*)\le(1-\epsilon)r`$ then the expected sum of the $`b_g`$ over the remaining labels is $`\Omega_\epsilon(n^4)`$ at balanced sizes. If their average expected dimension is at most $`k_*`$ this forces $`(G-|J|)k_*=\Omega_\epsilon(n^4)`$. Thus $`k_*=o(n^2/\log n)`$ yields a gain over $`D\log D`$.
* More abstractly, even with a different pair of surrounding maps per cell, suppose the observed matrix is a sum of arbitrary separate functions of $`A,C`$ and one contribution per physical label. If on that cell the contribution of label $g$ lies, modulo its own separate functions, in a space of dimension $`d_g`$, then $`h(M)\le\sum_g d_g`$ by linearity. This charges all changes of both ends of a switch **within** a cell. A varying scalar on one fixed line costs one there. Both ends varying in spaces of dimensions $`a_g,b_g'`$ cost at most $`a_g b_g'`$. For a general graph the actual costs above require no such factorization assumption.

These conclusions quantify a dependence across right data which disappears completely when the right data are fixed. They do not price the production of arbitrary settings by bits of a signed graph. In particular no upper bound on the entropy of the entire comparison record is assumed.
