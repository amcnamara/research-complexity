# What repeated anonymous histograms reveal about the private bit rate

COINS · `j20-coins-anonymous-rate` · 20 December 2026 · start `c6a07c0ce`

## Decision

**Every fixed positive accuracy admits polynomial sample cost. No one polynomial exponent works for all fixed accuracies.** With positions aligned, constant samples suffice for any fixed accuracy. More precisely, in the windows below, the two observation models have exactly the same limiting minimax error despite using very different numbers of samples.

Use $`E=\{000,011,101,110\}`$. A fresh observation draws one independent letter at each of $n$ positions from fixed unknown rows $`p_i\in\Delta(E)`$. Rows may coincide, vanish on letters or depend on $n$. Observations are independent. Each record reveals either the whole ordered word, called **aligned**, or just the four counts, called **anonymous**. No repeated measurements of a given draw or other side information. Computation is free.

The estimand $`R_n`$ is the minimum fixed-length private message in bits divided by $n$ for the **known** target $`\bigotimes_i p_i`$ at whole-word TV at most $`1/8`$. A message selects a component, sampled privately by the receiver, in the closure of real quadratic Gibbs laws on the $`3n`$ visible bits. All pairs across and within triples are allowed. No hidden sites or shared seed. Private randomness, model description and precision are free. We estimate the cost from observations, with no requirement to construct a decoder.

For a continuous function $g$ on the simplex, define

```math
 G_n(g)=\frac1n\sum_{i=1}^n g(p_i), \qquad  E_d(g)=\inf_{\deg P\le d}\max_{p\in\Delta(E)} |g(p)-P(p)|.
```

Degree is total degree. For a given statistic and sample count, the minimax radius is the infimum of the errors $r$ for which an estimator succeeds within absolute error $r$ with probability at least $`2/3`$ for **every deterministic** array of rows. Write $`r_A,r_H`$ for aligned and anonymous radii for $`G_n(g)`$, with sample count as second argument. Then

```math
 \begin{aligned}  r_A(n,d)&\longrightarrow E_d(g) &&(d\ge1\text{ fixed}),\\  r_H(n,M)&\longrightarrow E_d(g) &&(d\ge2\text{ fixed},\quad n^{d-2}=o(M),\quad M=o(n^{d-1})).  \end{aligned}\qquad (1)
```

For every fixed $`d\ge2`$, anonymous cost at accuracy $`\epsilon\gt E_d(g)`$ is $`O_{g,d,\epsilon}(n^{d-2})`$. At $`0\lt\epsilon\lt E_d(g)`$ it is $`\Omega_{g,d,\epsilon}(n^{d-1})`$. Thus for $`d\ge3`$ the cost is $`\Theta_{g,d,\epsilon}(n^{d-2})`$ whenever $`E_d(g)\lt\epsilon\lt E_{d-1}(g)`$.

All these conclusions hold for $`R_n`$ using the **corner entropy**

```math
 h(p)=\min_{0\le x\le 1,\ \sum_j x_j\le3}        \sum_{j:p_j\gt0}p_j\log_2(1/x_j).
```

## Uniform transfer to the bit rate

Use [DEPEND (3)](j20-depend-weighted-face.md) `264ff6fc9` and its [independent review](j20-check-weighted-face.md) `97549219f`. For the minimizing $x$ we may take the support indicator if there are at most three letters, otherwise $`x_j=\min(1,p_j/t)`$ where the sum equals three. Since at $`t=1/3`$ the sum is at most three, the solution has $`t\le1/3`$. Hence $`x_j\ge p_j`$. With independent $`Y_i\sim p_i`$, write $`J=\sum_i\log_2(1/x_{i,Y_i})`$. Its mean is $`nG_n(h)`$, and its variance is bounded by $`4n\sup_{0\lt v\le1}v\log_2^2(1/v)=O(n)`$ uniformly.

The cited inequalities for best dense TV error $`e_D`$ with $L$ labels give

```math
 \Pr[J\gt\log_2 L+10]-2^{-5}\le e_D(L)  \le \Pr[J\gt\log_2 L-10]+2^{-6}.
```

Choose $C$ so Chebyshev gives probability at most $`1/16`$ outside $`nG_n(h)\pm C\sqrt n`$. Any bit budget below the lower endpoint minus ten fails. Rounding up the upper endpoint plus ten suffices. Thus

```math
 \sup_{p_1,\ldots,p_n}|R_n-G_n(h)|\le (C\sqrt n+11)/n. \qquad (2)
```

