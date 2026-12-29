# Average the surviving ranks

**PRODUCT · circuit · candidate.** The loss in [the maximum support argument (3)](products.md#one-outage-and-one-rank-calculation) can be removed even with partial repair at each individual product. Keep the same class and reachable instance. Put $`\eta=E/p_0`$ for the fraction of erased senders, and $`k=|I|`$ for one product. Give the bank knowledge of the entire outage. Let $`\pi`$ be its probability of handling all inputs of the experiment at once, on a uniform outage of exactly $E$ senders. It can choose different retained query sets, output matrices and low-degree functions after the outage, as before. Then

```math
                  H\ge \pi(1-\beta)\alpha S D Q\,\eta^t .            \qquad (13)
```

There is no size cutoff in (13). A stronger permission allows each product to keep operating even when up to half the expected number of erasures in its own support actually occur. In this case replace $`\eta`$ in (13) by $`\eta/8`$. The output of such a product may use **any** surviving subset inside its fixed pool, still subject to the degree cap on its sender factor and the same separation of the query factor. This covers local rerouting and even arbitrary interpolation from the surviving subset if the result has the required degree there.

## One estimate per physical product

The identity (4) has rank $`S D|\mathcal J|`$ on any retained query set. For a fixed outage the contribution of an operating slot is at most $`\sum_{j=1}^{\min(t,k)}\binom{k}{j}`$, because the scalar difference removes the constant. For $`0\lt x\le1`$ this is at most $`x^{-t}(1+x)^k`$. In the strict case the chance to operate is at most $`\exp(-\eta k)`$ by sampling without replacement. Taking $`x=\eta`$ gives expected rank at most $`\eta^{-t}`$.

For the relaxed case let $Y$ count erasures among these $k$ senders. Expand $`2^{k-Y}`$ as the product of one plus each survival indicator. A specified $j$-subset survives with probability at most $`(1-\eta)^j`$, by successively checking those positions. Consequently

```math
     \mathbb E\,2^{-Y}\le(1-\eta/2)^k,\qquad
     \Pr[Y\le\eta k/2]\le \exp\big(-(1-\ln 2)\eta k/2\big)
                        \le \exp(-\eta k/8).
```

Use $`x=\eta/8`$. Sum the individual expectations. On any successful outage the sum of ranks must cover at least $`(1-\beta)\alpha S D Q`$ by the fixed-outage argument. This proves both assertions. It is unnecessary to average the identity matrices themselves or to keep the output wiring fixed from outage to outage. If one physical slot has $`m_0`$ alternative pools, the very same estimates apply with $`m_0H`$ in place of $H$. The bound requires a common outage across the requests, even though the right inputs all differ.

In particular for $`t=1`$ there is a linear loss in the erasure fraction, with **no logarithmic loss**. For the original $E$ this still excludes any fixed power saving under $`t=o(\log\log n)`$ and $`m_0=S^{o(1)}`$. For arbitrary degree caps the condition is $`t\log(8/\eta)+\log m_0=o(\log S)`$.

## A sharper scale with a constant rate code

Use the [linear encoder and positive local decoder](../l3-joint-operands/decoder.md) at `51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a`. Take $`S=2^{\lfloor\sigma\log_2 n\rfloor}`$ and $`p=2^{64}S`$. Only linearity and recovery with fewer than $S$ arbitrary faults are needed. The previous [construction of masks](reachable.md#columns-and-order) still works. It uses just the size of $S$, the code entries, and $`V\le S/16`$. In particular $`2D+V+f+O(\log n)\lt S`$ still ensures visibility, and $`p\lt n`$ eventually for every fixed $`0\lt\sigma\lt1`$. For each $`0\lt E\le S/16`$ take $`V=\lfloor S/16\rfloor`$ or reduce $V$ as needed. Both the mixed identity and the coefficient recovery apply. The systematic code has no nonzero word of weight at most $`E+V`$ by the stated recovery guarantee.

* Take $`V=E=\lfloor S/(2^{80}(1+\log_2 p))\rfloor`$. Even withholding the receivers this fits the initial budget of the [digit network](refresh.md#keep-the-exceptions-stable) with $`\log_2 p`$ binary levels. The erasures are a **vanishing fraction**, and $`Q=\Theta(nS/\log n)`$. For constant $`\pi,\alpha,1-\beta\gt0`$ and fixed pools, the price per request is $`\Omega(S^2/(\log n)^t)`$ for fixed $t$. It is $`S^{2-o(1)}`$ or larger for $`t=o(\log n/\log\log n)`$.
* For the single exchange, take $`V=E=\lfloor S/16\rfloor`$. This is a small fixed fraction of senders, within the code's budget. It need not fit the repeated routing budget. Then (13) gives $`\Omega(Q S^2)`$ for every fixed $t$, even in the relaxed case. This is sharp up to a constant for the outage-aware model. Use one slot per sending position, each of the $D$ inner coordinates and each query for the direct coded product. After erasures use a linear left inverse for the surviving code, which exists by recovery, and add the products. For $`t=o(\log n)`$ the lower price remains $`Q S^{2-o(1)}`$ or larger.

Finally this code also improves the **restricted upper price** (6). Replace $a$ in the routing budget by $`\log_2 p`$, take binary digits, keep the two original margins and the $`d,q`$ of the scan, and take the least odd $`K_*`$ as in that proof. There are $`O(p\log n)`$ edge occurrences. Decode a position set in $`O(p\log(2S))`$ gates by (34) there. Encoding the repaired short list by direct linear forms was already charged, and the last hop uses base positions. Thus $`E_n`$ in (6) can be replaced by $`2^{O(\sqrt u)}`$. An independent version error probability at most $`n^{-10}`$ gives probability $`2^{-\Omega(S)}`$ of exceeding the initial budget. Indeed for $`j=1+\lfloor E_*/2\rfloor=\Theta(S/u)`$ the union bound is at most $`(p n^{-10})^j`$. The common sequence failure has the same exponential order. The original amplification scale therefore suffices for this routing. This calculation retains [the rank restriction (8)](refresh.md#hypothesis-on-rank-and-information).
