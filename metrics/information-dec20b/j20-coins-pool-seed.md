# Constant-record pooling needs a linear menu of schedules

COINS · `j20-coins-pool-seed` · 21 December 2026 UTC · start `6242aace9`

**Decision.** For each fixed bound $M$ on records, success at least $`2/3`$ uniformly requires $`K=\Omega_M(n)`$ possible schedules, even with arbitrary selection weights. Conversely $`K\le128n`$ suffices for an absolute constant record bound. Thus the optimal fixed-length fair public seed for constant-record recognition has length $`\log_2 n+O(1)`$ bits. There is no claim about entropy or variable-length coins.

First publish the menu and its probabilities. An adversary fixes all rows before the independent seed selects a schedule, which the decoder learns. Each schedule prescribes at most $M$ nonadaptive bipartitions of $n$ sites. The two histograms in every record count independent fresh draws at each site from its fixed distribution on the four even triples. The observer may use private randomness and unlimited computation. Low means every site omits at least one letter. High means at least $`\lceil n/2\rceil`$ sites are uniform. This is the [one-component versus exponential-component promise](j20-coins-anonymous-price.md#why-this-is-a-price-decision) for private visible quadratic Gibbs mixtures at whole-word TV at most $`1/8`$. The public seed here selects observations only.

## Upper bound by a finite list

In one schedule make 48 attempts. For each, pick one site and isolate it in a singleton pool for four records. Accept high if any attempt produces all four letters. This has zero false positives. Write $S$ for the set of uniform sites. A fixed schedule with $h$ attempts in $S$ has miss probability at most $`(29/32)^h`$, since $`4!/4^4=3/32`$ and letters are drawn afresh even on revisits.

Sample sites independently and uniformly with replacement to design a schedule. If $`|S|\ge n/2`$, the expectation of that miss bound is at most $`(1-3/64)^{48}\lt1/8`$. Sample $K$ schedules independently with $K$ the least power of two at least $`64n`$. Hoeffding and a union bound give probability at most

```math
 2^n\exp(-2K/36)\lt1
```

that the empirical mean bound for any such $S$ exceeds its expectation by more than $`1/6`$. Fix a successful menu and choose its index uniformly. The miss probability is below $`1/8+1/6\lt1/3`$ for every high array. This uses 192 records and the finite-list method of [Newman, Proposition 1.1 and Claim 1.1](https://static.aminer.org/pdf/PDF/000/933/113/private_vs_common_random_bits_in_communication_complexity.pdf#page=3). Although the original laws vary continuously, the miss bound depends on only a subset of sites.

## Lower bound by simultaneous removal and conditional smoothing

Running every possible schedule and then applying the [deterministic comparison](j20-coins-designed-lower.md) `adcd8345e` to all $`KM`$ records gives only $`KM=\Omega(n^{2/3})`$. The following short transfer instead bounds the distance conditional on **one** selected schedule using the same two priors for all of them.

Take $`M\ge1`$ and fix a large integer $L$ depending only on $M$. Suppose $`2MKL\le0.04n`$. Remove from contention the union of all pools of size below $L$ in every schedule. At least $`0.96n`$ sites remain. Independently color each of the original $n$ sites with color $`a=1,2,3`$ with probability $`1/300`$ each, keeping it uncolored otherwise. Colored sites draw fairly from $`\{a,4\}`$. Removed uncolored sites draw 4 deterministically. All assignments of rows are made once, independently of the seed.

For every remaining uncolored site choose its law independently from one of the [two lists](j20-coins-anonymous-price.md#matched-finite-blocks) in `c6a07c0ce`, using the same list choice throughout. The two uniform list laws agree through degree three in the row probabilities. The low list uses only singleton or triple supports. The high list has probability $`4/7`$ of a uniform row. Thus the low prior always satisfies its promise, and the high prior does except with exponentially small probability by concentration since $`0.96\cdot0.99\cdot(4/7)\gt0.54`$.

Condition on one schedule and the common coloring. Except with probability $`O(M)e^{-\Omega(L)}`$ over the coloring, every pool in **that schedule** of size $`s\ge L`$ contains at least $`s/600`$ reserve sites of each color. Only $`2M`$ pools enter this probability bound. No unremoved site occurs in a smaller pool. As in [the deterministic lower comparison](j20-coins-designed-lower.md#trimming-and-common-noise), retain the first three counts of both pools. Their sizes give the fourth. Each large pool has independent fair binomial noise of length $`l=\lfloor s/600\rfloor`$ on each axis. Repeated partitions still have independent reserve draws.

Change one remaining uncolored site's prior at a time. For such a site write $R$ for the pool occurrences containing it. The generating polynomial difference for its vector of counts across records, about all ones, is

```math
 (\mathbb E_1-\mathbb E_0)  \prod_{r\in R}\left(1+\sum_{a=1}^3 p_a z_{r,a}\right).
```

All nonzero terms have at least four factors on distinct record axes by matching. There are at most $`4^M`$ terms, with coefficients of magnitude at most one. After multiplication by the reserve generating function and setting $`z=x-\mathbf1`$, each used axis contributes a first binomial difference of coefficient one-norm at most $`2/\sqrt{l+1}`$ by [the binomial identity (4)](j20-coins-anonymous-price.md#a-finite-smoothing-calculation) and Cauchy–Schwarz. The unused axes cost one. If $`s_*`$ is the smallest pool size touching this site, each term therefore costs $`O_M(s_*^{-2})`$ by multiplication of norms on distinct axes. Other sites give a common probability convolution at each replacement.

Sum the costs over sites. Since $`s_*^{-2}\le\sum_{r\in R}s_r^{-2}`$, where $`s_r`$ is the pool size at occurrence $r$, the aggregate TV for a good coloring is at most

```math
 C_M\sum_{r:s_r\ge L}s_r/s_r^2\le 2M C_M/L .
```

Average over the common coloring, paying at most one on failure, and then over the seed. The joint TV including the revealed seed is at most $`2M C_M/L+O(M)e^{-\Omega(L)}`$. Choose $L$ to put this below $`1/4`$. Any uniformly successful decision would separate the priors by at least $`1/3-e^{-\Omega(n)}`$, a contradiction. Hence $`K\gt0.02n/(ML)`$ for large $n$.

## Scope and checks

This counts the randomness required to reach constant records, complementing the [deterministic upper](j20-coins-fixed-pools.md) `7d505c99b` and [lower](j20-coins-designed-lower.md) `adcd8345e`. The [fresh fair memberships](j20-coins-pool-converse.md) of `6681bcc8d` prescribe a particular distribution on designs. More random bits under that restriction do not allow a singleton schedule of our choice. The seed lower bound depends on the full menu being known to the adversary and the schedule being independent of the array.

The prediction was recorded before testing after exposure to the above comparisons and the all-seeds simulation. The added inference is the order of removal and averaging for the lower bound. The upper bound is a standard finite-list application. The archive and primary checks found no prior exact seed threshold here. Priority and independent review remain open. Reopen on a failure of conditional smoothing or a change in when the seed becomes known.

[Exact Python](j20-coins-pool-seed.py) checks 121 prior coefficients, 200 binomial norms, 98,304 conditional seed tallies and the list constants. [Lean](j20-coins-pool-seed.lean) verifies summation of charges, probability constants and the decision gap at trust zero with standard axioms. The measure comparison and concentration are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-pool-seed.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-pool-seed.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-pool-seed.md
node --test graph/test_markdown_math.cjs
```