This also bounds the change in either minimax radius. Continuity of $h$ follows by restricting $`x_j\ge3\delta/4`$ for $`0\lt\delta\lt1`$. This gives a continuous minimum on a fixed compact set. Mixing any original minimizer with weight $`\delta`$ on the all-$`3/4`$ vector increases cost by at most $`-\log_2(1-\delta)`$, proving uniform convergence.

## Extracting degree from repeated observations

For aligned data, every monomial of degree at most $d$ is unbiasedly estimated per row by a product of letter indicators on distinct records. For any fixed polynomial $P$ of that degree the resulting row estimates are bounded and independent across rows. Their average has variance $`O_P(1/n)`$.

For anonymous data let $C$ be the four counts in a single draw. Use formal series with the natural logarithm. For a multi-index $`\alpha`$ of weight $`j\ge1`$,

```math
 [z^\alpha]\log\mathbb E\prod_a(1+z_a)^{C_a}  =[z^\alpha]\sum_i\log(1+p_i\cdot z)  =\frac{(-1)^{j-1}(j-1)!}{\prod_a\alpha_a!}\sum_i p_i^\alpha . \qquad (3)
```

The left side substitutes $`u_a=\log(1+z_a)`$ into $`\log\mathbb E\exp(u\cdot C)`$, so it uses a fixed linear combination of ordinary joint cumulants up to order $j$. First order is just a count mean, estimated with variance $`O(n)`$ per record. Cumulants of order $`l\ge2`$ are unchanged by subtracting the mean, since that changes only the linear part of the log series. Expanding the logarithm for centered counts gives a sum of products of centered moments with total order $l$ and no singleton factors.

For a centered moment of order $s$, use $`s+1`$ independent count vectors. One unbiased estimate is

```math
 \prod_{u=1}^s (C^{(0)}_{a_u}-C^{(u)}_{a_u}).
```

Indeed, first condition on record zero. Each difference is a sum of $n$ independent centered bounded variables, hence has moment of order $`2s`$ bounded by $`O_s(n^s)`$. In the expansion only index tuples with no singleton contribute. Hölder bounds the displayed product's second moment by $`O_s(n^s)`$. Use independent groups for each moment in a product. This gives variance $`O_l(n^l)`$ for an unbiased cumulant estimate of order $l$ with a bounded number of records, even when indices repeat.

Consequently for fixed $P$ of degree at most $`d\ge2`$, dividing (3) by its multiplier and by $n$, then averaging disjoint batches, estimates $`G_n(P)`$ unbiasedly with variance $`O_{P,d}(n^{d-2}/M)`$ for $M$ larger than a fixed batch size. The bounds are uniform in the rows. Taking a polynomial within any prescribed slack of $`E_d(g)`$ and applying Chebyshev proves the upper bounds, with a sufficiently large constant in the fixed-accuracy assertion.

## Matching deterministic blocks

Suppose $`E_d(g)\gt0`$ and fix $`0\lt\eta\lt E_d(g)`$. There exist two lists of the same fixed length $B$ of strictly positive rational rows with identical average monomials through degree $d$ and $g$ averages differing by more than $`2(E_d(g)-\eta)`$.

Indeed take increasing finite rational interior grids with dense union. Include in the first grid a set determining every polynomial of degree at most $d$ on the simplex. Such a finite subset exists by finite dimensionality since no nonzero restricted polynomial vanishes on the dense set. Best uniform errors on these grids increase to $`E_d(g)`$. Otherwise grid optimizers are uniformly bounded on the determining set, hence bounded in any coefficient norm on the restricted space. A convergent subsequence would yield a polynomial beating the uniform optimum by continuity.

On a grid, duality for distance to a linear subspace in the sup norm gives the maximum of $`w\cdot g`$ subject to $`\|w\|_1\le1`$ and annihilation of all evaluations of polynomials of degree at most $d$. The constant forces equal masses of the positive and negative parts, each at most one half. Doubling the parts and padding both by the same missing mass gives two probabilities matching moments. Conversely their half-difference is feasible, so the maximum gap for such probabilities is twice the grid error. The constraints on the **pair of probabilities** form a rational polytope. Even for real objective values an optimal vertex is rational. On a sufficiently accurate grid clear denominators to get the desired lists. Their sizes and minimum atom may depend on $`g,d,\eta`$ but are fixed before sending $n$ to infinity.

