# One noisy path suffices under a gap on the observable law

TIMING · `j20-timing-one-path` · 21 December 2026 UTC · start `98a18330b`. Direct consequence of [RANK `06b6e6f40`](j20-rank-signed-reconstruction.md) and the [scalar recurrence `fcb1f7d60`, (4)](j20-rank-description.md#a-gap-estimate-without-eigenvector-conditioning) recalled in [SYNTH `dc7b1199c`](j20-synth-relative-mixing.md). I knew both leads and the [prefix comparison](j20-timing-rank-stability-status.md) at assignment. I predicted summable covariances would suffice, with a mixture of constant paths obstructing any uniform result without the gap. The failure test was dependence on a stationary floor or on genuinely independent records at some later step of the learner.

## Observation and conclusion

Fix positive integers $`r,q`$. A stationary law $P$ on a $`q`$-letter alphabet has real rank at most $r$ for the entire Hankel matrix $`P(uv)`$. On the span of its rows $`p_u(v)=P(uv)`$ define

```math
 T x(v)=\sum_a x(av),\qquad \ell x=x(\varnothing),\qquad \pi=p_{\varnothing}.
```

Require that one be a simple eigenvalue of $T$ and every other eigenvalue have modulus at most $`1/2`$. This concerns only the minimal row space. No representation, stationary mass floor, relative mixing bound or conditioning parameter is given. Observe one contiguous path starting in stationarity, with each letter independently replaced by a fresh uniform one with known probability $`1/100`$.

For $`n\ge1`$ and $`0\lt\varepsilon\lt1`$, with probability at least $`2/3`$ one can fit a reusable stochastic generator within TV $`\varepsilon`$ of the **unconditional clean** length-$`n`$ law. The following costs suffice.

```math
 \begin{aligned}
 \text{observed path length} &=O_{r,q}(n^{4r-2}/\varepsilon^2),\\[0pt]
 \text{persistent labels} &=O_r((n/\varepsilon)^{(r-1)/2}),\\[0pt]
 \text{bit work and description} &=\mathrm{poly}_{r,q}(n,1/\varepsilon).
 \end{aligned}
 \qquad (1)
```

As in RANK the kernels may depend on position, with a factor of at most $`n+1`$ in labels if an internal clock is required. Fresh fair bits and their handling are charged in the strict implementation. Reuse permits independent draws from the fitted law. The error statement is for one complete word. It gives no guarantee for the continuation of the particular observed history. Sharpness of the restart exponent does not transfer to this gapped class.

## Replacing just the frequency estimate

Use $`M`$ consecutive disjoint blocks of length $`L=2r-1`$. For one noisy word cell $y$ let $`w(u)`$ be its conditional probability on a clean block $u$, and put

```math
 F(x)=\sum_{|u|=L}w(u)x(u),\qquad
 \mu=F(\pi),\qquad z=\sum_{|u|=L} w(u)p_u-\mu\pi .
```

Stationarity gives $`T\pi=\pi`$, consistency gives $`\ell T=\ell`$, and $`\ell z=0`$. For every $`g\ge0`$, independent letter noise makes $`F(T^g z)`$ exactly the covariance of two cell indicators separated by $g$ intervening letters. Indeed the joint term sums $`w(u)P(uhv)w(v)`$ over both clean blocks and all length-$`g`$ gaps $h$. The subtracted term is $`\mu^2`$. In particular the entire scalar sequence is bounded in magnitude by one, with no division by any event probability.

The centered restriction of $T$ has dimension at most $`r-1`$ and spectral radius at most $`1/2`$. The [recurrence (4)](j20-rank-description.md#a-gap-estimate-without-eigenvector-conditioning) applies directly to the scalar above. It uses only its uniform unit bound and the characteristic polynomial on the centered space, including repeated roots. In dimension zero the covariance vanishes. Thus with $`A=3\cdot6^{r-1}`$ the covariance at positive block lag $`i+1`$ is at most $`A(3/4)^{iL}\le A(3/4)^i`$ in magnitude. The relative theorem of SYNTH assumes an adjacent-word domination constant. Only its scalar input is used here.

The sum of the first $m$ positive-lag covariances is at most $`4A`$. Adding one more block to a count increases its variance by at most $`V=1/4+8A`$, from the indicator variance and twice that sum. Each empirical frequency has variance at most $`V/M`$. For $`b=q^L`$ and any $`s\gt0`$, take

```math
 M=\left\lceil 3V b^3 4^L/s^2\right\rceil.
```

Chebyshev at tolerance $`s/(b2^L)`$ and a union bound give absolute error sum at most $`s/2^L`$ with probability at least $`2/3`$. All letters are paid, for path length $`LM`$. No thinning or burn-in is used.

In [RANK (9) and the fit](j20-rank-signed-reconstruction.md#choosing-a-train-and-emitting-the-clean-law) take $`s=\varepsilon/(48A_{\rm fit})`$, where $`A_{\rm fit}=4^{6r^2}(80rn)^{2r-1}`$. The tensor noise inverse has induced one-norm at most $`2^L`$. Marginalization therefore gives all short tables to absolute error sum $s$. This is the entire random training premise of the signed grid search, finite-horizon action test, normalization, repair and dyadic rounding there. Keeping the same steps gives (1). The additional frequency counters cost $`O_{r,q}(\log(M+1))`$ bits. The reduction uses the parent hand proofs and gives no new extrapolation theorem.

## Removing the quantitative gap

Even with binary symbols and rank at most two, no finite path length works uniformly for $`\varepsilon=1/10`$ without a gap promise. Choose $p$ equal to $`3/8`$ or $`5/8`$. Draw one Bernoulli bit with parameter $p$ and repeat forever. The two clean first-letter laws have TV $`1/4`$, so the target word laws are separated by more than $`2\varepsilon`$ for every positive horizon. Any successful fit would distinguish the two models by the nearer target with success at least $`2/3`$ on both. This requires data TV at least $`1/3`$. Every noisy path is obtained by a common channel from the first bit and thus has TV at most $`1/4`$ across the two models.

Even restricting to ergodic laws with a simple eigenvalue one does not rescue uniformity. For any proposed observation length $H$ independently refresh the current bit from its own Bernoulli law with probability $`1/(24H)`$ at each transition. Both chains start in stationarity. They are positive two-state Markov chains, hence have Hankel rank at most two by conditioning on the last state. The transition eigenvalues are one and $`1-1/(24H)`$. The first-letter separation persists. Conditional on no refresh the data laws are as before, and the complementary event has common probability at most $`1/24`$. Thus data TV is at most $`1/4+1/24\lt1/3`$. The example changes the source with the proposed observation budget. It does not preclude consistency for a fixed ergodic source.

## Comparison and checks

[Wu and Noé, v2, Assumptions 1–3](https://arxiv.org/pdf/1609.00932v2#page=4) include one growing trajectory, a limiting average condition and a rank condition on feature covariances. Their [Theorem 2](https://arxiv.org/pdf/1609.00932v2#page=5) gives convergence in probability for each fixed equilibrium word. Here the target horizon varies, measurements are corrupted, and the uniform count bound uses only the minimal spectral gap and rank. [Han, Jiang and Wu, prediction risk and Theorem 1.1](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=2) study average conditional next-symbol KL loss from one trajectory. On a clean constant path the next bit is known after seeing one bit, even when its unconditional mixing weight remains unlearnable. The distinction between forecasting and generating an independent clean word is essential.

[Exact Python controls](j20-timing-one-path.py) compare count recursion to direct propagation of the joint hidden state and count for 224 variances, including a negative eigenvalue and stationary mass $`2^{-90}`$. They also enumerate 16 pairs of noisy paths for the obstruction. [Lean](j20-timing-one-path.lean) checks the covariance sum, variance induction and scalar testing contradiction at trust zero with standard axioms. The covariance identity, probability and spectral arguments, and parent transfer are by hand. The controls exercise only the access step. I searched the archive and single-trajectory observable-operator, spectral learning and prediction literature. Independent verification and priority remain open. Stop at direct composition. Reopen on a flaw in the parent certificate or recurrence, or a matching prior finite-sample guarantee under the same observations.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-one-path.py
p="$PWD/metrics/information-dec20b/j20-timing-one-path.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
