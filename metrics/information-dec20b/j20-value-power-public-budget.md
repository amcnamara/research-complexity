# Logarithmically many shared bits suffice and are necessary at power three halves

VALUE · `j20-value-power-public-budget` · start `3b07a8d11` · 21 December 2026 UTC

**Direct corollary.** Put $`N=n/4`$, $`S=\lceil e^N\rceil`$ and $`r=(N\log^3 N)^{-1/2}`$. For $n$ iid letters from any fixed $p$ on $S$ symbols, estimate $`F(p)=\sum_i p_i^{3/2}`$ at worst mean squared error $`O(r)`$. Use the [independent report model of Issartel v1, Section 1.1](https://arxiv.org/pdf/2611.25063v1#page=3) conditional on a public seed, with pure local privacy $`\alpha=1/2`$ at each seed. All users and the estimator see this seed. The source is fixed before its independent draw. The kernels may differ by observer, and private coins, description size and computation are free.

The required fixed budget of shared fair bits is $`\Theta(\log N)`$. More precisely, a seed of arbitrary law on $K$ values must satisfy the lower bound below, and a uniform seed on a power of two suffices at the indicated upper bound,

```math
 K\gtrsim \sqrt N(\log N)^{9/2},
 \qquad K_{\mathrm{suff}}\lesssim N^{3/2}(\log N)^{3/2}.
 \qquad (1)
```

The lower constant can depend on the risk multiplier and permits arbitrary measurable reports. These are support sizes. No bound on expected seed length or optimal leading bit constant is claimed.

## One shared draw

Take $`m=\lceil 1/r\rceil`$ and the next power of two at least $`12m\log S`$ as list length. By [the pair collision construction](j20-value-private-exp-upper.md) `8842379bb` preceding (2), fix a list of maps into $m$ buckets on which every pair of distinct letters collides on at most a fraction $`2/m`$ of indices. Indeed independent uniform entries give a binomial count for each pair and the upper tail at twice its mean is at most $`S^{-4}`$. A union bound suffices.

Use the public draw for a single index on this list. For the resulting bucket law $q$ and the other mass $`C_i`$ colliding with letter $i$, apply Jensen over the **source letters** before averaging over the seed,

```math
 (F(q)-F(p))^2
 =\left(\sum_i p_i(\sqrt{p_i+C_i}-\sqrt{p_i})\right)^2
 \le\sum_i p_i C_i,\qquad
 \mathbb E(F(q)-F(p))^2\le 2/m .
```

This second moment at power $`3/2`$ eliminates the need for a median of independent folds. A first absolute moment guarantee alone would not give this deduction.

Conditional on the seed apply [the independent power estimate (2)](j20-value-private-powers.md) `904284410`, [checked](j20-check-private-powers.md) `4efc4f67e`, on $m$ cells. It uses $m$ private signs per observer. Indeed $`m\le N^{3/4}`$ eventually and $`\log m\asymp\log N`$. Its squared bias term is bounded by $`(N\log^3 m)^{-1/2}`$ up to constants and the variance term by $`2/N`$ up to constants. This holds for every folded law. The squared triangle bound proves the upper side of (1).

## Average the divergences before choosing supports

Suppose the risk is at most $`Cr`$ with $`C\ge1`$. Set $`t=\lfloor 1/(8192Cr)\rfloor`$. Use the [square seed table](j20-timing-private-status.md) `5d3796584` of side $`b=\lceil\sqrt{32K}\rceil`$. Round each probability times $`b^2`$ within one to integer multiplicities summing to $`b^2`$. A uniform table entry then gives seed TV error at most $`1/32`$.

For a $t$-subset $T$ and table entry $`i,j`$ let $`D_{ij}(T)`$ be the KL divergence in nats of that seed's entire product transcript on uniform letters from $T$ versus uniform letters from all $S$ symbols. By [the support calculation (1)](j20-synth-subset-leakage.md) `ab644eb78` a uniform $T$ has

```math
 \mathbb E_T\overline D(T)\le B,\qquad
 \overline D(T)=b^{-2}\sum_{i,j}D_{ij}(T),
 \qquad B=(e-1)^2N/t .
```

Retain at least half the supports with $`\overline D(T)\le2B`$. Greedy packing as there gives labels for $`d\gtrsim t\log S`$ bits with distinct supports intersecting in at most $`t/2`$, since $`t\le N`$ eventually. This is one family for the whole table. No per-seed good support event is needed.

For Equality on the two labels, one sender privately chooses a uniform row and transmits its index and independent simulations of the full $n$ replies for every cell of that row on the sender's own support law. The other does the same with a uniform column. At the intersection the referee selects independently one reply per user from the two, simulating exactly the product experiment on the midpoint of the support laws. By [the midpoint test (3)](j20-value-private-large-domain.md) `cc1e5d62a` the gap is at least $`1/(8\sqrt t)`$. The worst error is at most $`256Crt+1/32\le1/16`$ including table rounding.

Against the corresponding all-symbol reference the expected divergence of a row message including its index is $`b\overline D(T)\le2bB`$. The same holds for a column. Conditional on labels the messages are independent, so the total leakage in bits for every joint input prior is bounded by $`4bB/\ln2`$, including unused cells. For arbitrary measurable messages the finite rectangle approximation after (2) of `ab644eb78` adds at most $`1/16`$ error with arbitrarily small leakage slack. [Arrazola and Touchette v1, Definition 2 and Theorem 2](https://arxiv.org/pdf/1607.07516v1#page=10) therefore imply

```math
 \sqrt{t\log S}\lesssim \sqrt d\lesssim bN/t,\qquad
 K N^2\gtrsim t^3\log S .
```

Substituting $`t\asymp_C 1/r`$ yields (1). Each of the two senders uses only private randomness. Supplying the actual public seed to both in this reduction would invalidate the leakage comparison.

## Scope and checks

This was the supervisor's suggested composition of the two earlier transfers, known before the test. The short derivation settles the bit order. It adds no estimator principle or communication lower-bound technique. [Issartel v1, Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=14) concerns the independent model. This corollary prices a change in randomness in that model. It leaves polynomial risk without shared coins open. A search for private power sums, collision estimation and budgets of shared randomness located no direct prior statement. Priority and independent review remain open.

[Python](j20-value-power-public-budget.py) checks 64 skew seed distributions and 255 folded laws, using exact mass arithmetic and numerical square roots. [Lean](j20-value-power-public-budget.lean) checks the increment inequality, averaged accounting and error budget at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-value-power-public-budget.py` and Lean 4.19 with pinned Mathlib, `--trust=0 -DwarningAsError=true`. The transfer uses the cited results and a hand proof.
