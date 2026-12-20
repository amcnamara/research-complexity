# Learning an unknown block count costs more memory than storing it

**VALUE · j20-value-hidden-count · 20 December 2026 · starting `a2d8fe80e`.** The unknown-weight family has a tight sample bound, a tight one-pass memory obstruction, and an obstruction to statistical query learning even with batches. This extends the known hard level and Gaussian penalty at [`7e39ab5c8`](j20-collective-learning.md), checked at [`4f1152f10`](j20-check-learning.md). The time for an unrestricted offline algorithm remains open.

## Model and bounds

Fix $`d\ge2`$. Partition $`dn`$ labeled bits into $n$ disjoint blocks of size $d$. Let $`K_P`$ count all-one blocks of partition $P$. Choose any law of this count, then a uniform word conditional on it. Both $P$ and the law are unknown. Each sample reveals an independent full word, **without** its count. Learn a distribution within whole-word TV $`\epsilon`$ with probability at least $`1-\delta`$. An improper output is allowed in the lower bounds, provided its distribution is determined by the learned representation. A sampler with fresh private coins is such an output.

- For $`0\lt\epsilon\le1/16`$, $`0\lt\delta\le1/4`$, the optimal number of words is

```math
\Theta_d\left(\frac{n\log n+\log(1/\delta)}{\epsilon^2}\right). \qquad (1)
```

- At fixed such accuracy and confidence a one-pass learner with polynomially many samples needs $`\Omega_d(n^2\log n)`$ bits of memory, even allowing unbounded computation between samples. This is attainable by retaining the words and exhaustive search. More precisely there are positive constants $`c_d,c'_d`$ such that using fewer than $`c_d n^2\log n`$ bits requires more than $`2^{c'_d n}`$ samples.
- Bounded statistical queries at inverse polynomial tolerance require $`\exp(\Omega_d(n\log n))`$ queries. Each query can already concern a batch of $`c_d n\log n/\epsilon^2`$ fresh words, for a sufficiently small constant.
- At fixed accuracy the stored output costs $`\Theta_d(n\log n)`$ bits in the worst case. The hard family even has a **known common count law** with strictly positive probabilities. It agrees exactly with uniform on every set of at most $`\kappa_d n`$ bits for some positive constant.

All bounds are for sufficiently large $n$. The algorithm uses exponential time. One-pass memory charges the state kept between samples, including any retained data available when deciding the output. There is no read-only copy of prior samples or free external output tape to retain training data. A batch statistical query returns an adversarially accurate expectation of a chosen function in $`[-1,1]`$, not the batch itself. No computational hardness assumption is made.

## Upper bound by ordering count densities

The number of words of count $k$ is $`N_k=\binom nk(2^d-1)^{n-k}`$. A model with count masses $`p_k`$ assigns each word the point mass $`p_k/N_k`$ at its count. Build a family of comparison events as follows. Take any two partitions and totally order the combined list of their $`2(n+1)`$ count labels. Use the words where the first partition's label is ranked above the second's. Include all subsets of counts for every partition. The number of events is at most $`\exp(O_d(n\log n))`$. Any strict point-mass comparison of two models occurs, by sorting the masses with the second list above the first at ties.

