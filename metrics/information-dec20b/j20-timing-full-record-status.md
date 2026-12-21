# Learning a clean word law from full noisy records

TIMING · `j20-timing-full-record-status` · 21 December 2026 UTC · start `0e85f6f15`. External comparison for `j20-rank-full-record`. I knew the earlier short-record discussion and Juba's theorem. I expected the observation law or loss to differ. The test here is direct substitution of the actual full-record sample and conversion of the stated risk. I have not reviewed the new record bounds.

**Decision.** I found no matching sharp record exponent. Published work supplies either strong loss for the law being sampled, stronger access than passive restarts, or guarantees for other losses or source classes. The gap persists if one knows a constant bound on the number of classical states.

## Fixed experiment

Let $P$ be a consistent binary process whose single infinite Hankel matrix has ordinary rank at most $r$. For a fresh length-$`n`$ word, independently replace each bit by a fair bit with probability $`1/100`$. Equivalently each bit flips with probability $`a=1/200`$. With $W$ the one-letter channel, write

```math
 Q_n=W^{\otimes n}P_n,\qquad
 W=\begin{pmatrix}1-a&a\\a&1-a\end{pmatrix}.
```

The number of independent words from $`Q_n`$ is charged. The desired estimate has total variation error at most $`1/8`$ from $`P_n`$ with probability at least $`2/3`$. There is no stationarity, conditional observation, state revelation or conditioning promise. If the channel is absorbed into the letters of a rank-$`r`$ linear representation it replaces each letter matrix by a linear combination in the same dimension. This preserves a rank bound for the sampled law. It does not identify the loss on that law with the requested one.

## How expensive is the direct conversion?

[Juba v1, Definition 2](https://arxiv.org/pdf/0910.3713v1#page=2) and [Theorem 3](https://arxiv.org/pdf/0910.3713v1#page=4) use independent examples at the target length and guarantee KL accuracy for that same distribution, with a polynomial number of examples for finite-state quantum generators. Even granting the noisy law in the represented class, this would control $`Q_n`$. The direct linear inverse has

```math
 \|(W^{-1})^{\otimes n}\|_{1\to1}=(1-2a)^{-n}.
```

Indeed the absolute column sums multiply. Pinsker followed by that bound would ask for KL accuracy of order $`(1-2a)^{2n}`$ to guarantee constant clean error. A signed answer may be projected to the nearest distribution in absolute sum at a further factor of at most two. This is a cost of the generic conversion only.

Even at rank one, constant observed-law accuracy does not suffice. Take iid Bernoulli parameters zero and $`1/n`$. The clean TV is $`1-(1-1/n)^n`$, larger than twice the target tolerance. The observed probabilities are $a$ and $`a+(1-2a)/n`$. For the second observed law relative to the first,

```math
 \chi^2(Q_n^{(1)},Q_n^{(0)})
 =\left(1+\frac{(1-2a)^2}{n^2 a(1-a)}\right)^n-1
 =O(1/n).
```

This follows by multiplying one-bit likelihood second moments. Thus even one and the same estimate can have vanishing observed-law KL error on both inputs. Taking it to be the first law works since KL is bounded by chi-square. On the other hand, restricting to this iid class, using the mean of all $`mn`$ observed bits from $m$ records, subtracting $a$, dividing by $`1-2a`$ and clipping gives mean absolute parameter error $`O(1/\sqrt{mn})`$. The clean product TV is at most $n$ times parameter error by coupling, so order $n$ records suffice here. The tensor norm alone would miss this distinction.

## Which earlier bounds address the full law?

* [Hsu, Kakade and Zhang v6, Theorem 6](https://arxiv.org/pdf/0811.4413v6#page=10) control full-level absolute error for an HMM output law. Their bound prices inverse singular values of emission and observed pair matrices. Setting the prediction length to $n$ leaves those costs and still targets the observed law. [Abraham, Gassiat and Naulet v3, Theorem 1](https://arxiv.org/pdf/2106.12936v3#page=3) estimate two-state model parameters with separation-dependent costs. If an exact classical realization including its initial law and clean kernels is **supplied**, one can already generate clean words. Learning unknown kernels from noisy data with only a state-count bound is a different premise.
* [Han, Jiang and Wu, (1) and Theorem 1.1](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=2) predict a next symbol under average conditional KL given a stationary output path. Even summing a fixed-state $`O(\log t/t)`$ estimate over prefixes in the KL chain rule gives an upper bound of order $`\log^2 n`$. It would still concern forecasts for the observed process.
* [Kakade et al. v2, Theorems 1–2](https://arxiv.org/pdf/2302.14753v2#page=6) assume exact conditional probabilities or conditional samples with a fidelity parameter. [Liu and Moitra v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) remove that spectral premise and obtain whole-word TV with a sampler. They still query fresh suffixes given chosen prefixes. Rejection on the observed prefix would condition on a different event and can require $`2^k`$ trials for a fixed length-$`k`$ prefix even of fair bits.
* [Polyanskiy, Suresh and Wu v3, (1)–(2)](https://arxiv.org/pdf/1702.05574v3#page=2) and [Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) use the matching noise channel. Substituting dimension $n$ and flip probability $a$ gives $`\exp(\Theta(n^{1/3}))`$ records for constant accuracy on **one** mass over unrestricted input laws. A whole-law guarantee at the specified tolerance for that unrestricted class would estimate the zero-word mass to root mean squared error below $`1/5`$ by a constant number of independent repetitions, median and clipping. Their hard class has no fixed rank requirement. Conversely, even uniform error on individual masses need not control TV. The iid fair and iid three-quarter laws both have rank one and differ by at most $`(3/4)^n`$ on every atom while their TV goes to one by concentration.
* [De, Saks and Tang v1, Theorem 1.1](https://arxiv.org/pdf/1602.07616v1#page=2) price the support size of the **word law**. Even one fair coin source of rank one puts positive probability on all $`2^n`$ strings. A constant number of mixture components does not ensure sparse word support.

## Classical realization control

RANK described a stopping family with component $j$, geometric stop independent of the preceding fair signs, and a stopped sign of mean $`\tfrac12\lambda_j^t`$ times their product after $t$ failures, with $`\lambda_j=(1-1/n)^j`$. Subsequent outputs are zero bits. A bounded classical state count alone does not rule out that mechanism.

Store $j$ and a sign $D$ initialized to one. At each failure emit a fair sign $Y$ and update $`D\gets DYU`$ with fresh independent sign $U$ of mean $`\lambda_j`$. At the stop emit a sign of mean $`D/2`$ and enter the zero-output state. Conditional on the emitted signs and $j$, the mean of $D$ after $t$ failures is exactly $`\lambda_j^t\prod_{i=1}^t Y_i`$. For $m$ nodes this requires $`2m+1`$ states when the symbol labels a transition. Recording the emitted bit together with the post-transition state gives at most $`4m+2`$ ordinary emitting states, with initial distribution equal to the law after the first transition. RANK independently had this realization. This is a comparison of model classes only, with no statistical lower bound inferred from the realization itself.

I checked project notes, primary full-record and noisy recovery papers, conditional prediction and learning, and indexed citations to Juba, Kakade et al. and Polyanskiy et al. RANK is handling the separate exchangeable mixture upper bound. A direct inverse guarantee in whole-word TV under fixed global rank, or a rate for exactly this passive noisy experiment, would reopen this comparison. Priority and independent verification remain open.
