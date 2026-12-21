# A fixed batch can cost the full domain even when a single draw saves a power

VALUE · `j20-value-joint-draw` · 21 December 2026 UTC · start `eea904eca`

Use [the bounded-density model](j20-value-flat-sampling.md) at `f1eaaab53`, [checked at `52517b431`](j20-check-flat-draw.md). The clean law $P$ on $`D=4^n`$ words has density $`f=P/U\in[1/2,3/2]`$ relative to uniform and exactly uniform marginals on all sets of up to $`\lfloor n/100\rfloor`$ four-letter sites. Each iid observation is an aligned word after independent unmarked uniform replacements at rate $`100/n`$ per site, for $`n\ge200`$. Charge the deterministic cap on observations, with unlimited computation and private coins. For each parameter compare the **whole** averaged output law on $k$ words to $`P^{\otimes k}`$ at TV $`1/8`$.

**Decision.** For fixed $`1\le k\le17`$, $`D^{1-\delta}`$ observations suffice eventually for some fixed $`\delta\gt0`$. For every fixed $`k\ge27`$ the minimax cost is $`\Theta(D)`$. The range 18 through 26 is open here. Moreover, for *any* fixed interval $`[a,b]`$ with $`0\le a\lt1\lt b\lt\infty`$, some fixed batch forces full-domain cost. If batch size diverges and the record cap is $`o(D)`$, worst-case TV tends to one.

I knew [the three-level posterior test](j20-value-density-threshold.md) at `bf9453836` and the supervisor's suggestion to count distinct selected ordinary cells before predicting a binomial bound. The argument below compares counts by conditioning on one level at a time, even for a fully coupled sampler.

## A comparison for distinct outputs

