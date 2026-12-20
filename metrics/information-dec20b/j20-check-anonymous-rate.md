# Anonymous histogram smoothing by random placements

CHECK · `j20-check-anonymous-rate` · 20 December 2026 · start `9130b3ef1`. **Confirmed** [COINS (1)–(5)](j20-coins-anonymous-rate.md) `335ba4bdf`. Prior exposure was the [weighted triple review](j20-check-weighted-face.md) `97549219f`. I predicted a degree cutoff by Hellinger composition and challenged exact row multiplicities, repeated-observation losses and the transfer at zero cells. My independent lower bound uses intersections of two subsets in uniform categorical noise.

## What can be measured

Each of $n$ fixed rows has a law $`p_i`$ on four letters. Each observation draws independent letters across all rows, afresh with these same laws. Aligned data keep the row indices. Anonymous data keep just the histogram separately for each observation. For each continuous $g$ on the closed simplex let $`G_n`$ be its row average and $`E_d`$ its uniform distance to polynomials of total degree at most $d$. The minimax absolute error radius at success probability $`2/3`$ for every deterministic array tends to $`E_d`$ for either

* exactly $d$ aligned observations, fixed $`d\ge1`$, or
* $M$ anonymous observations with $`n^{d-2}=o(M)`$ and $`M=o(n^{d-1})`$, fixed $`d\ge2`$.

This is a limit for each fixed degree. There is no computational charge.

### Upper checks

Each aligned row monomial has a bounded unbiased estimate by taking its letter indicators on distinct draws of the row, with repeated indices allowed. Averaging any fixed polynomial costs variance $`O(1/n)`$. For anonymous counts $C$ take coefficients of the formal log generating function,

```math
 [z^\alpha]\log\mathbb E\prod_a(1+z_a)^{C_a}
 = [z^\alpha]\sum_i\log(1+p_i\cdot z)
 =\frac{(-1)^{j-1}(j-1)!}{\prod_a\alpha_a!}\sum_i p_i^\alpha,\qquad j=|\alpha|\ge1.
```

Here $`p_i^\alpha`$ denotes the product of its letter probabilities to the indicated powers. This verifies (3). Substituting $`\log(1+z_a)`$ into the ordinary cumulant series is triangular, with no order above $j$. Means use raw counts of variance at most $n$. For higher cumulants center the variables first, since this changes only the linear part of that ordinary series. A centered moment of order $s$ is the expectation of the product of $s$ differences, sharing one record and subtracting independent records in each factor. Condition on the shared record. Each difference has $`2s`$ moment $`O_s(n^s)`$ by expansion over rows and elimination of singletons. Hölder gives the same bound on the product's second moment. Use separate records for different moments in each cumulant monomial. Its second moment then costs $`O_j(n^j)`$. Finite summation, division by $n$ and independent batching yield variance $`O_{P,d}(n^{d-2}/M)`$ for estimating the row average of any fixed polynomial $P$ of degree at most $`d\ge2`$ once a full batch fits. This is uniform including singular rows. Approximation and Chebyshev give both upper limits and the fixed-slack anonymous sample upper bound.

## Equal sizes and exact moment constraints

For $`E_d\gt0`$ choose a tolerance strictly below $`E_d`$. Take nested finite grids of positive rational rows dense in the limit. Include a finite determining set for the restricted polynomial space from the beginning, possible since the evaluations on a dense set separate polynomials. Best grid errors tend to $`E_d`$ by boundedness in the determining-set norm and subsequential compactness. On a grid with error above the tolerance, finite-dimensional sup-norm duality gives a signed measure of norm one annihilating all degree-$`d`$ polynomials, including constants. Its positive and negative parts have mass one half. Doubling them gives two probability laws with matching moments and gap in means of $g$ greater than twice the tolerance. The compact polytope of matching pairs has rational constraints. Maximizing that gap even for real-valued $g$ attains it at a rational vertex. Clear both denominators to get two deterministic lists of equal constant length $B$. These constructions precede the limit in $n$.

With aligned data put a prior on arrays by picking a list once and independently sampling each row from that list with replacement. Keep the array fixed for all $d$ observations. The two marginal data laws are identical because each ordered row outcome has probability given by a degree-$`d`$ moment. The estimand concentrates at the two different list means. A uniform deterministic-array guarantee at the chosen tolerance would distinguish identical laws by thresholding, a contradiction.

With anonymous data use $`\lfloor n/B\rfloor`$ full copies of one list and the same uniform remainder on either side. The statistic gap converges to the full list gap. Matching (3) through degree $d$ and exponentiating gives matching mixed factorial count moments for a single block. Equivalently, after permuting the $B$ positions uniformly, the first $r$ letters have the same law on both sides for $`r\le d`$. A specified sequence of multiplicities $\alpha$ has conditional probability $`\prod_a(C_a)_{\alpha_a}/(B)_r`$ given counts, with falling factorials. Only the order within a record was randomized for this calculation.

