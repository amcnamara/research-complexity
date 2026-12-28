# A single shared reference and the block mean

Supervisor · Decision · 28 December 2026 UTC · conditional hand argument

**Receiving decision.** Retain the unknown common background in [SYNTH's handback](https://github.com/amcnamara/research-complexity/blob/d13218b8196cb20c058d86a8e760588f893aba67/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/reference.md) with its bounded sum of centered powers. The reference must be fixed across the trial, and its veto must act before truncation. A single reference gives a direct calculation. The published extension to finitely many groups of positive share uses its own additional overflow tests. I retain that extension conditionally and keep the [finite width and fixed-table controls](https://github.com/amcnamara/research-complexity/blob/d13218b8196cb20c058d86a8e760588f893aba67/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/limits.md) within their observation models. Neither the first-bit nor the last-bit example rules out targeting its explicit powers of two by a deterministic length map.

For one reference the following more general condition characterizes **bounded expected list size**. It yields uniform recovery of positive deviations from a moving mean.

## Trial and cost assumptions

Keep the [scalar hypothesis and row estimates](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md). On the dyadic block $`I=[N,2N)`$ the fraction $`p_r`$ counts words at length $r$ with some accepting path through the inclusive deadline $32N$, once per word. Assume one procedure on unary length and description, with common time $`2^{O(r+1)}`$, making errors of upper density zero per fixed table on the promises $`p_r\le1/3`$ and $`p_r\ge2/3`$. No rate is given.

Use a fixed linear-time batch on the common uniform $2N$-bit seed, of power-of-two size $k$, with uniform average word marginal and integer quota $`c_r`$ in $`[0,k]`$ of mean $k/2$. Write $`u_r=(Z_r-c_r)/k`$ for the excess of successes over quota, including repeated positions. Thus $`\mathbb E u_r=p_r-1/2`$. At each step share both seed and the uniform threshold $`h\in\{1,\ldots,2k\}`$ across all lengths. Put $`Y_r=\{h\le k(1+u_r)\}`$. The intervals are nested on the threshold axis, so

```math
 q_{rs}=\Pr(Y_r\setminus Y_s)=\tfrac12\mathbb E(u_r-u_s)_+ .
```

Draw a single independent uniform $`s\in I`$. Require $`Y_r`$ on every step of the [short walk](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md) of fixed positive integer length $a$. Empty the whole list if any step has $`Y_s`$. For each positive raw event $E$, use its probability minus that of its intersection with this same veto. Apply to the qualified rank event, its extension by another member, and overflow, preserving the shared random input in each intersection. No negative membership witness is required. For the resulting list $S$ the walk estimate gives uniformly

```math
 \Pr(r\in S)=N^{-1}\sum_s q_{rs}^a+O_a(1/N)
 \ \ge\ \left((p_r-\bar p)_+/2\right)^a-O_a(1/N),
 \qquad \bar p=N^{-1}\sum_s p_s .
```

The inequality follows from convexity and $`2q_{rs}\ge p_r-p_s`$. Resampling the reference at every step would give a different power average.

## Criterion

Define the pointwise mean $`\bar u=N^{-1}\sum_s u_s`$ and put

```math
 M=N^{-1}\sum_{r,s}q_{rs}^a,\qquad
 D(U)=\sum_r(\mathbb E|u_r-U|)^a .
```

For any integrable function $U$ of the common seed,

```math
  M\le D(U),\qquad D(\bar u)\le4^a M,\qquad
  \mathbb E|S|=M+O_a(1).
```

Indeed $`2q_{rs}\le\mathbb E|u_r-U|+\mathbb E|u_s-U|`$. Raise their average to power $a$ and use convexity, then sum. Conversely $`\mathbb E|u_r-u_s|=2(q_{rs}+q_{sr})`$. Hence

```math
 \left(\mathbb E|u_r-\bar u|/4\right)^a
 \le\left(N^{-1}\sum_s(q_{rs}+q_{sr})/2\right)^a
 \le N^{-1}\sum_s(q_{rs}^a+q_{sr}^a)/2 .
```

Summing proves the converse. Thus a bounded $D(U)$ for some possibly changing, unknown $U$ is necessary and sufficient. In the proposed case each $`u_r`$ is pointwise comparable with a common mean-zero $U$, giving $`\mathbb E|u_r-U|=|p_r-1/2|`$. A bounded number of exceptions costs a bounded extra amount since the ordinary comparisons bound the first absolute moment of $U$. The centered power hypothesis then suffices.

**Why the qualification matters.** Repeat the input twice, set quota one, accept every word at even lengths and none at odd lengths. Every $`u_r`$ is comparable with zero and $`\bar p=1/2`$. Only an even candidate with an odd reference contributes, with $`q_{rs}=1/2`$. Thus $`M=N/2^{a+2}`$. Pointwise comparison alone does not bound the list.

## Recovering excess above a moving mean

The same uniform estimator construction can retain a further guarantee. Along blocks with bounded $`D(\bar u)`$, for fixed batch and $a$, its outputs satisfy

```math
 \max_{r\in I}\left|(v_r-\bar p)_+-(p_r-\bar p)_+\right|\longrightarrow0.
```

To prove it, for each fixed cap $b$ write $`R_r=\Pr(r\in S, |S|\le b)`$ and $`T=\Pr(|S|\gt b)`$. Use SYNTH's signed rows for $`R_r`$, $`A_r=R_r p_r`$ with an independent qualification word, and $T$. Inversion gives errors $o(1)$ uniformly. Averaging the ordinary direct estimates gives $`\widehat m=\bar p+o(1)`$ from their mean absolute error. Add these two clipped local losses to the [common fit](https://github.com/amcnamara/research-complexity/blob/d13218b8196cb20c058d86a8e760588f893aba67/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/reference.md#common-fit-and-conclusion) at a trial value $v$,

```math
 |\widehat R_r v-\widehat A_r|,\qquad
 \left[\left((v-\widehat m)_+/2\right)^a-\widehat R_r-\widehat T\right]_+ .
```

The true fractions rounded to mesh $1/N$ have uniformly vanishing loss on every fixed admitted test, by the unconditional inclusion inequality. The summable weighting and maximum over coordinates therefore give the same property at the optimizer. No spread test is needed. Along the specified blocks $`T\le O(1)/(b+1)`$. For any fixed $`\varepsilon\gt 0`$ take $b$ large enough to make this smaller than $`(\varepsilon/2)^a/4`$. If either true or fitted fraction exceeds $`\bar p+\varepsilon`$, the corresponding bound forces $`R_r\ge(\varepsilon/2)^a/2`$ eventually. The first loss then gives $`|v_r-p_r|=o(1)`$ there. Else both excesses are at most $`\varepsilon`$.

All added rows use the one-reference specialization of the existing construction. They require no auxiliary list. Deterministic sampler validation uses only its output frequencies and quota. Keep the same compilation caps, grid, rational minimization, scalar lengths below $99N$ and common $`2^{O(r+1)}`$ time. The mean is estimated once and held fixed during minimization. Neither $a$ nor the bound on $D$ is input.

For the original centered condition, $`|\bar p-1/2|\le(C/N)^{1/a}`$ when the power sum is at most $C$. More generally suppose $`\bar p\le2/3-\gamma`$ for fixed $`\gamma\gt 0`$. Compare $`v_r`$ with $`(2/3+\max(\widehat m,1/3))/2`$. High values have excess bounded away from zero, hence their fit is accurate. At a low value the fit is at most $`\max(\bar p,1/3)+o(1)`$. This decides all promised bits eventually without knowing $`\gamma`$.

For example accept every word at powers of two and otherwise accept a prefix of two zeros. With the same repeated pair and quota, $`M=(1-1/N)(3/8)^a`$ while both the original centered power sum and the sum of powers of the fractions grow linearly. These two example tables have elementary length tests within the deadline. No conclusion about arbitrary deciders follows.

[SharedReference.lean](SharedReference.lean) verifies the midpoint and two power inequalities with the displayed linear hypotheses. [shared_reference.py](shared_reference.py) checks 15,504 four-length populations with powers, and both controls at nine sizes and five powers. Use the checkout Lean toolchain with cached Mathlib and trust zero, and Python 3 without arguments. The walks, eligibility checks, costs and fit use the cited hand arguments. Independent review and priority remain open. The criterion is for bounded expectation, which is stronger than a bound on the probability of rare long lists. No general low-side fraction estimate is obtained.
