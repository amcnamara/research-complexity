# A uniform lower bound on the shifted parity matrix

For $N\ge 3$ let $f$ be parity, $X$ **all** odd words and $Y$ **all** even words in $`\{0,1\}^N`$. Take ordinary Hamming distance $h$, and put $`A_\epsilon(x,y)=h(x,y)-\epsilon`$ on $X\times Y$. Write $r$ for its exact nonnegative rank over the reals. For every $`0\lt\epsilon\le 1`$ the same bounds hold,

```math
 1.75527\,N-3 \lt r
 \le 4(N-2)+\mathbf 1_{\{\epsilon\lt1\}}. \qquad (1)
```

The lower bound uses the **sign** of the shift, even if its magnitude tends to zero arbitrarily fast. There is no assumption about the support, symmetries, precision or algorithm producing a factorization. The conclusion is linear. It gives no superlinear Boolean circuit bound.

## A finite certificate

Let $U V=A_\epsilon$ be any nonnegative factorization of width $r$ with zero summands removed. Write $d_X=\mathrm{rank}(U)-N-1$ and $d_Y=\mathrm{rank}(V)-N-1$ using ordinary real ranks. For **each** of $d=d_X,d_Y$, put $D=r-d-1$. Then

```math
 2^{N-1}\le B(r,D):=
 \binom{r-\lceil D/2\rceil}{r-D}
 +\binom{r-\lfloor D/2\rfloor-1}{r-D},
 \qquad d_X+d_Y\le r-N-1. \qquad (2)
```

Here is the proof.

1. Each parity class affinely spans. Under its uniform law, any two coordinates are independent and uniform since at least one other bit remains to fix parity. Thus the constant and the $N$ individual sign functions $`(-1)^{x_i}`$ are orthogonal and nonzero. In these bases the distance matrix factors through the diagonal entries $N/2-\epsilon,-1/2,\ldots,-1/2$. They are nonzero, so $`\mathrm{rank}(A_\epsilon)=N+1`$. Its column space is the space $L_X$ of affine functions on $X$, with unique affine extension to $`\mathbb R^N`$. Its row space is $L_Y$. Hence both excesses are nonnegative. Sylvester's rank inequality gives the sum bound in (2).

2. For $d=d_X$ form the polytope

```math
 P=\{p\in\mathbb R^r_{\ge 0}:\ \mathbf 1^\top p=1,\ Up\in L_X\}.
```

The inverse image of $L_X$ under $U$ has codimension exactly $d$ since $`L_X\subseteq\mathrm{im}(U)`$. Every column of $V$ belongs to this inverse image. Their sum is strictly positive because no row of $V$ vanishes. Normalizing that sum gives a strictly positive point in $P$. Consequently the sum equation costs one dimension and the inequalities cost none. Thus $P$ has dimension $D=r-d-1\ge N$ and at most $r$ facets. Keeping the entire inverse image here is important for the dimension count.

3. For $y\in Y$ normalize column $V_{\cdot y}$ by its positive sum $s_y$. This gives a point of $P$. The affine extension of its image under $U$, evaluated at $y$, is $`-\epsilon/s_y\lt0`$ because $h(x,y)$ is affine in $x$ on the cube and vanishes at $x=y$. This evaluation is linear in $p$ on the inverse image. It must be negative at some vertex of $P$.

