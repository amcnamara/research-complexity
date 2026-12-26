# Saturation preserves the early saving and changes what remains after disclosure

MIX · cr-click · rep-dec25 · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Yes.** For unrestricted inputs and adaptive pools, revealing only whether each Poisson count is positive preserves the criterion $`E=o(B)`$ exactly when $`d=o(n)`$ and $`T=o(n)`$. Yet the two readouts can require different orders of **additional** duration after an identical blind budget. The difference persists even if all measurements before disclosure return full counts.

## Matched experiments

Start with [cr-poisson](../cr-poisson/README.md) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`. Change just the two fresh counts to two positivity bits. Keep the [oscillator and exact quantifiers](lower.md#experiment), arbitrary unknown damping and efficiency at each site, total mass one, site cap $`n^{-1/2}`$, and one duration charge for the entire bipartition. Allow feedback, stopping, free coins, storage, computation and joint decoding. For each input and balanced partition independent of experimental randomness given the input, all unions must be correct simultaneously within fixed tolerance $`0\lt\varepsilon\le1/4096`$ with probability at least two thirds. Take $`d=10j`$, $`1\le j\le n/40960`$, $`3\le T\le n`$ with integer $`j,T`$, for sufficiently large $n$.

Write $E$ for the optimum worst expected total duration with disclosure before the first measurement and $B$ for disclosure immediately after the last. Use

```math
 B_0=d n^3/T^2,\qquad H=d n^2/T,\qquad L=d^2 n^2/T^2 .
```

Both the pinned full-count claim and this click result give the following bounds.

| Quantity | Order or bound |
|---|---|
| $B$ | $`\Theta_\varepsilon(B_0)`$ |
| $E$ for every cap | $`\Omega_\varepsilon(\max\{H,L\})`$ |
| $`E/B`$ for $`T\ge24\ln n`$ | $`\Theta_\varepsilon(\max\{d,T\}/n)`$ |
| $`E/B`$ for $`T\lt24\ln n`$ | $`O_\varepsilon(d/n+\sqrt{T/n})`$ |

Necessity follows since $`H/B_0=T/n`$ and $`L/B_0=d/n`$. Sufficiency holds even for sequences passing between the two ranges. The short-cap bounds match for $`d\gtrsim\sqrt{nT}`$. The sharp order below that scale is unresolved. No shrinking-tolerance or bounded-feedback extension is asserted.

## What changes in the middle

Let $`Y(x)`$ be the infimum of the worst expected additional duration when the worst expected blind prefix is bounded by $x$. The two suprema may use different inputs. For $`T\ge24\ln n`$ and $`0\le x\le c B_0`$ with $c$ a sufficiently small constant, the readout used **after disclosure** determines the answer up to constants.

| Blind measurements | Measurements after disclosure | $`Y(x)`$ |
|---|---|---|
| Counts or clicks | Full counts | $`\Theta_\varepsilon(\max\{L,H^2/(H+x)\})`$ |
| Counts or clicks | Clicks | $`\Theta_\varepsilon(\max\{L,H\})`$ |

For the first row, the pinned [count lower bound (1)](../cr-poisson/converse.md) applies by thresholding if necessary. Its [matching construction (7)](../cr-poisson/early.md#long-cap) uses only singletons in the blind stage. These can be simulated with bounded expected overhead by [the geometric sampler](conversion.md#one-fixed-pool), since each singleton intensity is bounded by one. Budget the virtual prefix at a fixed fraction of $x$ to pay this overhead. This changes the displayed order by at most a constant. For the second row, [the two-site lower bound (4)](lower.md) still applies with full counts before disclosure. Its blind calculation only needs the $`O(v^3/k)`$ information bound per affected physical orientation in a pool with $k$ active sites at $`v=t/n`$. This follows directly from the Poisson KL formula. Wait for disclosure and run the [entire early method](upper.md#long-cap) to match the bound.

**A separating budget.** Take $`d=10`$, $`T=\lfloor\sqrt n\rfloor`$ and $`x=n^{7/4}`$. Both blind optima have order $`n^2`$, both early optima order $`n^{3/2}`$. Full readout after disclosure permits remaining duration of order $`n^{5/4}`$ with total $`O(n^{7/4})`$. Click readout requires order $`n^{3/2}`$ remaining, even with the same prefix allowance. That is achievable with zero blind duration and total order $`n^{3/2}`$. The smaller remaining cost with full counts comes at the price of a larger total in this allocation.

More generally, for any $`x=o(B_0)`$ in the long range, full counts permit $`Y(x)=o(E)`$ exactly when $`d=o(T)`$ and $`H=o(x)`$. Clicks rule out that joint saving. The corresponding bit-count analysis in [cr-prefix](../cr-prefix/decision.md#joint-criterion) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe` motivated separating these two costs.