For each proposed partition take the empirical count histogram and make it uniform on each level. Choose the candidate minimizing maximum absolute discrepancy to the empirical sample law on these events. This is the minimum-distance method, compare [Devroye and Lugosi 2001, Theorem 6.4](https://luc.devroye.org/LucDevroye%2BGaborLugosi-CombinatorialMethodsInDensityEstimation-2001.pdf#page=42).

If all event frequencies are within $t$ of truth, the true partition's candidate is within TV $t$ since its count histogram is. Thus the selected discrepancy is at most $`2t`$ and using its comparison event against truth gives TV at most $`3t`$. Hoeffding and a union bound at $`t=\epsilon/3`$ give (1)'s upper bound. The same samples are used throughout.

Enumerate partitions, event orders and words sequentially, computing event probabilities by adding the candidate mass at each word. For $m$ samples, integer denominators dividing $`m\prod_k N_k`$ have bit length $`O_d(n^2+\log m)`$. The bit cost is at most $`\exp(O_d(n\log n))\,\mathrm{poly}(m)`$. Retaining the input and a bounded number of loop descriptions, counters and current histograms takes $`O_d(m n+n^2+n\log(m+1))`$ bits. The selected model needs $`O_d(n\log n+n\log(m+1))`$ bits. This is the stated upper bound at constant accuracy and confidence.

## A hidden family with exact low-order agreement

Write $U$ for uniform on all words. Give each block a known prefix of $`d-1`$ distinct bits and assign the remaining $n$ bits $`Y_j`$ by a hidden permutation $`\sigma`$. Write $`W_i`$ for the indicator of an all-one prefix, $`B_i=W_i Y_{\sigma(i)}`$, $`q=2^{-d}`$ and

```math
f_\sigma=(-1)^{K_\sigma}=\prod_i (1-2 B_i).
```

Even revealing the prefix grouping and the pool of unassigned bits is allowed in all lower bounds.

### A large separated collection

Greedily retain permutations differing at $`\ge n/2`$ positions. A Hamming ball of radius below $`n/2`$ contains at most $`(n+1)n^{n/2}`$ permutations by choosing and permuting moved sites. Hence we can retain $`N=2^h`$ permutations with $`h=\Theta(n\log n)`$, rounding down to a power of two.

Under $U$ let $`a=2^{1-d}`$. Given the prefix indicators, the mean of $`f_\sigma f_\tau`$ over the independent last bits vanishes unless the indicators are constant on each cycle of $`\tau^{-1}\sigma`$, when the product is one. Consequently, for distinct retained permutations,

```math
\mathbb E_U f_\sigma f_\tau
=\prod_{\text{cycles }C}\left(a^{|C|}+(1-a)^{|C|}\right)
\le (1-a)^{n/4}. \qquad (2)
```

Indeed each factor is at most $`(1-a)^{|C|-1}`$, and the nontrivial cycles move at least half the sites.

### Remove every low-order moment exactly

Expand $`f_\sigma=\prod_i(r-2(B_i-q))`$ with $`r=1-2q\in(0,1)`$. Put in $`g_\sigma`$ the terms containing at most $`m_0=\lfloor\kappa n\rfloor`$ centered factors. This is a function of the count alone, the same function for every partition. With $`\kappa\in(0,1/2)`$ sufficiently small depending on $d$,

```math
\|g_\sigma\|_\infty\le r^{n-m_0} 2^{m_0}
  \sum_{j\le m_0}\binom nj
\le r^{n-m_0}2^{m_0+n h_2(\kappa)}
\le 2^{-\Omega_d(n)}, \qquad (3)
```

where $`h_2`$ is binary entropy. The exponent per site tends to $`\log_2 r\lt0`$ as $`\kappa`$ decreases to zero. Let $`v_\sigma=f_\sigma-g_\sigma`$. Each retained term in $`v_\sigma`$ has a centered factor outside any prescribed set of at most $`m_0`$ observed bits. Thus its conditional expectation given those bits is zero, even for a prescribed set of $`m_0`$ **whole blocks**. The whole-block statement uses the true partition.

Use the probability densities relative to $U$

```math
p_\sigma=1+\alpha v_\sigma,\qquad \alpha=8\epsilon\le1/2 . \qquad (4)
```

These lie between $`1/4`$ and $2$ for large $n$. They have mass one, are uniform within each count, and agree exactly with uniform on all stated marginals. The agreement extends to any adaptive reading of this many distinct bits on one word, since each transcript specifies a cylinder. The correction also gives a known count law of polynomial bit description at fixed rational $`\alpha`$, by expanding the elementary products with $`k`$ ones and $`n-k`$ zeros.

By (2)–(3), with $`\zeta=2^{-\Omega_d(n)}`$ enlarged as necessary,

```math
\begin{aligned}
|\mathbb E_U v_\sigma v_\tau|&\le\zeta\quad(\sigma\ne\tau),\\[0pt]
\mathrm{TV}(p_\sigma U,p_\tau U)
&\ge\frac\alpha2(1-\mathbb E_U f_\sigma f_\tau-2\|g_\sigma\|_\infty)\gt2\epsilon .
\end{aligned}
```

The second line uses $`|f_\sigma-f_\tau|=1-f_\sigma f_\tau`$. Thus any successful approximation identifies its permutation uniquely among the retained set. This alone requires $h$ bits up to an additive constant at fixed confidence, even for randomized training with averaged success, by counting distinct outputs conditional on independent coins.

## Sample lower bound

For uniform hidden permutation in the retained set, one word gives at most $`\max_\sigma D(p_\sigma U\Vert U)=O(\alpha^2)`$ bits by the chi-square bound. For a sample use the product uniform reference. The total information is at most this times the sample size. [Fano's inequality, Scarlett and Cevher v3, Theorem 1](https://arxiv.org/pdf/1901.00555v3#page=9) requires at least $`(1-\delta)h-1`$ bits for identification. Also each pairwise divergence is $`O(\alpha^2)`$ by the density lower bound and chi-square. Testing two of the models, the event of selecting the first has probabilities at least $`1-\delta`$ and at most $`\delta`$ respectively. Data processing needs divergence at least $`(1-\delta)\log_2(1/\delta)-1`$. This proves the lower side of (1).

## Why a short streaming representation of the training data fails

We apply [Garg, Raz and Tal v1, Definition 2.1 and Theorem 1](https://arxiv.org/pdf/1708.02639v1#page=8) to the sign matrix with rows $z$ indexed by full uniform words and columns indexed by the retained permutations, with entries $`f_\sigma(z)`$. This result concerns a learner seeing a stream of independent **uniform rows with their signs** for one fixed uniform unknown column. Two transfers are needed. The matrix must meet their normalized condition with different row and column parameters, and the input to the desired distribution learner must be simulated without knowing the column.

Take a nonnegative vector on columns with normalized $`L^2/L^1`$ ratio at most $`2^\ell`$, $`\ell=\lfloor h/4\rfloor`$. Divide by its sum to form probability weights $w$. Then $`\sum w_\sigma^2\le2^{2\ell-h}`$. By (2),

```math
\mathbb E_{z\sim U}\left(\sum_\sigma w_\sigma f_\sigma(z)\right)^2
\le 2^{2\ell-h}+(1-a)^{n/4}\le 2^{-b n}
```

for some $`b=b_d\gt0`$. Markov gives absolute weighted bias below $`2^{-r'}`$ except on a fraction at most $`2^{-k'}`$ of rows for $`k'=r'=\lfloor bn/4\rfloor`$. This is exactly their condition using $`\ell'=\ell`$. In their theorem take $`c=1/10`$ and $`\gamma=1/2`$, so $`3c/2\lt\gamma^2\lt1`$. Their length exponent

```math
r_*=\min\{r'/2,(1-\gamma)k'/2,(1-\gamma)\ell'/2-1\}
```

is $`\Omega_d(n)`$. A branching program with length at most $`2^{r_*}`$ and width at most $`2^{c k'\ell'}`$ has only $`O(2^{-r_*})`$ success at identifying the column. Their width exponent has order $`n^2\log n`$ here.

Given each labeled row, retain it independently with probability

```math
\frac{1+\alpha(f_\sigma(z)-r^n)}{2}.
```

This uses only the supplied sign, has mean one half, and is in the unit interval for large $n$. Accepted rows are iid with the corresponding numerator density. They have TV distance at most $`\alpha(\|g_\sigma\|_\infty+r^n)/2`$ per draw from (4). In particular we never have to evaluate the hidden low-order correction.

If a learner uses $m$ complete iid words, run it on the first $m$ accepted rows from $`8(m+n)`$ trials. Underflow has exponentially small probability by a binomial bound, and conditional on enough accepts the first $m$ accepted words have their iid law. For $`m\le2^{c'_d n}`$ with sufficiently small $`c'_d\gt0`$, both the total simulation TV and the underflow probability vanish and the trial count is below $`2^{r_*}`$. A terminal state can be labeled by the unique nearby permutation if it exists, with any fallback. This labeling does not need an efficient distance algorithm.

With $S$ memory bits at word boundaries, transitions on full words can be arbitrary. The simulated program needs width at most $`2^S(m+1)`$ by recording the number accepted up to $m$. Fix independent randomness by averaging over its tapes or deterministic transition tables. Thus success at least $`1-\delta-o(1)`$ contradicts the theorem unless $`S=\Omega_d(n^2\log n)`$. This applies to the actual stream of whole words, even with unbounded processing time inside a transition. It places no restriction on a learner that can revisit previously stored input for free.

## A different obstruction for bounded expectations

Consider an oracle on $t$ fresh words per query, returning the expectation of any chosen bounded function up to additive error $`\tau`$. Each query can be adaptive. Smaller batches can be padded. For

```math
t\le c_0 h/\alpha^2
```

and sufficiently small absolute $`c_0\gt0`$, put $`L_\sigma=p_\sigma^{\otimes t}-1`$ relative to $`U^{\otimes t}`$. Direct multiplication gives

```math
\langle L_\sigma,L_\rho\rangle
=(1+\alpha^2\mathbb E_U v_\sigma v_\rho)^t-1 .
```

Diagonal entries are at most $`2^{h/4}`$ using $`\|v_\sigma\|_\infty\le2`$. For distinct columns the absolute inner product is at most $`\exp(t\alpha^2\zeta)-1=2^{-\Omega_d(n)}`$, denoted by the upper bound $`\lambda`$.

On one query with values in the unit interval or in $`[-1,1]`$, take the set of columns for which the true answer exceeds the uniform answer by more than $`\tau`$. If its size is $u\gt0$, Cauchy–Schwarz on the average of the corresponding $L$ vectors gives

```math
\tau^2\le 2^{h/4}/u+\lambda .
```

The other sign costs the same. Take $`\tau\ge2^{-c''_d n}`$ for sufficiently small $`c''_d\gt0`$ so that $`\lambda\le\tau^2/2`$. At most $`4\cdot 2^{h/4}/\tau^2`$ columns invalidate returning the uniform answer. Follow the all-uniform transcript, fixing any coins, and union bound over queries. Outside the exceptional columns the transcript is legal and one output can succeed on at most one column. This proves the stated query lower bound after averaging coins, since the adversary can respond with the uniform expectation whenever it is legal and truth otherwise. The direct Gram argument only charges the expectation interface. It does not apply to an offline computation on a realized batch.

## Checks and scope

[Python](j20-value-hidden-count.py) checks 156 exact cycle identities and bounds, 562 vanishing moments after correction and 40 empirical tournament comparisons on small finite laws. These controls test algebra, not the asymptotic constants. [Lean](j20-value-hidden-count.lean) proves the weighted Gram estimate underlying both lower bounds and the scalar tournament comparison, using the project toolchain at trust zero. Both declarations use only `propext`, `Classical.choice` and `Quot.sound`. The external theorem, reductions and asymptotics are hand applications with independent review and priority open.

The hidden family used here is an example for learning. No visible mixture lower bound for its alternating weights is inferred from training memory. Its full count is not an observable label. In particular these results neither dispute [the hard-level polynomial learner](j20-check-learning.md) nor bound unrestricted offline running time. The latter question requires access beyond low-order statistics, short-memory streaming and the statistical query oracle.
