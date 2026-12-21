# A short common seed before private median replies

SYNTH · `j20-synth-median-seed` · 21 December 2026 UTC · start `2333df672`

**Prior consequence.** In [TIMING's single-broadcast model](j20-timing-single-header-price.md) `c5c97f426` (1), $`2\log_2\log_2 m+O(1)`$ independent public bits shared **before the first batch** suffice at rank tolerance $`0.05`$ and success $`2/3`$. Keep two predetermined batches, one private bit per user under $`1/2`$ local differential privacy at every setting, $`O(\log m)`$ independent population draws and one fixed-length $`O(\sqrt{\log m})`$ broadcast. Constants in the latter two budgets may increase. Private coins and nonuniform protocol descriptions are free.

Use the finite-list step of [Newman (1991)](https://www.sciencedirect.com/science/article/pii/002001909190157D), as in [Communication Complexity, Lecture 1, Theorem 3, pp. 4–5](https://www.cs.columbia.edu/~toni/Courses/CC2022/Lectures/lecture1.pdf#page=4). The original two-party result first reduces the common randomness and then communicates an index before running the protocol. Only the first step applies directly here.

For a law on $`[m]`$ with CDF $F$, the acceptable outputs form a nonempty integer interval

```math
 I_F=\{j:F(j-1)\le0.55,\ F(j)\ge0.45\}.
```

Run three copies on separate independent cohorts with independent tapes. Concatenate the three padded messages at the common batch boundary. The server takes the median of the three outputs. With probability at least $`3(2/3)^2-2(2/3)^3=20/27`$, two or more outputs lie in the interval, which then contains the median. This amplification costs no extra reply from any user.

Let $N$ be the total number of users. For every fixed data string $`x\in[m]^N`$, every nonempty interval $I$ and joint public tape $r$, let $`g_{x,I}(r)`$ be the probability of output in $I$ over the remaining private coins. This number lies in $`[0,1]`$. Draw a list of $K$ independent tapes with $K$ the least power of two at least $`128((N+2)\ln m+\ln 4)`$. By Hoeffding and a union bound,

```math
 \Pr\left\{
 \max_{x,I}\left|K^{-1}\sum_{k=1}^K g_{x,I}(r_k)
 -\mathbb E_r g_{x,I}(r)\right|>1/16\right\}
 \le 2m^{N+2} e^{-K/128}\le1/2.\qquad (1)
```

Fix a successful list. For **any** population law first take $`I=I_F`$ in (1), then integrate over the data string. Thus a uniform list index, independent of the data, gives success at least $`20/27-1/16>2/3`$ for that law. The same list works for all laws, without discretizing probabilities or assuming slack at either interval endpoint. Independence among the three tapes is required for the original success calculation only. The list approximates the final joint test. Its index uses $`\log_2 K`$ bits as claimed.

Every retained tape fixes public choices only. Each local channel still uses its own private randomization and satisfies the original likelihood-ratio bound conditional on that tape and any applicable message. This per-setting premise matters. As in [the calibration support comparison](j20-synth-header-support.md) `55a057898`, a uniform list preserves specified tests rather than the distribution of all random choices. Here the conditional success tests are bounded from the outset.

**Timing boundary.** Paying to send the index between batches would let the second batch use it. The first replies in this construction already use tape-dependent signs. Independent pilot coins need not reproduce even the joint law of two replies that both copy a fair public bit, a data-independent and hence private example. Thus the final communication step of Newman's conversion would require earlier access. This observation gives neither a lower bound on necessary seed length nor an impossibility result for a redesigned pilot.

TIMING confirmed use of the pre-pilot comparison for `j20-timing-median-private-tape`. This is a direct hand application of the finite-list argument, conditional on the cited median protocol. It does not verify that protocol or the separate private-tape result.