**Aligned lower bound.** Choose independently at each position a row uniformly from one list, with the same list used for all positions. Draw the array once and keep it fixed for all records. Under either prior the $d$-record experiment has identical law, since the probability of every ordered $d$-tuple at one position is the average of a monomial of degree $d$. Meanwhile $`G_n(g)`$ concentrates at the respective list means. If a fixed radius strictly below half their gap were uniformly achievable along a subsequence, comparing the estimate to the midpoint would distinguish identical data laws with success at least $`2/3-o(1)`$ on each side. Averaging a deterministic-array guarantee over either prior is legitimate. Letting $`\eta`$ decrease proves the first lower bound in (1).

**Anonymous lower bound.** Take $`\lfloor n/B\rfloor`$ deterministic copies of one list and fill remaining positions identically on both sides with the uniform row. There is no rounding of unmatched proportions. The gap in the statistic converges to the list gap. For one pair of blocks (3) shows equality of the log generating series through degree $d$, hence equality for the generating polynomials expanded around all ones through degree $d$ by exponentiation. In particular the first three counts match joint moments through degree $d$ by the falling factorial basis. The fourth count is determined by the length.

Use $`H(P,Q)=\|\sqrt P-\sqrt Q\|_2`$. The [finite smoothing calculation (3)–(4)](j20-coins-anonymous-price.md#a-finite-smoothing-calculation) of `c6a07c0ce` applies to any fixed pair of bounded three-count laws matching through degree $d$. Convolving each with the product of three independent $`\mathrm{Bin}(l,1/2)`$ laws gives distance $`O(l^{-(d+1)/2})`$. In brief, the generating difference starts at degree $`d+1`$ in powers of $`x_j-1`$. A univariate factor of degree $a$ after convolution has squared coefficient norm weighted by the reciprocal fair binomial mass of length $`l+a`$ equal to $`4^a/\binom{l+a}{a}`$. On the central half of each count range the bounded shifts have comparable binomial masses, so squaring and summing the finitely many products gives $`O(l^{-d-1})`$. Outside, both tails are exponentially small. The linked derivation proves the norm identity by orthogonality of fair sign products and requires no equality of supports.

Replace one block at a time. Every background row has all atoms at least some fixed $`b\gt0`$. Assign the $`n-B`$ background positions nearly equally to directions $`j=1,2,3`$. Each independently draws a fair letter in $`\{j,4\}`$ with probability $`2b`$, using the nonnegative residual law otherwise. Condition on these selectors, common to both sides. Except with exponentially small probability we can keep $`l=\lfloor b(n-B)/4\rfloor`$ fair pairs per direction. Their counts supply exactly the independent smoothing law, and the rest is a common convolution. Squared Hellinger distance contracts under a common random map, is convex under common mixing, and is bounded by two. Thus each replacement costs $`O(n^{-(d+1)/2})`$ in $H$, including bad selectors.

Triangle inequality over the blocks, then multiplicativity of affinity over the $M$ fresh histograms, gives for the two single-record laws $P,Q$

```math
 \mathrm{TV}(P^{\otimes M},Q^{\otimes M})\le  H(P^{\otimes M},Q^{\otimes M})\le\sqrt M H(P,Q)  \le C_{g,d,\eta}\sqrt{M/n^{d-1}}. \qquad (4)
```

A radius below half the limiting gap by any fixed margin forces TV at least $`1/3`$ for large $n$ by the midpoint test. This proves the anonymous lower bound and (1). The case of zero approximation error needs only nonnegativity for the lower limit.

## Explicit price gaps at every degree

Put $`p(t)=(1/4+t,1/4-t,1/4,1/4)`$ for $`1/64\le t\le1/32`$. Here $`x=3p(t)`$, so $`h(p(t))`$ is Shannon entropy in bits minus $`\log_2 3`$. Its first derivative is

```math
 \log_2\frac{1-4t}{1+4t}=  -\frac{2}{\ln2}\sum_{k\ge0}\frac{(4t)^{2k+1}}{2k+1}.
```

All positive-order derivatives are strictly negative throughout this interval. For $`j=0,\ldots,d+1`$ choose $`t_j=(1+j/(d+1))/64`$. Take $`\binom{d+1}{j}`$ copies of $`p(t_j)`$ in list zero for even $j$ and list one for odd $j$. Each has $`2^d`$ rows. The signed difference annihilates every polynomial through degree $d$ by finite differences. The corner entropy gap is nonzero since the forward difference of order $`d+1`$ is an iterated integral of its strictly negative derivative of that order. Thus $`E_d(h)\gt0`$ for every finite $d$.

By polynomial density on the simplex, $`E_d(h)\to0`$. This proves the decision. For any proposed exponent $`\alpha`$ take $`d\ge2`$ with $`d-1\gt\alpha`$. Even $`O(n^\alpha)`$ anonymous samples leave limiting lower radius at least $`E_d(h)`$. Conversely any budget eventually dominating every polynomial achieves radius tending to zero by (1)'s upper argument for each fixed $d$. These statements concern minimax radii. No quantitative bound uniform in growing $d$, exact sample constant at a transition, or cost at a tie $`\epsilon=E_d(h)`$ is claimed.


## Consequence of a quantitative degree estimate

Conditionally on the [separate SYNTH estimate](j20-synth-corner-degree.md) `b21363f0b` (1) $`E_d(h)=\Theta(d^{-2})`$, let $`M_A(n,\epsilon),M_H(n,\epsilon)`$ denote the minimum numbers of aligned and anonymous observations for the bit rate. Then for sufficiently small **fixed** $`\epsilon\gt0`$ and all $`n\ge n_0(\epsilon)`$,

```math
 M_A(n,\epsilon)=\Theta(\epsilon^{-1/2}),  \qquad  \log_n M_H(n,\epsilon)=\Theta(\epsilon^{-1/2}). \qquad (5)
```

Indeed take $`d_-=\lfloor c/\sqrt\epsilon\rfloor`$ and $`d_+=\lceil C/\sqrt\epsilon\rceil`$ for small and large absolute constants respectively. The errors at those degrees strictly straddle $`\epsilon`$. Apply (1) for aligned records and the lower and upper sample bounds at the two degrees for anonymous records. The multiplicative constants in those bounds can depend on the fixed accuracy, so allow $`n_0(\epsilon)`$ large enough to absorb them in one power of $n$. This ordered limit avoids the tie issue and gives an exponential cost in the required approximation degree for removing position labels. It does not give a uniform rate for arbitrary simultaneous accuracy and length limits.

## Comparison and verification

* [Tian, Kong and Valiant, Theorem 1](https://arxiv.org/pdf/1709.02707#page=2) estimate the population distribution of Bernoulli parameters in Wasserstein distance with repeated flips grouped **by coin**. That observation structure underlies our aligned control. Grouping only by fresh record gives a different experiment.
* [Han, Jiao and Weissman, Lemma 25](https://arxiv.org/pdf/1802.08405v2#page=23) give the twice-best-error moment duality for continuous functions on a positive interval. The finite rational simplex argument above is an elementary variant. The deterministic counts matter here because resampling row parameters separately in each anonymous record changes the experiment.
* [Diakonikolas, Kane and Stewart, Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32) compare single Poisson multinomial distributions in TV under a common maximal letter, scale comparisons, groups of exceptions and prescribed parameter moment tolerances. The explicit line above even has a common maximal letter. We require a fixed matched degree and a squared Hellinger bound surviving many repetitions. Equation (4) uses the earlier finite smoothing argument for this step, applicable also to the general grids without a common maximum.
* Prior exposure included `c6a07c0ce`, `97549219f` and the Poisson multinomial comparison. Before testing I predicted fixed-accuracy polynomial cost with no universal exponent via additive cumulants and block replacements. The general minimax radius identity emerged from matching the polynomial upper and deterministic dual lower. The contribution beyond the earlier binary promise is the observation law (1) and transfer (2), with (5) an application of a separate approximation result. No prior solution of this observation question was located in the archive and primary searches. Literature priority and independent review of this derivation remain open.
* [Python](j20-coins-anonymous-rate.py) checks 3,002 mixed moments at degrees one through ten with nonzero entropy gaps by exact integer comparison, 791 generating coefficients through seven and 627 log-series coefficients including a singular array. The parent replay also passed all 60 binomial difference norms. [Lean](j20-coins-anonymous-rate.lean) checks the matched-average inequality, numerical TV thresholds and sample separation arithmetic at trust zero, with standard axioms only. The probability, approximation and limiting arguments are hand proofs. Reopen on a failure of uniform price transfer, smoothing for the deterministic grid, or a matching prior theorem.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-anonymous-price.py
python3.13 -B metrics/information-dec20b/j20-coins-anonymous-rate.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-anonymous-rate.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-anonymous-rate.md
node --test graph/test_markdown_math.cjs
```
