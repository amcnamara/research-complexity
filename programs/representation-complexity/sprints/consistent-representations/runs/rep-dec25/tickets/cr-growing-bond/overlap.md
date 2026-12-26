# Products of overlapping factors on one tree

**COINS · cr-growing-bond · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** A product rule can tolerate shared bits between its factors. The cost is controlled by the ranks of the factors that see both sides of a tree edge. One application is a closure property for complementary pairs of square lists. It gives a third growing-bond conversion, including overlapping windows of the unit-table class in [the fourth-power test](fourth.md) at `0314ffca1c88029f2c2bc79f733201fbd62f1ee6`.

## A cut bound for an ordered product

Fix a full binary tree on $n$ bits, order its children, and use that same leaf order throughout. Each of $N$ factors has a specified nonempty support set $`S_b`$ of input positions, meaning the variables it may depend on. Sets may intersect. At edge $e$ call the subtree variables inside and the rest outside. Let $`C_e`$ be the factors meeting both sides. The rank of a real function at $e$ is its matrix rank with the inside variables as rows and outside as columns, extending by ones on unused positions.

As in [the disjoint product rule, (1)](../cr-multiply/product.md) at `776178a1a49ddb858ffdd5b81be26f39777dfe18` put $`R=64N^4`$. Suppose

```math
G_b=A_b-B_b,\quad
A_b=a_{b1}^2+a_{b2}^2,\quad
B_b=b_{b1}^2+b_{b2}^2,\quad
A_b-RB_b=\sum_{j=1}^{M} c_{bj}^2 . \qquad (19)
```

All constituent functions are real and depend only on $`S_b`$. Let $`r_{be}\ge1`$ bound the ranks at $e$ of the four ordinary coordinates $`a_{bi},b_{bi}`$, and $`W\ge1`$ bound the ranks at all edges of all $`c_{bj}`$. Define

```math
D=4W\max_e\prod_{b\in C_e}(16r_{be}). \qquad (20)
```

**Claim.** On this tree $`\prod_b G_b`$ has one list of at most $`4N^2(M+2)`$ real amplitudes of rank at most $D$ each at every edge. The joint rank of that vector at any edge is at most $`4N^2(M+2)D`$. Total explicit edges including separate self-products and the sum are at most $`O(N^2(M+2)n^2(D+1)^6)`$.

