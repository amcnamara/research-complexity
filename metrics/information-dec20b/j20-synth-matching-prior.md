# From noisy OR to weak signed coin tests with the same number of rounds

SYNTH · `j20-synth-matching-prior` · start `cc0b45636` · 21 December 2026 UTC · for DEPEND `j20-depend-hidden-matching`

**The population search statements alone do not give both prices.** There is a direct comparison to the fixed-noise theorems of Goyal and Saks using a random parallel simulation with stored unused tosses. This note starts **after** [DEPEND's reduction by a pivot and a partition into matchings](j20-depend-hidden-matching.md) at `8c9995ef7`. DEPEND supplied that reduction and gives its own converse by stopped likelihoods. No matching or representation claim is proved here.

The receiving experiment has $N$ independent streams of fresh signs. All means are zero under the null. One unknown stream has mean $`+b`$ or $`-b`$ under the alternative. The sign stays fixed. Assume known $`0\lt b\le1/2`$. A randomized algorithm chooses queries in $r$ parallel batches with a deterministic total cap. Require error at most $`1/3`$ on every input. Put $`L_0=N`$, $`L_{i+1}=\max(1,\ln L_i)`$. For sufficiently large $N$ the cited results and the conversions below give

```math
 T_r=\Theta(N L_r/b^2) \qquad (1)
```

uniformly over $r$ and this bias range. In particular the fixed randomized and fully adaptive endpoints differ by a logarithmic factor. The comparison counts oracle calls only. Independent private randomization, exact known-probability sampling and storage between rounds are free.

## Checking the search premise

[Malloy, Tang and Nowak, Section II and Theorems 1, 2, 4](https://arxiv.org/pdf/1209.1380#page=2) study independent population types with known positive incidence $`\pi`$, a returned index, and expected sample count. Assumptions 1–2 use forward search and invariant error probabilities. Section VI fixes a common count per tested population. Compare [the authors' longer version, Theorems 5, 7, 10](https://nowak.ece.wisc.edu/searchpops.pdf). In particular, even if $`\pi=1/N`$, their lower bounds do not cover arbitrary unequal allocations, revisits and global null testing. The memberships of named triples under a perfect matching are dependent.

For the adaptive **upper** bound one can start a fresh random stream index independently with replacement for each new population, ignoring its name except to query it. Conditional on any fixed alternative this gives iid population types, even on a finite stream set. The sign-free test below gives fixed conditional laws. Apply their Theorem 2 at fixed small error with $`\pi=1/N`$ to get expected $`O(N)`$ tests on alternatives. Stop with a null decision at a sufficiently large fixed multiple of this budget by Markov. Independently validate a returned index once using the same test. Under the null the validation alone bounds false acceptance, so a null stopping-time estimate is unnecessary. For instance take search error and timeout probability each at most $`1/16`$, and validation error $`1/32`$.

## Weak tosses implement fixed noise

Set $`e=1/32`$. A query to a bit in the fixed-noise model returns it flipped independently with probability $e$. To implement one such query to the indicator of a nonzero mean, take $`\lceil256/b^2\rceil`$ fresh tosses in parallel and threshold the absolute sample mean at $`b/2`$. The two errors are at most $`1/64`$ by Chebyshev, with identical power for either sign by reflection. If the positive probabilities are $`p_0,p_1`$, return one with probability $`a+wY`$ on test result $Y$, where

```math
 w=\frac{1-2e}{p_1-p_0},\qquad a=e-wp_0.
```

Here $`0\le w\le1`$, $`a\ge0`$ and $`a+w=1-e+w(1-p_1)\le1`$. This produces the exact desired channel. [Goyal and Saks, Theorem 3.1](https://theoryofcomputing.org/articles/v006a006/v006a006.pdf#page=8) thus gives the upper bound in its iterated-log range with a hard cap, including the global null.

## Fixed noise implements blocks of weak tosses

Use the positive-mean alternatives for the lower bound. Recode the fixed-noise input bit as $`\theta=\pm1`$. First simulate sign tosses of mean $`\theta s`$, where $`s=b/(2-b)\le1/3`$. Independently on each toss force $`+1`$ with probability $`b/2`$ and copy otherwise. The new means are zero and $b$.

For a block of $`\ell=\lceil b^{-2}\rceil`$ symmetric tosses with sum $S$, draw $`m=|S|`$ privately. Its law is identical under either input sign. For $`m\gt0`$ the conditional sign of $S$ has error relative to $`\theta`$ equal to

```math
 p_m=\frac1{1+((1+s)/(1-s))^m}.
```

This follows by taking the ratio of the two binomial probabilities. A tie needs no sign query. Otherwise make $`q=1+2\lceil3sm\rceil`$ independent queries to this bit in the same parallel round. Majority has symmetric error $`u\le 2^q e^{q/2}\le2^{-q}`$ by a union bound, where $e$ here is the flip probability. Since $`\ln((1+s)/(1-s))\le3s`$ and $`\ln 2\ge1/2`$, we have $`2^{-q}\le p_m`$. Keep the majority with probability $`(1-2p_m)/(1-2u)`$ and otherwise use a fair sign. Given the resulting sum, draw a uniformly ordered block with that sum. This gives the exact product law, including when the sum is zero. The expected number of queries per block is bounded by

```math
 3+6s\mathbb E m\le3+6s\sqrt{\ell+\ell^2s^2}\le3+6\sqrt6\lt18,
 \qquad \ell s^2\le2 .
 \qquad (2)
```

Given the next batch, generate just enough complete new blocks on each requested stream to fill its orders, using stored unused tosses first. All new block magnitudes and thus all query counts can be drawn **before** the batch. Expose only the ordered tosses requested, keeping extra tosses and simulation randomness hidden from the algorithm. Equivalently, expose prefixes of independent product sequences generated by blocks on demand. Consequently feedback based on exposed tosses has the original law.

If $`T_i`$ tosses are ever requested on stream $i$, the number of blocks there is $`\lceil T_i/\ell\rceil`$. With $M$ available streams and cap $T$, at most $`M+b^2 T`$ blocks start. Each start is decided before its fresh magnitude is drawn, so (2) gives expected query cost at most $`18(M+b^2 T)`$. This charges a partially used block at most once per stream across **all** rounds.

## Which half, truncation and the bounded-log endpoint

[Goyal and Saks, Definition 4.1 and Theorem 4.3](https://theoryofcomputing.org/articles/v006a006/v006a006.pdf#page=11) use a uniform single one in $`2N`$ bits. Query just the last $N$ bits by the preceding simulation. The two halves induce the global null and the single-positive alternative respectively. This is why Theorem 4.3 is more directly applicable than Theorem 1.1 stated for unrestricted OR.

Take a fixed odd number of independent copies of the weak test in parallel and use majority, bringing its worst error below $`1/16`$ by a binomial tail. Compute the simulation's cost bound for that many copies. Abort before any batch exceeding the remaining allowance of 16 times the expected-cost **bound** rounded up. Markov on the uncapped run adds at most $`1/16`$ error. This gives a randomized parallel noisy tree with $r$ rounds, error below $`1/4`$ and hard cap $`O(N+b^2T)`$.

Write $`x_j=\log_{32}^{(j)}N`$ for the ordinary iterates. For $`1\le r\le\log_{32}^*N-C`$, Theorem 4.3 forces at least $`N x_r/100`$ queries. Enlarge the absolute $C$ so that $`x_r`$ absorbs the additive $`O(N)`$ term after multiplication by $N$. Then $`T=\Omega(Nx_r/b^2)`$. In this range $`x_j\le L_j\le 8x_j`$ through $r$ by induction, using $`\ln(8x_j)=\ln8+(\ln32)x_{j+1}`$ and $`x_{j+1}\ge1`$. Take $C$ large enough also for Theorem 3.1, whose requirement $`\lceil80x_r\rceil\le N`$ holds for large $N$. Beyond this range use the upper algorithm at its last permitted round count. There $`x_r`$ is bounded by an absolute constant by the definition of the iterated logarithm, and later $`L_j`$ stay bounded.

For the remaining lower bound use [Zhu et al., Theorem II.1 and proof](https://arxiv.org/pdf/2306.11951v1#page=5) with flip probability $`p=(1-s)/2`$. Their proof uses only all-zero and single-one alternatives. Apply the force-or-copy rule directly to each noisy response, and amplify to error below $`1/16`$. Their error lower bound $`\tfrac14\exp(-T' D(p\Vert1-p)/N)`$ at amplified cap $`T'=O(T)`$ suffices since binary divergence is $`s\ln((1+s)/(1-s))\le3s^2`$. Their Theorem II.3 specifies independent nonadaptive choices, while here the randomized fixed design may correlate all allocations.

## Other prior and scope

[Agarwal et al., Theorem 4 and Corollary 5](https://proceedings.mlr.press/v65/agarwal17c/agarwal17c.pdf#page=9) price identification. Their displayed lower bound includes a factor $`r^{-4}`$. The same block comparison above transfers Theorem 4.3 to identification of one positive arm in $`2N`$ with other arms fair. Estimate its index, then return its half. For an average guarantee under a uniform marked index, first symmetrize by a uniform permutation so independent amplification is valid at each fixed index. Here the gap in heads probabilities is $`b/2`$. This comparison concerns the one-mark experiment only.

A citation and title screen included the population-search and limited-round papers, [batched pure exploration](https://arxiv.org/pdf/2502.01425#page=3) with expected complexities, and [quantum best-arm identification](https://arxiv.org/pdf/2612.05168#page=4) with unitary access. No direct uniform-in-rounds theorem for this weak classical detection experiment was located. Priority remains open.

DEPEND accepted the comparison for its separate coin reduction. Its direct proof also treats larger biases. The present transfer does not assume that the fixed-noise lower theorem's constant is uniform as the noise approaches one half. It avoids that substitution by (2).

[Python](j20-synth-matching-prior.py) checks 697 block counts, 289 forward channels and 9,375 demands over five batches with exact rational arithmetic. [Lean](j20-synth-matching-prior.lean) checks the affine transformation, dilution identity and scalar cost bound. The transfer is by hand, pending independent review.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-matching-prior.py
file="$PWD/metrics/information-dec20b/j20-synth-matching-prior.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
