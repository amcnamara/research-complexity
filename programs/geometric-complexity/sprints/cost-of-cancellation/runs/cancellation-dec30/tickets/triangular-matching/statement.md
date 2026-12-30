# Statements for separate review

## Model

One fixed acyclic scalar graph uses arbitrary signed affine operations and $G$ binary maxima. Count each maximum once under unrestricted sharing. Write its collected form as

```math
z_i(w)=b_i+v_i\cdot w+\sum_{j\lt i}A_{ij}r_j(w),\quad r_i(w)=(z_i(w))_+,\quad
F(w)=b_0+v_0\cdot w+\sum_i c_i r_i(w).
```

A compatible mask takes $`s_i=1`$ at positive $`z_i`$, zero at negative $`z_i`$, and any value in $[0,1]$ independently at zero. Define

```math
\lambda_i=c_i+\sum_{j\gt i} A_{ji}d_j,\quad d_i=s_i\lambda_i,\quad
(y_{i,+},y_{i,-})=(\lambda_i-d_i,d_i),\quad
(f_{i,+}(u),f_{i,-}(u))=((z_i(u))_+,(-z_i(u))_+).
```

An index contracts when $`\lambda_i\lt0`$. It meets an opponent $u$ when some slot has $`y_{i,\sigma}\lt0`$ and $`f_{i,\sigma}(u)\gt0`$. A comparison cell means a full-dimensional open set with all comparison signs fixed, allowing persistent zeros. Homogeneous means all biases vanish. For a polytope $P$ write $`h_P(w)=\max_{x\in P} w\cdot x`$.

## A. Physical count on a cell

For every homogeneous graph computing $h_P$ exactly at every real price, on every comparison cell there is a compatible mask such that the preactivation gradients at **strict** indices with $`\lambda_i\ge0`$ span the same space as all raw rows $`v_1,\ldots,v_G`$. In particular the number of distinct indices that contract or tie on this mask is at most $G$ minus the rank of the raw rows.

More strongly, prescribe any nonnegative combination of the gradients of the strict magnitudes $`|z_i|`$ on the cell. There is a compatible mask and a full basis of these magnitude gradients at indices with $`\lambda_i\ge0`$ whose nonnegative cone contains the prescribed combination. The mask and basis may depend on that combination.

## B. One moving facet

Take two real polytopes in $k$ coordinates defined by

```math
0\le t_i\le U_i(t)=b_i+\sum_{j\gt i}A_{ji}t_j.
```

All widths must be at least one at every feasible suffix. Only $`b_k`$ changes, from one to two. Use the same linear projection $`\pi(t)=\sum_i t_i v_i`$ to images $Q,R$. For a nonvertex $p\in P$ the least $k$ giving $`R=Q+(P-p)`$ equals the least physical graph size for $h_P$ plus one. For a vertex shift the asserted interval is between that graph size and one more, inclusive. At every price use maximizing suffixes in both lifts with fractions $`t_i/U_i=s_i`$ from the same compatible mask of the homogeneous graph with these $v_i,A$ and $`c_i=\mathbf1_{i=k}`$. The difference of upper bounds, second minus first, is $`\lambda_i`$. The exposed-face equivalence relations on prices for $Q$ and $R$ coincide, even with projection and all ties.

## C. Matching on open cells

Let $P$ be the convex hull of perfect matching edge indicators on the complete graph on even $N$ labels, $`D=\binom N2`$. Suppose $`G\le N^a`$ for fixed $a$ in an exact homogeneous graph for $h_P$. For all but a vanishing fraction of vertices, each such vertex admits a comparison cell uniquely exposing it on which every mask has at least

```math
\Omega_a(N\log\log N/\log^5 N)
```

contracting comparisons whose individual preactivation gradients across **all** open cells span at least $`D-O_a(D/\log N)`$ dimensions each. On that same mask at least $`\Omega_a(N\log\log N/\log^6 N)`$ such comparisons meet a **single** opponent on an open cell. The opponent may depend on the mask. Separately, without the rank condition the asserted count is $`\Omega_a(N\log\log N/\log^2 N)`$ contractions on a possibly different cell per vertex, for all but a vanishing fraction of vertices.

## D. Finite matching prices

For the same $P$, let $B$ be a positive integer with $`\log(B+2)\le c\sqrt N`$. Use natural logarithms, an absolute sufficiently small $c\gt0$ and sufficiently large $N$. Let $m$ be the least odd integer at least $`C\log(2BN)`$ for a sufficiently large absolute constant $C$. Put

```math
t=499(m+1)+3,\quad T=\lfloor N/(2(t+1))\rfloor,\quad J=2T+1,\quad L=T\log t,\quad
A=\lceil 256(D+1)1024B\log(2BN)\rceil,\quad R=4DA t^T.
```

Start with all labels free. At each of $T$ steps draw a uniform free $t$-set. Pair all but one uniformly chosen label inside it uniformly, pair that singleton to a uniform free label outside the set, and remove all paired labels. Use two successive digits, the edge indicator of the clique on the set and the indicator of the pairs just frozen. Complete the matching uniformly and use its full indicator as last digit. For these digits $`\xi_j`$ return the price

```math
w=\sum_{j=1}^J R A^{J-j+1}\xi_j+z,\qquad z\text{ independent uniform in }[-R,R]^D\cap\mathbb Z^D.
```

For a mask at $w$, its list consists of the slots admitting some other support price $u$ with

```math
(-y_{i,\sigma})_+ f_{i,\sigma}(u)\gt\frac{\lVert u-w\rVert_\infty}{2BA}.
```

For any graph with biases allowed and $`G\le B`$ attaining absolute error at most one at every support price, each fixed list can occur under some mask on a set of probability at most $`\exp(-\Omega(L))`$. Outside a set of probability $`\exp(-\Omega(L))`$, every mask has at least $`\Omega(L/\log(B+2))`$ distinct indices on its list and at least $`\Omega(L/\log^2(B+2))`$ distinct listed indices with a listed slot strictly positive in its row factor at a single common opponent from the same support. The quantitative threshold itself may use different opponents.

Conversely, if $`B\ge3g+6D+4`$ where $g$ is the minimum homogeneous exact graph size on the whole real domain, there exists an exact homogeneous graph of size at most $B$ on which a fixed singleton list occurs on a set of mass at least $`\exp(-2T\log t-O(T))`$ under every mask.

## E. Separate structural transfer

For the hull of $n$ singles and all distinct pair products of a binary word, suppose an exact homogeneous support graph has $`G\le n^a`$. Outside an $`\exp(-\Omega_a(n/\log n))`$ fraction of words, each word has a comparison cell uniquely exposing it on which every compatible mask has $`\Omega_a(n/\log^2 n)`$ contracting indices each of height at least $`\Omega_a(n/\log n)`$. Height counts the most comparisons on a path to the index including itself.