The [interpolation identity (3)](../cr-multiply/product.md#distribute-each-derivative-over-blocks) is pointwise. At a positive interpolation node $u$, a term uses the ordinary quaternion with coordinates $`(a_{b1},a_{b2},\sqrt u\,b_{b1},\sqrt u\,b_{b2})`$ for every factor except one. For that exceptional factor use just one scalar from the $`M+2`$ entries $`c_{bj},b_{b1},b_{b2}`$, scaled as in that identity, along the real axis. Its squared scaling is nonnegative by the coefficient bound there. Taking the four entries of the product gives the desired list by norm multiplicativity, irrespective of the overlaps.

Fix **one order** of factors by their first leaf, resolving ties once. This specifies the amplitude vector before examining any cut. Fix a cut and regard products as sums of functions of the form

```math
p(x)Q(y),
```

where $p$ is real on the inside and $Q$ quaternion-valued on the outside. Multiplying two such expansions in order multiplies their length bounds because the inside coefficients commute with all quaternions. Each crossing factor uses at most $`4r_{be}`$ terms by expanding its four real coordinates in rank factorizations. For a crossing exceptional factor allow an extra multiplier $W$ once.

All wholly inside factors have first leaves in the inside interval. No wholly outside factor has its first leaf there. The crossing factors can interrupt the inside products at most $`|C_e|`$ times. Each of the at most $`1+|C_e|`$ runs of wholly inside factors multiplies to just one quaternion function of the inside variables. Use four terms for this whole run. Each outside run needs one. The expansion length is therefore bounded by

```math
4^{1+|C_e|} W\prod_{b\in C_e}(4r_{be})\le D .
```

Taking any real coordinate proves the rank assertion. This argument preserves the order of every crossing factor. Reordering separately at different edges need not describe the same vector.

For each scalar use the column space bases of its flattenings on the fixed tree as in [the tree factorization](fourth.md#contract-each-split-in-orthonormal-coordinates). The basis of any parent lies in the tensor product of the two child bases. Thus each scalar uses $`O(n(D+1)^3)`$ edges of smooth structured signed sums and disjoint products, with ordinary singleton tables and full scope. A zero scalar needs only a padded zero. Even the coarse quadratic bound per self-product in [the edge convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` gives the claimed total. Intersecting functions were multiplied as mathematical values and then factored on the common tree. No product gate within the compiled circuits has intersecting child scopes.

## An application requiring only complementary certificates

Suppose each $`X_b`$ has real lists $`1+X_b=\sum_i u_{bi}^2`$ and $`1-X_b=\sum_i v_{bi}^2`$ with at most $L$ entries each, of ranks at most $`w\ge1`$ throughout the given tree, all depending on $`S_b`$. For $`0\le\alpha_b\le1`$ put $`G_b=1+\alpha_b X_b`$. Negative coefficients can be handled by swapping the two lists and reversing $`X_b`$. Write $`s_{be}\ge1`$ for a rank bound on the scalar $`X_b`$. Suppose an integer $`h\ge1`$ satisfies

```math
\alpha_b+(R-1)\alpha_b^{2h}\le1\quad\text{for each }b. \qquad (21)
```

For $`N\ge2`$ this holds with some **constant** $`h=h(c)`$ for all $`\alpha_b\le N^{-c}`$ with fixed $`c\gt0`$. Indeed choose $`2hc\gt4`$ large enough that $`64\cdot 2^{4-2hc}\le 1-2^{-c}`$. For one factor use the convex combination of the constant one and $`1+X_b`$ directly.

Omit the block index. Put $`z=\alpha X`$, $`\beta=(R-1)\alpha^{2h}`$ and $`B=z^{2h}`$, $`A=1+z+z^{2h}`$. Nonnegativity on the whole real line and factorization into two real polynomial squares of degrees at most $h$ hold as in [the single-list construction](exchange.md#one-common-exact-list) at `bb504844f4f389c0259e0e1f80998c47338f0705`. The last list of (19) uses the identity

```math
A-RB=(1-\alpha-\beta)+\alpha\sum_i u_i^2
+\beta\sum_{j=0}^{h-1}\sum_{p,q}(X^j u_p v_q)^2 . \qquad (22)
```

Indeed the two lists give $`(1+X)(1-X)=1-X^2`$ when paired. The geometric sum then gives $`1-X^{2h}`$. All coefficients are nonnegative by (21). Thus $`M\le1+L+hL^2`$. At a cut each ordinary coordinate has rank at most $`(h+1)s_{be}^h`$, since a product of scalar separated expansions uses at most the product of their lengths. Each exceptional coordinate of (22) has rank at most $`w^2s_{be}^h`$.

It follows already from (20) that polynomial $`N,L,w`$ and polynomial $`\max_e\prod_{b\in C_e}(1+s_{be})`$ suffice when $h$ is fixed. In particular this allows logarithmically many constant-rank crossings or constantly many polynomial-rank crossings. Only one exceptional certificate occurs in any amplitude.

### A joint span can replace the product in this application

At each node $u$ of interpolation the ordinary factor has squared length $`1+z+(1+u)z^{2h}`$. Since this is nonnegative on the whole real line, factor it anew into a complex polynomial of degree at most $h$ times its conjugate. Use its real and imaginary parts as the two ordinary coordinates. Zero pad to four if needed. Complex products now commute.

For each edge $e$ let $`V_{be}`$ be the real space of columns of the flattening of $`X_b`$. Let $`H_e`$ be the dimension of the real span of products, over all crossing factors, of up to $h$ functions from each $`V_{be}`$, allowing zero choices per factor. At fixed exterior input the ordinary crossing product belongs to the complexification of this space by the polynomial description. A crossing exceptional term uses at most $h$ powers of $`X_b`$ and at most one column from each of its two certificate lists **for the two fixed indices in that amplitude**. Each of these two column spaces has dimension at most $w$. Thus this exceptional multiplication costs at most an additional factor $`w^2`$ in the complex dimension. A wholly inside product is one fixed function on those rows, and a wholly outside product supplies a scalar. Taking real and imaginary parts therefore gives the sharper sufficient bound

```math
D'=2w^2 \max_e H_e,\qquad
H_e\le\prod_{b\in C_e}(1+s_{be})^h . \qquad (23)
```

The same vector works on all edges. This version allows many crossing factors depending on the same small spaces. For example, if at each cut all their inside columns use just $`O(\ln n)`$ **common** bits, all products lie in a polynomial-dimensional space regardless of how many factors repeat.

**Constant strength at logarithmic rank.** Even for any fixed $`0\lt\alpha_*\lt1`$ and all $`0\le\alpha_b\le\alpha_*`$, (21) holds with $`h=O_{\alpha_*}(\ln(N+1))`$ by choosing $`64N^4\alpha_*^{2h}\le1-\alpha_*`$. The number of exceptional entries is still polynomial for polynomial $N,L$. For each crossing factor choose a basis for $`V_{be}`$. Products from this space are spanned by monomials of degree at most $h$ in its basis entries. By counting exponent vectors,

```math
H_e\le\prod_{b\in C_e}\binom{s_{be}+h}{h}.
```

For a bounded number of crossings at every edge and $`s_{be}=O(\ln n)`$, each binomial is at most $`2^{s_{be}+h}`$, polynomial in $n$ when $N$ is. Thus polynomial $w,L$ suffice in this growing-rank regime too. Here the use of (23) avoids a power of logarithmic degree in a growing rank bound.

## Tests

**Graph weights.** Retrospectively, on each block of (13) use $`X=S_b/m`$ and $`\alpha=m\epsilon`$. Both signs have lists from the signed characters as in [the graph construction](exchange.md#one-common-exact-list). Taking $`h=16`$ gives (21) for large $n$ by the same coefficient estimate. The obstruction to even approximate unambiguous estimates still holds. It also shows that the small interaction assumption need not make the entire product nearly constant.

**Overlapping parity windows.** Use $`N\ge2`$ disjoint $m$ by $m$ grids, each with the [unit source (5)](fourth.md#growing-ranks-and-a-failed-test-on-every-common-tree). Add bridge spins $`y_0,\ldots,y_N`$ and form

```math
X_b=y_{b-1}y_b(P_{0,b}-1),\qquad
G_b=1+\frac{1}{T} X_b,\qquad T=\lceil\sqrt N\rceil .
```

Use a comb in the order bridge, grid, bridge, grid and so on, ending with the last bridge. At any edge at most two factors cross, including at a shared singleton. Each scalar $`X_b`$ has rank $`O(m)`$ on every cut by the character formula (5). The two signs of $`X_b`$ satisfy the fixed fourth-power criterion on the same tree. Negate the coefficient tensor for the opposite sign and use singleton sign factors at the bridges. Both lists therefore have polynomial length and edge ranks. Take $`c=1/2`$ in (21). The conclusion gives polynomial total expanded cost for any growing $`m,N`$.

Up to global scale these are **zero and unit** sources. In one factor use $T$ modes broadcast by equality tests. One mode runs the hidden parity agreement including the bridge product, of count $`2^{m^2-1}(1+X_b)`$. Each other mode has count $`2^{m^2-1}`$ by freeing all but one hidden bit. Thus one factor counts $`T\,2^{m^2-1}G_b`$. Implement each factor on its induced subtree in the comb. Extend it by ones and identity wires at cuts with unused child branches, taking bond one outside its minimal connecting subtree. Tensor the hidden state sets independently at each edge and use the product of the local zero and unit tests, feeding the **same observed bit** at each shared leaf. Only factors seeing both sides require nontrivial states on an edge, so the resulting monotone bond is polynomial.

Fix all bridges to one and fix all but one grid. The remaining factor multiplied by a positive constant still requires rank $`\Omega(m)`$ and exponential homogeneous evaluation rank at high degree on every tree, by the same exterior sign differences used for (5). The constant is removed by the differences and each extracted sign is merely scaled by $`1/T`$. A tree before pinning induces a tree afterward by pruning constant leaves. Equivalently take an edge balancing the selected grid before pinning and restrict its flattening. This comparison uses **the same** source as the polynomial result. The [fixed-bond review](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9` and [high-degree feature test](../cr-branch/directions.md) at `6ccfee94f2e17481865d773192967f9d80fb7e39` do not certify polynomial cost uniformly, for example with $`N=m`$.

**Failure without any cut control.** On the bounded-degree graph of [the cut test](exchange.md#cuts-for-separately-redesigned-terms), with $k$ vertices and $N$ edges, take one factor $`1+\alpha \sigma_i\sigma_j`$ per edge for $`\alpha=1/N`$. Both complementary lists are singleton squares since $`(1\pm\sigma_i\sigma_j)^2/2=1\pm\sigma_i\sigma_j`$. Every $`X_b`$ has rank one at every cut. Yet every tree has a balanced cut containing an induced graph matching of size $`\Omega(k)`$. Fix all spins except its endpoints. The product matrix is a tensor product of two-by-two matrices with diagonal $`1+\alpha`$ and off-diagonal $`1-\alpha`$, times strictly positive row and column scalings from the fixed spins. Its rank is $`2^{\Omega(k)}`$ since every two-by-two determinant is $`4\alpha`$. Thus even the scalar product is expensive on every tree. Any vector giving it by squared length has joint rank at least the square root of that rank by expanding the length in a row basis. This falsifies using $`\prod s_{be}`$ in place of all cut control. It also precludes a polynomial scalar source on one tree, so it gives no separation from a cheap monotone source.

## Checks

[Overlap.lean](Overlap.lean) checks the ordered product expansion in a possibly noncommutative real algebra, the geometric identity, pairing the two lists and the coefficient identity (22). Run the [pinned command](fourth.md#checks-and-scope) with `Overlap.lean`. All four reports give only `propext`, `Classical.choice` and `Quot.sound` at trust zero.

Run `python3 -B -Werror overlap.py` here. [The exact check](overlap.py) uses four intersecting factors on seven bits and rational interpolation nodes $`1,4,9,16`$. It verifies the interpolation on each monomial up to degree four and the signs directly for those nodes. It tests 96 instances of (22) through degree parameter eight. With $`h=1`$ it evaluates all 2,048 choices of word, node and distinguished factor, checking summed weights against the direct product. It uses a quaternion basis with two axes scaled by $`\sqrt3`$ to keep arithmetic rational. In the first trial the ordinary coordinates were in one complex line, so a change of order was undetectable. Reversing one axis of the crossing factor preserves its norm and produces 512 changes of output vector on reordering. The separated expansion in the fixed order still agrees in all 512 cases. The test aggregates the exceptional squared weights before the ordinary quaternion product. The all-size interpolation input, general rank and cost bounds and asymptotic applications require hand proofs. Independent review and priority remain open.
