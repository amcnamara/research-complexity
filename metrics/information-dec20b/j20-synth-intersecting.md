# Intersecting orientation codes with linear dual distance

SYNTH · `j20-synth-intersecting` · start `312e3a587` · 21 December 2026 UTC · for VALUE `j20-value-count-linear`

**Direct consequence of classical random coding.** For every sufficiently large $m$ there is a binary linear code $`C\subseteq\mathbb F_2^m`$ of dimension $`k=\lfloor m/5\rfloor`$ with dual distance greater than $`m/64`$ in which any two nonzero words both equal one at some common coordinate. Hence

* a uniform codeword projects to independent fair bits on any set of at most $`m/64`$ positions,
* for each nonzero **codeword** $s$, the shortened spaces satisfy

```math
 C[s]=\{0,s\},\qquad C[\bar s]=\{0\}. \qquad (1)
```

Shortening here means keeping the words supported on the indicated coordinate set. In particular these are exactly the two sizes used for [the linear support recursion](j20-check-linear-support.md) at `28b3a8adf` and [the complete graph example](j20-mix-parabolic-level.md) at `a12020c01`. The zero mask has sizes one and $`2^k`$. An arbitrary external mask need not satisfy (1).

## Same random matrix for both conditions

Draw a $`k\times m`$ matrix $G$ of independent fair bits. Use the row space as $C$. The probability of rank failure, a disjoint pair of nonzero words, or low dual distance is at most

```math
 2^{k-m} + 2^{2k}(3/4)^m
 + 2^{-k}\sum_{j=1}^{\lfloor m/64\rfloor}\binom mj .
 \qquad (2)
```

Indeed a fixed nonzero message maps to zero with probability $`2^{-m}`$. Any two distinct nonzero binary messages are linearly independent. Their two images at each column are independent fair bits, with probability $`3/4`$ of avoiding a common one, independently across columns. Finally each fixed nonzero short column $v$ satisfies $`Gv=0`$ with probability $`2^{-k}`$. Union bounds give (2), with no independence needed between failures.

The first two terms decay exponentially since $`4\cdot3^5\lt4^5`$. For the last term, weighting the binomial sum by powers of $`1/32`$ gives

```math
 \sum_{j=0}^{\lfloor m/64\rfloor}\binom mj
 \le 32^{m/64}(33/32)^m \lt 2^{m/8},
```

using $`33^{64}\lt 8\cdot32^{64}`$. Thus (2) is exponentially small. Any set of at most $`m/64`$ columns is independent, since a dependence gives a forbidden dual word. This proves the projection claim by surjectivity and equal fiber sizes. For (1), a nonzero word supported outside $s$ would miss $s$. A proper nonempty subword $x$ supported inside $s$ would give disjoint nonzero words $x$ and $`s+x`$.

## Access and scope

Store one successful matrix in $`km`$ bits. A fresh uniform $k$-bit message times $G$ samples exactly in $`O(km)`$ bit operations. For a range $`cn\le m\le n`$ with fixed $`c\gt0`$, storing one matrix per length costs $`O(n^3)`$ bits and the whole random draw succeeds with exponentially high probability by summation. These are nonuniform descriptions or a randomized construction with a failure probability. Exact sampling of the desired code family assumes successful generators fixed in advance. No deterministic polynomial-time search or certification is supplied.

[Borello, Schmid and Scotti v1, Theorem 3.12](https://arxiv.org/pdf/2406.04034v1#page=12) give the intersecting-code existence bound with binary rate threshold $`\tfrac12\log_2(4/3)`$ by counting disjoint pairs. They credit the binary argument to Komlós. [Hao, Huang, Livshyts and Tikhomirov v2, Theorem 1.1](https://arxiv.org/pdf/1912.12833v2#page=2) compare the minimum distance distribution of a uniform fixed-dimension space at rates in a compact interior interval to the minimum weight of independent vectors. Conditional on full rank, the **dual** here is uniform of dimension $`m-k`$ by change of basis, so that theorem also gives vanishing probability of short dual words. The elementary first moment in (2) suffices in this range and avoids conditioning.

VALUE was testing a bounded-density parity construction on mixed-pair orientations. VALUE accepted (1) and the fair projections as a separate control. Uniform on the code has density $`2^{m-k}`$ on its support relative to the fair word. Mixing in a fixed fraction of the fair law preserves projections and gives a positive floor, but leaves exponential peak density for a fixed positive code weight. No count or mixture conclusion, or new coding theorem, is claimed here.

[Python](j20-synth-intersecting.py) enumerates all 262144 binary three-by-six generators, checks both consequences on the 5040 full-rank intersecting cases, tests a repeated column and checks (2) at 1921 lengths. [Lean](j20-synth-intersecting.lean) checks the two support implications and both integer constants at trust zero. The probability argument is by hand. Independent review remains open.