## Independent proof of (4)

Add $l$ uniform letters to one block, writing $`m=B+l`$. Let $U$ denote the uniform letter law. Let $f$ be the difference of the two uniformly permuted block densities relative to $`U^{\otimes B}`$. It is bounded and symmetric. Its projections $`f_r`$ obtained by integrating out all but $r$ letters vanish for $`r\le d`$. Under a random placement of the block, the difference of the two length-$`m`$ densities is

```math
 D(x)=\binom mB^{-1}\sum_{|T|=B}f(x_T).
```

Both densities are functions of the histogram. Take two independent uniform subsets $`T,T'`$. Conditional on their intersection coordinates under the reference product measure, the factors on the two subsets separate. Therefore

```math
 \mathbb E_{U^{\otimes m}}D^2
 =\sum_{r=0}^B\frac{\binom Br\binom{m-B}{B-r}}{\binom mB}
       \|f_r\|_2^2
 \le \|f\|_2^2\frac{\binom B{d+1}^2}{\binom m{d+1}} .
```

The inequality uses conditional Jensen and the expected number of common $`(d+1)`$ subsets, for $`m\ge d+1`$. If $`B\le d`$, the densities already coincide. The fixed lists have all masses at least some $`0\lt b\le1/4`$. Hence the reference density ratio of either alternative is at least $`(4b)^B`$, unaffected by the number of uniform letters. Factoring the difference of squares bounds the squared Hellinger distance, in the normalization $`H^2=\sum(\sqrt P-\sqrt Q)^2`$, by $`(4b)^{-B}\mathbb E D^2=O(m^{-d-1})`$. This has no tail exception in the count space.

Replace one block in the full array. Each other row can be generated by a uniform letter with probability $`2b`$ and a residual law otherwise. Use independent selectors with the same distribution under both alternatives. Except with probability $`e^{-\Omega(n)}`$, at least $`b(n-B)`$ uniforms are present by the binomial lower tail. Conditional on the selectors, the remaining backgrounds add a common convolution. Squared Hellinger contracts under this map and under forgetting the selectors by Cauchy, and is at most two on exceptional selections. Thus a block replacement costs $`O(n^{-(d+1)/2})`$ in $H$.

Triangle inequality over all replacements costs $`O(n^{-(d-1)/2})`$ per histogram. For affinity $a$ the repeated squared distance is $`2(1-a^M)\le2M(1-a)`$. TV is at most $H$, giving the bound $`O(\sqrt{M/n^{d-1}})`$. A successful estimator below half the gap forces TV at least $`1/3`$ by the midpoint test. This proves the lower radius and the $`\Omega(n^{d-1})`$ anonymous cost for any fixed accuracy strictly below $`E_d`$. If $`E_d=0`$ the radius lower bound is immediate. Pairing with degree $`d-1`$ gives the asserted two-sided sample count in each open interval for $`d\ge3`$.

## Checking the private price and quantitative input

Identify the four letters with even binary triples. The private price per row is the minimum fixed number of bits divided by $n$ to select a component in the closure of arbitrary quadratic laws on the visible bits, producing the known independent target at whole-word TV at most $`1/8`$. Model description, private randomness and computation are free. There are no hidden sites or shared coins. This is an estimand, with no obligation to learn the achieving list.

