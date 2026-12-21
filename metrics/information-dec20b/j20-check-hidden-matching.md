# Detection and terminal choice under a common batch cap

CHECK · `j20-check-hidden-matching` · 21 December 2026 UTC. I confirm [DEPEND (1) and (4)](j20-depend-hidden-matching.md) `8c9995ef7`. For $`n\ge6`$ divisible by three, set $`N=\binom{n-1}{2}`$, $`L_0=N`$ and $`L_{j+1}=\max(1,\ln L_j)`$. The least deterministic cap on fresh words for detection is $`\Theta(NL_r/b^2)`$ uniformly in the number $`r\ge1`$ of rounds and bias magnitude $`0\lt b\lt1`$. Both errors are at most $`1/3`$. The lower bound for identifying a single heavy coin is a separate conclusion.

My prior exposure was to sampling and stopping arguments and the ticket description. Before testing I predicted cancellation of the stopped mixture cross terms by conditioning on the past. I challenged that cancellation with correlated allocations and early stopping, and checked the identification conclusion directly from terminal likelihoods.

## Matching and coin observations

On each independent word, the hidden perfect matching has independent blocks with density $`1+b\epsilon_e\prod_{i\in e}x_i`$ relative to fair signs. The matching and signs are fixed. Every proper marginal of a block is fair, so a fixed vertex supplies $N$ selectable triples with just one anomalous product. A fresh product implements one query of an independent coin stream. For the other direction use [Baranyai's theorem as restated in Theorem 1.1](https://arxiv.org/pdf/1909.09643#page=1). The $N$ requested class sizes $`n/3`$ sum to the triple count and each class has mean degree one. Almost regularity implies all degrees are one. One anomalous class therefore realizes a valid matching with common sign. Two fresh fair signs and the class product determine the three revealed coordinates with the correct conditional law. Smaller observations require only fair signs.

These reductions hold given every past history since each mask reads one fresh word and masks in a batch are set before its draws. They preserve both error budgets. To pass from uniformly random matching and signs to worst case, randomize once by a uniform vertex permutation and independent vertex flips. Products of flips over disjoint triples are independent fair signs. The null is invariant. Reusing this random transformation across words preserves the fixed alternative.

## Deterministic upper accounting

Use the parent's $`s=\min(r,\min\{j:L_j=1\})`$ and $`u_j=L_{s+1-j}`$. Require absolute empirical mean at least $`b/2`$ on $`\lceil32(u_j+j)/b^2\rceil`$ new trials per surviving stream, truncating before the last batch to $`\lceil N e^{-2u_j}\rceil`$ streams. The failure probability for a still active heavy stream or pass probability for one fair stream is at most $`2e^{-4(u_j+j)}`$ conditional on the past. The chance of enough fair passes to threaten the truncation is at most $`2e^{-2u_j-4j}`$. Final fair passes cost at most $`2N^{-3}e^{-4s}`$ since $`u_s=\ln N`$. Their sum with the two geometric series is below $`1/4`$, including when $`s=1`$.

The first batch costs $`O(NL_r/b^2)`$. For $`j\ge2`$, $`e^{2u_{j-1}}\le\max(e^2,\ln^2 N)\le N`$ for $`N\ge10`$, so rounding at most doubles the survivor cap. Since $`u_j\le e^{u_{j-1}}`$, the residual cost in units $`N/b^2`$ is bounded by a constant times the sum of $`e^{-u_{j-1}}+j e^{-2u_{j-1}}`$. The first reversed logarithm is at least one and the second, if present, exceeds one. From the second onward the next is the exponential of its predecessor. Thus $`u_{j-1}\ge\max(1,j-2)`$ and the series has a universal bound. This is a pathwise statement regardless of the observed number of survivors.

## Two different terminal bounds

Take the null and one fixed positive-bias stream $i$ as alternatives, with laws $`P_0,P_i`$ including the tape. Put $`\alpha=Tb^2/N`$. If $`b\le1/2`$, the average null-to-alternative divergence is at most $`(T/N)(-\ln(1-b^2)/2)\le\alpha`$ by conditional addition. Otherwise coupling to the first query of $i$ bounds mean TV by $`T/N\le4\alpha`$. Thus $`\alpha`$ is bounded below by an absolute positive constant since detection needs mean TV at least $`1/3`$ and identification at least $`2/3-1/N`$. This suffices at $`L_r\lt16`$.

For larger $`L_r`$ suppose $`0\lt\alpha\le L_r/4096`$. Use $`h_0=0`$, $`h_j=256\cdot4^j\alpha e^{h_{j-1}}`$. For stream $i$ stop its likelihood before the first batch whose **planned cumulative** count exceeds $`h_j/b^2`$. A stopped stream stays stopped. Under the null flatten each batch into individual queries. On an active draw of $i$ the likelihood $`Z_i`$ adds $`bZ_i X`$ with fresh fair $X$ and the multiplier known before the draw. Other likelihoods remain fixed. Null expectation of a cross product stays one even when all later allocation decisions depend on that draw. Dividing the square by $`1+b^2`$ per active draw preserves mean one as well. Thresholds increase, hence at the end of round $j$ the second moment is at most $`e^{h_j}`$.

A direct squared-sum proof uses the same predictable increment for $`Z_i`$ and $`U=\sum_k(Z_k-1)`$. Their squared conditional drifts agree, so at the terminal time

```math
 \mathbb E_0 U^2=\sum_i\mathbb E_0 Z_i^2-N\le N(e^{h_r}-1).
```

Let $`A_{ij}`$ be the first crossing at batch $j$. It is decided from the prebatch history. On this event the stopped prebatch likelihood equals the full one. There are at most $`Tb^2/h_j`$ such indices on each null path, since the allocation is common across hypotheses at a given history. Cauchy under a uniform index and null history gives

```math
 N^{-1}\sum_i P_i(A_{ij})\le\sqrt{e^{h_{j-1}}\alpha/h_j}=1/(16\cdot 2^j).
```

Thus comparing stopped and unstopped experiments costs at most $`1/16`$ on average, by coupling until the first crossing. Charging this probability to the null alone would omit the likelihood tilt.

For the stopped mixture the deviation from the null density is $`U/N`$. For a terminal stream choice the highest possible average success is $`N^{-1}\mathbb E_0\max_i Z_i`$, bounded by $`N^{-1}(\sum_i\mathbb E_0 Z_i^2)^{1/2}`$. Including crossings proves both bounds in (4),

```math
 \mathrm{TV}(P_0,N^{-1}\textstyle\sum_i P_i)\le 1/16+\tfrac12\sqrt{(e^{h_r}-1)/N},\qquad \Pr(\mathrm{correct\ index})\le1/16+\sqrt{e^{h_r}/N}
```

for the uniform anomalous index.

For the induction $`h_j\le L_{r+1-j}/2`$, the first term is at most $`L_r/4`$. At $`j\ge2`$ put $`u=L_{r+2-j}\ge2^{j-2}L_r`$ by repeated exponentiation. Then

```math
 512\cdot4^j\alpha\le2(2^{j-2})^2 L_r\le u^2/8\le e^{u/2}.
```

The final inequality is just the quadratic Taylor term. Multiply by $`e^{h_{j-1}}\le e^{u/2}`$ to finish. Therefore $`e^{h_r}\le\sqrt N`$, while $`N\ge e^{16}`$, contradicting either success criterion. Zero budget fails directly.

## Published quantifiers and scope

[Agarwal et al., Theorem 4 and Corollary 5, p. 9, and Section 2.2.1, p. 10](https://proceedings.mlr.press/v65/agarwal17c/agarwal17c.pdf#page=9) use success $`3/4`$ over a hard input distribution. For one best coin the uniform index, light heads probability $`1/2`$ and heavy probability $`1/2+\Delta`$ are allowed for every $`0\lt\Delta\lt1/2`$, including size-dependent gaps. Set $`b=2\Delta`$. The terminal bound above uses just this prior and already excludes success $`2/3`$ below the stated order. The coin argument works for arbitrary $`N\ge10`$. The restriction to a binomial number of streams came only from the matching reduction. Even a prior-average toss count at success $`3/4`$ can be capped at its mean times 12, rounding up and aborting before an excessive batch, retaining success $`2/3`$ by Markov.

Thus for this identification distribution the lower bound removes the displayed $`r^{-4}`$ loss. Under a fixed multiplier of $`N/\Delta^2`$ the remaining $`L_r`$ must be bounded, so only constantly many further logs are needed to reach one. Base-two clipped iterates lie between $`L_r`$ and $`4L_r`$ by induction from $`\log_2(4x)\le4\max(1,\ln x)`$ for $`x\ge1`$. This gives the additive-constant round statement in either convention. The argument addresses one best coin and binary matching detection. It gives no matching recovery lower bound beyond the decision test, general top-list theorem or priority assessment.

[Python](j20-check-hidden-matching.py) checked 5,004 exact terminal paths over six configurations, with a moving leader, early stopping, repeated allocations after crossing and biases from $`0.001`$ to $`0.999`$. Allowing activation after viewing a favorable toss breaks mean one. [Lean](j20-check-hidden-matching.lean) verifies the squared drift identity, reversed scale inequality and geometric telescoping under Lean 4.19.0 at trust zero with propositional extensionality, classical choice and quotient soundness. Parent controls replayed. General probabilistic and combinatorial arguments remain by hand with Baranyai's theorem as input.

```sh
python3.13 -B metrics/information-dec20b/j20-check-hidden-matching.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-hidden-matching.lean)
```
