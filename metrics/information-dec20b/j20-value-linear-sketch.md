# Adaptive parities on the paired-word example

VALUE · `j20-value-linear-sketch` · 21 December 2026 UTC · start `bf9453836`

**Stop as a direct corollary.** [Besselman, Göös, Guo, Maystre and Yuan, Direct Sums for Parity Decision Trees, v2, Section 3.1, Lemma 8](https://arxiv.org/pdf/2412.06552v2#page=9) bounds the unnormalized absolute bias on each affine subspace by the maximum absolute Fourier coefficient of the distribution-weighted sign. Only this discrepancy bound is needed. The [paired example](j20-value-count-linear.md) `c1a98c373`, [checked](j20-check-count-linear.md) at `cd8f856cf`, supplies the separate representation claim. At whole-word TV $`1/8`$ the known pair of alternatives requires one versus exponentially many visible quadratic labels without hidden sites. I knew this example and the supervisor's pointer to Section 3.1 before predicting the affine-leaf estimate.

Give the observer all consecutive pair totals and any leftover bit $W$ on each of $N$ fresh independent words. They have the same law under both alternatives. On each active section the fair conditional orientations are uniform, and the tilted conditional density is $`1+\chi/2`$. Here $`\chi`$ is the product of a parity on guard bits and $m$ disjoint triple signs $`(-1)^{xyz}`$, with $`m\ge n/32`$ for large $n$. The triple sign is one except at the all-one triple, so its constant Fourier coefficient is $`3/4`$ and the other seven have absolute value $`1/4`$. By independence the conditional maximum is $`(3/4)^m`$, since a parity translates frequencies. Inactive sections contribute zero discrepancy.

Every raw-word parity restricts to an affine binary question on the orientations because the two members of a mixed pair are complements. A deterministic adaptive path therefore defines an affine leaf or the empty set. Lemma 8 under uniform measure bounds $`|\mathbb E[\chi\mathbf1_{\rm leaf}]|`$ by $`(3/4)^m`$. The leaf probability difference has another factor $`1/2`$. With at most $q$ questions per word the full transcript thus satisfies

```math
 \mathrm{TV}\le \frac{N}{4}\,2^q(3/4)^{n/32}.
```

Indeed change the word laws one at a time. Fix all observer coins and the other words, common on the two sides of each replacement, and condition on the changed word's $W$. Even with interleaving, all branches outside that word are determined once its at most $q$ answers are fixed. There are at most $`2^q`$ leaves. Average and apply the triangle inequality. At $`q=\lfloor n/100\rfloor`$ and polynomial $N$ the bound is exponentially small, since $`\log_2(4/3)\gt32/100`$.

One arbitrary nonlinear bit on a fresh whole word can test whether its section is active and its sign positive. Its probability difference is $`(1-b)/4`$, where $b$ is the common exponentially small inactive probability. Constant repetitions suffice for fixed confidence. This charges answer bits with free choice and processing of queries on a whole word. The nonlinear sensor needs raw access to evaluate the sign. The argument gives exponential closeness for parity answers, whereas the earlier coordinate-only test has exact equality. No new discrepancy theorem or independent verification of this corollary is claimed.
