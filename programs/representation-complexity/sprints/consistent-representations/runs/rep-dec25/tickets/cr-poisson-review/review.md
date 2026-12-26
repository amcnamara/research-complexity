# Early and late disclosure with two fresh Poisson counts

**Confirmed for the frozen statement.** CHECK of [cr-poisson](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/README.md#decision-and-comparison) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f` for the [partition obligation](../../../../../../OBLIGATIONS.md). I found no unsupported step in the two endpoint comparisons. All ten files in the default pin matched main at review.

## Model and conclusion

At $n$ sites use nonnegative masses $`p_i\le n^{-1/2}`$ summing to one, fixed unknown $`\gamma_i\in[1,2]`$, $`\eta_i\in[1/2,3/4]`$, and

```math
 q_i(t)=\frac{\eta_i}{2}(1-Z_i(t)),\qquad
 Z_i''+\gamma_i Z_i'+4(\arcsin\sqrt{p_i})^2 Z_i=0,\qquad
 Z_i(0)=1,\quad Z_i'(0)=0 .
```

Each shot chooses a bipartition and an integer $`1\le t\le T`$. It costs $t$ once and returns independent fresh Poisson counts with means equal to the respective sums of $`q_i(t)`$. Allow arbitrary feedback, stopping, free independent coins, storage and joint decoding. One partition into $d$ cells of sizes differing by at most one may depend on the input but is independent of protocol randomness conditional on that input. For **each** input and partition require probability at least $`2/3`$ of simultaneous absolute error at most $`\epsilon`$ on **all unions of that partition**.

Let $E$ and $B$ be the infimal worst expected total duration with disclosure before the first shot and after the last shot, respectively. For fixed $`0\lt\epsilon\le1/4096`$, all sufficiently large $n$, $`d=10j`$, integer $`1\le j\le n/40960`$ and integer $`3\le T\le n`$, the [lower proof](lower.md) and [upper proof](upper.md) give

```math
 B=\Theta_\epsilon(dn^3/T^2),\qquad
 E/B=\Omega_\epsilon(\max\{d,T\}/n).
```

| Range | Upper bound on $`E/B`$ |
|---|---|
| $`T\ge24\ln n`$ | $`O_\epsilon(\max\{d,T\}/n)`$ |
| $`T\lt24\ln n`$ | $`O_\epsilon(d/n+\sqrt{T/n})`$ |

Hence **$`E=o(B)`$ exactly when $`d=o(n)`$ and $`T=o(n)`$**. The lower bound forces both limits. In the short range the extra term is at most $`\sqrt{24\ln n/n}`$, which tends to zero, and the long bound vanishes under the two limits. The sequence can cross the cutoff arbitrarily often. At $`T=n`$ there can be no order saving, even with fixed $d$. At $`T=3`$ a sublinear $d$ suffices.

## Prior exposure and independent method

This is a continuing review session. I previously checked [late disclosure](https://github.com/amcnamara/research-complexity/blob/e5bcd2f8108c159c16ca6eefec19f525bdfbf503/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-late/review.md), [the timing theorem for sums of bits](https://github.com/amcnamara/research-complexity/blob/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-timing/review.md), and the independent-miss nonadaptive count comparison, among other assignments. I knew the response analysis, matching of nuisance parameters and hidden-layout methods. I did not recall a proof for these joint Poisson rates. The [run record](../../results/cr-poisson-review.json) preserves the exposure and tests frozen at 08:32:11 UTC. I pinned the supervisor's revision before inspecting the parent proof.

I tested whether concentrating duration on rare outcomes could separate more signs, whether late decoding implicitly needed one successful record across many partitions, and whether pilot errors in heterogeneous cells could invalidate the cost calculation.

* For the blind lower bound I used [two-site swaps](lower.md#disclosure-after-acquisition) and decoded the logical signs by conditional entropy. There is no simultaneous success event across partitions. I used the earlier seven-site input for early disclosure and replaced duration quotas by [stopping the comparison at a predictable information threshold](lower.md#stop-a-comparison-according-to-its-accumulated-information). This separates the realized cost and posterior divergence even though both are chosen by the same history.
* For the upper bounds I used Poisson detection probabilities at screening. The [blind estimator](upper.md#blind-acquisition-by-repeated-singleton-searches) searches for positive singleton observations and then calibrates. The [early estimator](upper.md#early-acquisition-with-detection-indicators) uses inclusion probabilities for repeated trials, estimated using independent pilots. A common signed estimate with coefficients on duration-normalized responses suffices in both regimes. These constructions prove the requested expected costs. They use full counts after screening.

## Audit of the pinned argument

### Revealing the partition

In [the converse](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/converse.md#information-through-the-blind-prefix), conditional on the layouts the independent swaps make the physical block orientations independent fair bits even for fixed logical signs. Once the other signs and swaps are given, the other physical orientations are fixed. The likelihood of the blind record, including stopping, depends on the remaining latent variables only through the remaining physical orientations. This gives the information equality in that proof. The inequality before it is the chain rule adding the swaps to the sign being tested. The chain rule over independent physical orientations then bounds the sum by single-coordinate replacement costs. Conditioning on the swaps first and assuming the same product prior for the physical orientations would be invalid.

Resampling an orientation changes the pool mean by $`O((t/n)^2)`$ because each affected position preserves $`\eta p`$. Changing a layout costs a larger $`O(t/n)`$ mean change. At positive active size $k$ the reference mean is at least $`ck t/n`$. There are at most $k$ touched blocks of each kind per pool. This gives the two summed information charges $`O((t/n)^3)`$ and $`O(t/n)`$. Zero active size gives identical zero observations. Both pools are included. For the fair mixture of neighbor laws the triangle inequality through their mixture and squared Hellinger bounded by KL give the stated factor four on binary information. Thus the blind endpoint needs order $`d n^3/T^2`$.

### Constraining adaptive selection

For [the early endpoint of (3)–(4)](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/converse.md#selection-and-concentrated-spending-after-disclosure), membership of active positions is fixed. A complete observable transcript and swaps determine which occurrences count toward each quota. They do not reveal the random selected subsets as auxiliary data to the policy. At fixed signs, swaps and tape, posterior divergence of a pair's subsets controls the tilted expectation of each score. The quota therefore multiplies a **single** divergence per pair. The sum of expected divergences is bounded by the full layout information through prior independence. The first excluded nodes are disjoint in each comparison. The two endpoint probabilities bound the loss of affinity on their entire subtrees, charging the two pools at most twice per path. This validates the argument even for unbounded realized counts. Finite-horizon truncation controls the expected-duration stopping rule.

At zero blind prefix and early duration $y$, (3) forces $`y\gtrsim d^2n^2/T^2`$. Taking the quota multiplier large in (4) forces $`y(dn+y)\gtrsim(d n^2/T)^2`$, hence $`y\gtrsim d n^2/T`$ since $`T\le n`$. Both tests use the same balanced family. Swapping a fraction $f$ of the pairs moves union distance $`f/119`$, so successful nearest-answer decoding gives at most $`238\epsilon`$ error fraction. The strict margin $`1/3+238/4096\lt7/16`$ rules out mean neighbor TV at most $`1/8`$. This works with mutually inconsistent answers as well.

### Clipping and calibration

The main risk in [the count screen](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/screen.md#multiplicity-instead-of-a-detection-probability) is that a selected site with large multiplicity could have a very small denominator estimate. I checked the comparison against the ideal **unclipped** vector. At $`q=q_1\gt0`$, with $Z$ the total from $M$ unit trials, $`R=Z/(Mq)`$ and $`Z'=\min(Z,D_0(1+My))`$, put $`R'=Z'/(Mq)`$. The calibration pilot $y$ can be generated hypothetically even when $`Z=0`$, independently of $Z$. Thus when $`y\ge q/2`$,

```math
 \mathbb E[R-R'\mid y]\le\frac{1+Mq}{D_0(1+My)}\le 2/D_0.
```

On bad pilots one can use $`R'\le R`$ and integrate $R$ first. This avoids a false independence assumption for $R'$ and $y$. The site total is nonnegative integer valued, so the expected number of pilot requests is at most $`M\sum_i q_i`$. The hard abort adds only its probability under a coupling to the uncapped policy. The unclipped vector has summed cell variance $`O(1/M)`$ including the case $`M\gt n`$. The [blind calibration](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/screen.md#blind-calibration-with-three-times) really uses fresh measurements at the adaptively chosen third time, so its conditional second moment bound is valid.

For [the long case](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/early.md#long-cap), put $`u=q/y`$ on acceptance. The target absolute value is bounded by $`C R p(1+u^2)`$. Above $`q=2a/n`$ a bad pilot costs a factor $`O_\delta((Pnq)^{-2})`$, which absorbs $`1+(nq/a)^2`$. Below this threshold $`u\le2`$ on acceptance and total mass is $`O(a)`$. In the shortened individual measurements $`y l\ge\rho/2`$ cancels the two inverse powers of $`y l`$ in the noise bound. The pilot ceiling guarantees $`l\ge6\ln n`$ only for sufficiently large $n$ after fixing $`\rho`$.

For [the short case](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/early.md#short-cap), the multiplicity adds an extra $`q/y`$ to the comparison with $`R'p`$. The normalized second response is $`q_2/2`$, so the second coefficient must include $2$. It does in the pin. The inverse row cancels the first damping derivative. The remaining squared pilot error relative to mass is bounded in expectation by $`C/(T H_p qp)`$ on the good event, which is $`O(1/(P a^2))`$ above $`q=a/(2n)`$ with $`H_p\ge P n^2/T`$. On a bad accepted event the relative factor $`C n^2 q/(T a^2)`$ is offset by the probability $`C/(H_p q)`$. Below the threshold use $`C n^2 q/(H_p a^2)`$ for acceptance and $`nq\le a/2`$. The lost mass from small discarded sites is $`O(a)`$. This verifies the uniform bias estimate.

The median of five averages has tail bounded by ten times the cube of the single-average Chebyshev bound, capped at one. Integrating gives both moments used in the proof. Independent signed masks within a cell add mask variance proportional to the weighted sum of squared responses, absorbed by the bounded responses. In the short case the expected sum of absolute coefficients weighted by mass is $`O(n/T)`$ using $`\mathbb E[R\mathbf1_{\rm accept}u^2]=O(1)`$. The long common-time calculation gives the same bound on normalized observations.

Finally the pinned early algorithm pays **both** parts. At $`M\asymp dn/T`$ the long singleton cost is $`O_\epsilon(nM)`$. At $`M\asymp d\sqrt{n/T}`$ the short one is $`O_\epsilon(Mn^2/T)`$. The remaining cost in either case is $`O_\epsilon(dT+(d^2n^2/T^2)(1+n/M))`$. The $`dT`$ term includes integer roundings. All of these costs count toward $E$ when disclosure is at the start. The blind vector costs $`O_\epsilon(d n^3/T^2)`$ with zero further measurement after disclosure. Normalization and rounding apply to one vector, so no probability union bound over the exponentially many requests is necessary.

## Verification and coverage

Run from the repository root with the pinned checkout and the sibling Mathlib environment.

```sh
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-poisson-review"
pin=57265b31e5be1441cafcf31bd556e8f6b2b4fe0f
.research-cache/venv/bin/python -B -Werror "$dir/check.py"
git show "$pin:$base/cr-poisson/checks.py" | .research-cache/venv/bin/python -B -Werror -c '
import sys
data = {"__name__": "pinned"}
exec(compile(sys.stdin.read(), "checks.py", "exec"), data)
for name in ("physical", "adaptive", "schedules", "pilots"):
    data[name]()'
src="$PWD/$dir/Adaptive.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src"
  git show "$pin:$base/cr-poisson/Check.lean" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

* [check.py](check.py) passed with Python 3.12.13, NumPy 2.2.6 and mpmath 1.3.0. The small combinatorial control enumerates 32,768 worlds and 1,048,576 union differences. The adaptive calculation uses $`n=40979`$, $`d=10`$, two independently hidden blocks and 1,225 layouts per direction. Counts are binned with both infinite tails included. Among 211 leaves the rare complementary-count branch has probability about $`0.00138`$. The directed threshold is about $`0.001012`$, with mean crossing probability $`0.02207`$. Mean neighbor TV is about $`0.01109`$ before the test stop and $`0.01092`$ after. The code checks the threshold comparison per layout and the posterior inequality per record, with the second layout entering the reference mean.
* The same script checks 96 clipping and detection cases, seven pilot laws by probability recurrence, and 15 signed masks with all 32 selection patterns each. The calibration grid uses $`n=2^{48},2^{60}`$, both extreme cell counts, the integer cutoff and its neighbors, times three and four and caps through $n$. The same inputs contain zero, tiny, ordinary and capped masses. There are 1,152 short and 1,536 long denominator cases. Deliberately omitting the factor two fails the test at $`p=1/n`$. With true damping and an exact denominator, the largest relative deviations were about $`0.0000632`$ and $`0.0426`$ in the short and long tests. These are diagnostics with illustrative constants. They do not certify the required tolerance or the entire adaptive protocol.
* The [parent replay](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/checks.py) covered the physical, adaptive, schedule and pilot checks, including 9,576 pool compositions, 553 adaptive leaves per layout, 98 schedules, 40 clipped screens and 792 accepted pilot cases in each regime. The proof requires $n$ sufficiently large depending on the fixed tolerance and constants.
* [Adaptive.lean](Adaptive.lean) checks the Poisson scalar inequality and the change-of-measure and crossing bounds given the prior exponential moment and the pointwise information bound. The [pinned file](https://github.com/amcnamara/research-complexity/blob/57265b31e5be1441cafcf31bd556e8f6b2b4fe0f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-poisson/Check.lean) checks in particular the scalar divergence, clipping and short coefficients. All three new and seven pinned axiom reports list only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The physical estimates, sequential conditioning, hypothesis tests, schedules and joint error analysis remain hand proofs.

## Attribution and scope boundary

The comparison to [the reviewed bit experiment](https://github.com/amcnamara/research-complexity/blob/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-timing/review.md#claim-checked) keeps the response curves, allowed designs, duration, feedback, disclosure order and joint loss. With Poisson counts the matched total mean yields identical whole-block laws. The earlier Bernoulli proof had to control the residual difference in laws at equal means. A mean identity alone cannot justify the lower bound for an arbitrary observation channel.

* [Jiang, Raskutti and Willett, v1, proof of Lemma 4.2](https://arxiv.org/pdf/1403.6532v1#page=18) gives the Poisson divergence inequality. Their [Theorem 2.1](https://arxiv.org/pdf/1403.6532v1#page=5) and [journal record](https://doi.org/10.1109/TIT.2015.2441072) concern sparse linear recovery under physical constraints. Here the dependence of the response on both duration and unknown nuisance parameters, and the timing of one balanced partition, require additional arguments.
* [Russo and Zou, v3, Proposition 2](https://arxiv.org/pdf/1511.05219v3#page=4) and [journal record](https://doi.org/10.1109/TIT.2019.2945779) relate a selected sub-Gaussian statistic's second moment to information. The observation-specific costs of replacing a hidden assignment and of reversing a sign must still be proved.
* [Jiang et al., weighted LASSO v2, (1.1)](https://arxiv.org/pdf/1509.08892v2#page=2), [Section 4](https://arxiv.org/pdf/1509.08892v2#page=9) and [journal record](https://doi.org/10.1109/TIT.2018.2869578) use linear Poisson observations with a Bernoulli design in that section. The random masking operation is related. A recovery risk for a fixed linear design does not price acquisition with this oscillator and disclosure schedule.

I compared the program and historical indexes, semantic paper matches, primary texts and citing records by preprint and journal identifiers. The local search used partial S2AG CS of 10 November 2026, Crossref to arXiv of July 2026, arXiv metadata through 25 December and selected OpenAlex updates of 26 December. The latter include 40 citing records for the minimax paper and 32 for weighted LASSO. Several reference lists were empty, and identifier resolution for the LASSO journal edition differed between sources. Edition equivalence and priority remain open.

**Decision.** Accept the two Poisson endpoint duration comparisons at fixed tolerance. This verifies the timing criterion for a second count law. In the short range the ratio bounds can differ when $`d=o(\sqrt{nT})`$. Exact optimality there would need a stronger converse or a cheaper procedure. This verdict excludes intermediate disclosure, shrinking tolerance, storage bounds, the alternate count channel and the support-recovery and feedback comparisons.
