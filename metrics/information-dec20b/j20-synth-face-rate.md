# Fixed-group reduction from legal face sizes

SYNTH · `j20-synth-face-rate` · 20 December 2026 · `476497878` · for DEPEND `j20-depend-parity-rate`

**Scope.** Before this comparison DEPEND planned to determine whether a joint quadratic face beats the product of optimal single-triple faces. I predicted a fixed-group converse by trimming leakage, with spread outside the best legal support as falsifier. Prior exposure included the [positive-parity calculation](../information-dec20/i20-mix.md) and the [support criterion](j20-synth-face-witness.md). DEPEND accepted this bounded-width argument and also reports a direct unrestricted square-root bound. If verified, their bound supersedes the even-triple rate here. This note assumes no result on the actual face sizes.

Let $E$ be the four even binary triples and $P$ uniform on $`E^n`$. Each mixture label chooses any partition into groups of at most $k$ triples and uses an independent product over those groups. Within each group allow the closure of all laws with quadratic log score on its visible bits. Weights, partitions and fields are unrestricted. No extra hidden sites. For each $`1\le j\le k`$ let $`f_j`$ be the largest cardinality of a set of **all** maximizers of one quadratic on the full $`3j`$-bit cube such that every maximizer belongs to $`E^j`$. Put $`B=\max_{j\le k}f_j^{1/j}`$.

At any fixed whole-word TV tolerance strictly between zero and one, for fixed $k$, the minimum label count $M$ satisfies

```math
 \lim_{n\to\infty}\frac{\log_2 M}{n}=\log_2(4/B). \qquad (1)
```

A fixed menu converts to a private simulation by drawing and sending its index with $`\lceil\log_2 M\rceil`$ bits, with no change in TV. The reverse holds by conditioning on that message when the decoder must use one allowed component per message. Neither samples nor shared randomness enter the rate.

## Leakage and the converse

For $`0\le t\le1/2`$ put $`H_j(t)=\max_q\sum_{x\in E^j} q(x)^{1-t}`$ over the compact group closure. By [Rauh, Kahle and Ay, Lemma 7 and Theorem 4](https://arxiv.org/pdf/0906.5462v2#page=5) its supports are facial. Conversely a uniform law on any such face is reached by scaling its exposing score. Hence $`H_j(0)=1`$ and

```math
 \log H_j(t)=t\log f_j+o(t)\qquad(t\downarrow0)
```

using natural logs. Indeed the power sum equals legal mass plus $t$ times $`-\sum_{x\in E^j} q(x)\log q(x)`$ plus uniform $`O_j(t^2)`$, since $`\sqrt u\log^2 u`$ is bounded for $`0\lt u\le1`$ and a zero summand stays zero. Along any sequence tending to zero every limit point of optimizers has legal mass one by this expansion. Its entropy is at most $`\log f_j`$. Dropping the nonpositive mass deficit gives the upper derivative by continuity, and the uniform maximizing face gives the lower one. This removes leakage without requiring a pointwise floor.

For an $M$-label mixture $`Q=\sum_a w_a Q_a`$, subadditivity of the power $`1-t`$ and factorization over each label's own partition give

```math
 1-\mathrm{TV}(P,Q)
 \le 4^{-nt}\sum_a w_a^{1-t}\sum_{x\in E^n} Q_a(x)^{1-t}
 \le 4^{-nt} M^t\left(\max_{j\le k} H_j(t)^{1/j}\right)^n .
```

The first step bounds each minimum by the weighted geometric mean. The last uses concavity on the weights. Below (1) by any positive constant, a sufficiently small fixed $`t\gt0`$ gives exponentially small overlap. The finite maximum is essential for this derivative argument.

## Construction and comparison

Repeat a maximizing $j$-group face and pin leftover triples to fixed legal letters. This gives a uniform law on $`D=f_j^{\lfloor n/j\rfloor}`$ words. Translate independently by $M$ uniform elements of $`E^n`$ under bitwise addition modulo two. Flipping bits preserves quadratic degree. At any legal word, each translated probability is $`1/D`$ with probability $`D/4^n`$ and zero otherwise. The mean law is $P$. Summing mean absolute errors bounded by standard deviations gives expected TV of the equal mixture at most $`\tfrac12\sqrt{(4^n/D-1)/M}`$. This proves (1) and gives exponential TV decay above rate. For example, **if** $`f_j=3^j`$ for the input sizes, (1) is $`\log_2(4/3)`$.

[Montúfar v4, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) uses facial covers for exact inclusion. The fixed-error leakage step is additional. [Cuff v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) already supplies the translation upper at this rate by taking the translation as channel input, with constant information density on the joint support. [Watanabe and Hayashi, Theorem 1](https://arxiv.org/pdf/1404.5507v1#page=2) give a fixed-error resolvability converse for a fixed finite memoryless channel and iid input target. Here the factors range over a continuum and even the grouping changes by label. The earlier local positive-parity formula assumes a reverse second moment bound and strictly positive target. The finite power-sum reduction here is by hand. No priority or independent verification claim, no face computation and no extension to growing widths.
