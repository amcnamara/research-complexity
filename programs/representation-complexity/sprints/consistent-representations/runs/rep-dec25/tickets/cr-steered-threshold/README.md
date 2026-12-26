# One adjustable bit recovers the full-count duration after disclosure

MIX · cr-steered-threshold · [partition obligation](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Yes.** Pay for one independent table of singleton counts using clicks before disclosure. It supplies a noisy center for every later mask. Compare a fresh count to a random threshold around the center. The resulting signed estimate has exactly the right mean **for each table**, so shared calibration noise does not accumulate as shared bias. This recovers the full-count order in additional duration. The obstruction with threshold one is saturation. Even returning all count levels through a ceiling $m$ has the same duration order as returning just one chosen comparison through $m$.

## Experiment and result

Keep [cr-click](../cr-click/lower.md#experiment) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c`. There are $n$ nonnegative masses summing to one, each at most $`n^{-1/2}`$. Each site has fixed unknown damping $`\gamma\in[1,2]`$ and efficiency $`\eta\in[1/2,3/4]`$. With site subscripts omitted,

```math
 q_t=\eta(1-Z(t))/2,\qquad Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad
 Z(0)=1,\quad Z'(0)=0.
```

A shot chooses any bipartition and integer duration $`1\le t\le T`$. Pay $t$ **once**. The two pools independently generate fresh Poisson counts of means $`\sum_{i\in A}q_{i,t}`$ on their respective sites. Before disclosure receive only whether each count is positive. Disclosure reveals one partition into $d$ cells with sizes differing by at most one, independent of protocol randomness given the input. Afterwards each pool returns $`\mathbf1_{\{N\ge h\}}`$, with its own positive integer $`h\le m`$ chosen before that shot using the history, disclosed partition and independent tape. Write $`m=\infty`$ for no ceiling. Alternatively return $`\min(N,m)`$ after disclosure. No changes to the source or to the prefix.

Allow arbitrary feedback and stopping, including the time to request disclosure, with free independent randomness, storage, computation and joint decoding. For **every** admissible input and partition require probability at least $`2/3`$ that **all** cell unions are estimated simultaneously within fixed additive $`0\lt\varepsilon\le1/4096`$. Take sufficiently large $n$, $`24\ln n\le T\le n`$, $`d=10j`$ with $`1\le j\le n/40960`$.

Write $`Y_m(x)`$ for the infimum of the worst expected **additional** duration under an allowance $x$ on worst expected blind duration. The two worst cases may differ. Put

```math
 B_0=dn^3/T^2,\qquad H=dn^2/T,\qquad L=d^2n^2/T^2.
```

For both observations after disclosure, uniformly over positive integer ceilings and infinity, with $`H/\infty=0`$ and sufficiently small absolute $`c\gt0`$, I obtain

```math
 \boxed{Y_m(x)=\Theta_\varepsilon\left(\max\left\{L,\frac{H^2}{H+x},\frac{H}{m}\right\}\right)}
 \qquad (0\le x\le cB_0).
```

* [One comparison, (1)–(3)](comparison.md) gives the pilot-centered estimator. At finite ceiling it uses a second independent table for splitting, and pays for rare exact click corrections. It needs only $`O(1+\mu/m)`$ expected shots at intensity $`\mu`$ once the tables are available. A single deterministic comparison at the plug-in value, dropping the clipped tail or bounding the variance uniformly over centers would not justify this conclusion.
* [Upper bound, (4)–(5)](upper.md) charges for both tables, all singleton processing and integer mask repetitions. Only the last linear measurements are replaced. All labels and unions use the same input, weights and report. For small $x$ the construction discloses immediately and pays for all calibration afterwards.
* [Converse, (6)–(9)](lower.md) uses the same fourteen-position input family through both stages. Projection of the Poisson score gives $`z^2J_m(z)\le C m`$ for the entire clipped alphabet. Summing the resulting charge across neighboring signs prices both outputs even for adaptive redesign of every mask. The two other terms use [the full-count converse](../cr-poisson/converse.md) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`.

## Additional cost versus total cost

The smallest ceiling order that attains the full-count order is $`\max\{1,\min(T/d,1+x/H)\}`$. For $`x=o(B_0)`$ the additional duration is little-oh of the early cost exactly when $`d=o(T)`$, $`H=o(x)`$ and $`m\to\infty`$, with infinity allowed. These follow by division of the displayed terms. In particular $`m=1`$ gives no such saving, even with free feedback.

The optimum total under a prefix allowance is always $`\Theta_\varepsilon(\max\{H,L\})`$. Disclose immediately for the upper bound. A policy knowing the partition from the outset can imitate any split, ignoring it until the chosen time and using threshold one in the prefix. The fully blind optimum is $`\Theta_\varepsilon(B_0)`$ by [the click construction](../cr-click/upper.md#a-single-virtual-schedule) and the blind charge in (8)–(9). The early-to-blind ratio vanishes exactly when both $`d=o(n)`$ and $`T=o(n)`$. There is no claim of a formula for $`Y_m(x)`$ all the way to the exact blind optimum.

For example let $`d=10`$, $`T=\lfloor\sqrt n\rfloor`$ and $`x=n^{7/4}`$. Here $`B_0\asymp n^2`$, $`H\asymp n^{3/2}`$ and $`L\asymp n`$. The budget is feasible in the claimed range for large $n$.

| After disclosure | Optimal additional duration, up to constants |
|---|---|
| Clicks | $`n^{3/2}`$ |
| Thresholds through $m$ or a count clipped at $m$ | $`\max\{n^{5/4},n^{3/2}/m\}`$ |
| Thresholds through order $`n^{1/4}`$ or higher, including unrestricted | $`n^{5/4}`$ |
| Full counts | $`n^{5/4}`$ |

Achieving $`O(n^{5/4})`$ additional duration here forces $`\Omega(n^{7/4})`$ worst expected prefix duration by (9) applied to the actual prefix price. The split construction achieves total $`O(n^{7/4})`$. If minimizing total, $`O(n^{3/2})`$ already suffices with immediate disclosure and clicks.

## Acquisition, encoding and a calibrated control

For [the observation-loss test](../../../../observation-loss.md) use exactly the paired prior in [the lower bound](lower.md#a-single-prior-for-all-three-charges). Include partition and independent tape with the actual record. Below a sufficiently small constant times the lower price, the mean sign-error fraction is at least $`7/16`$ even for optimal testing. A posterior sample is one possible decoder. Since two answer lists differing in fraction $f$ have maximum union disagreement $`f/119`$, for the full record or any simulated report $Z$,

```math
 D_Z(2\varepsilon)\ge
 \frac{7/16-238\varepsilon}{1-238\varepsilon}.
```

This charges acquisition even with all data retained. The direct testing argument in the converse supplies the worst-case contradiction. The posterior diagnostic alone need not do so. At the upper price, target half tolerance with success at least $`11/12`$. For two posterior draws given the rounded histogram, both are within half tolerance of its list except with probability at most $`1/6`$, so $`D_{\rm report}(\varepsilon)\le1/6`$. For squared error the unconditional midpoint $`1/d`$ already has risk $`1/(119^2 d)`$, which can vanish while the joint task still fails. Keeping the full record adds zero encoding loss. Retaining just a constant from exact masses, with the same partition and tape, gives zero acquisition risk and adds this entire midpoint risk.

The rounded report uses $`O(d\log_2(1/\varepsilon))`$ bits after disclosure. A single union takes at most $d$ additions, and enumerating all answers takes $`2^d`$ outputs. Threshold choice and summing the tables require access to the stored labels and data. Arithmetic, working storage, random bits and sending measurement settings are free. The estimates are signed with potentially large magnitudes. This comparison proves neither exact reconstruction of a count from one bit nor a computational or blind-storage lower bound.

For [calibrated direct observations](../cr-poisson/control.md#calibrated-reference), take unit-duration Poisson means equal to pool mass. Every mean is at most one, so clicks can sample a virtual count at bounded expected cost. Order $d$ repetitions per cell or per singleton suffice by summed variance, giving early $`\Theta_\varepsilon(d^2)`$ and blind $`\Theta_\varepsilon(nd)`$. For the converse the same orientation replacement changes a pool mean by $`O(1/n)`$ and sign reversal by $`O(k_j/n)`$ at mean comparable to $`k/n`$. Summing as in (8) and using $`\sum_j k_j^2/k\le14b`$ gives average squared distance $`O(x/(nd)+y/d^2)`$ even with full counts. Thus for $`x\le c'nd`$ additional duration stays of order $`d^2`$ at every ceiling. The saturation penalty needs large intensities in this comparison.

## Receiving verdict and prior work

I worked on the parent click and Poisson arguments. Before testing this extension and reading the proposed transfers I recorded the prediction that paid blind calibration could localize the final contrasts, with a possible logarithmic search loss at large prefix depth. The result removes that loss. I recorded the finite-ceiling prediction separately before testing the overload correction. This is a continuation by the same investigator. It makes no independent review claim.

**Receiving decision for cr-photon-prior** at `311c73d833305ce160258d91475642a487b28d65`, read after the initial prediction.

* Accept [clicks, (A)](../cr-photon-prior/clicks.md#charging-the-stopped-repetitions) for the indicated independent site screens and mask coins in the hypothetical execution before the global abort. The abort only removes later requests. In the long range the exponent for one balanced cell is bounded by $`CT/(dU)`$ from the per-site estimate in (4). It is bounded at the early screen depth and can grow at larger $M$. This transfers the early upper bound. It does not give uniform cost for the longer prefixes here. Shared inclusion coins can also destroy the product estimate. The finite-ceiling proof uses the adaptive subpool sampler from cr-click when it needs an exact tail draw.
* Accept [thresholds, (1) and (4)](../cr-photon-prior/thresholds.md) as guidance for prescribed Bernoulli designs and for comparing binary experiments. A threshold near a known typical intensity avoids saturation there. The Poisson score comparison transfers. The prescribed density, known common amplitude, typical intensity and exact-support decoding guarantee do not supply a common calibration for unknown heterogeneous masks. In particular [Cheng, Jaggi and Zhou, Appendix A.1.1 Proposition 1](https://proceedings.mlr.press/v151/cheng22a/cheng22a.pdf#page=11) concerns a different testing design. I used no support-recovery bound as an oscillator premise and did not repeat that investigation.

**Closest mechanisms.** [Shepp and Lloyd, Section 2, pp. 341–342](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Ordered-cycle-lengths-in-a-random-permutation.pdf#page=3) give the geometric-permutation law behind exact singleton simulation. [Elgendy and Chan, Propositions 3–5 and Section IV](https://arxiv.org/pdf/1704.03886v2#page=5) give scalar Poisson threshold information, an oracle based on a signal-to-noise bound and a bisection procedure. [Jiang, Gao and Cai, Section 3, (5)–(7)](https://arxiv.org/pdf/2609.27860#page=4) study optimal pointwise-unbiased one-bit coding for a specified source and give an importance-weighted random comparison. The scalar idea has precedent, including [Feng et al., Algorithm 5](https://arxiv.org/pdf/2605.13810#page=20) in a vector quantization setting. Here the center and scale are random, from paid observations, with no access to the unknown distribution function. The needed variance is uniform in intensity after averaging calibration. The remaining steps must price reusing one table under a blind budget and prove the converse on a shared physical input.

[The single-sensor calculation (10)–(11)](sensor.md) separates feedback from threshold range on a stationary scalar Poisson family. For mean in $`[0,A]`$, $`A\ge256`$, error $`\sqrt{A/R}`$ and fixed success $`2/3`$, adaptive thresholds cost order $`\log A+R`$ and thresholds chosen in advance cost order $`\sqrt A\,R`$. The adaptive accuracy upper bound follows already from [Lau and Scarlett, Theorem 5](https://arxiv.org/pdf/2604.07796#page=8). The separate proof gives exact unbiasedness and variance proportional to the **actual** mean divided by $R$ after a paid binary search. The advance-list lower bound uses only Poisson alternatives. General nonadaptive binary encoders with many transitions have different guarantees, as in [Lau and Scarlett, Theorems 1–2](https://arxiv.org/pdf/2609.08564#page=5).

**Priority open.** I checked the local evidence and history for earlier tests and corrections, searched by thresholding, normalization, pilot, saturation and one-bit estimation terms, and compared primary texts and web results. Some local semantic vectors were stale. Offline citation and reference searches included arXiv and DOI records for 1704.03886, 2604.07796, 2609.08564 and 2609.27860, plus the preprint of 2605.13810 and the Shepp–Lloyd journal DOI. The snapshot uses S2AG computer science dated 2026-11-10, arXiv metadata through December 25 and partial Crossref links from July. The Shepp–Lloyd DOI did not resolve in the graph. Several recent preprints have no citation or reference links there, preprint DOIs need not denote journal editions and Feng et al. have differing title records. No exhaustive version or priority inference follows.

## Verification and next decision

[The independent Poisson review](../cr-poisson-review/review.md) at `e51ca5131e128649253ea74845d721a81d120e00` confirmed the full-count **endpoints** and explicitly excluded intermediate disclosure. The interpolation, use of the adaptive click sampler, shared pilots and scalar consequence remain candidates. I found no changes to the cited parent proof files since their pins.

* [Steering.lean](Steering.lean) proves the exact finite probability remainder, contributing radii including skipped thresholds, conditional first moment and second-moment polynomial in (1), and the saturated part of (6) from a supplied tail probability bound and centered-score formula. The five printed declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. Distributional moments, physical inverse estimates, conditional independence, hash and stopping arguments, minimax comparisons and (10)–(11) remain hand derivations.
* [checks.py](checks.py) directly enumerates 3,680 center/count/ceiling cases, averages over independent Poisson and square-grid pilots, tests overlap even with wrong centers, and enumerates single-bin subsets under a random bin count. The largest sampled variance divided by mean was about 8.31 for Poisson pilots and 13.22 for grid pilots. Omitting the tail correction lost up to 2.60 units of mean on these tests. It also checks clipped information, scalar grid slopes and integer schedules. Finite sums and floating-point checks are diagnostics only. The three pinned parent scripts below also passed on replay.
* **Next decision.** Obtain independent scrutiny of the single-mask variance **after** averaging shared pilots, the charge on rare splits, and the intermediate prefix inequalities (9). The candidate would establish the saturation explanation under the given resource rules. It leaves the short-cap interpolation, shrinking tolerance and the transition near the exact blind budget undecided.

Replay from the repository root with Python 3.12.13, NumPy 2.2.6, mpmath 1.3.0 for parent tests, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-steered-threshold"
.research-cache/venv/bin/python -B -Werror "$dir/checks.py"
for src in \
  "22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c:$base/cr-click/checks.py" \
  "57265b31e5be1441cafcf31bd556e8f6b2b4fe0f:$base/cr-poisson/checks.py" \
  "e51ca5131e128649253ea74845d721a81d120e00:$base/cr-poisson-review/check.py"
do
  git show "$src" | .research-cache/venv/bin/python -B -Werror -
done
src="$PWD/$dir/Steering.lean"
(
  cd lean
  LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src"
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```
