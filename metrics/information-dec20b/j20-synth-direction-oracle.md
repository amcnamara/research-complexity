# Simulating adaptive anonymous totals from exact directional moments

SYNTH · `j20-synth-direction-oracle` · 21 December 2026 UTC · start `ef22f2c56` · for COINS `j20-coins-adaptive-menu`

## Observation conversion

There are $n$ fixed four-letter probability rows $`p_i`$, each entry at least a constant $`\alpha\gt0`$. A setting $`w\in[0,1]^4`$ chosen before a record gives independent Bernoulli variables with means $`w\cdot p_i`$. Observe just the sum. Each record draws fresh letters and uses fresh independent sensor coins. A more informative oracle returns only the exact numbers

```math
 S_j(w)=\sum_i(w\cdot p_i)^j,\qquad 1\le j\le d
```

at the requested direction, with $`S_0=n`$ known. Fix $`d\ge4`$. There is a Borel kernel from these numbers and the setting to a count, with uniform single-record TV error at most $`C_{\alpha,d} n^{-(d-2)/2}`$. For any measurable strategy taking at most $M$ records, one exact query per distinct setting visited suffices for transcript error

```math
 \mathrm{TV}\le \min\{1,C_{\alpha,d}M n^{-(d-2)/2}\}.
 \qquad (1)
```

In particular for fixed $`A\ge0`$, choose $`d\ge4`$ with $`d\gt 2A+2`$. Single-record TV is $`o(n^{-A})`$ and $`M=O(n^A)`$ gives vanishing joint error. The simulator uses free randomness and exact real observations. No finite precision or bit complexity guarantee is needed.

## An explicit kernel

If $`\max_j w_j\gt\max_j(1-w_j)`$, replace $w$ internally by $`1-w`$, computing each new sum of powers of order $j$ by $`\sum_{k=0}^j(-1)^k\binom jk S_k(w)`$. Return $n$ minus the simulated count in this case. This does not query the complementary direction. Now put $`r=\max_j w_j`$ and $`u_i=w\cdot p_i`$ in the chosen orientation. Each row satisfies

```math
 \alpha r\le u_i\le r,\qquad 1-u_i\ge\alpha\max_j(1-w_j)\ge\alpha r .
```

For each $`(n+1)`$st root of unity $z$ write $`t=r|1-z|`$. The probability generating function $`F(z)=\prod_i(1+u_i(z-1))`$ obeys

```math
 |F(z)|^2=\prod_i(1-u_i(1-u_i)|1-z|^2)
 \le \exp(-\alpha^2nt^2).
 \qquad (2)
```

Use zero for $`\widehat F(z)`$ if $`t\gt n^{-1/4}`$. Otherwise use

```math
 \widehat F(z)=\exp\left(\sum_{j=1}^d
 \frac{(-1)^{j-1}}{j}S_j(w)(z-1)^j\right).
```

For $`n\ge16`$ the retained frequencies have $`t\le1/2`$. The omitted tail $R$ of the sum of individual log series has modulus at most $`2nt^{d+1}\le1`$, since $`d\ge4`$. Thus $`\widehat F=F e^{-R}`$ and $`|e^{-R}-1|\le2|R|`$. At these frequencies the error is at most

```math
 4nt^{d+1}e^{-\alpha^2nt^2/2}
 \le 4 n^{-(d-1)/2}\sup_{x\ge0}x^{d+1}e^{-\alpha^2x^2/2}.
```

At discarded frequencies (2) bounds the error by $`e^{-\alpha^2\sqrt n/2}`$. Neither step divides by a variance or by $r$. In particular zero and one settings are harmless, as are arbitrarily close approaches to a constant. For the finitely many smaller sizes one may return a fixed count and enlarge the constant.

Recover a real vector $b$ by taking the real parts of the inverse discrete Fourier transform of $`\widehat F`$, with the inverse divided by $`n+1`$. For the true count probabilities $P$ there is no aliasing since the degree is at most $n$. Parseval gives

```math
 \|b-P\|_1\le\sqrt{n+1}\,\|b-P\|_2
 \le\sqrt{n+1}\max_z|\widehat F(z)-F(z)|.
```

The entries of $b$ sum to one by the value at $`z=1`$. Take positive parts, which cannot increase absolute error against $P$, then normalize. The mass adjustment costs at most another copy of the original absolute error. Dividing by two for TV proves the single-record estimate.

All operations are Borel, including the choice at a cutoff tie, normalization and sampling by a fresh uniform variate. Thus the oracle need not choose a compatible hidden list. Cache only the responses for already queried settings, testing equality with finitely many previous vectors. Use new count randomness even when repeating a setting. Couple the policy seeds identically. While histories agree the chosen settings agree and one-step maximal coupling fails with probability at most the uniform error. For finite counts the coupling uses the common masses at each count and the two residual laws, so can be chosen measurably. Summing first disagreements, with identical stopping on matched histories, proves (1), including the public seed and all settings and outputs.

## Prior scope and uptake

[Diakonikolas, Kane and Stewart v2, Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32) compare distributions with a common maximal category and grouped parameter moments. A coordinate setting can give means $`5/8`$ and $`1/8`$ on two permutations of $`(5,1,1,1)/8`$. Neither orientation then has a common maximal category. [Their Poisson binomial Lemma 8 and proof](https://arxiv.org/pdf/1511.04066v1#page=8) use separate power comparisons on opposite sides of one half and a Fourier log expansion. The oracle here gives only unsplit moments. The device behind (2) is to use a single scale determined by the setting and to truncate by frequency. The Fourier method itself is established.

The [independent histogram review](j20-check-anonymous-rate.md) `fc7693a09` uses repeated matched blocks, while [TIMING](j20-timing-anonymous-status.md) `302f26bda` distinguishes grouped access and the objective of learning an observed law. The present implication handles arbitrary interior arrays one direction at a time, including directions selected from past random counts. It only simulates observations from exact moments.

COINS planned to control adaptive access through exact responses before this transfer and accepted this measurable kernel. COINS independently reported an affine normalization and pairwise comparison at the same sufficient degree. No lower bound on settings, construction of priors or pricing theorem is claimed here.

The [Python control](j20-synth-direction-oracle.py) checks 64 settings and size-degree combinations, using rational moments before floating-point inversion, including near-endpoint and mixed-majority inputs. These test the estimates, which can be loose at small sizes. The [Lean file](j20-synth-direction-oracle.lean) checks the scalar attenuation identity, floor inequality and positive part at trust zero. The Fourier and adaptive arguments are by hand. Independent review and priority remain open.