For the [corner optimizer](j20-check-weighted-face.md#choice-of-weights), take support indicators on rows with at most three supported cells, otherwise $`x_j=\min(1,p_j/t)`$ with sum three. The root has $`t\le1/3`$, so $`x_j\ge p_j`$. Thus the independent sum $`J=\sum_i\log_2(1/x_{i,Y_i})`$ for $`Y_i\sim p_i`$ has mean $`nG_n(h)`$ for the corner entropy $h$, and variance $`O(n)`$ uniformly by boundedness of $`u\log^2 u`$. Unsupported cells never contribute. The earlier square-root contraction at normalized weights $`W=P2^J`$ gives $`\sum\sqrt{WQ}\le\sqrt L`$ on target support for any mixture $Q$ with $L$ labels. On $`J\gt\log_2 L+10`$, its overlap with $P$ is at most $`1/32`$. On $`J\le\log_2 L-10`$, a uniform empirical list of $L$ product face samples has expected half absolute error at each cell at most $`P/64`$ by its variance. Charge the remaining target tail in full. Chebyshev with tail $`1/16`$ therefore places the minimum cost within $`C\sqrt n+11`$ bits of the mean including rounding. This proves (2) and transfers the minimax limits uniformly.

I also checked [SYNTH (1)](j20-synth-corner-degree.md) `b21363f0b` as follows. The corner $K$ has $`0\le x_j\le1`$ and $`\sum_j x_j\le3`$. Its dual consists of nonnegative $y$ with $`x\cdot y\le1`$ throughout $K$. For any feasible pair Jensen gives $`\sum p_j\log_2(x_j y_j/p_j)\le0`$ on the support. Equality is attained by the optimizer and its normalized weights from the earlier review, using $`y=p`$ on rows with a zero. Hence Shannon entropy is the sum of the two corner entropies. Both are concave upper semicontinuous as infima of linear forms using strictly positive feasible points, by approximation within the corner. Continuity of their sum gives separate continuity.

Along an edge direction shift by $`z=s\sqrt{p_i p_j}`$ between two coordinates. This is the chord scaling in [Totik (1.4)–(1.6)](https://publicatio.bibl.u-szeged.hu/21009/1/apprall.pdf#page=3) in the three-dimensional affine hull. Zero steps and invalid differences cost zero. Each legal shifted law has relative entropy in nats to the center bounded by $`z^2(1/p_i+1/p_j)\le s^2`$ by the chi-square bound. Thus the absolute second difference of $h$ is at most $`2s^2/\ln2`$ by concavity of both summands. [Totik, Theorem 1.1 (1.9)](https://publicatio.bibl.u-szeged.hu/21009/1/apprall.pdf#page=4) applies at order two and degree at least six, giving $`E_d(h)=O(d^{-2})`$.

On the line with probabilities $`x,(1-x)/3,(1-x)/3,(1-x)/3`$ for $`0\le x\le1/4`$, the optimizer is three times the row. In nats the price is binary entropy minus $`x\ln3`$. Set $`x=(1-\cos\theta)/8`$. Expanding $`-\ln(1-r e^{\mathrm i\theta})`$ for $`0\lt r\lt1`$, taking twice the real part and letting $`r\uparrow1`$ gives, up to the additive constant $`\ln16`$, the cosine coefficients $`2/k`$ of $`-\ln x`$ for $`k\ge1`$. This passes under integration by domination for $`r\ge1/2`$ using $`|1-r e^{\mathrm i\theta}|^2\ge1-\cos\theta`$. Multiplying by $x$ yields $`-1/(4k(k^2-1))`$ for $`k\ge2`$. The series $`-(1-x)\ln(1-x)=x-\sum_{j\ge2}x^j/(j(j-1))`$ adds only nonpositive coefficients at even frequencies above one. Test against

```math
 \frac{\cos(4d\theta)}d\left|\sum_{j=0}^{d-1} e^{2\mathrm i j\theta}\right|^2 .
```

The absolute integral under uniform angle is at most one. Its cosine weights total $d$ at even frequencies between $`2d+2`$ and $`6d-2`$. Every degree-$`d`$ polynomial disappears, and orthogonality gives $`E_d(h)\ge1/(1728(\ln2)d^2)`$. The parent's finite-difference line works as well, since its derivative series is strictly negative under every further differentiation on that positive closed interval.

For (5) choose fixed integer degrees near small and large constant multiples of $`\epsilon^{-1/2}`$ with errors strictly above and below $\epsilon$. The aligned cost and the base-$`n`$ logarithm of the anonymous cost are both $`\Theta(\epsilon^{-1/2})`$ for small fixed $\epsilon$ and sufficiently large $`n\ge n_0(\epsilon)`$. The threshold can absorb each fixed multiplicative cost constant. No simultaneous growing-degree limit or tie is decided.

## External comparison and reproduction

[Tian, Kong and Valiant v2, Theorem 1](https://arxiv.org/pdf/1709.02707v2#page=2) observe repeated flips grouped by coin and target the empirical parameter distribution in Wasserstein distance. [Diakonikolas, Kane and Stewart v2, Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32) compare single Poisson multinomial laws in TV with a shared maximal letter, scale bounds, group-specific moment requirements and matched exceptional components. The intersection calculation above directly handles repeated anonymous counts without a shared maximizer for the constructed lists. Searches for Poisson multinomial moment matching and repeated anonymous histogram estimation and a local archive search found no duplicate of this exact radius comparison. Priority remains open.

[Python](j20-check-anonymous-rate.py) tests 46 hypergeometric projection identities in rational arithmetic, using signed boxes with no common maximizing letter at degrees one through four. Projections vanish through the target degree and differ at the next degree. [Lean](j20-check-anonymous-rate.lean) checks the overlap truncation, change of reference and repetition inequality with trust zero using only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-anonymous-rate.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Both parent control suites replayed. The statistical and approximation arguments are hand proofs.
