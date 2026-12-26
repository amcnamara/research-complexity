# A positive rank-three family separating three simulation tests

TIMING · `rep-dec25/cr-rank-three` · 26 December 2026 UTC · [simulation and witness](../../../../../../OBLIGATIONS.md) · hand proof

**Claim.** On infinitely many numbers $n$ of Boolean variables there is a strictly positive integer table $P$ with the following properties.

* Every flattening has ordinary real rank at most three. On **each** binary variable tree there is a smooth monotone structured source with $`O(n^4)`$ edges and strictly positive polynomial-bit rational input values and weights.
* On **each** tree there is an edge at which any polyhedral cone in the observable row space containing the actual rows and staying nonnegative has $`2^{\Omega(n)}`$ rays and as many facets. Even allowing auxiliary coordinates, a positive realization there with $r$ inequalities and pointed dimension $d$ needs $`\binom r{d-1}\ge 2^{\Omega(n)}`$ after dividing the message span by lineality. Consequently any polynomial-size monotone realization has some gate-function span of dimension $`\Omega(n/\log n)`$. These conclusions hold in both orientations.
* One real square costs $`2^{\Omega(n)}`$ edges on any tree. On each tree **two** compatible real squares cost $`O(n^2)`$ total edges including the self-products.

Thus even choosing the tree and dropping unobservable directions cannot force the small cones in the [bounded-span conversion](../cr-branch/cone.md) at `611964bd940be92011a955bed24b00a565ddb2a7`. Keeping the auxiliary dimensions can be essential for positivity. The list of squares can avoid this obstruction entirely.