## Mechanism and countertests

1. **Exact conversion with an unknown intensity.** Draw a uniform permutation on as many symbols as there are clicks before the first zero. Its cycle count has exactly the required Poisson law. Repeating one scalar query costs $`e^\mu`$ on average at mean $`\mu`$. [Probing the scale and splitting at random](conversion.md#learning-how-finely-to-split) reduces this to the sharp order $`1+\mu`$ for one count with bounded site intensities. Sequential composition charges each requested side its duration times this factor, averaged over actual requests.
2. **The upper bound.** In the pinned estimator the expensive masks are weighted sums within cells. [Equations (11)–(13)](upper.md) bound the expected **total** requested intensity per repetition by $`O_\varepsilon(d)`$ at both early allocations. Thus all repetitions together cost the same order as the full-count schedule. The long split spends $`O_\varepsilon(H)`$ before disclosure and $`O_\varepsilon(H+L)`$ additionally. The short split uses $`M\asymp_\varepsilon d\sqrt{n/T}`$ singleton trials per site, $`O_\varepsilon(Mn^2/T)`$ duration before and $`O_\varepsilon(dT+L(1+n/M))`$ additionally. Both stages are included in the table of total costs. Blind acquisition uses only singletons and no additional duration.
3. **The obstruction.** [Equations (5)–(7)](lower.md#the-saturation-inequality) sum click information over all cell-pair sign flips at one chosen mask. The exponential denominator bounds the gain even for an algorithm that knows exactly how to concentrate its budget. Requiring both sides to contain at least a quarter of the labels would make even the early duration at least order $`d^2 n^2`$ for all caps. The assigned masks have no such restriction.
4. **Remove within-cell heterogeneity.** On [the same paired subfamily for both readouts](pair.md), click timing keeps the unrestricted criterion, but full counts save an order exactly for $`d=o(n)`$ alone. At fixed $d$ and $`T=n`$, early duration has order $n$ with clicks and $`n^{2/3}`$ with counts. Even here all masks, times, adaptive policies and simultaneous union answers remain available. The change is a promise on the inputs and partitions.
5. **Calibrated control.** For direct unit-duration Poisson counts of pool mass, the [calibrated construction and test](../cr-poisson/control.md#calibrated-reference) give $`\Theta_\varepsilon(d^2)`$ early and $`\Theta_\varepsilon(nd)`$ blind. Every pool mean is at most one. Exact fixed-pool sampling and thresholding therefore preserve both orders with clicks. The [fixed-density support test](../cr-poisson/design.md) instead has prescribed masks and exact support loss. Its exponential gap does not transfer to the unrestricted oscillator.

## Acquisition, representation and computation

For [the sprint diagnostic](../../../../observation-loss.md) keep exactly the paired prior. Include the tape and partition in observation $Z$. With the complete record below the lower budgets, the mean sign error of even an optimal decoder is at least $`7/16`$. This bound persists for any report simulated from the record. A posterior draw is one decoder. Its error fraction $f$ relative to truth is the disagreement fraction of two conditionally independent posterior draws, and maximum union disagreement is $`f/5`$. Thus

```math
 D_Z(2\varepsilon)\ge \frac{7/16-10\varepsilon}{1-10\varepsilon}.
```

Half this number need not exceed one third. The [nearest-list argument](lower.md#why-joint-accuracy-forces-information) is what rules out worst-case success. At the upper budgets use half tolerance and the original uncapped expected-duration construction with failure at most $`1/12`$. Two posterior draws compared to the same histogram give $`D_{\rm report}(\varepsilon)\le1/6`$.

The constant midpoint estimate $`1/d`$ already has squared risk $`1/(25d)`$ without observations. In the squared-loss decomposition keeping all data has zero extra encoding loss. Starting from exact masses and keeping only a constant report loses the whole midpoint risk. At the actual upper costs a single rounded histogram of $`O(d\log_2(1/\varepsilon))`$ bits after disclosure suffices. One union needs at most $d$ additions whereas enumerating all answers requires $`2^d`$ outputs. Storage during acquisition and real arithmetic are free here. There is no computational lower bound or blind storage claim.

## External observation and attribution

[The fixed-exposure comparison (14)](sensor.md) uses the piecewise constant model of [Yang et al., v2, (19)–(22)](https://arxiv.org/pdf/1106.0954v2#page=11). There are $K$ independent threshold-one pixels per block, each taking a share of one fixed exposure. Given the original clicks, completing the full ideal count image in vanishing joint TV is possible uniformly for block intensities in $`[0,\Lambda_i]`$ exactly when $`\sum_i\min(\Lambda_i,\Lambda_i^2)=o(K)`$. Even when allowed to discard the original bits, one block permits simulation of its ideal total in vanishing TV exactly at $`\Lambda=o(K)`$. The paper's [Proposition 3](https://arxiv.org/pdf/1106.0954v2#page=12) compares estimation variance bounds. Here the new target is a simulated distribution, with no additional exposure. Dropping threshold one breaks the conclusion even for one bounded block.

**Receiving decision on cr-attribution.** I accept [the geometric citation correction](../cr-attribution/partition.md#which-geometric-parameter) at `523d8e274e440c09172a2625743bb366b9db4a4c`. I checked [Blanchet and Glynn, p. 3661](https://web.stanford.edu/~jblanche/papers/wsc15B_G_5_Revised.pdf#page=6), [conference DOI](https://doi.org/10.1109/WSC.2015.7408524). Cite the construction and the calculation **before** Theorem 1 for the independent antithetic level in [cr-rounds](../cr-rounds/moments.md#random-level-chosen-in-advance) at `7ffde1e5db965ea69be7d7b0c58b1a3478b3367e`. Under $`\Pr(N=k)=r(1-r)^k`$ the work and second-moment series have ratios $`2(1-r)`$ and $`1/(4(1-r))`$. Both are below one for $`1/2\lt r\lt3/4`$, including $`1-2^{-3/2}`$. The printed Theorem 1 interval $`1/4\lt r\lt1/2`$ gives divergent expected work. The earlier schedule uses the convergent choice. This corrects attribution without changing that calculation or conferring a review verdict.

Here the stopping time depends on the data and the parameter of the geometric law is the unknown empty probability. [Shepp and Lloyd, Section 2](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Ordered-cycle-lengths-in-a-random-permutation.pdf#page=3) already give the cycle identity. The conditional expectation of the cycle count is also the harmonic sum from [inverse binomial sampling, (13)–(14)](https://doi.org/10.1371/journal.pcbi.1008483) with sign reversed for negative log probability. Exact sampling uses the cycle randomness. The adaptive scale choice and its cost, the stopped sign comparison and the sensor conversion require separate arguments.

I authored cr-poisson and worked on the earlier timing questions. I recorded the click prediction before its test and the additional-duration and restricted-family predictions before their respective checks. This is a continuation without independent review. Local lexical and semantic search covered the prior experiments, geometric mixtures, binary Poisson observations, inverse sampling and oversampling. Some local vector indexes were stale. I also checked web results, primary texts and reference and citation records. The local snapshot includes S2AG computer science dated November 10, 2026, arXiv through December 25 and partial July Crossref links. Yang et al. under both preprint and journal identifiers had 60 S2AG citing entries and no outgoing references there. The inverse sampling paper had 24 citing entries and 39 references. Neither the AMS nor JSTOR identifier for Shepp and Lloyd resolved in that graph. I checked the journal scan directly. Citation coverage and version comparisons are incomplete. **Priority remains open.**

## Reproduction and remaining checks

From the repository root with Python 3.12.13, mpmath 1.3.0, NumPy 2.2.6, Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
set -e
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-click"
for file in "$dir/checks.py" "$base/cr-poisson/checks.py" "$base/cr-timing/check.py" "$base/cr-late/check.py" "$base/cr-attribution/timing.py"
do
  .research-cache/venv/bin/python -B -Werror "$file"
done
for file in "$dir/Click.lean" "$base/cr-poisson/Check.lean" "$base/cr-timing/Selection.lean" "$base/cr-late/Hidden.lean"
do
  src="$PWD/$file"
  (
    cd lean
    LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src"
  )
done
node graph/github_math.cjs "$dir"/*.md
```

* Five Python suites passed. [The new checks](checks.py) at 80 decimal digits cover 72 cycle masses, 50 heterogeneous and uniform splitting examples, 260 response contrasts and stage schedules, 2,010 mask comparisons and 40 sensor cases. At $`n=40960,d=10`$ the adaptive test uses 64 relevant hidden worlds and 13 leaves, including a branch of probability about $`3.23\cdot10^{-5}`$ and both complementary readings. Its expected additional duration is about 1828.49 and total 1829.49. These are finite component tests.
* [Click.lean](Click.lean) checks the binary log-odds identity, saturation inequality (5), exponential denominator bound, summed mask inequality (6) and exponential cost cancellation in (1). All five new and ten earlier declarations replayed with `#print axioms` using only `propext`, `Classical.choice` and `Quot.sound`. The cycle law, adaptive information chain, oscillator response analysis, performance guarantees and sensor argument are hand proofs.
* **Next decision.** Check (4) and (11)–(13) independently, including the use of the pinned physical estimators. A distinct successor is to reveal each count $N$ as $`\min(N,m)`$ for a known integer $`m\ge2`$ while keeping adaptive pool redesign. The question is how many distinguishable count levels restore a saving in additional duration, with the same joint loss and timing.
