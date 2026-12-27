# A distribution on cheap truth tables for testing affine conditions

**Lemma.** Put $`N=2^n`$ and take a positive integer $`q=O(n^{6/5}\log n)`$. For all sufficiently large $n$ there is one distribution $`\mathcal D`$ on $N$-bit truth tables with both properties below.

1. Every table in its support has a charged De Morgan circuit of size $`o(n^2)`$ on $n$ inputs.
2. For **each** affine condition $A$ over $`\mathbb F_2`$ given by at most $q$ equations on the $N$ bits,

```math
 \Pr_{X\sim\mathcal D}[X\in A]\ge
 \tfrac12\Pr_{X\ \mathrm{uniform}}[X\in A].
 \qquad (1)
```

The input of the small circuit is an address. The constants defining the sampled function can be hardwired. There is no requirement to test the equations or compute the distribution in the decision circuit. For [two affine selector bits](branches.md) it suffices to take $`q=O(n\log n)`$.

## Symbolic coefficient vectors

Take $`l=16n`$ and fix a binary linear map $`c:\mathbb F_2^n\to\mathbb F_2^l`$ under which distinct addresses differ in at least $`l/4`$ positions. Such a map exists. For each nonzero difference a uniformly random binary matrix has a uniform image, and the chance of weight below $`l/4`$ is at most $`\exp(-l/8)`$ by the fair-coin tail bound. Sum over fewer than $`2^n`$ differences.

Put $`b=\lceil 4q/l\rceil`$, $`J=lb`$ and choose a field $F$ of characteristic two whose size is the smallest power of two greater than $`2q(J+n)`$. Thus a field element has $`O(\log n)`$ bits. For every position $j$, bit $e$ and $`1\le u\le b`$ introduce a distinct indeterminate $`a_{j,e,u}`$. Associate to address $x$ the coefficient row $`P_x`$ in increasing powers of $T$ of the polynomial

```math
 p_x(T)=\prod_{j=1}^{l}\prod_{u=1}^{b}(T-a_{j,c(x)_j,u}).
 \qquad (2)
```

