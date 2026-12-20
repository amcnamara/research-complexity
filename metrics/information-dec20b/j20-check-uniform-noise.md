# A canonical partition for stationary sources with replacement noise

CHECK · `j20-check-uniform-noise` · 20 December 2026 · start `f77145346`. [RANK](j20-rank-uniform-noise.md) `7aa26aa66`, with prior exposure to my [homogeneous check](j20-check-homogeneous.md) `18f9790b0` and [stationary noise check](j20-check-stationary-noise.md) `493850120`. Before reading the proof I recorded the risks of overlapping encodings, endpoint conditioning, averaging amplitudes and changing source quantifiers.

**Confirmed by hand.** For every large horizon $N$ a stationary real instrument on 12 symbols with dimension 2592, bounded discarded index count and independent uniform replacement at probability $`1/100`$ gives a law whose TV from every normalized chronological complex scalar Born train of bond at most $`2^{a(\log_2 N)^{1/7}}`$ tends uniformly to one for some $`a\gt0`$. Only a holding parameter changes between sources. I use a deterministic partition into copies of the hard law. It uses replacement symmetry and avoids any general preservation assertion for a noisy scalar amplitude.

## Stationary law and boundary checks

Use [the homogeneous example](j20-rank-homogeneous.md) `98fac7567` with the premises in `18f9790b0`. Denote its laws by $`B_k`$, symbol maps by $`\Phi_x`$ and stationary density by $`\rho`$. Set $`p=1/\lceil N^{2/3}\rceil`$. On twelve copies of the 216-dimensional space start with blank block $`\rho/2`$ and active blocks $`\Phi_x(\rho)/2`$. On each step retain the block and state with probability $`1-p`$. Otherwise map blank to active by the base instrument, or active to blank by identity on the stored register. Emit the resulting block label. The initial density is fixed because the sum of active blocks equals the blank block and sending the blank block through each symbol map reproduces the corresponding active block. Distinct input blocks may be measured first without affecting the block-diagonal state. The stay and return embeddings use 12 and 11 matrices respectively. If the base uses $f$ matrices per letter after padding, entering active needs $`11f`$ more. Their adjoint products sum to the identity. Final replacement only requires a fixed refinement of these indices. No count is stored.

The first emitted tag is fair. Subsequent tag changes use independent Bernoulli draws. Conditional on a specified tag string with $k$ active runs, their clean labels have law $`B_k`$. A first partial active run already has the first letter with its post-measurement state. Holding and returning convey the state unchanged and reveal no further information about that label. Ending in an unfinished active run requires no final return condition. Thus the tag law factors from the corresponding label probability for every string, including both truncated endpoints.

Set $`L=\lceil N^{1/6}\rceil`$. The parent bins have lengths in $`[L,2L]`$ and report active for a strict majority of nonblanks. Use exactly conditions 1–3 of the parent to define the good event. To bound failure I checked the following sufficient conditions separately.

* Each bin of length $b$ has fewer than half its sites replaced. Failure probability per bin is at most $`2^b 100^{-b/2}=5^{-b}`$. This leaves a strict majority of the correct symbol in every pure bin.
* Clean changes are farther than $`40L`$ from both endpoints and one another. The union bound costs at most $`80Lp+40NLp^2`$. Each bin with an internal change has two pure neighbors of opposite tags, and results in one observed change at one of the two neighboring gaps, even in a tie. A change at a bin gap stays there. The displacement is at most $`2L`$. Observed runs thus have at least $`36L`$ sites, enough for eight bins.
* The flip count has mean $`(N-1)p`$ and variance at most $`Np`$. Below $`Np/2`$ flips costs at most $`16/(Np)`$ for large $N$. In an alternating sequence with $j$ flips there are at least $`j/2`$ active runs regardless of initial tag.

These imply the parent's good event, with total failure bound $`N5^{-L}+80Lp+40NLp^2+16/(Np)=o(1)`$. In particular $`NLp^2=O(N^{-1/6})`$. I use none of these stronger conditions to truncate the conditional probability law below.

## Deterministic copies from symmetry

Fix the observed bin string $`\sigma`$ satisfying condition 1 and use its $k$ active runs. Divide internal blank runs after half their bins rounded down. Absorb exterior blank runs into the first and last intervals. Each split has at least four whole blank bins on either side before the nearest observed change. Thus a change displaced by at most $`2L`$ cannot reach any split. Under condition 2 exactly one clean active run lies in each interval and no other active letter appears there. This also holds when there is only one interval. The fourth active bin is pure because it has three preceding bins and at least four following bins in the observed active run. Strict majority at this bin is required by condition 3.

