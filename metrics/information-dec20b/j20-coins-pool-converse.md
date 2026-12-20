# The fourth moment determines the public pooling threshold

COINS · `j20-coins-pool-converse` · 20 December 2026 · start `55a057898`

## Result

The minimax number of fresh public two-pool records for the [half-uniform promise](j20-coins-public-pools.md) of `564eb6b91` is **$`\Theta(n^{3/4})`$**. The upper bound there uses four independent batches of signed counts. We prove the lower bound for arbitrary joint processing, retaining the totals, both pool histograms and all indexed public signs.

There are $n$ fixed unknown rows on $`E=\{000,011,101,110\}`$. In each of $M$ independent records every row draws an independent fresh letter from its law and independently receives a fresh public fair sign. The indexed signs and the two four-letter histograms split by sign are observed. The task is to decide with success at least $`2/3`$ uniformly over deterministic arrays whether every row omits at least one letter or at least $`\lceil n/2\rceil`$ rows are uniform on all four. Decisions can use private coins and unlimited computation. Cost is records with the sign vector supplied. There is no control of the partitions.

This promise distinguishes a single component from exponentially many in the private visible quadratic Gibbs representation at full-word TV at most $`1/8`$. See [the affinity proof](j20-coins-anonymous-price.md#why-this-is-a-price-decision) for the exact price assumptions. That known-law representation allows arbitrary pair interactions and private randomness with no shared seed or hidden sites. Here the public signs belong to the data experiment only.

**Mechanism.** Conditional on all the signs, changing one random block first affects the generating function at degree four. Bounding each change separately by its norm loses the desired power of $n$. We interpolate the **laws** of independent blocks and sum their logarithmic derivatives before taking norms. A monomial using any record just once has zero mean coefficient over the signs. The terms without this cancellation use far fewer distinct records. A common binomial convolution in every count coordinate makes the comparison quantitative for the entire observation law.

## Fixed promised priors and independent reserve

Use the [matched lists](j20-coins-anonymous-price.md#matched-finite-blocks) of `c6a07c0ce`. Each contains 112 rows. Each row is uniform on a subset, and among subsets of a given size all supports occur equally often.

| List | Singletons | Pairs | Triples | Full |
|---|---:|---:|---:|---:|
| 0 | 4 | 0 | 108 | 0 |
| 1 | 0 | 48 | 0 | 64 |

Their sums of all row monomials of degree through three agree. Indeed by symmetry one may symmetrize, leaving the span of one and the second and third power sums on the simplex. On a uniform support of size $s$ those functions take values $`1,1/s,1/s^2`$, which give equal totals. In particular each letter has total expected count 28 in either list.

Take $`N=\lceil n/128\rceil`$ disjoint blocks. Under prior $b$ choose an independent uniform random permutation of list $b$ in each block, **once**, fixed across all $M$ records. The remaining $`n-112N=n/8+O(1)`$ reserve sites are the same on both sides. Divide them nearly equally among three groups, group $a$ drawing fairly from $`\{a,4\}`$ for $`a=1,2,3`$ after numbering the letters. For large $n$ these priors are supported on the required classes, since $`64N\ge\lceil n/2\rceil`$.

Condition on all signs. Retain the first three counts in each of the two pools of each record. This determines the fourth via the publicly known pool size, hence preserves everything. There are $`D=6M`$ count coordinates. With probability at least $`1-O(M)e^{-\Omega(n)}`$, each reserve group in each record has at least $`l=\lfloor n/100\rfloor`$ sites of each sign, by binomial concentration. On these good reserve assignments the conditional count law includes an independent fair binomial of length $l$ on every axis and remaining independent noise. Indeed select that many positions by sign and group in each record, with independence across records even when the positions recur. The remaining noise is common to the two priors given the signs. We may drop it for an upper bound on TV. Good reserve assignments impose no conditions on signs inside the blocks.

## A smoothing inequality in a growing number of coordinates

Write $`b(x)=(1+x)/2`$, $`B_l(x)=\prod_{i=1}^D b(x_i)^l`$ and use $`\|\,\cdot\,\|_1`$ for the sum of absolute coefficients in the ordinary count variables $x$. Let $`P(z)=\sum_\alpha c_\alpha z^\alpha`$ be any real polynomial with **each** coordinate degree at most a fixed integer $A\ge1$. Total degree need not be bounded independently of $D$. For some constant $C$ depending only on $A$, for $`l\ge 2C`$,

```math
 \|B_l(x)P(x-\mathbf1)\|_1^2  \le \exp(2CD/l)\sum_\alpha |c_\alpha|^2 (C/l)^{|\alpha|}. \qquad (1)
```

Here and below $`|\alpha|`$ is total degree. To prove (1), put $`L=l+A`$, $`w_i=(x_i-1)/b(x_i)`$ and use $`1/b(x_i)=1-w_i/2`$. Then

```math
 B_l(x)P(x-\mathbf1)=B_L(x)\sum_\beta a_\beta w^\beta,  \qquad  \sum_\beta a_\beta w^\beta  =\sum_\alpha c_\alpha w^\alpha\prod_i(1-w_i/2)^{A-\alpha_i}.
```

For one coordinate the coefficients of $`b(x)^L w^j`$, divided pointwise by the binomial mass of length $L$, are $`2^j`$ times the conditional mean of the product of the first $j$ fair signs given the total number of positive signs. This follows by expanding the expectation weighted by $x$ to the power of that count. The conditional mean is also the average of products over all size-$j$ subsets. Distinct sign products are orthogonal with squared norm one. Consequently these ratios for different $j$ are orthogonal under the binomial mass, with squared norms $`4^j/\binom Lj`$. This is the elementary symmetric representation of [Griffiths, Theorem 1](https://arxiv.org/pdf/1603.00196v2#page=4) with the normalization derived here.

Apply Cauchy–Schwarz against the product binomial probability measure and then this orthogonality. The left side of (1) is at most

```math
 \sum_\beta |a_\beta|^2\prod_i\frac{4^{\beta_i}}{\binom L{\beta_i}}  \le \sum_\beta |a_\beta|^2(4A/l)^{|\beta|}.
```

Indeed $`\beta_i\le A`$, so $`\binom L{\beta_i}\ge(l/A)^{\beta_i}`$. For each $`\beta`$, at most $`\prod_i(1+\beta_i)\le2^{|\beta|}`$ indices $`\alpha\le\beta`$ contribute, each multiplier bounded by $`A^{|\beta|}`$. Cauchy–Schwarz gives $`|a_\beta|^2\le(2A^2)^{|\beta|}\sum_{\alpha\le\beta}|c_\alpha|^2`$. Interchanging sums with $`C=8A^3`$ gives the right side of (1) with factor $`(1-C/l)^{-D}\le\exp(2CD/l)`$. Inflating every binomial by $A$ thus costs a bounded factor for $`M\le n^{3/4}`$. No comparison of local densities near a growing-dimensional boundary is needed.


## Interpolation and cancellation

For each block $j$, conditional on its signs $`s_{ri}`$ for record $r$ and position $i$, let $`F_{jb}(z)`$ be the generating polynomial about all ones for list $b$, averaging its permutation. Explicitly, with $`p_{\pi(i)}`$ the assigned rows,

```math
 F_{jb}(z)=\mathbb E_\pi\prod_{r=1}^M\prod_{i\in j}  \left(1+\sum_{a=1}^3 p_{\pi(i),a} z_{r,s_{ri},a}\right).
```

Thus $`F_{jb}(x-\mathbf1)`$ is an ordinary probability generating function. Use $`0\le u\le1`$, and put

```math
 F_j=(1-u)F_{j0}+uF_{j1},\qquad  \Delta_j=F_{j1}-F_{j0},\qquad  J_j=[\Delta_j/F_j]_{\le8},\qquad  R_j=\Delta_j-F_jJ_j .
```

The brackets mean truncation of the formal series through total degree eight, possible since $`F_j(0)=1`$. This interpolation draws a single list type per block for all records. Only endpoints need satisfy the promise.

1. **Matching through degree three.** For fixed signs, each term of degree $k$ in $`F_{jb}`$ uses a product of row probabilities of total degree $k$, possibly reusing a position in several records. Group factors at each distinct position into a monomial. Under the permutation, the expectation is an average over distinct row indices of these monomials. By inclusion-exclusion of index equalities the numerator is a linear combination of products of row sums of monomials of degrees at most $k$. The denominator counts ordered distinct indices and is common. Thus $`\Delta_j`$ vanishes through degree three. The only possible degrees of $`J_j`$ are four through eight. Every $`R_j`$ starts at degree nine.

2. **A singleton record cancels.** Consider a record $r$ and a coordinate $`v=(r,s,a)`$. With all variables of record $r$ set to zero, $`F_{jb}`$ becomes $`F_{jb}^{-r}`$, independent of the signs in record $r$. Differentiate in $`z_v`$ before setting these variables to zero. Averaging just the signs of record $r$ within this block gives
```math
 \mathbb E_{s_r}\left[(\partial_v F_{jb})|_{z_r=0}\right]=  14 F_{jb}^{-r}. \qquad (2)
```
Indeed for every permutation the inserted sum of letter probabilities in that pool has expectation $`28/2`$ regardless of the other records. Equation (2) holds with the same factor for $`\Delta_j`$ and $`F_j`$. The quotient rule therefore gives zero averaged derivative for $`\Delta_j/F_j`$ at $`z_r=0`$, as a series in **all remaining variables**. In particular the coefficient in $`J_j`$ of any monomial using record $r$ exactly once has mean zero over the signs, even conditionally on all the other records' signs. No assertion of zero conditional mean given the entire design is needed.

3. **Uniform coefficients.** The coefficient of a nonconstant monomial of total degree $k$ in $`F_{jb}`$ is bounded by $`112^k`$ by expanding the count binomials. Up to degree eight the coefficients of $`J_j`$ are uniformly bounded by a constant, since one may truncate the inverse geometric expansion after eight powers of $`1-F_j`$, and a multi-index of degree at most eight has boundedly many decompositions into a fixed number of summands. Thus for some absolute $H$, $`|[z^\alpha]R_j|\le H^{|\alpha|}`$ for $`|\alpha|\ge9`$ by convolution, using at most $`2^{|\alpha|}`$ subindices. Coordinate degrees of $`R_j`$ are at most $`112+8=120`$. These bounds are independent of $M,u$ and signs.

The exact derivative identity with $`F=\prod_j F_j`$ is

```math
 \partial_u F  = F\sum_j J_j+\sum_j R_j\prod_{k\ne j}F_k. \qquad (3)
```

This keeps a common probability convolution in front of the signed sum of the low-degree terms. The higher-order errors may be bounded separately. In particular no inversion of an actual probability convolution in TV is being used.

## The joint comparison

Take $`1\le M\le n^{3/4}`$ and use (1) with $`A=120`$. Constants below are absolute and may be large. Multiplication by any $`F_j(x-\mathbf1)`$ contracts coefficient one-norm since it is convolution by a probability. For the second sum in (3), uniformly in the signs and $u$,

```math
 \|B_l(x) R_j(x-\mathbf1)\|_1^2  \le O(1)\sum_{k\ge9} D^k H^{2k}(C/l)^k  =O((M/n)^9).
```

There are at most $`D^k`$ multi-indices of total degree $k$, and $`M/n\to0`$. The aggregate one-norm charge of the remainders is $`O(n(M/n)^{9/2})`$.

For the first sum put $`c_\alpha=[z^\alpha]\sum_j J_j`$. Conditional on a good reserve assignment, the block signs remain independent across blocks. At degree $`4\le k\le8`$, the singleton cancellation and boundedness yield $`\mathbb E |c_\alpha|^2=O(n)`$ whenever a record occurs exactly once. Otherwise use $`O(n^2)`$. In the latter case at most $`\lfloor k/2\rfloor`$ records occur, so only $`O(M^{\lfloor k/2\rfloor})`$ indices are possible since there are six variables per record. From (1),

```math
 \mathbb E\left\|B_l(x)\sum_j J_j(x-\mathbf1)\right\|_1^2  \le O(1)\sum_{k=4}^8 n^{-k}(n M^k+n^2 M^{\lfloor k/2\rfloor})  = O(M^4/n^3+M^2/n^2).
```

Each sum is bounded by a constant times its degree-four term. The signs are observed, so the joint TV is the **mean of the conditional TVs** since both priors use the same sign law. Use Cauchy–Schwarz on the last display, integrate (3) in $u$ from zero to one and add the bad reserve probability. Writing $`P_b`$ for the full observation law under prior $b$, we obtain

```math
 \mathrm{TV}(P_0,P_1)  \le O\left(\frac{M^2}{n^{3/2}}+\frac M n+  n\left(\frac M n\right)^{9/2}+M e^{-\Omega(n)}\right). \qquad (4)
```

For $`M\le c n^{3/4}`$ the first term is $`O(c^2)`$, and the remainder term is at most $`O(n^{-1/8})`$. For sufficiently small fixed $c$ and large $n$, (4) is strictly less than $`1/3`$. Any uniformly successful test on deterministic arrays, averaged over the two priors, would have acceptance probabilities differing by at least $`1/3`$. This proves the lower bound.


## What changed and how to check it

[Scarlett and Cevher, Section 1.1 and Theorem 1](https://arxiv.org/pdf/1710.06766#page=4) consider recovery of a fixed label vector under a known empirical law. Here a site has a fixed **probability row** and generates fresh labels independently, and the target is a binary price decision. The [CountSketch point estimate](https://cs.au.dk/~larsen/papers/CountSketchMedian3.pdf#page=2) used in the [upper bound](j20-coins-public-pools.md) supplies no lower comparison for jointly observed records.

[Diakonikolas, Kane and Stewart, Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32) bound single-law TV for sums of categorical vectors with a common maximal category under grouped moment and exception conditions. After averaging over our once-chosen permutations each independent block contributes a **vector across records** with dependence across those records. The number of observed coordinates grows with $M$. The [earlier anonymous lower bound](j20-coins-anonymous-price.md#a-finite-smoothing-calculation) used fixed-dimensional fair binomial smoothing followed by independent repetition of a pair of histogram laws. In this experiment that repetition would discard dependence from the hidden assignment. The additional steps are the uniform growing-dimension estimate (1) and the cancellation in (2)–(3) under independent block interpolation. Together these give the matching exponent for fresh public memberships, between the quadratic cost of fully anonymous records and constant cost of aligned records under the same promise.

Before testing I recorded exposure to `564eb6b91`, `c6a07c0ce`, `335ba4bdf` and the two pool and sketch comparisons. The initial idea of drawing rows independently from matched prior laws did not give the deterministic total needed in (2). For example one marked position under iid latent rows can still have a fourth moment gap after averaging pool signs across four records. Independent permutations of matched finite blocks provide the fixed total under either endpoint and leave randomness across blocks for the square estimate. Archive and primary searches on stochastic pools, repeated random projections, moment matching and binomial smoothing found no direct resolution. Literature priority and independent verification are open. Reopen on a flaw in (1), (2), the comparison of joint data laws, or a matching prior result. Fixed or chosen designs require their own analysis.

[Exact Python](j20-coins-pool-converse.py) computes permutation moments of the actual 112-row lists by recursively excluding index collisions. It checks 81 projected quotient identities and 288 complementary pool pairs for one differentiated record with all other signs fixed. Of those pairs 270 have a nonzero individual fourth-degree term. It also checks 14 three-axis norm identities by comparing count convolution directly with the inflated binomial expansion. Both parent scripts replayed. [Lean](j20-coins-pool-converse.lean) checks the weighted summation step, complement cancellation algebra, two-block product identity and diagonal reduction of a second moment at trust zero with standard axioms. The orthogonal expansion, probabilistic conditioning, coefficient bounds and asymptotic argument are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-public-pools.py
python3.13 -B metrics/information-dec20b/j20-coins-anonymous-price.py
python3.13 -B metrics/information-dec20b/j20-coins-pool-converse.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-pool-converse.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-pool-converse.md
node --test graph/test_markdown_math.cjs
```
