# A law defeating separated comparisons at every balanced split

**SUPPORT · circuit · unconditional hand obstruction.** Here is an adverse law for the [one-law test](duality.md#exact-equivalence-and-one-sided-weak-testing). It works at the first proposed growing gap and also at fixed gaps. Every monotone weighted threshold has exponentially small **forward** advantage. The same holds for a sublinear number of real comparisons as specified below, even with a different balanced split for each accepting path. The identical obstruction applies on the original fixed matrix directly. Yet for just the words in this example a joint monotone computation has **linear** size. Thus these weak tests can fail for a scalar reason even if no omitted response is demanded.

## Two choices per bit

Let $`m\ge1024`$, $`g\ge1`$, $`d=g+1`$. Choose a binary $`m\times m`$ matrix $D$ as specified below. In the [independent promises](dense.md#two-independent-sets) take $`h=2m`$ with ambient basis $`u_1,\ldots,u_m,v_1,\ldots,v_m,\theta,f_1,\ldots,f_g`$. Take

```math
 t=\sum_i u_i,\qquad F=\{t+\theta,f_1,\ldots,f_g\}.
```

These $`d+1`$ designated columns are independent. The $`4m+g`$ variable positions consist of the following pairs, followed by one copy of each $`f_j`$.

```math
 \left(u_i,\ u_i+\sum_j D_{ij}v_j\right),\qquad
 \left(v_j,\ v_j+\theta\right).
```

For $`a,b\in\{0,1\}^m`$ select one of each pair according to its bit, using the second position for one. Let $`W(a,b)`$ denote this word with the last $g$ positions low. Write $`z=a^{\mathsf T}Db`$ over the binary field. The selected columns are independent by their successive $u$ and $v$ pivots. The combination producing the $u,v$ coordinates of $t$ is unique and produces exactly $`t+z\theta`$.

* At $`z=0`$, $`W(a,b)`$ is a positive complement to $F$ containing $t$.
* At $`z=1`$ enable the final $g$ positions too to obtain $`Y(a,b)`$. This is an independent set of size $`h+g`$ spanning a hyperplane through $F$ missing $t$.

Embed by the [orthogonal extension](duality.md#extending-arbitrary-lists-by-fixed-positions) at dimension parameter $`H=6m+2d+1`$. Write $`E`$ for the fixed enable and disable substitution. Define the law $`\mu`$ on positive words by the following fair mixture, with $`a,b`$ uniform conditional on the indicated parity.

```math
 E(W(a,b))\text{ at }z=0,\qquad
 \overline{E(Y(a,b))}\text{ at }z=1 .
```

Complementarity gives the second positive case. The two orientations of the fixed positions are essential. Testing just one of them under a law supported only on the first case would be trivial.

## Which tests are excluded

Let $T$ be any monotone Boolean test on these positions. On each of $`E(W(a,b))`$ and $`\overline{E(W(a,b))}`$, suppose its accepting event as a function of the $`2m`$ bits is a disjoint union of at most $L$ events. Each event is an intersection of at most $k$ real comparisons. For **that event** one may choose any split of the $`2m`$ bits with each side of size at least $`m/2`$. A comparison may compare an arbitrary real function of one side with an arbitrary real function of the other. These functions need not be monotone, cheaply computable or the same at different comparisons. Each input bit here specifies a whole pair of positions. Splitting the two positions representing a bit is outside this hypothesis.

This includes a depth $k$ comparison tree with $`L=2^k`$ if each path has such a split. It includes any single nonnegative weighted threshold with $`k=L=1`$, since the weight sum decomposes additively across **every** split. All these resources are free for the obstruction. Put $`\rho=\lfloor m/1024\rfloor`$. We have

```math
 \mathbb E_\mu\big[T(X)-T(\bar X)\big]
 \ \le\ 6 L(2m+1)^k\,2^{-\rho/2}. \qquad (1)
```

In particular exponential smallness holds for $`\log_2 L+k\log_2(2m+1)=o(m)`$. Polynomial advantage for the specified trees requires depth $`\Omega(m/\log m)`$. There is no restriction here to comparisons at constant or integer thresholds.

## One matrix for all splits

Use the union of 128 independent random perfect matchings of the $m$ row and $m$ column vertices, taking the indicator of the union, even for repeated edges. Some choice hits every submatrix with at least $`m/8`$ rows and $`m/8`$ columns. For fixed sets, exposing one matching row by row, the probability of no hit is at most $`(1-1/8)^{m/8}\le e^{-m/64}`$. Across 128 matchings a union bound over $`4^m`$ choices suffices. Fix this $D$ once. Degrees are at most 128.

For a balanced split into left and right, either there are at least $`m/4`$ left row bits and $`m/4`$ right column bits, or the same holds with sides exchanged. Indeed a shortage of left rows forces at least $`m/4`$ left columns and more than $`3m/4`$ right rows. A shortage of right columns gives the same conclusion. In the resulting crossing block repeatedly take an edge and discard all neighbors of its two ends on their respective opposite sides. Each step discards at most 128 vertices from each side. There are at least $`\rho`$ steps before either remaining set falls below $`m/8`$. The chosen edges induce a permutation submatrix. Consequently the binary rank of that crossing block is at least $`\rho`$. This also lower bounds the rank of $D$.

## Comparing two functions of the split bits

For a chosen split write $`x,y`$ for the two uniformly random bit strings. The sign $`\epsilon=(-1)^z`$ has exponent

```math
 z=\alpha(x)+\beta(y)+x^{\mathsf T}Cy
```

over the binary field. The matrix $C$ contains the indicated crossing block or its transpose, so has rank at least $`\rho`$. On a rectangle $`P\times Q`$ with side probabilities $`p,q`$,

```math
 \left|\mathbb E\,1_P(x)1_Q(y)\epsilon\right|
 \le\sqrt{pq}\,2^{-\rho/2}.
```

Apply Cauchy–Schwarz in $x$, putting the row sign with its indicator. The second moment of the inner sum over $y$ is at most the probability of $`y,y'\in Q`$ and $`C(y+y')=0`$ for independent $`y,y'`$. Indeed averaging the binary character over $x$ eliminates every other pair. This probability is at most $`q2^{-\rho}`$.

For one comparison, sort the left words by the left score, reversing if needed. For each right word the accepted rows are a prefix. In the standard binary interval partition this prefix splits disjointly into at most one interval of each dyadic length, including the full length. At one length the event is a union of rectangles disjoint on **both** projections, grouping right words by their chosen interval. Ties cause no difficulty. There are at most $`2m+1`$ lengths. For the intersection of $k$ comparisons fix the length separately in each. Intersecting the corresponding rectangles preserves disjointness on both projections, since distinct tuples differ in at least one comparison. All resulting tuples for the different length choices are disjoint as events. Within one length choice the sum of $`\sqrt{p_iq_i}`$ is at most one by Cauchy–Schwarz. Summing over lengths and the $L$ disjoint events gives, for either restricted test $B$,

```math
 |\mathbb E B\epsilon|\le L(2m+1)^k 2^{-\rho/2}.
```

This uses a single split within each event only. Also $`\delta=\mathbb E\epsilon=2^{-\mathrm{rank}(D)}\le2^{-\rho}`$ by first averaging over $b$. Writing $`\mathbb E_i`$ for expectation conditional on $`z=i`$,

```math
 |\mathbb E_0 B-\mathbb E_1 B|
 =\frac{2|\mathbb E B\epsilon-\delta\,\mathbb E B|}{1-\delta^2}
 \le 6 L(2m+1)^k 2^{-\rho/2}
```

for $`L\ge1`$. The empty case is immediate. In the expression for the advantage, monotonicity lets us replace $`T(E(Y))`$ by the smaller $`T(E(W))`$ in the subtracted term and $`T(\overline{E(Y)})`$ by the larger $`T(\overline{E(W)})`$ in the added term. The two resulting differences, each weighted one half, are bounded by this last display. This proves (1).

## Directly on the sparse matrix

Project modulo $F$ without doing the orthogonal augmentation. Then $`\theta`$ becomes $t$ and all dummy columns are zero. Map $t$ to the first coordinate by an invertible row transformation. Use only incoming variable bits in the [fixed programming](dense.md#a-common-block-on-the-sparse-matrix). At index $n$ take $`m=\lfloor n/4\rfloor`$, $`1\le g\lt n`$. There is room for the $`2m`$ rows and $`4m+g`$ columns. The even and odd words above thus become actual bases and actual prescribed negatives at the **same** gap. The first expectation difference alone proves the same bound for any monotone test satisfying the comparison condition on the programmed $W$ words. One may place the pairs at the first $`4m`$ incoming roots in their given order. This gives one adverse pair of laws for all allowed splits, for all sufficiently large $n$. No hypothesis about total rank signals is used.

As a check on scope, each bit on a pair comes with both signs on these words. Compute both signs of the $`\le128m`$ products and accumulate the parity by signed XORs in linear monotone size. This gives a separator on this **support**. In the augmented version use one high and one low pivot-block indicator to select the two orientations by ANDs and an OR. In the second orientation interchange the signs of the paired bits and accept odd parity. This works on the support and its complement. Neither the law nor (1) proves a superpolynomial bound on the unrestricted scalar task.

## Reproduction and status

Run `python3 -B dual.py` in this ticket directory. In [dual.py](dual.py) the rank-four check enumerates all 48 orthogonal systems in the chart $`[I_4\mid C]`$, 6,336 choices of designated roles and 63,360 pairs of complementary sets. The 4,608 positive cases satisfy the odd witness test. The extension is replayed on three small examples at $`(m,g)=(1,1),(2,1),(2,2)`$, verifying all 36 paired words by explicit witnesses. The script also checks the dyadic prefix partition and all 65,536 rectangles for one rank-three crossing term. The small examples check identities only. They do not substitute for the large-order graph argument.

For [the amplification price](duality.md#direct-price-at-the-host-cap), all 65,814 binary words of lengths one, two, four, eight and sixteen check both sorting and the exact comparison count. At the hypothetical weak-test price $`s=P^3,\gamma=1/P`$ the upper budgets have rounded-up binary logarithms $`281,508,959,1858`$ at $`\lg P=32,64,128,256`$ respectively. These are evaluations of the formula only. [CHECK's simultaneous cap review](https://github.com/amcnamara/research-complexity/blob/bc46dd502386253e31b5fd769f95f5da3387b2df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md) covers the prior six and eleven saved NOTs, with the matching conventions of [price.md](price.md#fixed-comparison). The new reduction and comparison obstruction are author hand deductions. [The earlier finite and Lean checks](checks.md) have their stated narrower scope.

For comparison, the shared academic index and [On Binary Identically Self-dual Matroids, 1984, abstract](https://doi.org/10.1016/S0195-6698%2884%2980019-0) identify the existing basis and cobasis terminology. The self-dual matrix property, finite minimax, the sorting network and binary character orthogonality are standard ingredients. The deductions at issue are the endpoint-preserving augmentation, the quantitative transfer from (1) in [duality.md](duality.md#exact-equivalence-and-one-sided-weak-testing) and the adverse paired law here. There is no priority claim. The open test is whether **general shared monotone circuits**, allowed to mix the two sides without those comparison constraints, always give inverse polynomial advantage at a single fixed size exponent for the prescribed growing gap.