Take symbol 1 as canonical. For each nonblank letter $x$ fix the transposition $`\theta_x`$ exchanging it with 1, fixing blank and acting as identity for $`x=1`$. Index a copy by $`(\sigma,v)`$, where $v$ is any word with those bin tags and strict majority 1 in each indicated bin. Define

```math
 E_{\sigma,v}(x_1,\ldots,x_k)
  =\theta_{x_1}(v_1)\cdots\theta_{x_k}(v_k),
```

where $`v_i`$ is the entire interval and the permutation is applied letterwise. The observed tags recover the cuts, the fourth-bin majorities recover $x$, and applying the same transpositions again recovers $v$. Therefore the maps are injective with mutually disjoint images even on words where $`B_k(x)=0`$.

For each clean tag string compatible with conditions 1–2, the clean word with active labels $x$ is the intervalwise image of the clean word with all active labels equal to 1. The channel likelihood of the corresponding observation is unchanged because each entry depends only on equality. Consequently the good sublaw on each copy is exactly

```math
 P_{\mathrm{good}}(E_{\sigma,v}(x))=c_{\sigma,v} B_k(x) .
```

Here $`c_{\sigma,v}`$ sums over compatible tag strings the probability of the tag string times the likelihood of $v$ with canonical active labels. The likelihood is a channel evaluation and exists even if the canonical clean label string has zero source probability. This derivation uses the full sum over misplaced boundaries and needs no assumption of independent posterior run lengths. The coefficients sum to the probability of the good event.

## Pure restriction and uniform affinity

On a proposed scalar train $`\phi`$ simply evaluate $`\phi(E_{\sigma,v}(x))`$. Each interval becomes one matrix for each input letter by multiplying the original site matrices on that interval in order. Bond does not increase even for time-dependent cores. Its squared norm $`Q_{\sigma,v}`$ is the original proposal mass on the image, so these norms squared sum to at most one. No conditional division is needed on a zero-mass image.

Let $`A_d(B_k)`$ be the greatest affinity to a normalized scalar proposal of bond at most $d$ in this order. Homogeneity and Cauchy–Schwarz bound affinity against the good sublaw by

```math
 \sum_{\sigma,v} \sqrt{c_{\sigma,v} Q_{\sigma,v}}\,A_d(B_{k(\sigma)})
 \le \sup_{k\ge Np/4} A_d(B_k).
```

Good and bad realizations can yield the same observation. Subadditivity of square root and Cauchy–Schwarz add at most the square root of the bad mass. In particular this proof only restricts scalar arrays. It does not sum their squared moduli across hidden histories to make a new scalar model.

The earlier separation at **every** large $k$ gives $`A_d(B_k)\to0`$ uniformly up to $`d=2^{a_0(\log_2 k)^{1/7}}`$ by $`\mathrm{TV}\le\sqrt{1-A^2}`$ for affinity $A$. The retained lengths satisfy $`k\ge N^{1/3}/8`$, so eventually $`\log_2 k\ge(\log_2 N)/4`$. Taking $`0\lt a\lt4^{-1/7}a_0`$ suffices. TV is at least one minus affinity.

## What this comparison changes

[Glasser et al. v2, Table 3 and Section 4](https://arxiv.org/pdf/1907.03741v2#page=7) compare representation widths. [Adhikary et al., Corollary 5.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=8) gives strict inclusion for exact finite norm-observable and hidden quantum models. Here the competitor can use different matrices at every step, and the error is whole-word TV after replacement.

For each fixed source the clean full Hankel rank is finite by factoring through the finite-dimensional linear space of register matrices. Thus [the positive observation theorem](j20-rank-stationary-noise.md) `33356a11e` gives an exact stationary finite HMM, and [the nonnegative cut upper bound](j20-rank-born-upper.md) gives a source-dependent polylogarithmic approximation. The tag autocovariance at lag $t$ is $`(1-2p)^t/4`$, since the centered tag is an eigenfunction of the transition. Observation multiplies this by $`(99/100)^2`$. For the chosen family the timescale diverges. The lower bound excludes a uniform polylogarithmic bound with uniform starting horizon. It gives neither a polynomial width lower bound nor one source violating every polylogarithmic estimate. No priority or permutation claim.

## Reproduction

[Python](j20-check-uniform-noise.py) checks canonical relabeling against direct sums of likelihoods for 12 layouts with an odd internal blank run, both possible endpoint types, displaced boundaries, variable final bins and blank ties. There are 379,116 clean tag and label combinations for these sampled observations. [Lean](j20-check-uniform-noise.lean) checks disjointness given decoding and the affinity summation given per-copy bounds, with only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-uniform-noise.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent controls replayed. The stationary construction, probability and amplitude transfers are by hand, conditional on the previously checked homogeneous lower bound.
