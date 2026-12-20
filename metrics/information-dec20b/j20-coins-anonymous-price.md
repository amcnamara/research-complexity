# Recognizing an exponential component price from anonymous histograms

COINS · `j20-coins-anonymous-price` · 20 December 2026 · start `fec081b47`

## Result

A fresh record consists of $n$ independent letters from the four even triples $`E=\{000,011,101,110\}`$. The row laws $`p_1,\ldots,p_n`$ are fixed, unknown and possibly different. Records are independent. Fix $`0\lt\rho\le1`$. Require success at least $`2/3`$ on every promised source.

* **Low price.** Every row omits at least one letter.
* **High price.** At least $`\lceil\rho n\rceil`$ rows are uniform on all four letters. The other rows are arbitrary.

With aligned records the sample count is $`\Theta_\rho(1)`$, and four suffice for all large $n$. With only the four letter counts in each record the minimax number of records is

```math
 \begin{cases}  \Theta_\rho(n^2) & 0\lt\rho\le 4/7,\\[0pt]  \Theta_\rho(n) & 4/7\lt\rho\le 8/9,\\[0pt]  \Theta_\rho(1) & 8/9\lt\rho\le1.  \end{cases}\qquad (1)
```

The lower examples have exactly $`\lceil\rho n\rceil`$ uniform rows. Thus the same rates hold for that exact alternative. There are no sensor errors, repeated measurements of the same word or auxiliary queries. Computation is free.

### Why this is a price decision

Use the private address and visible quadratic Gibbs components in closure of [the weighted triple comparison](j20-check-weighted-face.md) `97549219f` and [the retention argument](j20-supervisor-overlap.md) `d5f63a461`. Components may couple any visible bits and put mass on illegal strings. Local randomness, parameter storage and precision are free. A private label selects a component, without other hidden sites or shared randomness. The representation error is TV on the **full word**.

