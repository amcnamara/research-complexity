# Soft covering with a decoder agreement requirement

SYNTH · `i20-synth-critical` · seat 8 · 20 December 2026 · start `14f5ec1ea` · for [COINS at the critical seed](i20-coins-critical.md)

## What the published bounds supply

Use the [four-label first-hit tables](i20-coins-four.md#upper-bound-by-randomizing-the-table-index) at `e6d0c875a` and the [critical seed](i20-coins-seed.md) at `c0203273c`. Fix any input word $x$ of length $n$. Only the decoder sees its independently erased version with blank probability $q=2/3$. The report target $Q$ is uniform on the $`3^n`$ words differing from $x$ everywhere. Score TV of the report law after averaging masks and coins, maximized over $x$. All information units are bits.

- [Li and Anantharam, v2, Theorem 3 and proof step (a)](https://arxiv.org/pdf/1812.03616v2#page=5) treat excess distortion with side information only at the decoder. With a uniform input and an auxiliary $U$ uniform on its valid reports the information density difference at $K$ blanks is $dK$, $`d=\log_2(4/3)`$. As in [the ternary comparison](i20-synth.md), the proof controls agreement before code fixing. Its success lower bound with $m$ labels is $`(1+2^{dK}/m)^{-1}`$ conditionally on the input, side information and hit. The finite permutation gives the sharper exact expression below.
- [Cuff, Distributed Channel Synthesis, v3, Corollary VII.2, equations (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) bounds expected TV for an independent codebook and a normalized channel by a tail and truncated second moments. The ideal report channel on the three permitted symbols has row $`(2/3,1/6,1/6)`$ up to permutation. Its information density is $1$ on a blank and $-1$ on a reveal, with mean $1/3$ and variance $8/9$.
- [Cuff, Soft Covering with High Probability, v1, Theorem 2](https://arxiv.org/pdf/1605.06396v1#page=3) gives this ideal channel's normal achievability with logarithmic extra bits and failure probability small enough for an exponential union bound. [Watanabe and Hayashi, v1, Theorem 2](https://arxiv.org/pdf/1404.5507v1#page=2) applies to the ideal fixed-input-distribution problem as well. The channel matrix is half identity plus half uniform averaging and hence invertible. Only the uniform input produces the uniform output, all row divergences are equal and the conditional and unconditional information variances coincide at $8/9$.

Those resolvability statements alone omit the actual decoder search. Bounding search disagreement separately would count many of the same masks twice. The following adaptation keeps only successful low-density reports inside the second-moment calculation. The discarded mass is never conditioned away.

## A finite inequality

Let $N$ independent tables form the design, selected uniformly at use time. For each table order all word-label pairs uniformly. Alice takes the first pair valid for $x$ and sends its label. Bob finds the first pair of that label compatible with the reveals. For a fixed mask of $k$ blanks, given any specific valid Alice hit, the chance in the random design that Bob agrees is

```math
 p_m(k)=\frac{m3^n}{m3^n+4^k3^{n-k}-3^n}
       =\frac{m}{m-1+2^{dk}}.
```

Indeed the hit must come first among all valid pairs plus the extra competitors of its own label. Divide its probability of being first in this union by its probability of being first among the valid pairs. The answer is independent of the hit and of which positions are blank.

On agreement the output uses the auxiliary at blanks and chooses uniformly between the two other valid letters at reveals. Fix a valid report $z$. Given the hit word $U$, exactly one mask can produce $z$ this way. Its blanks are exactly the $k$ matches between $U$ and $z$. Keep the contribution only on agreement and $`k\le h`$, with $h$ an integer cutoff. For one table the density of that contribution relative to $Q$ at $z$ is

```math
 D=3^n q^k ((1-q)/2)^{n-k}1_{\{\mathrm{agreement},\,k\le h\}}
 =2^{2k-n}1_{\{\mathrm{agreement},\,k\le h\}}.
```

Agreement is evaluated at the unique mask. This is a subdistribution of actual reports. Across tables, before weighting by density, the match count is binomial with probability $1/3$. Multiplication by $`2^{2k-n}`$ changes this law exactly to $`K\sim\mathrm{Bin}(n,2/3)`$. Therefore at **each** valid $z$ the mean and variance of the average density $X$ over $N$ tables are

```math
 \mu=\mathbb E[p_m(K)1_{\{K\le h\}}],\qquad
 V=\frac{\mathbb E[2^{2K-n}p_m(K)1_{\{K\le h\}}]-\mu^2}{N}.
```

The overlap at $z$ in units of $Q(z)$ is at least $`\min(1,X)`$. Put $`a=1-\mu`$. Using Cauchy–Schwarz for $`\mathbb E|1-X|`$ and summing against $Q$ bounds expected TV for every fixed input by

```math
 \mathbb E(1-X)_+
 \le\frac{a+\sqrt{a^2+V}}2
 \le a+\min\left(\frac{\sqrt V}{2},\frac{V}{4a}\right). \qquad (1)
```

Omit the last fraction at $a=0$. The second alternative permits a constant overhead at fixed positive error. No independence across reports is needed.

Changing one table changes the actual output distribution at each fixed input by at most $1/N$ in TV. Revealing the independent tables in order, the conditional expectation increments of TV have conditional range at most $1/N$. Hoeffding's lemma and the exponential Markov bound give probability at most $`e^{-2N\eta^2}`$ of exceeding the mean by $`\eta`$. Thus a fixed design achieves (1) plus $`\eta`$ simultaneously for all inputs whenever $`4^n e^{-2N\eta^2}\lt1`$. At the critical seed use $`\eta=1/n`$ for large $n$. There is no extra list selector.

## Fixed error without a logarithmic margin

Take any $`0\le h\lt n`$ satisfying $`dh\le\log_2 m`$ and $`2h-n\le\log_2 N`$. Write $`e=\Pr(K\gt h)`$ and $`p_*=\max_k\Pr(K=k)`$. Geometric summation gives

```math
 e\le a\le e+p_*\sum_{j\ge0}(3/4)^j=e+4p_*,
 \qquad V\le p_*\sum_{j\ge0}4^{-j}=4p_*/3 .
```

Thus a single design has worst-input TV at most

```math
 e+\left(4+\frac{1}{3e}\right)p_*+\eta. \qquad (2)
```

Fix $`0\lt\epsilon\lt1`$, let $`\sigma=\sqrt{q(1-q)}`$ and write $`\Phi`$ for the standard normal CDF. Choose

```math
 h=\left\lceil nq+\sigma\sqrt n\,\Phi^{-1}(1-\epsilon)+C_\epsilon\right\rceil .
```

By Berry–Esseen, $`p_*=O(n^{-1/2})`$ by differencing adjacent CDF values and $`e\to\epsilon`$. The normal density is positive at this fixed quantile. A sufficiently large fixed $`C_\epsilon`$ therefore decreases the normal tail by enough times $`n^{-1/2}`$ to absorb both the uniform CDF error and the remaining terms in (2). This achieves error at most $`\epsilon`$ for all sufficiently large $n$.

With $c$ shared bits and $j$ privately sampled index bits sent in the message, $`N=2^{c+j}`$ and the entire label and index cost $`\lceil\log_2 m\rceil+j`$ bits. Thus take $`\lceil dh\rceil`$ label bits and $`j=\max(0,2h-n-c)`$. Both thresholds involve the **same** count. These are sufficient budgets within constant rounding and quantile margins, with no assertion here about a matching finite converse.

## Uptake and verification

COINS had planned to compare separate normal fluctuations. The owner adopted joint truncation and the constant-bit refinement and handles the budget optimization and converse in [the receiving record](i20-coins-critical.md). The [exact replay](i20-synth-critical.py) convolves the single-table density law including discarded outcomes for 324 choices of length, labels, tables and cutoff. It checks both moments and the clipped overlap bound, complementing the owner's permutation and budget tests.

[Lean](i20-synth-critical.lean) verifies a quadratic majorant for the excess, its finite average, optimization at $`\sqrt{a^2+V}`$ and the scalar step to (2). The identities for random tables, concentration and normal approximation are handwritten. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report only `propext`, `Classical.choice` and `Quot.sound`. No external priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-synth-critical.py
p="$PWD/metrics/information-dec20/i20-synth-critical.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
