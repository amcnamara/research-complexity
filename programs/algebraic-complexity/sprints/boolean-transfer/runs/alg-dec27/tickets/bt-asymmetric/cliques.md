# Dense components, sparse rejects and movable padding

Use the [matching rectangle](cuts.md) with $`n=2m\ge6`$, $`0\lt t\le1`$ and $`0\le\lambda\le1`$. Write $`b=|y|-m`$ and $`D=|x\setminus y|`$. This comparison concerns what happens as the **column family** changes. All perfect matching rows remain available.

## Two small tests

Use vertices $1,2,3$ and $4,5,6$ and pair off all remaining vertices.

* Two triangles give $b=3$. A matching using $12,34,56$ and all padding pairs has $D=1$ and value $`1-t+4\lambda`$. When $`3\lambda\ge t`$ the incidence features alone suffice for every such column.
* Replace the triangles by paths with edges $12,23$ and $45,56$. This gives $b=1$, the minimum possible for a rejecting cover. The same matching has value $`1-t+2\lambda`$. The incidence argument based on $`\lambda b\ge t`$ now requires $`\lambda\ge t`$. The cut-count argument covers both examples with a fixed bound on the core size even at price zero.

The sign in [the second case](cuts.md#the-two-signs) can actually occur. Add the padding pair $78$, and take $`U=\{1,2,3,7\}`$. Then $q=1$ and $`x=\{12,37,45,68\}`$ has $c=0$. Extra common pairs may be placed outside $U$. The cut is selected by the column, and either sign may occur as the row varies.

## Exact threshold for using the incidence features alone

On the full rectangle, for $n\ge6$ the specific $N$ functions $`x_e`$ suffice **if and only if** $`t\le3\lambda`$ within the legal shift range. This is about the choice of features. It does not rule out other factorizations of width $N$.

For sufficiency the [inexpensive cases](cuts.md#column-arithmetic-and-inexpensive-cases) already handle isolates and covers with $`b\ge3`$. For the remaining covers write

```math
D=\sum_{J}\left(\frac{|V(J)|}{2}-x(E(J))\right)
```

over components $J$ of $y$. Each summand equals half the sum, at vertices of $J$, of incident bits outside $J$ and has nonnegative incidence coefficients. A three-vertex path contributes $1/2$ plus the nonnegative sum on the star at its center outside the path.

There are at least two odd components. Each contributes at least $1/2$ to $b$, and at least $3/2$ unless it is a three-vertex path. Even components contribute nonnegatively. At $b=1$ we therefore have two such paths, and at $b=2$ at least one. Reserve their constant contributions toward $(1+\lambda)D+\lambda b$. This covers $t$ since $`1+2\lambda\ge1`$ in the first case and $`(1+5\lambda)/2\ge3\lambda`$ in the second. Constants themselves use a star.

For necessity use the triangle pair with arbitrary outside pairs. Put $1/2$ on each triangle edge, one on the pairs and zero elsewhere. This point is nonnegative and has all degrees one. The [switch calculation](cuts.md#a-common-lower-floor) puts every such point in the affine span of the perfect matchings. Indeed, it annihilates each weight vector orthogonal to those rows, and the coefficients of any linear representation sum to one by a degree equation. Thus a column identity using incidences must extend to this point. The affine distance minus shift evaluates to $`3\lambda-t`$, which must be nonnegative. In particular the absolute unit-shift boundary for the original features is $1/3$. The cut-count construction moves below that price by changing the row functions.

## Two cliques with no padding

More generally take two odd cliques on a total of $a$ vertices with sizes $s,a-s$ and pairs on the remaining vertices. Their edge excess is

```math
b=\binom{s}{2}+\binom{a-s}{2}-a/2
 =a^2/4-a+(s-a/2)^2. \qquad (1)
```

For the maximal rejects take $a=n$. The minimum $`b_*=n^2/4-n+[m\ \mathrm{even}]`$ is attained by the closest odd sizes. As soon as $`\lambda b_*\ge t`$, all these columns together have width at most $N$.

For the converse let $s$ be the smaller of those two closest odd sizes and take $k=s-1$, even and of order $n$. Choose $k$ active vertices and a fixed pairing on the other $n-k$. For **every odd subset** $V$ of the active set, put $V$ and exactly $`(s-|V|)/2`$ whole pairs on the smaller shore. There are enough pairs. Take both full cliques. For each active perfect matching $M$ extend by the fixed pairs. Then $D$ is exactly $`|M\cap\delta(V)|`$. If $`\lambda b_*\le(1-\eta)t`$ with fixed $`\eta\gt0`$ and fixed $t$, we recover the matching crossing matrix at shift $`\eta t/2`$ from the normalized submatrix by adding at most one nonnegative constant. This gives exponential rank by [Braun and Pokutta, v6, pp. 9–13](https://arxiv.org/pdf/1403.6710v6#page=9), with the [source qualifications](sources.md). Thus the unpadded case changes at the inverse-square scale in $n$ for unit shift. There is an exact comparison even within the shrinking window. Write $`L(j,u)`$ for the nonnegative rank of the matrix of crossing counts minus $u$ for all perfect matchings and odd sets on $j$ vertices. When $`u_*=(t-\lambda b_*)/(1+\lambda)\gt0`$, the same padding maps this matrix on $k=s-1$ vertices at shift $`u_*`$ exactly into the scaled maximal-reject matrix. For the upper bound use $L$ on all $n$ vertices and add the nonnegative column function $`\lambda(b-b_*)/(1+\lambda)`$. Thus the maximal-reject rank lies between $`L(k,u_*)`$ and $`L(n,u_*)+1`$. This identifies the extremely small residual shift as the remaining issue in that window.

## A mobile pair of cliques with arbitrary common pairs outside

Allow any even $a$ with $`6\le a\le n`$, every placement, every split into two odd cliques of size at least three, and every matching on the remaining vertices. Let $`R_{\mathrm{cl}}`$ be the nonnegative rank on these columns. The following bound holds even if we require the two cliques to have the same size. For any fixed $`C\ge0`$ and $`n^{-C}\le t\le1`$ we have

```math
\log R_{\mathrm{cl}}
=\Theta_C\left(\log n+\min\{n,\sqrt{t/\lambda}\}\right). \qquad (2)
```

The uniform lower bound in this version uses the [sparse shifted theorem](sparse.md#external-input). At fixed shift the complete-graph result of Braun and Pokutta suffices. Use infinity when dividing by zero.

**Upper bound.** Only $`\lambda b\lt t`$ needs work. By (1) it suffices for positive price to consider

```math
a\le A=\min\{n,\lfloor 2+2\sqrt{1+t/\lambda}\rfloor\} .
```

Use $A=n$ for zero price. A random cut assigns opposite constant bits to the two cliques with probability $`2^{1-a}`$. At most $`(2n+1)^A`$ patterns must be hit by the list, encoding each vertex and its clique label and padding with blanks. Thus we can fix a list of at most $`\lceil 2^{A-1}(1+A\log(2n+1))\rceil`$ cuts. With this choice of $s$ in [the feature count](cuts.md#bound), the same two signs prove the upper bound. A singleton clique, if allowed, has an isolated vertex and is already inexpensive.

**Lower bound.** Choose any even $k$ with $`2k+2\le n`$ and $`\lambda k^2\le t/2`$. On $2k+2$ vertices carry out the preceding active-set test with two shores of size $k+1$. In particular, besides the $k$ active vertices there are $k+2$ vertices in fixed pairs that enter the cliques. Add arbitrary fixed common pairs on the remaining $`n-2k-2`$ vertices. Now $`b=k^2-1`$ and again $`D=|M\cap\delta(V)|`$. This reproduces the shift $`t/(2(1+\lambda))`$ by the [same addition](sparse.md#paying-the-reverse-term-by-adding-one-column-function). Restricting $M$ to matchings of the hard graph suffices. The largest eligible $k$ gives a bound of order $`t\,2^{\Omega(\min\{n,\sqrt{t/\lambda}\})}`$ on $`R_{\mathrm{cl}}+1`$ once that minimum is large.

For a polynomial floor, fix just the two triangles and one row pairing of their six vertices. Independently vary the column and row matchings $P,Q$ on the remaining $`j=n-6`$ vertices. The entry is a constant minus $`(1+\lambda)|P\cap Q|`$. The matrix of intersections is the Gram matrix of the matching incidence vectors, of rank $`\binom j2-j+1`$ for $`j\ge4`$ by the [span calculation](cuts.md#a-common-lower-floor). Adding a constant loses at most one in ordinary rank. Combining these estimates as in [the full bound](sparse.md#rates-and-the-order-of-optimization) proves (2).

Thus at unit shift $`\lambda=\Theta(1/\log^2 n)`$ already suffices for the entire padded two-clique family. At that price the full rectangle has superpolynomial width by the sparse example. A small odd set in a dense complete complement, a small pair of cliques with disjoint pairs outside, and a sparse graph split by an odd cut all impose different reverse costs.