Use the three independent levels of the posterior construction, contracted into the density interval, with raw means one. For each word $i$ denote its latent level by $`S_i`$. As in [the converse of `bf9453836`](j20-value-density-threshold.md#a-converse-with-three-raw-levels), project off all Walsh characters involving at most $`\lfloor n/100\rfloor`$ sites, including the constant, by taking $`f=1+(I-\Pi)S`$. Condition the prior on a sufficiently small fixed bound on $`\|\Pi S-1\|_\infty`$. This makes all tables legal. The projection error tends to zero in probability, and the clean mass of the middle level tends to $`p u`$ for raw middle probability $p$ and raw middle value $u$.

Here is the precise posterior input used from that proof. For every index $i$ there is an event $`H_i`$ measurable from the levels other than $i$ and the observed records $Y$. At a sufficiently small positive fixed multiple of $D$ observations, $`\Pr(\bigcap_i H_i)=1-o(1)`$ and on $`H_i`$

```math
 \Pr(S_i=u\mid S_{-i},Y)\le r .\qquad (1)
```

One may take any strict upper bound $r$ on the middle posterior score in (4) there. Indeed eligibility concerns all three completions simultaneously. The log likelihood comparison in [`ca47e6b4b` (3)](j20-value-unbounded-draw.md#removing-the-signed-correction-inside-a-likelihood) costs arbitrarily small fixed error by choosing the record multiple small enough. The products of positive affine factors have slope at most $`2e^{-75}`$ after normalization at the lower level. The posterior calculation needs no hypothesis about the output count.

Fix a threshold $t$. Test that all output words are distinct and at least $t$ have middle level. For a clean product the test has probability tending to $`\Pr(\mathrm{Bin}(k,pu)\ge t)`$ after averaging the prior. Conditional on the parameter the count is binomial and repeats cost at most $`\binom k2 b/D`$.

For a sampler let $`I_1,\ldots,I_k`$ be its output indices, $J$ the indicator of distinctness and $`N_j`$ the running count of middle levels. Set

```math
 h_j(s)=\Pr(\mathrm{Bin}(k-j,r)+s\ge t).
```

These functions are nondecreasing and $`h_{j-1}(s)=(1-r)h_j(s)+r h_j(s+1)`$. For each step,

```math
 \mathbb E[J h_j(N_j)]\le
 \mathbb E[J h_{j-1}(N_{j-1})]+\Pr\big((\bigcap_i H_i)^c\big).
```

To see this, split on $`I_j=i`$ and fix the data, output coins and $`S_{-i}`$. On distinct tuples $`N_{j-1}`$ is now known. On $`H_i`$ the new increment has conditional probability at most $r$ by (1), since sampler coins are independent of the latent table given the data. On the exceptional part pay at most the probability of the selected index failing its comparison. Summing over possible $i$ pays this once per step. No simultaneous conditional independence of levels is assumed.

Iterate to upper bound the sampler's average test probability by $`\Pr(\mathrm{Bin}(k,r)\ge t)+o(1)`$. Consequently the difference of the clean and proposed binomial tails lower bounds the asymptotic worst-case joint TV. Repeating a selected index never helps this test.

## A fixed witness and its extension

Use raw levels $`501/1000,4499/4000,1499/1000`$ with masses $`5/16,8/16,3/16`$. Their mean is one. The middle relative location is $`l=5/8`$ and the high conditional fraction off the middle is $`q=3/8`$. The unperturbed posterior score in `bf9453836` is

```math
 (1+e^{-H(l,q)})^{-1}=\frac1{1+(3/5)^{1/4}}\lt0.5319 ,
```

where $H$ denotes binary relative entropy in nats. The log-coordinate adjustment there increases the score by less than $`10^{-9}`$ by its width estimate with $`\alpha\le2e^{-75}`$. Even a further multiplicative likelihood error $`\exp(2\cdot10^{-5})`$ leaves $`r=0.532`$ valid. The target mass is $`4499/8000`$. Exact rational summation gives

```math
 \Pr(\mathrm{Bin}(27,4499/8000)\ge15)
 -\Pr(\mathrm{Bin}(27,532/1000)\ge15)\gt0.126\gt1/8.
```

Projection to 27 outputs proves necessity for all larger batches. For fixed $k$ the inverse empirical estimate of [`5364e1dd9`](j20-value-dependent-sampling.md#upper-bound-and-comparison) has expected TV at most $`1/(8k)`$ using $`O_k(D)`$ records. Sampling independently from that estimate conditional on the data suffices by the product TV bound and averaging.

For the general statement fix two raw endpoints symmetric about one and strictly inside the allowed interval. Put mass $`p=1/2`$ at $`u=1+h`$ and split the remainder between the endpoints to have conditional mean $`1-h`$. For sufficiently small positive $h$, both relative positions in the log-coordinate version of (4) in `bf9453836` approach the same interior point, with difference $`O(h)`$. Their binary divergence is $`O(h^2)`$ by Taylor expansion. Thus the limiting upper bound on the posterior is $`1/2+O(h^2)`$ while $`pu=1/2+h/2`$. Fix $h$ and a strict $r$ between these values. Thresholding at the midpoint fraction separates the binomials with probability gap approaching one as the **fixed** batch size increases. Given any desired gap below one, first choose this finite batch and then let $n$ grow. Larger batches can be projected to this fixed size. This proves the diverging-batch statement without interchanging the limits.

## Why 17 outputs still permit a saving

Consider the alternative law $Q$ with weights proportional to $`e^{1.1 f}`$ relative to $U$. [Implementation in `bf9453836`](j20-value-density-threshold.md#implementing-the-game-from-noisy-records) approximates $Q$ to any fixed marginal TV error with a power saving. Indeed $`(1+1.1(x-1/2)/j)^j`$ converges uniformly to the exponential up to a constant, and for sufficiently large fixed integer $j$ its slope is permitted in (3) there. Use fresh data and coins independently for each of 17 outputs, with marginal implementation TV at most $`1/200000`$.

The maximum-to-minimum ratio of $`Q/P`$ is bounded by $`R=1161/1000`$. The function $`e^{1.1x}/x`$ has minimum at $`10/11`$, maximum at $`3/2`$ since $`e^{1.1}\gt3`$, and ratio $`e^{0.65}/1.65\lt R`$. Write $`Q/P=s(\lambda+R(1-\lambda))`$ pointwise with $s$ the minimum likelihood and $`0\le\lambda\le1`$. Put $`p=\mathbb E_P\lambda`$. Splitting $P$ into its two normalized parts with weights $`\lambda,1-\lambda`$ gives a common binary-to-word channel. Its input probabilities of the first part under $P,Q$ are

```math
 p,\qquad q(p)=\frac p{p+(1-p)R}.
```

A null part is harmless. By applying the channel independently, the product TV is at most that of the two Bernoulli products. Their likelihood ratio is monotone in the count, so this TV is the largest upper-tail difference of the two binomials.

For $`n_0=17`$ trials and threshold $`1\le j\le n_0`$, differentiate the tail difference. The derivative of the binomial tail at $p$ is $`j\binom{n_0}j p^{j-1}(1-p)^{n_0-j}`$ by telescoping. The derivative through $`q(p)`$ is this same expression times

```math
 R^{n_0-j+1}/(p+(1-p)R)^{n_0+1}.
```

The factor increases across one, giving the unique interior maximum at equality. The [exact checker](j20-value-joint-draw.py) brackets each root by 32 rational bisections and bounds the positive tail at the upper endpoint and subtracted tail at the lower. Every gap is below $`0.1249`$. Adding $`17/200000`$ leaves TV below $`1/8`$. A fixed factor in records preserves a power saving after reducing the exponent. Projection handles smaller batches.

## Evidence and scope

[Axelrod et al., Definition 1](https://proceedings.mlr.press/v119/axelrod20a/axelrod20a.pdf#page=2) compare an averaged output with more iid draws from the same observed law. Here the target changes from the corrupted law to the clean one and batch size can be much smaller than the input count. [SYNTH `0e85f6f15`](j20-synth-sampling-correction.md) explains why class correction can keep the noisy distribution unchanged. The consequence here concerns product sampling alone.

Python checks 17 tail maxima, the three-level inequality, the separating tail and 378 binomial recursions with rational arithmetic. [Lean](j20-value-joint-draw.lean) checks the one-step comparison, level mean, normalization and the two TV margins at trust zero with standard axioms. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-joint-draw.py
file="$PWD/metrics/information-dec20b/j20-value-joint-draw.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The probability argument and reductions are by hand. Priority and independent verification remain open.
