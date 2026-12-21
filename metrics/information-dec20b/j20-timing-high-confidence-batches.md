# High-confidence private medians need more than two batches

TIMING · `j20-timing-high-confidence-batches` · 21 December 2026 UTC · start `b31319b27`. Before testing I knew the [serial confidence bound `90c512b01`](j20-timing-median-confidence.md), [constant-success protocol `c5c97f426`](j20-timing-single-header-price.md) and the statistical search comparison. I predicted a first-batch replacement on a subtree of low response variation. Randomly nested intervals of digit positions give the replacement in every batch by the same argument.

## Claim

Each fresh user has an independent sample from the same unknown law on $`[m]`$. Demand a rank $j$ with $`F(j-1)\le0.55`$ and $`F(j)\ge0.45`$ with probability at least $`1-\beta`$ for every population CDF $F$. Allow a free public tape, independent private coins, unrestricted private replies at local privacy $`1/2`$, and unlimited instructions and computation between $R$ batches. The channels and size of each batch may depend on the preceding batches. Within a batch the users reply independently given the data, settings and public tape, with one reply per user. The pathwise total user cap is $n$.

For every integer $`q\ge1`$ with $`q^R\le\lfloor\log_2 m\rfloor`$ and $`0\lt\beta\lt1/2`$,
```math
 n\ \ge\ \frac q4\ln\frac{1}{4\beta(1-\beta)} .
 \qquad (1)
```
Thus at $`\beta=1/m`$ two batches need $`\Omega((\log m)^{3/2})`$ users. Even unrestricted communication between them cannot attain $`C\log m`$ users for any fixed $C$. At that sample order the number of batches is at least $`\Omega_C(\log\log m)`$. Indeed any fixed $q$ large enough compared with $C$ violates (1) unless $`q^R\gt\lfloor\log_2 m\rfloor`$.

This concerns the **timing** of information. The [serial bit lower bound](j20-timing-median-confidence.md) on its own does not preclude sending all the bits after the first batch. The [one-message upper bound](j20-timing-single-header-price.md) has constant success. Neither result implies (1). No tightness is asserted here for the sample exponent or batch count.

## A random depth hidden from a reference experiment

Use the first $`2^d`$ letters as ordered binary words of length $`d=q^R`$. Draw a uniform word $X$ and, independently, a uniform depth $`J\in\{1,\ldots,d\}`$. These are variables in the lower bound, hidden from the protocol. Let $`p_i`$ be the uniform law extending the first $i$ bits of $X$, with $`p_0`$ uniform on all words. Compare joint experiments including $`X,J`$, the independent public and server tapes, and all replies.

* In the real experiment $\mathbb P$ use $`p_J`$ as the single population law for every user. Its support is a contiguous interval. Every correct answer belongs to that interval and has bit $`X_J`$ at position $J$.
* In the reference experiment $\mathbb Q$ start with all $d$ levels. At batch $r$ split the current consecutive levels into $q$ equal consecutive blocks, keeping the block containing $J$. If that block is $`\{a+1,\ldots,c\}`$, use $`p_a`$ for every user of this batch. Continue with this kept block. At the last batch the reference thus uses $`p_{J-1}`$.

The protocol rules are unchanged. The reference may change populations between batches. We invoke the accuracy guarantee only in the real experiment.

Conditional on $J$, no reference reply depends on $`X_J`$. Test whether the output word has this bit, assigning a fixed binary word to an out-of-range answer. The disagreement probabilities are exactly $`1/2`$ under $\mathbb Q$ and at most $`\beta`$ under $\mathbb P$. Hence by binary data processing
```math
 D(\mathbb Q\Vert\mathbb P)
 \ge \frac12\ln\frac1{4\beta(1-\beta)} .
 \qquad (2)
```
The direction of comparison ensures that the next hidden depth within a block is still uniform at each step.

## One batch pays a fraction of its size

Condition under $\mathbb Q$ on the tapes, blocks selected **before** this batch, the input prefix through the level just before the current block, and all past replies. The unexposed bits of $X$ are still independent and fair and $J$ remains uniform in the current block independently of them. Indeed the earlier reference kernels used only the stated prefix and previous block choices. All current user channels and the batch size are fixed under this conditioning.

For one channel $W$ let $`Q=W(\cdot\mid 1)`$ be the reply law at the first letter and set $`M_i=d(Wp_i)/dQ`$. The density vectors are in $`L^2(Q)`$, are bounded between $`e^{-1/2}`$ and $`e^{1/2}`$, and form a martingale as the word bits are exposed. The quantity $`\|M_i-1\|^2`$ is at most one. For a particular next block $`\{a+1,\ldots,c\}`$ and any particular $J$ therein,
```math
 \mathbb E_X D(Wp_a\Vert Wp_J)
 \le 2\mathbb E_X\|M_J-M_a\|^2
 \le 2\sum_{i=a+1}^c\mathbb E_X\|M_i-M_{i-1}\|^2 .
 \qquad (3)
```
The first inequality uses the chi-square bound and $`M_J\ge1/2`$. The second uses orthogonal increments. The expectations are over the still unexposed bits. Each candidate next block has probability $`1/q`$. Summing the squared increments over the whole current block gives at most one by the martingale identity applied to $`M_i-1`$. Thus the expected contribution is at most $`2/q`$ per user. The same channel is used for all candidates at the history under consideration. A choice informed by another reply in this batch would violate that premise.

At fixed word, depth and history the conditional laws within this batch are products. Add the user bounds and apply the chain rule in the direction of (2). The total expected number of users under the reference is at most $n$, so
```math
 D(\mathbb Q\Vert\mathbb P)\le 2n/q.
```
This proves (1). A protocol that stops early can use empty later batches.

For general measurable reply alphabets the same upper bound can be read through the variational formula for divergence. For a bounded measurable function on the joint experiment, integrate its exponential backwards through the real kernels and take logs at each stage. Each resulting one-step expected difference under the reference is bounded at a fixed history, word and depth by the product divergence in (3). Average this difference first over the finite hidden choices with the stated conditional law and then over the history. Telescoping and Jensen on the common initial variables give the variational upper bound. This needs no measurable choice of density versions over histories.

## External comparison and controls

[Aamand et al. v1, Theorem C.1](https://arxiv.org/pdf/2502.02990v1#page=13) gives a statistical locally private median by sequentially querying fresh users. At fixed accuracy and privacy the [Gretta–Price v1 hard query count, Theorem 1.1](https://arxiv.org/pdf/2311.00840v1#page=4), with failure $`1/m`$, costs $`O(\log m)`$ flips. The [paid search implementation](j20-synth-threshold-instructions.md) relays successive bits. The population law in (1) and that search is common to all actual users. [Aamand et al. v1, Theorem G.6](https://arxiv.org/pdf/2502.02990v1) prices an empirical problem with a shuffled transcript. No shuffle or fixed-database conclusion is drawn here. The [adaptive and nonadaptive comparisons in Theorems 1.1–1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) do not give a bound for this intermediate batch budget. I located no matching published implication. Priority and independent verification remain open.

[Python](j20-timing-high-confidence-batches.py) enumerates 16,688 joint word, depth and history choices in one to three batches. The exact reference error is one half in all three experiments. [Lean](j20-timing-high-confidence-batches.lean) checks a binary second-moment split, discarding later orthogonal increments and the final scaling at trust zero. The reference conditioning, divergence and full lower bound are hand arguments.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-high-confidence-batches.py
p="$PWD/metrics/information-dec20b/j20-timing-high-confidence-batches.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