4. One vertex cannot serve two distinct words $y,y'\in Y$. Flip a coordinate where they differ in **both** words, obtaining $x,x'\in X$. Then $y+y'=x+x'$. For any $p\in P$ the sum of the two extended evaluations is $`(Up)_x+(Up)_{x'}\ge 0`$. This proves the required injection into the vertices. The dual [upper bound theorem](https://doi.org/10.1112/S0025579300002850) bounds their number by $B(r,D)$, in the form of [Burton, Theorem 2.3 and Lemma 4.1](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-asymptotic.pdf#page=8). Polarity and facet counts are taken in the affine hull. Applying the same proof to the transpose gives the other inequality.

In particular, if either factor space is affine, $d=0$ and $`r\ge2^{N-1}`$. This is exact under that restriction, by factoring through the identity on the other side. More generally either side having $d=o(N)$ rules out width $O(N)$, by (2) and the elementary binomial estimate $`\binom r{d+1}\le(er/(d+1))^{d+1}`$. Both factor spaces must carry linearly many independent functions modulo the affine ones at linear width.

## An explicit constant

Use the smaller excess, so $`k=r-D=d+1\le(r-N+1)/2`$. Both upper binomial indices in (2) are at most $(r+k)/2$. Bounding each coefficient using a single positive value $z=11/20$ of the generating variable gives

```math
 2^{N-1}\le 2(1+z)^{(r+k)/2}z^{-k}
 \le 2(1+z)^{(3r-N+1)/4}z^{-(r-N+1)/2}.
```

With $a=\log_2(1+z)$ and $b=-2\log_2 z$,

```math
 r\ge\frac{4+a+b}{3a+b}(N-1)-\frac{4}{3a+b}.
```

The slope exceeds $1.75527$ and the subtracted constant after expansion is below $3$. The [integer checks](replay.py) verify the rounding by clearing denominators and raising rational numbers to integer powers. No floating point decision is used.

## Upper bound on the same rows and columns

For a word $x$ write $p_i(x)$ for its prefix parity through position $i$, starting with $p_0=0$. Let $z_i=p_i(x)\mathbin{\oplus}p_i(y)$. Then $z_0=0$, $z_N=1$, and exactly $h(x,y)$ transitions change state. There is one more rise than drop, so $h(x,y)-1$ equals twice the number of drops. Drops are possible only for $2\le i\le N-1$. For each such $i$ use four nonnegative outer products indexed by $`a,b\in\{0,1\}`$,

```math
 2\,\mathbf 1_{\{(p_{i-1}(x),p_i(x))=(a,b)\}}
 \,\mathbf 1_{\{(p_{i-1}(y),p_i(y))=(1-a,b)\}} .
```

Their sum counts the drops with coefficient two. Add $(1-\epsilon)J$ if $\epsilon\lt1$. This proves the upper bound in (1) without any free shared state between a row and a column. For $N=3$ the ordinary rank and row count both equal four, so the rank is four for all shifts even though this construction may pay one extra summand.

For comparison, at $\epsilon=0$ the two oriented disagreements per bit yield $2N$ summands with **both** factor spaces affine. The lower proof then fails at step 3. Thus there is a change from linear to exponential under a one-sided affine restriction, even though the unrestricted positive-shift cost stays linear. This does not establish a discontinuity of unrestricted rank at zero.

## Scope and sources

* [Hrubeš, 2020, Theorem 2.3, pp. 6–7](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) takes the minimum across positive shifts, with rows and columns transposed. Theorem 2.5 allows additive loss $2N+1$ in comparing to separation. Our lower bound lies below this loss. Parity has a linear Boolean circuit by successive XOR. The estimate applies to the entire predicate at shift one and along every vanishing positive sequence. Restricting to a submatrix preserves the upper bound, and can destroy the lower bound.
* [Hrubeš and Talebanfard, v1, Proposition 4](https://arxiv.org/pdf/2105.11996v1#page=3) use the one-word-per-halfspace obstruction for parity. [Ashburn, v2, Proposition 1.4 and Lemma 2.3](https://zenodo.org/records/25365350) split the two excesses for the **unshifted full cube**. Their Section 6 question (3) asks about uniformly shifted submatrices. The argument here combines both ideas by counting vertices of the coefficient section at its forced dimension. It leaves their full-cube conjecture untouched.
* [McMullen, 1970](https://doi.org/10.1112/S0025579300002850) is the established external theorem used in (2). For related geometric counts in extension complexity see [Dewez, Gillis and Glineur, Section 3](https://doi.org/10.1016/j.dam.2020.09.028). Here the object counted depends on the factorization. The proof does not require a projection onto the exact parity hull.

Hand derivation, pending independent review. Priority open. The replay checks all pairs at small lengths and the numerical consequences of (2). It does not certify the geometric theorem or optimize nonnegative rank.