**Every set of at most $q$ such rows is independent over the rational function field $`F(a)`$.** Use Lovett, [MDS matrices over small fields, arXiv v2, Definitions 1.4 and 1.6 and Theorem 1.7, pp. 4–5](https://arxiv.org/pdf/1803.02523v2#page=4). In his notation use parameter $`J+1`$ and the binary indicator vectors of the root sets. Each vector has weight $J$, so it contributes exactly one polynomial. For one row, the intersection size plus the number of rows is $`J+1`$. For any two or more rows the common roots number at most $`3J/4`$ by distance. Adding at most $`q\le J/4`$ rows gives at most $J$. These are the required intersection inequalities. The vectors are binary in all coordinates. This application is over symbolic independent roots, without requiring the exponentially many minors to remain nonzero at any one finite-field evaluation.

## One fixed system of equations

Give each address a scalar $`w_x=\prod_{i:x_i=1}v_i`$ using $n$ further indeterminates. Let $P$ have rows $`P_x`$ and let $`W=\mathrm{diag}(w_x)`$. For any binary matrix $R$ of $`1\le r\le q`$ independent rows of length $N$, the matrix $`RWP`$ has rank $r$ over $`F(a,v)`$. This is the monomial scaling argument of Forbes, Saptharishi and Shpilka, [Pseudorandomness for Multilinear Read-Once Algebraic Branching Programs, in any Order, September 22, 2013, Lemma 3.10, p. 16](https://www.cs.tau.ac.il/~shpilka/publications/ForbesSS13.pdf#page=16), applied over $`F(a)`$. Here is the exact argument needed.

Order the columns of $R$ by the integer represented by the address. Scan in this order, retaining each column increasing the span until obtaining a basis $I$. The $j$th retained index is the earliest prefix at which rank reaches $j$. In the sorted list of any other basis, each index is at least its counterpart in $I$, with at least one strict inequality. Thus $I$ has strictly smaller sum of address integers than any other basis.

Choose $r$ coefficient positions $H$ on which $`P_{I,H}`$ has nonzero determinant. Cauchy–Binet gives

```math
 \det (RWP)_{:,H}
 =\sum_{|E|=r}\det R_{:,E}\,\det P_{E,H}
   \prod_{x\in E}w_x.
 \qquad (3)
```

The term for $I$ cannot cancel. Equality of its monomial in $v$ with another product would imply equality of each digit sum and hence of the sums of the represented integers. Other sets with that sum cannot be bases. This argument only uses integer weights for the proof. No exponentially large exponents enter (2) or (3).

The polynomial (3) has total degree at most $`r(J+n)`$. Sample all $`a,v`$ independently uniformly in $F$. The polynomial zero bound gives failure probability at most $`r(J+n)/|F|\lt 1/2`$. For clarity, this bound follows by induction on the variable count. If the last variable has degree $j$, the leading coefficient has total degree at most the total degree minus $j$. Outside its zero set, there are at most $j$ roots in the last variable. This proves the bound even with possible coincidences among the sampled roots.

Finally choose a uniform binary linear functional $`\lambda`$ on the $`(J+1)\log_2|F|`$ binary coordinates of a coefficient vector in a fixed field basis. Set

```math
 X_x=\lambda(w_x P_x)\qquad\text{for every address }x .
 \qquad (4)
```

This is the same random functional at every address. Conditional on full rank in (3), the $r$ rows of $`RWP`$ are independent over $F$, hence also over the binary field after expanding coordinates. Applying $`\lambda`$ to them gives a uniform $r$-bit vector, exactly $RX$ by binary linearity. A consistent system reduces to independent equations and has uniform mass $`2^{-r}`$. The inconsistent and rank-zero cases are immediate. This proves (1), with the good rank event allowed to depend on $R$ but the sampling law independent of it.

## Gate count for each draw

Use only charged binary AND, OR, unary NOT and constant gates, with free fan-out and input references. A binary XOR costs at most four gates, for instance by combining OR with the negation of AND. Use one shared source for each Boolean constant.

* **Address code.** Split the $n$ variables into groups of $`\lfloor(\log_2 n)/2\rfloor`$ bits, with possibly one shorter group. In each group build all subset parities using one XOR for each nonempty subset from a smaller subset. Each of $`16n`$ outputs takes at most one partial parity per group and XORs them. Total size is $`O(n^2/\log n)`$.
* **Products.** Each factor of (2) uses the code bit to choose between two fixed roots. Every binary coordinate of a chosen root is a constant, the bit, or its negation. Use the same selection for the scalars $`1,v_i`$ on the address bits. Field addition and multiplication cost $`O(\log^2 n)`$ Boolean gates each. For multiplication use a polynomial basis with fixed irreducible modulus. Form the binary coefficient products, sum on each diagonal, and apply the fixed linear reduction map.
* **Polynomial arithmetic.** A length-$`2h`$ product splits the operands into low and high parts of length $h$. Three length-$h$ products suffice, using the two corresponding products and the product of the sums. Subtract the corresponding products to get the middle term. This gives $`O(d^{\log_2 3})`$ field operations for length $d$, rounding up to a power of two. In a balanced product tree of $J$ linear factors, the work at scale $`2^j`$ is $`O((J/2^j)3^j)`$, summing to $`O(J^{\log_2 3})`$. Computing the scalar product, scaling each coefficient and applying the fixed functional contribute at most $`O((J+n)\log^2 n)`$ further gates.

Thus the total is

```math
 O\!\left(\frac{n^2}{\log n}+(J^{\log_2 3}+n)\log^2 n\right)
 =o(n^2),
 \qquad (5)
```

since $`J=O(n+q)`$ and $`(6/5)\log_2 3\lt 2`$. The proof gives a nonuniform family supported on small tables. It makes no claim about a short seed or an efficient adaptive inspection policy.
