# A missing space of prices forces a clique on one translate

Use the full [signed model](star.md) on a child with $n$ bits. Consider **any** $d$-dimensional linear subspace $W$ of its real prices. There is one translate $`w_*+W`$ and a finite list of prices there whose winning word sets are pairwise disjoint, of size at least

```math
 2^{\,c(\sqrt{2d}-1)-1},\qquad
 c=\frac{1-\log_2(4/3)-(\log_2 3)/4}{196608}\gt0.                       \qquad (4)
```

Thus, if all retained signals are affine on every translate of $W$, that many different globally dominated readings are necessary. Indeed for listed prices $u,v$ the signed evaluation

```math
        \delta_u+\delta_v-2\delta_{(u+v)/2}                              \qquad (5)
```

annihilates the features and is positive on $`h_n`$. Equality for the maximum at the midpoint would give a common winning word. Choose any full cell containing each listed price, even if it lies on a wall. The witnesses give a clique of distinct types in [the exact table](star.md#the-table-and-its-invariance), hence a **coloring** lower bound. After labeling the prices, add the same generic sufficiently small price vector to all of them if desired. Finiteness preserves the strict midpoint inequalities and permits avoiding cell boundaries. The order of the exponent in (4) is sharp for this disjoint-winner test. If $`W`$ consists of all $`D_j`$ prices on $j$ specified bits only, on any translate each prescribed pattern has a fixed set of best completions, so at most $`2^j`$ disjoint winning sets are possible.

## Find many directions with one distinguished bit each

Prices identify bijectively with quadratic multilinear polynomials modulo constants on the Boolean cube. This follows by evaluating on zero, singles and pairs. The assertion for $`d=0`$ is immediate. Otherwise, as long as setting a bit to zero preserves dimension $d$ after restriction modulo constants, do so. On the remaining $k$ bits we have $`d\le k(k+1)/2`$. For each $i$, setting it to zero now loses rank. So some nonzero restricted direction vanishes modulo constants on $`x_i=0`$. Subtracting a constant shows that it has the form

```math
   x_i B_i,\qquad B_i=b_{i0}+\sum_{j\ne i}b_{ij}(2x_j-1),\qquad
   b_{i0}^2+\sum_{j\ne i}b_{ij}^2=1.                                    \qquad (6)
```

The last normalization just rescales the direction. No independence among these choices is required.

Leave each of these bits free independently with probability $`1/8192`$. Give every other bit in this stage an independent fair value. Conditional on $i$ free, let $`v_i`$ be the sum of squares of its coefficients $`b_{ij}`$ on the other free bits. Its expectation is at most $`1/8192`$, so with probability at least half, $`v_i\le1/4096`$. Given such a free set, the constant part $`a_i`$ of $`B_i`$ after the assignments has second moment $`1-v_i`$ and fourth moment at most three. For the latter, multiply the whole sum by a fresh independent random sign, making even the constant term a signed coefficient with all signs independent. In the fourth power only terms with even multiplicities survive, giving at most three times the squared second moment.

Consequently $`\Pr(|a_i|\ge1/2)\ge1/12`$. Indeed split the second moment there and bound the two terms by $`1/4`$ and $`\sqrt{3\Pr(|a_i|\ge1/2)}`$. Fix a single restriction with a set $I$ of $`s\ge k/196608`$ good free indices by expectation. On the still free cube their directions after rescaling are, modulo constants,

```math
           x_i(1+z_i),\qquad z_i=(B_i-a_i)/a_i,\qquad
           \mathbb E z_i^2\le1/1024\quad (i\in I).                       \qquad (7)
```

This expectation is uniform on all free bits, including the free bits outside $I$. These random choices only prove existence. The circuit gets no randomness.

## One common quadratic price controls even exceptional words

For requested bits $`r\in\{0,1\}^I`$, use the score on the free cube

```math
    F_r(x)=\sum_{i\in I}(2r_i-1)x_i(1+z_i(x))-8\sum_{i\in I}z_i(x)^2.   \qquad (8)
```

The first sum lifts term by term to $W$. The last sum is a **single** quadratic independent of $r$, since each $`z_i`$ is affine. Reduce squares of bits to bits. Extend this price to the original cube and include in it a sufficiently large common linear penalty per violated fixed bit. For fixed ones a constant can be dropped. There are only finitely many scores and words, so the penalty can exclude every violation for all requests at once. This gives (8) up to a request-dependent constant on the specified subcube, always in the same translate of $W$.

For a uniform word $x$ of the free cube take $`r=x_I`$. By (7) and Cauchy–Schwarz,

```math
     \mathbb E\sum_{i\in I}(|z_i(x)|+8z_i(x)^2)
       \le s(1/32+8/1024)=5s/128.
```

For at least half of the requests there exists such an $x$ with the sum at most $`5s/64`$, since all requests have equally many completions. Thus their best score is at least $`|r|-5s/64`$ where $`|r|`$ counts ones. For **every** candidate $y$, even one with unusually large errors, completing the square gives

```math
   F_r(y)\le |r|-\mathrm{dist}(r,y_I)+s/32,
   \qquad |z|-8z^2\le 1/32.
```

Every winner for a good request differs on at most $`7s/64`$ of its requested bits. [Decode.lean](Decode.lean) verifies this estimate and separation. Without the common penalty, control on average at the intended assignments would give no such upper bound on competing words.

Greedily keep good requests at mutual Hamming distances greater than $`s/4`$. Each choice removes at most $`(4/3)^s 3^{s/4}`$ words by weighting the binomial sum with $`(1/3)^j`$ up to radius $`s/4`$. Their winner sets are disjoint since $`14/64\lt1/4`$. Starting with at least $`2^{s-1}`$ requests and using $`k\ge\sqrt{2d}-1`$ proves (4).

## What this forces before a cut

Write the normalized retained gaps in a valid order as $`g=Bw+A[g]_+`$. Include arbitrary signed paths and raw bypasses. On a translate of $`W=\ker B`$, *every* retained hinge is constant by induction. The raw functions are affine there. The argument also applies using the common space of translation invariance whenever determined directly. For the complete list of these hinge functions, its invariant directions are precisely $`\ker B`$ if an invariant direction is required to work everywhere. Indeed an affine change of a gap along a whole line with constant positive part must have zero slope.

Therefore, for the actual prefix on the child, the least cover size $`\tau`$ must satisfy

```math
     D_n-\mathrm{rank}\,B
       \ \le\ \tfrac12\left(1+\frac{1+\log_2\tau}{c}\right)^2 .         \qquad (9)
```

The same upper bound on missing dimension applies with $n$ replaced by $j$ **on every further exposed copy of the full problem on $j$ bits**. Differentiate the exact maximum of the readings once more at that exposure and pull back its directions. Only readings tight there are needed and the rest drop out. Use the raw gap matrix after strict substitution on this copy. This second test bounds the *same* $`\tau`$. It gives no sum of savings on different copies.

In particular a proposed budget $`\tau\le t`$ requires at least $`D_j-O(\log^2(2t))`$ independent raw gap rows at that cut on each such copy. This charges an actual requirement to gates before the cut and remains meaningful even for $`t\gg D_j`$. Supplying all the rows does not establish a coloring. For example, at a strict record with a polynomial size promise, a late cut allowing polynomially many readings can miss only $`O(\log^2 m)`$ dimensions on **any** of these copies. A rank deficit $`\omega(\log^2 m)`$ on just one rules out that cut for every polynomial budget.

For comparison, in any genuine minimum, in **every** order, a prefix of at most $`D_n/2`$ hinges on the child forces a clique of size $`2^{\Omega(n)}`$ by (4). This holds even if taken from a larger all-price parent after restriction. The pair witnesses inside that clique can share a single anchor price. The tests (5) against this anchor can be made linearly independent as point measures, with each nonanchor price appearing in only its own test. To ensure the stated independence, choose individual small perturbations **within the translate** so that no listed point is any pair's midpoint. This is possible for positive $d$ by avoiding finitely many proper affine subspaces while preserving all strict inequalities. The tests annihilate the entire prefix. Even counting only one witness per other winner cannot give an injective charge to earlier gates, or to the $`D_n`$ input coordinates. This phenomenon uses the actual target and no auxiliary graph. The early-cut conclusion alone says nothing about whether a **short** suffix can be replaced.

## Why a linear slice through zero can miss the obstruction

Take $`N=2^a\ge8`$, $`n=N-1`$. Index $N$ signs by binary strings of length $a$, setting $`s_0=1`$ and using the other signs for the bits. Write $`\chi_t(i)=(-1)^{t\cdot i}`$ for binary dot product. Take $W$ spanned modulo constants by

```math
                \left(\sum_i\chi_t(i)s_i\right)^2
                   =\sum_j\chi_t(j)\sum_i s_i s_{i+j}.
```

Indices add by bitwise exclusive or. The $`N-1`$ nonconstant inner sums for $`j\ne0`$ are independent by disjoint pair supports including pairs with index zero. Character orthogonality gives $`d=N-1`$. At the origin-based slice the vector of squares is nonnegative with sum $`N^2`$, and all $N$ corners occur by setting $`s=\chi_t`$. Thus the projection has only $N$ vertices.

Now fix the signs in the first half (leading bit zero) to minus one except for $`s_0`$. For each $j$ in the second half the inner sum becomes

```math
                2\left(2s_j-\sum_{i\text{ in second half}}s_i\right).
```

These span all the remaining linear fields since $`2I-\mathbf1\mathbf1^\top`$ is invertible in dimension $`N/2\ne2`$. A sufficiently large common price enforcing those first-half signs therefore lets this translate expose all $`2^{N/2}`$ different second halves, with pairwise disjoint winners. This tests the geometry of real price directions. It requires no assertion that a particular minimum has that kernel.