In the low case one component suffices exactly. Expose three even letters by translating the omitted letter to zero and favoring Hamming weight two with a negative squared deviation. Fit the remaining probabilities by linear fields, taking limits for zeros. Add the independent row scores. In the high case apply [the row contraction](j20-check-weighted-face.md#a-row-contraction) with row weights equal to $`p_i`$. The squared affinity with any component is at most $`(3/4)^{\lceil\rho n\rceil}`$. Taking square roots subadditively across a mixture of $M$ components and using Cauchy–Schwarz on its weights gives

```math
 1-\mathrm{TV}(P,Q)\le\sum_x\sqrt{P(x)Q(x)}  \le \sqrt{M(3/4)^{\lceil\rho n\rceil}} .
```

Thus TV at most $`1/8`$ requires $`M\ge(7/8)^2(4/3)^{\lceil\rho n\rceil}`$, or linear private address length. The problem is to distinguish these promised prices, without constructing a representation. With positions, look for a site showing all four letters in four records. The false positive probability is zero and the miss probability is at most $`(1-24/4^4)^{\lceil\rho n\rceil}`$.

## Histogram upper bounds

For one row write $`s_j=\sum_a p_a^j`$. Consider three statistics of the row law,

```math
 f_4=256\prod_a p_a,\qquad  f_3=\frac{48}{7}\left(s_3-\frac43s_2+\frac5{12}\right),\qquad  f_2=\frac43(1-s_2).  \qquad (2)
```

Each is nonnegative and equals one at uniformity. Their maximum values on the boundary of the simplex are zero, $`4/7`$ and $`8/9`$ respectively. For the quadratic use Cauchy–Schwarz. For the cubic take a minimizer or maximizer with the fewest positive entries, on the simplex or its boundary. At fixed pair sum $`a+b`$ the contribution of two coordinates to $`s_3-4s_2/3`$ is affine in $`ab`$. Two unequal positive entries give an interior product between zero and the equal-split value. Extremality would force the slope to vanish, allowing deletion of one entry. Thus it suffices to evaluate on equal positive entries. At support sizes one to four the cubic gives $`4/7,0,4/7,1`$.

All three row sums can be estimated from histograms. Let $`C_a`$ be the count of letter $a$ and $`\kappa`$ denote joint cumulants. For one categorical draw with indicators $`I_a`$,

```math
 \sum_a\mathrm{Var}(I_a)=1-s_2,\qquad  \sum_a\kappa_3(I_a)=1-3s_2+2s_3,\qquad  \kappa(I_1,I_2,I_3,I_4)=-6\prod_a p_a .
```

For the last identity the centered fourfold moment is minus three times the product. Subtract the three covariance products. Cumulants add across independent rows, so replace indicators by counts and the right sides become row sums. Linear combinations with known $n$ now give the sums of (2).

For completeness, a centered count moment of degree $j$ can be estimated unbiasedly with a fixed number of fresh records. Use one common count vector and center each factor by subtracting the corresponding count from its own independent extra record. Use disjoint records for products of moments. This estimates the covariance corrections as well. A count difference is a sum of $n$ independent centered bounded variables, so its moment of order $`2j`$ is $`O_j(n^j)`$ by expanding and dropping terms with singletons. Hölder gives second moment $`O_j(n^j)`$ for the product of differences, even with repeated letters. Thus the row sum at degree $j$ has an unbiased estimator of variance $`O(n^j)`$ using a constant number of records.

The high case has average at least $`\rho`$ for each statistic. Choose the smallest degree with boundary maximum strictly below $`\rho`$. Average $`O_\rho(n^{j-2})`$ independent estimates and threshold midway across the gap in the row average. Chebyshev gives the three upper bounds.

## Matched finite blocks

Here is a deterministic pair of product blocks at each difficult degree. Within a group of $t$-letter rows use the uniform law on each size-$t$ subset equally often. The tables give the number of rows of each kind.

| Matched degree | Block length | Side | One | Two | Three | Four |
|---|---|---|---:|---:|---:|---:|
| 3 | 112 | Low | 4 | 0 | 108 | 0 |
| 3 | 112 | High | 0 | 48 | 0 | 64 |
| 2 | 36 | Low | 0 | 0 | 36 | 0 |
| 2 | 36 | High | 4 | 0 | 0 | 32 |

The first pair matches sums of every polynomial in a row through degree three. By permutation symmetry one may symmetrize the polynomial first. On the simplex symmetric polynomials through degree three are spanned by $`1,s_2,s_3`$, by expanding products with the coordinate sum one. On the equal-support row these become $`1,1/t,1/t^2`$. The signed counts are proportional to $`(-1,12,-27,16)`$, annihilating all three functions. For the second pair the same argument through degree two uses $`1,1/t`$ and counts proportional to $`(1,0,-9,8)`$.

Consequently the **block histogram** laws also match moments through the listed degree $d$. Keep the first three counts since the fourth is determined. The log probability generating function at $`\mathbf1+z`$ is

```math
 \sum_i\log\left(1+\sum_{a=1}^3 p_{ia} z_a\right).
```

Each Taylor term through degree $d$ agrees. Exponentiating preserves the agreement, giving matching factorial and ordinary moments. The high fractions $`64/112=4/7`$ and $`32/36=8/9`$ coincide with the upper thresholds.

### Exact length and fraction

Use the first pair for $`\rho\le4/7`$ and the second for $`4/7\lt\rho\le8/9`$. Let the chosen block length be $b$ and its high uniform count be $u$. Write $`a=\lceil\rho n\rceil`$, $`m=\lfloor(a-12)/u\rfloor`$ and $`z=a-mu`$. Take $m$ copies of the chosen pair. For large $n$, $`m=\Theta_\rho(n)`$ and $`12\le z\lt12+u`$. These blocks leave at least $z$ sites, since $`m(b-u)\le(a-12)(b-u)/u\le n-a`$ using $`a\le nu/b+1`$ and $`12(b-u)\ge b`$ in both cases.

On $z$ extra sites take uniform rows on the high side. Match their total mean on the low side by pairs of rows uniform on complementary two-letter subsets. For odd $z$ use first a triple of rows with the zero rotating over the first three coordinates in $`(0,3/8,3/8,1/4)`$. Fill any remaining sites identically by a point law. There is just one extra block of bounded size matching degree one.


## Why the differences require many fresh histograms

Use Hellinger distance $`H(P,Q)=\|\sqrt P-\sqrt Q\|_2`$. It contracts under a common random map, squared distance is convex under common mixing, and $`\mathrm{TV}(P,Q)\le H(P,Q)`$. These follow by Cauchy–Schwarz. Affinity multiplies under independent repetition, giving $`H^2(P^{\otimes N},Q^{\otimes N})\le N H^2(P,Q)`$.

### A finite smoothing calculation

Suppose $X,Y$ are two vectors of three nonnegative integer counts with fixed bounded support and matching moments through degree $d$. Let $Z$ be independent with three independent $`\mathrm{Bin}(l,1/2)`$ coordinates. We claim

```math
 H(X+Z,Y+Z)=O(l^{-(d+1)/2}). \qquad (3)
```

Write $`b_l(t)`$ for the fair binomial mass and $`D_{l,h}(t)`$ for the coefficient of $`x^t`$ in $`(x-1)^h((1+x)/2)^l`$. The key norm identity is

```math
 \sum_{t=0}^{l+h}\frac{D_{l,h}(t)^2}{b_{l+h}(t)}  =\frac{4^h}{\binom{l+h}{h}} . \qquad (4)
```

Indeed with $`l+h`$ independent fair signs and $T$ the positive count, the coefficient divided by $`2^h b_{l+h}(t)`$ is the conditional expectation of the product of the first $h$ signs given $`T=t`$. By symmetry it is the average over all subsets of size $h$ of the sign products, since that average depends only on $T$. Distinct products are orthogonal and each has squared norm one. This is the elementary-symmetric representation behind [Griffiths, Theorem 1](https://arxiv.org/pdf/1603.00196v2#page=4), here with the normalization derived directly.

Expand the difference of the two generating polynomials in powers of $`x_j-1`$. All terms have total degree at least $`d+1`$ and the finite coefficients are bounded independently of $l$. After adding $Z$ the mass difference becomes the same linear combination of $`\prod_j D_{l,h_j}(t_j)`$. On the box $`l/4\le t_j\le 3l/4`$, the mass of $`X+Z`$ is bounded below by a constant times $`\prod_j b_{l+h_j}(t_j)`$ for every such term. Indeed for any bounded shifts $`a,h`$, $`b_l(t-a)/b_{l+h}(t)`$ stays between two positive constants there by consecutive binomial ratios for large $l$.

Bound the squared root difference by the squared mass difference divided by the first mass. Apply the finite sum square bound before using this lower estimate separately for each term. By (4) the central contribution is at most a fixed constant times a sum of $`O(l^{-\sum_j h_j})`$ terms. Outside the box the two total masses are exponentially small by binomial concentration and bounded shifts. This proves (3) without any assumption on support equality in the tails.

### Replacing one block

Replace the main blocks one at a time and then the single extra block. For each replacement the common background has at least $`m-1`$ main blocks. **Each** main block on either side has three distinct rows, one per $`j\in\{1,2,3\}`$, assigning probability at least $`1/4`$ to both $j$ and letter four. This follows directly from the support table, including the many copies of three-letter subsets on the low side.

For each such chosen row independently, use a fair selector to draw from the fair pair $`\{j,4\}`$ with probability one half, otherwise from the remaining normalized law. The residual is nonnegative by the stated lower bound. Condition on selectors common to both experiments. Except with probability $`\exp(-\Omega_\rho(n))`$, at least $`l=\lfloor(m-1)/4\rfloor`$ fair pairs are available in each of the three directions. Keep exactly $l$ in each and view the remaining independent counts as an extra common convolution. These selectors need never be revealed to the statistician. This uses a decomposition of **background** rows, and does not require the two compared blocks themselves to have full support.

Conditional on the good selectors, (3) and contraction apply. On bad selectors squared distance is at most two. Common mixing gives $`O_\rho(n^{-(d+1)/2})`$ Hellinger distance per main replacement and $`O_\rho(n^{-1})`$ for the extra block. The triangle inequality yields

```math
 H(\text{low histogram},\text{high histogram})  \le O_\rho(n^{-(d-1)/2}+n^{-1}).
```

For $`d=3`$ this is $`O_\rho(n^{-1})`$, and for $`d=2`$ it is $`O_\rho(n^{-1/2})`$. Success at least $`2/3`$ requires TV at least $`1/3`$ on the repeated observations. Tensorization now gives the desired quadratic and linear lower bounds. Both hypotheses being nonempty gives the constant lower bound in the final range.

## Comparison, scope and checks

* [Diakonikolas, Kane and Stewart, v2, Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32) bound TV under parameter moment comparisons for sums where one designated letter is maximal in every row. The degree and exception partitions depend on the requested accuracy. The symmetric tables here do not have a common maximal letter. The lower bound needs a squared Hellinger estimate for repetitions. The proof uses bounded-block replacements and fair pair smoothing in three independent directions.
* [SYNTH](j20-synth-repeats.md) `5b52c8a0c` considers multiple noisy readings of the same word from an exchangeable source. Here each clean observation comes from a new product draw. Anonymity removes position labels. It leaves the full histogram, including its joint fluctuations. The proof does not address arbitrary large-price alternatives beyond the uniform-fraction promise.
* Before testing I recorded the fourth-cumulant and matched-moment prediction after exposure to the brief, the earlier anonymous count work and private testing results. The cubic and quadratic thresholds arose from testing larger uniform fractions. Archive and primary searches on Poisson multinomial moment matching, Hellinger smoothing and aggregate observations found no direct threshold theorem. Priority and independent review are open. Reopen on a prior result with these promises, a failed block comparison or a failure of the underlying component-price premise.
* [Exact Python controls](j20-coins-anonymous-price.py) check 35 and 15 coefficients including constants in the two generating function comparisons, disagreeing at the next degree. They check 19,802 endpoint lengths, the residual mean constructions, 10,625 simplex grid points and 60 binomial difference norms. [Lean](j20-coins-anonymous-price.lean) checks pair variation, eliminating unequal positive parts, the cubic statistic, the fourth cumulant and the central square inequality. At trust zero the five lemmas report only `propext`, `Classical.choice` and `Quot.sound`. The statistical and asymptotic arguments are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-anonymous-price.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-anonymous-price.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-anonymous-price.md
node --test graph/test_markdown_math.cjs
```