We use the [circuit conventions](../cr-scope/scope.md#what-counts-as-one-representation) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` for [Loconte, Mengel and Vergari, Definitions 1–4 and Section 6](https://arxiv.org/pdf/2408.11778v3#page=2). In particular every amplitude has full scope. We count its explicit unsimplified self-product by the recursive multiplication algorithm and include the final sum. The statement concerns exact size, with no efficiency requirement on finding the parameters.

## The table

Let $h$ be a sufficiently large multiple of six and set $`k=h/6`$. Take the union of 64 permutations as perfect matchings between $h$ left and $h$ right vertices. We need every two opposite sets of size $k$ to have an edge. For fixed sets one random matching misses with probability at most $`(5/6)^{h/6}\le\exp(-h/36)`$ by sampling without replacement. The union bound for independent matchings is at most $`4^h\exp(-64h/36)\lt1`$. Choose any successful graph. Parallel edges count as separate positions.

There are $`m=64h`$ positions $`e=0,\ldots,m-1`$ and $`n=2h+2m`$ variables. Use core bits $`x_l,y_r`$ on the vertices and two private bits $`u_e,v_e`$ per edge. With $`l(e),r(e)`$ its endpoints, set

```math
A=\sum_e8^e(x_{l(e)}+u_e),\qquad
B=\sum_e8^e(y_{r(e)}+v_e),\qquad
D=A-B,\qquad P=1+TD^2 .
```

Use an integer $`T\gt1`$ of $`O(n^2)`$ bits. Only the single-square bound will require a special choice. Since $D$ is an additive linear form, across any split it is $`a+b`$ in the two partial sums. Expanding the quadratic gives rank at most three. Each of the $`s=3m`$ binary digits of $A$ or $B$ depends on at most two input bits, since each octal digit is zero, one or two. The variables shared across positions force a large distance submatrix on every tree.

## An integer distance matrix on every tree

Mark the $`2h`$ core leaves. Descend through a heavier child until the first subtree containing at most $`4h/3`$ marks. Both sides of this edge contain at least $`2h/3`$. If the subtree contains $a$ left and $b$ right vertices with $`a\ge b`$, then $`a\ge h/3`$ and $`h-b\ge h/3`$. In the other case interchange the sides. Thus in one orientation there are at least $`2k`$ left cores on the row side and $`2k`$ right cores on the column side. Select $k$ disjoint crossing edges in this orientation greedily. Before each selection at least $k$ eligible vertices remain on each side, so the graph property applies.

For each $`z\in\{0,1\}^k`$, assign the same bit of $z$ to the two cores of each selected pair. Set all other cores to zero. At selected positions put both private bits zero. **Everywhere else** set $`u_e=y_{r(e)}`$ and $`v_e=x_{l(e)}`$. Thus $`D=0`$ digit by digit, including edges that share a core with a selected edge. Split this complete assignment into row $`R_z`$ and column $`C_z`$. Write $`t_z`$ for the partial sum of $D$ in $`R_z`$, so the other partial sum is $`-t_z`$. Mixing assignments gives

```math
P(R_z,C_w)=1+T(t_z-t_w)^2 . \qquad (1)
```

The placement of private bits is arbitrary. At a selected digit the coefficient of the row partial sum is the corresponding bit of $z$. In every digit the difference of two row coefficients has absolute value at most four, and in fact at most two. The full difference of the two diagonal assignments is zero digitwise, so either half's difference is bounded by the smaller count of the digit's four terms on the two sides. Hence comparing two differences, even after changing a sign, gives coefficients of modulus at most four. A nonzero highest digit dominates the lower ones since $`4\sum_{j\lt i}8^j\lt 8^i`$. In particular the $`N=2^k`$ integers $`t_z`$ are distinct. Equal signed differences imply equality of the corresponding vectors of bit differences on the matching. This is equality of partial sums obtained from a submatrix, without having to fix all private bits globally.

## A small monotone source

We apply the reflection behind [Hrubeš, Theorem 1](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=3) to the two $`s`$-bit integers. Here the factors themselves must have efficient circuits. Put $`F_0(a)=a`$. For $`0\le i\lt s`$, put $`b=s-i`$, $`c=(2^b-1)/2`$ and

```math
F_{i+1}(a)=|F_i(a)-c|-1/2 .
```

This maps the $`b`$-bit interval to the $`(b-1)`$-bit interval. For $`i\gt0`$, $`F_i(a)`$ is the low $b$ bits of the original word if its bit $b$ is one, and their complement otherwise. The same rule holds initially with virtual bit $s$ equal to one. Indeed one step keeps the tail of the current word when its high bit is one, and complements the tail otherwise. Complementing the entire current word leaves the fold unchanged.

Set $`X=F_i(A)-c`$ and $`Y=F_i(B)-c`$. With $`x_+=\max(x,0)`$ the reflection identity is

```math
(X-Y)^2=(|X|-|Y|)^2+4(X_+(-Y)_++(-X)_+Y_+) .
```

Subtract the next squared difference and telescope to the final value zero. The increment is the indicator of opposite signs times $`(1+2F_{i+1}(A))(1+2F_{i+1}(B))`$. The positive sign test for $A$ is equality of original bits $b$ and $`b-1`$. The magnitude factor is one plus the sum over $`j\lt b-1`$ of $`2^{j+1}`$ times the indicator that bits $j$ and $`b-1`$ agree. Likewise for $B$. Consequently the expansion of $`TD^2`$ uses $`O(s^3)`$ positive multiples of predicates of at most six binary digits, hence at most twelve input variables. Expand each predicate on its distinct variables as a disjoint union of satisfying assignments. Each local assignment indicator is a product of singleton tables, padded by ones to the full scope on the prescribed tree. This costs $`O(n)`$ edges per term, even without sharing.

We can insist on strict positivity. Write the expansion as $L$ terms $`c_\omega{\bf1}_{x=\omega}`$ on local words of possibly varying lengths $`j\le12`$, retaining repetitions. Split the constant one equally among them. Let $C$ be the largest coefficient and put $`\delta=1/(2^{14}L(1+C))`$. Use the two by two matrix $K$ with diagonal entries one and off-diagonal entries $`\delta`$. The local table $`1/L+c_\omega{\bf1}_{x=\omega}`$ is exactly the sum over words $y$ of $`\prod_i K(x_i,y_i)`$ with weights

```math
\frac{1}{L(1+\delta)^j}
+\frac{c_\omega(-\delta)^{\mathrm{dist}(y,\omega)}}{(1-\delta^2)^j} .
```

This follows by tensoring the two by two inverse, with Hamming distance in the exponent. The first term is at least $`1/(2^{12}L)`$. A negative second term has magnitude at most $`2C\delta`$ since $`(1-\delta^2)^{12}\ge1-12\delta^2\gt1/2`$. These weights are strictly positive with polynomial bit length. This changes the size by a constant factor. The resulting source has all the claimed properties.

## The observable cone and lifted dimensions

Order the points in (1) as $`t_1\lt\cdots\lt t_N`$. The restricted matrix $M$ has rank exactly three. The evaluation columns of $`1,t,t^2`$ are independent and the coefficients of the rows $`1+T(t_i-t)^2`$ span all quadratics by the same Vandermonde test. Thus the original edge also has rank three and restriction of columns on its row space is an isomorphism onto the space of these evaluations.

Suppose nonnegative vectors from this evaluation space generate a cone containing the rows of $M$. Write the vectors as quadratics $q$ evaluated at the points, allowing degrees below two. In any nonnegative expansion of row $i$ the values at $`t_i`$ sum with their weights to one and the leading quadratic coefficients sum with the same weights to $`T\gt1`$. Hence some generator satisfies

```math
0\le q(t_i)\lt [t^2]q .
```

It has positive quadratic coefficient, so normalize it to be monic. It cannot be below one at two nonconsecutive sample points $`a\lt c`$. For an intermediate sample point $b$ the value would be

```math
q(b)=\frac{c-b}{c-a}q(a)+\frac{b-a}{c-a}q(c)-(b-a)(c-b)\lt 0
```

by integer spacing. Thus each generator serves at most two indices, requiring at least $`N/2`$. This survives restriction from **any** cone inside the full observable row space between the rows and the nonnegative orthant. Such a polyhedral cone is pointed of dimension three. The slice by coordinate sum one is a polygon, with as many edges as vertices. Both facet and ray counts are at least $`N/2`$. This excludes a small family even before demanding consistency of the cones at joins.

Here is the precise allowance for auxiliary dimensions. Let the row messages have linear span $U$ of dimension $d$. Suppose a polyhedral cone in $U$ given by $r$ homogeneous inequalities contains the messages and the linear evaluation map sends that cone into the nonnegative orthant of the columns. The image belongs to the observable span by linearity. The cone can first be factored by its lineality, which evaluation kills. Denote the resulting dimension by $`d'`$. There are at most $`\binom r{d'-1}`$ extreme rays, since each is determined by independent active equalities of rank $`d'-1`$. Indeed if their common kernel had dimension greater than one, a small perturbation in both directions would preserve all strict inequalities and contradict extremality. The pointed cone is generated by its extreme rays, as is seen by slicing at sum of the defining forms equal to one. Therefore

```math
2^{k-1}\le\binom r{d'-1}\le r^{d'-1} . \qquad (2)
```

One must take the section by the span of the actual **messages** before counting. Generators of a larger unsliced cone could project outside the observable space. In (2) use the pointed dimension, which is $d$ for a subspace intersected with an orthant. Arbitrary signed changes of coordinates preserve the argument. For a model with positive joins and a positive root, fixing siblings on the route to the root makes each column evaluation positive on the local cone. Thus (2) applies to that model as well. There is no analogue claimed here for arbitrary nonpolyhedral cones or signed joins lacking this positivity property.

For a monotone circuit collect at a lower scope all distinct gate outputs there into a vector. Expansion from the root gives a nonnegative linear functional on this vector for each fixed complementary input. Only one child of any enclosing product contains the scope. Sums collect repeated terms, including those due to sharing, and the expansion stops at the chosen scope. Hence $`r\le S+1`$ for $S$ edges and $d$ equals the span dimension of the gate functions, by equality of row and column rank. Equation (2) yields $`d\ge1+(k-1)/\log_2(S+1)`$. This applies after any redesign. For an ordinary nonnegative matrix factorization $`M=UV`$ it applies with $`d=\mathrm{rank}(U)`$ and $r$ the inner size, and by transposition for $V$.

There is a second obstruction. Any two of the $N$ row messages in nonnegative coordinates have multiplicatively separated directions. If positive rescalings made them coordinatewise within a factor $`\lambda`$ in both directions, the same would hold under all nonnegative column functionals. On the two corresponding columns the ratio of the two row ratios is $`(1+T(t_i-t_j)^2)^2\gt4`$. Thus even $`\lambda=2`$ is impossible. The [homogeneous evaluation packing lemma](../cr-branch/directions.md#why-the-labels-are-few) at `6ccfee94f2e17481865d773192967f9d80fb7e39` therefore forces evaluation rank at least $N$ on the nonzero directions at its specified degree. For a polynomial-size nonnegative tree with polynomial-bit entries and logarithmic depth that degree is polynomial. The dyadic range condition there follows by clearing all denominators as in [the scope argument](../cr-branch/cone.md#balancing-with-restricted-interfaces). This also rules out applying that sufficient test after rebalancing to a different positive tree. The statement concerns relative direction labels, with no restriction on what a general real amplitude may do.

## How much dimension can lifting save?

At the split $A$ versus $B$ one can attain the order of (2) for **one** factor in a nonnegative factorization. All the core bits may be zero, giving $`2^m`$ common values from the private bits alone. Thus dimension $`\Omega(m/\log m)`$ is required at polynomial inner size. For a matching upper bound group $p$ successive reflections at a time, truncating the final group if necessary. Let $x,y$ be the two integers at entry to a group and $H$ the composed fold. Its contribution to the squared difference is

```math
g_y(x)=(x-y)^2-(H(x)-H(y))^2\ge0 .
```

On each of at most $`2^p`$ intervals of $y$ with the same leading group of bits, $`H(y)`$ is affine of slope one or minus one by the digit formula. Thus $`g_y(x)`$ is affine in $y$. Interpolate between the two integer endpoints using nonnegative weights supported on that interval, using one term for a singleton. This gives at most $`2^{p+1}`$ nonnegative rectangles for the group. Their first factors all lie in the span of $`1,x,H(x),x^2-H(x)^2`$, viewed as functions of $A$. Summing groups and including the constant gives

```math
r\le1+2^{p+1}\lceil s/p\rceil,\qquad
\mathrm{rank}(U)\le1+4\lceil s/p\rceil .
```

Take $`p=\lceil\log_2 s\rceil`$. This is a factorization at one split. It does not assert simultaneous tightness on both factors or at all descendant scopes.

## One square and two

Choose $`M_0=4^s`$. By the [private-prime counting argument](../cr-build/lift.md#why-one-square-can-be-expensive-here) at `920affd4871ad26e48b977431fb8a757bc85bc3e` there exists a single $`T\gt1`$ with $`\log T=O(\log^2 M_0)`$ such that every $`1+aT`$, $`1\le a\le M_0`$, has a prime above $`M_0`$ to odd exponent. The argument bounds the fraction of bad choices up to $`\lceil\exp(16\log^2 M_0)\rceil`$ by $`6M_0^{2+\mathrm e-16}`$ for large $`M_0`$. No such prime divides two different values, by taking a linear combination. All our nonzero squared differences are within this range since the two words have $s$ bits.

In (1) fix one matching bit to one in rows and zero in columns. On disjoint sets of $`j=\lfloor(k-1)/2\rfloor`$ other matching positions vary the row and column bits independently, respectively. Put all other bits of these indices zero. The vector of bit differences determines the entry uniquely, and two such vectors cannot be negatives by the fixed position. The signed-digit property above therefore makes **all** the $`2^{2j}`$ squared distances nonzero and distinct.

Any choice of real square-root signs on this submatrix has rank $`2^j`$. The private primes give independence of the square classes over the rationals. Consequently the subset products of roots are linearly independent over the rationals by the sign-flip induction in the cited argument. In the determinant each permutation uses a different subset with coefficient plus or minus one. This applies to each tree using the **same** $T$. Across the selected edge a signed amplitude with $E$ edges has rank at most $`E+1`$ by the same gate expansion as before, now allowing arbitrary real linear combinations. Under the explicit multiplication convention a self-product retains at least the original edge count, by following diagonal gate pairs. This proves the single-square lower bound.

Yet the amplitude vector

```math
v=(1,\sqrt T\,D)
```

works on every tree. Carry the constant and the signed partial sum in each subtree. At a join multiply the constants, and add the two partial sums each multiplied by the opposite constant. This uses $`O(n)`$ edges and common splits. Two separately compiled self-products by pairing gates and edges, plus the final sum, cost $`O(n^2)`$. Its joint edge ranks are at most two since the functions below each split lie in the span of one and the local partial sum. This is a single exact witness even though positive directions and scalar real roots are expensive.

## Comparisons and checks

* [Hrubeš, Theorem 1](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=3) gives a logarithmic nonnegative rank bound for consecutive integer squared distances. [Gillis and Glineur, Theorems 5 and 8](https://arxiv.org/pdf/1009.0880) relate nonnegative and restricted nonnegative rank and give full restricted rank on the zero-diagonal distance matrix. See also [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138#page=3) on small extensions of the consecutive parabola polygon. The reflection and the polyhedral projection method are prior techniques. The argument here combines a positive shift, integer spacing, a circuit for the factors and a simultaneous restriction on every tree. It also gives the one-sided dimension estimate by grouping the folds.
* [Fawzi et al., Example 5.18](https://arxiv.org/pdf/1407.4095#page=22) gives the prime-based square-root rank method. [Loconte et al., Theorem 1](https://arxiv.org/pdf/2408.11778v3#page=3) already separate a single square. Here all the obstructions hold together for a strictly positive polynomial-bit monotone source of ordinary rank at most three on **every** split. None lower-bounds compatible lists of two or more squares. Priority remains open.
* [Lean](Distance.lean) verifies reflection, the affine interpolation identity, extraction of a generator and the three-point inequality. At trust zero on Lean 4.19.0 all four axiom reports list `propext`, `Classical.choice` and `Quot.sound`. The graph restriction, projection and counting arguments, rank and circuit bounds are hand proofs.
* [Python](distance.py) checks all 16,384 pairs of seven-bit words and 114,688 grouped interpolations. It tests all 91 distance classes of the positive expansion through twelve bits, all 3,498 balanced core cuts in a seeded six-by-six graph and neighborhood conditions at sizes twelve and eighteen. For the smaller complete two-by-two graph it checks all 4,096 assignments, exactly eliminates the 22 flattenings of one tree over the rationals and tests 512 matching and private-bit placements. The separate small prime control covers distances one through fifteen only. The monic test attains two adjacent points. These controls do not enumerate asymptotic families.

From the repository root with `T` set to the ticket directory, run

```sh
python3 -B "$T/distance.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Distance.lean")
node graph/github_math.cjs "$T/distance.md"
```
