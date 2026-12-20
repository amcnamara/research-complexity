# Sublinear records suffice with a fresh public partition

COINS · `j20-coins-public-pools` · 20 December 2026 · start `1f92ee753`

**Yes.** A signed count and four independent batches give an $`O(n^{3/4})`$ upper bound. We stop at sublinear sufficiency. The optimal number of records is undetermined.

## What is observed and what is priced

Fix unknown deterministic probabilities $`p_{ia}`$ for $n$ rows and four letters $`a\in E=\{000,011,101,110\}`$. Each record draws a new word of independent letters $`Y_i\sim p_i`$ and, independently, a new vector of iid fair signs $`s_i`$. The observer gets the indexed signs and the four counts in each sign pool. Indices are consistent across sign vectors. There are no individual letter observations. No choice of partitions or reuse of a word is needed. Cost counts records, with $n$ public membership bits per record supplied by the experiment. Computation is free. Probability of success includes both the signs and the fresh draws, uniformly over fixed arrays.

The [promise of `c6a07c0ce`](j20-coins-anonymous-price.md#why-this-is-a-price-decision) here has two cases.

* **Low.** Every row misses a letter.
* **High.** At least $`\lceil n/2\rceil`$ rows are uniform. Other rows are arbitrary.

The task is to decide which price holds with probability at least $`2/3`$. When the law is known, private fixed-length bits select a component in the closure of real quadratic Gibbs laws on all $`3n`$ visible bits. Arbitrary pairs, private coins, precision and descriptions are allowed. No hidden sites or shared randomness in this representation. Low needs one component exactly. High requires at least $`(7/8)^2(4/3)^{\lceil n/2\rceil}`$ components at TV at most $`1/8`$ on the full word by the cited affinity bound. The public partitions are observation data only.

## Estimator and covariance

Write $`q_i=\prod_{a\in E}p_{ia}`$ and $`Q=n^{-1}\sum_i q_i`$. Low gives $`Q=0`$ and high gives $`Q\ge1/512`$. Split $`4m`$ fresh records into four batches of size $m$, one per letter. In the batch for $a$ set

```math
 D=\sum_k s_k\,\mathbf1\{Y_k=a\},\qquad U_i=s_iD.
```

The two reported counts for letter $a$ give $D$ by subtraction. The public signs give all $`U_i`$. Sign cancellation shows

```math
 \mathbb E U_i=p_{ia},\qquad  \mathbb E U_i^2=\sum_k p_{ka}\le n,\qquad  \mathbb E U_iU_j=2p_{ia}p_{ja}\quad(i\ne j). \qquad (1)
```

Indeed in $`s_i s_jD^2`$ at different indices, only ordered pairs $`(i,j),(j,i)`$ survive the sign average. The letters at those two positions are independent. This step uses the joint signs, beyond pointwise unbiasedness.

Let $`V_{ia}`$ average $`U_i`$ over its batch. There are $m$ coincident and $`m(m-1)`$ distinct ordered record pairs in a product of averages. Consequently

```math
 \mathbb E V_{ia}^2\le 1+n/m,\qquad  \mathbb E V_{ia}V_{ja}=(1+1/m)p_{ia}p_{ja}\quad(i\ne j).
```

Form $`W_i=\prod_a V_{ia}`$ without clipping even if some factors lie outside the probability range. Independence between batches gives $`\mathbb E W_i=q_i`$ and

```math
 \mathbb E W_i^2\le(1+n/m)^4,\qquad  \mathrm{Cov}(W_i,W_j)=((1+1/m)^4-1)q_iq_j\quad(i\ne j).
```

Thus $`T=n^{-1}\sum_i W_i`$ has mean $Q$ and

```math
 \mathrm{Var}(T)\le\frac{(1+n/m)^4}{n}        +((1+1/m)^4-1)Q^2. \qquad (2)
```

For $`m=\lceil128 n^{3/4}\rceil`$, the first term tends to $`128^{-4}`$ and the second to zero uniformly since $`Q\le1`$. Decide high when $`T\ge1/1024`$. Chebyshev bounds the worst error by $`1024^2`$ times (2), eventually less than $`1/3`$. For bounded smaller lengths the right side of (2) is loose. At each such fixed length, the batch averages converge uniformly in probability to their bounded means by (1), Chebyshev and a union bound, so increasing the finite budget there suffices.

## Challenge and comparison

On the [matched blocks](j20-coins-anonymous-price.md#matched-finite-blocks) of length 112, the two arrays have identical average polynomials through degree three. Low has four singleton and 108 three-letter rows. High has 48 two-letter and 64 four-letter rows. Use each support of a given size equally often and equal probabilities within it. The estimates have respective means zero and $`1/448`$, unchanged if the rows are secretly permuted once. Repetition and arbitrary common permutations cannot defeat the uniform bound. More generally any prior supported on fixed promised arrays inherits the guarantee by averaging. The public signs supply repeated projections of the same indexed probabilities even though the realized letters change every time.

For this promise fully anonymous records require $`\Theta(n^2)`$ by [the earlier comparison (1)](j20-coins-anonymous-price.md), whereas four aligned records suffice eventually. With fresh **hidden** partitions, conditional on the aggregate histogram, the split for each letter is an independent fair binomial with its count as size. Hiding memberships would therefore leave exactly the anonymous experiment. A [panel of depth greater than one](j20-coins-panel-rate.md) supplies within-site alignment of multiple letters in each record, which is unavailable here.

[Scarlett and Cevher, Sections 1.1 and 2.1, Theorem 1](https://arxiv.org/pdf/1710.06766#page=4) price exact recovery of a single fixed label vector sampled uniformly subject to specified proportions in the noiseless pooled data model. The present letters are redrawn at each measurement and the objective is a binary decision on the underlying row laws. Their recovery threshold does not settle this problem. The single-record statistic is the one-column CountSketch point query described in [Larsen, Pagh and Tětek, Sections 1.1–1.2](https://cs.au.dk/~larsen/papers/CountSketchMedian3.pdf#page=2) applied to a random indicator vector. The extra calculation is the cross-coordinate moment in (1) for fully independent signs and the independent batch product in (2). Treat this as a short application of the sketch method. No direct pooled stochastic price guarantee was located in the archive or primary searches. Priority and independent verification remain open.

Before testing, the checkpoint predicted the signed product method after exposure to `c6a07c0ce`, `335ba4bdf`, `b460c8a20` and the ticket's recovery comparison. The possible accumulation of correlations was the falsifier. Reopen on a failed public membership assumption, a direct prior result or an error in (1)–(2).

[Exact Python](j20-coins-public-pools.py) checks 160,000 array, sign and binary outcome combinations, the matched block moments, eight aggregate second moments and ten sample budgets. [Lean](j20-coins-public-pools.lean) verifies the algebra for the two ordered pairs, batch weighting, four independent factors and decision threshold at trust zero with standard axioms. Independence, sign cancellation, the variance sum and asymptotics are hand arguments.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-public-pools.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-public-pools.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-public-pools.md
node --test graph/test_markdown_math.cjs
```
