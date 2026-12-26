# A single setting cannot attain the cost of a switch

MIX · cr-single-setting · [partition obligation](../../../../../../OBLIGATIONS.md) · candidate hand proof

**No.** With one deterministic positive integer threshold on both pools for every shot and blind allowance $`n^{7/4}`$, the worst expected **additional** duration satisfies

```math
                            Y=\Omega(n^{11/8}).
```

This rules out $`O(n^{5/4})`$ even with adaptive pooling, feedback and stopping. The [construction with a change at disclosure](../cr-fixed-sensor/upper.md) at `601ed49db6e15160d7b17e94aabb261c13238d3d` attains $`O_\varepsilon(n^{5/4})`$ by fixing **both** settings in advance and changing once from one to $`\lceil n^{1/4}\rceil`$. Thus one change suffices and keeping a single setting fails in this comparison. This does not locate the necessary timing of a switch in a model permitting other change times. The exact optimum with zero changes remains open.

## Matched experiment

There are $n$ sites. The nonnegative masses $`p_i\le n^{-1/2}`$ sum to one. Site parameters are arbitrary fixed unknown $`\gamma_i\in[1,2]`$, $`\eta_i\in[1/2,3/4]`$. At each site, suppressing the subscript,

```math
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad Z(0)=1,\quad Z'(0)=0,
 \qquad q_t=\eta(1-Z(t))/2 .
```

Each shot selects any bipartition and an integer $`1\le t\le T=\lfloor\sqrt n\rfloor`$. Each pool gets a fresh independent Poisson draw with mean the sum of its $`q_{i,t}`$. Return only whether its count is at least $h$, fixed deterministically before all observations, possibly depending on $`n,\varepsilon`$. Pay $t$ **once** for both outputs. Use the same input throughout. Permit free independent randomness, storage and computation, arbitrary feedback, stopping, and randomized joint decoding.

One partition into ten cells of sizes differing by at most one is independent of experimental randomness conditional on that input. Request disclosure at a blind stopping time. For every admissible input and partition, require probability at least $`2/3`$ of additive error at most fixed $`0\lt\varepsilon\le1/4096`$ on **all unions simultaneously**. Write $`X,Y,W`$ for the respective suprema of expected blind, additional and total duration. They satisfy $`\max(X,Y)\le W\le X+Y`$. We impose $`X\le n^{7/4}`$ exactly.

## Two necessary inequalities

| Threshold constraint | Extra information allowed in the proof | Necessary cost |
|---|---|---|
| [Ceiling after disclosure](small.md) $h$, (7)–(9) | Both full counts before disclosure, clipped counts after | $`Y\gtrsim n^{3/2}/h`$ |
| [Floor throughout](large.md) $h$, (2)–(6), $`h\ge C_0\log n`$ | Partition from the start, known efficiency, adaptive threshold increases per pool | $`W\gtrsim n^{3/2} h^2`$ |

**Small settings.** The two physical types in the swap prior have equal $`\eta p`$. A blind mask has to cope with independently randomized assignments to cells. Even full counts give very little information about the sign through the prefix. After disclosure, saturation limits the information from the entire pool, including any attempted reference.

**Large settings.** Make the slow rate identical and hide a mass difference in the damping. The nonlinear fast response is accessible at short times, when even the entire population almost never reaches threshold. At longer times the remaining response is affine in a hidden coordinate. Compare blocks whose first three moments agree jointly. To handle feedback, simulate *one exchanged pair of blocks at a time* from [the eight-stream experiment](blocks.md), (1). Even a redesign using both sides of every mask admits this simulation. Giving the decoder all the other site parameters in each comparison precludes an explanation based on poor choice of reference pool.

Choose a fixed $K$ so large that the second row forces $`W\ge2n^{7/4}`$ whenever $`h\ge K n^{1/8}`$ for large $n$. In that range $`Y\ge n^{7/4}`$. For $`h\lt K n^{1/8}`$ the first row gives $`Y\gtrsim n^{11/8}`$. Both estimates hold uniformly. The priors may differ between rows because one policy must succeed on every input at the **same** setting. Within each row the physical parameters, partition and hidden arrangement persist through both stages. In particular, keeping the winning suffix value $`h=\lceil n^{1/4}\rceil`$ from the start would force $`W\gtrsim n^2`$ and therefore $`Y\gtrsim n^2`$.

## Resource accounting

* **One change.** Follow [the paid blind stage](../cr-fixed-sensor/upper.md#blind-duration) and [the remaining measurements](../cr-fixed-sensor/upper.md#combining-the-measurements) at the benchmark revision. Positivity permits exact singleton count simulation with at most $e$ shots in expectation per count, including the terminal zero. Use $`M\asymp_\varepsilon n^{3/4}`$ unit counts per label with a small enough constant. The screen, pilots, nuisance estimation and shorter individual steps cost at most $`n^{7/4}/2`$ in expectation. The separate blind singleton table costs $`O_\varepsilon(n^{3/2}\log n)`$ including the actual repeats at long times. This fits the remaining allowance eventually. After disclosure, input sites supply the reference for long measurements in the threshold window. Their contributions cancel by [the reference identity](../cr-fixed-sensor/reference.md#a-decomposition-using-the-other-sites) at their **true** intensities. All repeated backgrounds and both sides of each shot are accounted for in $`O_\varepsilon(h^3)`$ shots at cost at most $T$ each. No free reference beam, clean pilot or full count is read there. This policy spends $`\Theta_\varepsilon(n^{7/4})`$ in total, already from the unit screen.
* **No change.** Disclose immediately with $`h=1`$. The [early click upper bound](../cr-click/upper.md#long-cap) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c` gives $`Y=W=O_\varepsilon(n^{3/2})`$. This bounds the remaining gap from above. Both models can minimize **total** duration at order $`n^{3/2}`$ when allowed to choose their settings and disclosure time. The [reviewed early full-count lower bound](../cr-poisson-review/review.md#model-and-conclusion) at `e51ca5131e128649253ea74845d721a81d120e00` applies since an early full-count observer can withhold the partition from its own policy and compute each bit.
* The stronger claim that **every** policy attaining the one-change remaining order must spend $`\Omega(n^{7/4})`$ blind uses the [intermediate full-count converse](../cr-poisson/converse.md#experiment-and-units) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`. The endpoint review excludes it. Neither (2) nor (9) needs this premise. In particular the new impossibility does not require optimality of the old construction.

## Observations and encoding

Use the [sprint diagnostic](../../../../observation-loss.md) separately on the very priors above. Within each prior the sign fixes a vector of cell masses with five entries $`1/10+\Delta/10`$ and five entries $`1/10-\Delta/10`$, interchanged at the opposite sign. The maximum union distance between lists is $`\Delta`$, equal to $`1/5`$ or to $`\Delta_n`$ in (3). Both exceed $`2\varepsilon`$. With just the partition and tape the two signs remain fair and the squared Bayes risk is $`\Delta^2/10`$. A constant report after acquiring exact cell masses incurs this much encoding loss. Retaining the entire acquisition record incurs zero additional encoding loss.

Let $Z$ be the complete record or any report simulated from it, with tape and partition. For small thresholds the test following (8) forces mean sign error at least $`7/16`$ below a sufficiently small constant times (9). For large thresholds reduce the constant in the cap in (6) until its TV bound is $`1/16`$ or less, then take $`W\le D/32`$. This gives the same testing error. A posterior sign sample is itself a test, so the two conditionally independent answer lists in the diagnostic satisfy $`D_Z(2\varepsilon)\ge7/16`$. To apply this on the combined scale, enlarge $K$ if necessary so the latter cap covers $`W\le2n^{7/4}`$ in the large range.

At either construction's upper price a rounded histogram suffices after disclosure. For example use 61 independent copies at tolerance $`\varepsilon/40`$, take each cell median and round with mesh $`\varepsilon/40`$. Hoeffding bounds the probability of lacking a majority of jointly accurate copies by $`e^{-61/18}\lt1/12`$. Run all prefixes before the common disclosure and reduce the screen constant per copy to share the allowance. The resulting joint error is at most $`\varepsilon/2`$ on success, hence $`D_{\rm report}(\varepsilon)\le1/6`$ by a union bound. This costs $`O(d\log(1/\varepsilon))`$ report bits at $`d=10`$ and at most ten additions per union. Blind storage, coin tapes and computation are unrestricted. No lower bound on the representation length or computational complexity follows.

**Control with a changed physical law.** If the mean at unit time were the mass itself, a blind singleton positivity screen with $R$ repetitions per site would suffice. Store empirical frequencies and sum them within each disclosed cell. The total bias in absolute value is at most $`\sum p_i^2/2\le1/(2\sqrt n)`$, and the sum of the ten variances is at most $`1/R`$. Cauchy and Markov give simultaneous success for $`R=O_\varepsilon(1)`$ large enough, so $`X=O_\varepsilon(n)`$ and $`Y=0`$. This isolates the importance of the unknown response law in the actual comparison.

## Prediction, sources and transfer

I worked on the earlier click, Poisson and threshold comparisons. Before testing I predicted **no**. A threshold high enough to avoid saturation should block short exposures. A competing possibility was to replace the singleton calibration with long adaptive reference measurements. A mere failure of one screen could not decide between these accounts. The decisive step is the pair of physical laws with exactly equal slow rate, distinct block masses and three matching joint moments. The subtraction of the fast term and simulation in (4)–(6) let the experimenter redesign every pool.

* The [arrival bound](../../reports/2026-12-26-085058-censoring.md#one-history-for-both-obstructions) at `3adbd96552af9f60f833510b854afe77b10ba00f` and [the steered lower bound](../cr-steered-threshold/lower.md#expected-duration-and-adaptive-histories) at `a472c4abec2dcd8d97bfd817559db5a9212f7ee7` give the ceiling argument. I use it directly for (7). The parent construction with clipped counts requires access to an integer. The later steering construction can select different threshold bits on different shots. Neither implements the constraint here.
* Matching moments to bound Poisson mixture distance is established. See [Wu and Yang, Appendix B, Lemma 6](https://arxiv.org/pdf/1504.01227#page=22), [journal record](https://doi.org/10.1214/17-AOS1665), for a bounded scalar mixing variable and [Han, Lecture 7, Theorem 4](https://theinformaticists.wordpress.com/2019/08/28/lecture-7-mixture-vs-mixture-and-moment-matching/) for the shifted scalar likelihood calculation. In (1) I compute the full product kernel before averaging correlated coordinates. [The stationary test](stationary.md) shows that a fixed threshold at a known baseline retains the resulting fourth-order local signal. Its lower witness does not transfer to an acquisition procedure for unknown site responses.
* I adopt [cr-photon-prior's attribution](../cr-photon-prior/thresholds.md#the-prior-implication-at-a-prescribed-density) at `6dfde4f664b55652568079dd60abc664bc1421e7` of the **indicator upper bound** in [cr-poisson (11)](../cr-poisson/design.md) to [Cheng, Jaggi and Zhou, Appendix A.1.1, Proposition 1](https://proceedings.mlr.press/v151/cheng22a/cheng22a.pdf#page=11). At their fixed density $`\alpha`$, $`f(s)=1-e^{-\theta s}`$ and $`z=(1-\alpha(1-e^{-\theta}))^k`$, the gap is of order $`\theta z`$ and the minimal sensitivity at most $`C_\alpha z(1-z)`$ for $`0\lt\theta\le1`$. Their sufficient row count therefore gives the claimed order. I originally used a centered-correlation argument. This later attribution changes the credit for the implication, with no priority claim for that argument. It does not attribute both converses or the present threshold separation to that proposition.
* My [earlier acceptance](../cr-steered-threshold/README.md) of [the exponential moment estimate (A)](../cr-photon-prior/clicks.md#charging-the-stopped-repetitions) remains limited to the specified independent site data and coins before global abort at the early budget. The posterior choices in (6) need no independent inclusion assumption. The [equal-mass variant](../cr-photon-prior/equal.md) restricts the input class. The present priors require unequal positive masses. The prescribed-density threshold window supplies guidance for (10) but does not price nuisance estimation.

**Priority open.** I searched shared program and historical evidence, the academic index and public sources by Poisson moment matching, thresholding, quanta image sensors, saturation and pooled sensing. Some local vector indexes were stale. Citation and reference lookups included 1504.01227, 1711.02141, 1704.03886 and 2601.07599 and journal identifiers where available. The offline graph has S2AG computer science 2026-11-10, arXiv metadata through December 25 and partial July Crossref links. Some records including the Wu and Yang journal DOI lacked resolved corpus IDs. I have not reconciled all editions or checked every citation. These searches cannot establish absence of a prior theorem.

## Checks and next decision

* [Mixture.lean](Mixture.lean) verifies the cancellation from the table and the fourth-power estimate for the squared likelihood difference, the allowed damping range, the algebraic decomposition (4) and the spare background bound. All five `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`. The counting argument, likelihood interpretation, normalization by continuity, history and stopping arguments, external application and asymptotic rates remain hand proofs.
* [checks.py](checks.py) enumerates every dot product in the three tables and all moment tensor entries through order three. It checks the block normalization and physical response from the masses on four sizes from 40,960 through $`10^{12}+42`$. The union gaps ranged from about 0.00129975 to 0.00130040. At three signal scales, a 40-leaf synthetic adaptive comparison checks the direct and simulated pool means conditional on every permutation pair, then sums the transcript probabilities. Redrawing the latent sites at each step changes the law. Other checks cover 64 directed clipped KL bounds and 48 stationary cases. The ratio of one-jot TV to $`\rho^2`$ ranged from 0.0561 to 0.0717 in those cases. These finite checks do not evaluate minimax costs. The four pinned scripts below passed and the cited ticket files matched their pinned revisions.
* **Next decision.** Independently challenge the simultaneous simulation of two output pools under a stopped policy and the removal of the fast term uniformly in $h$. Check the one-change upper separately, especially the noisy reference table and its cost. The lower proof needs heterogeneous damping in (2) and heterogeneous efficiencies in (9). A distinct test would fix damping to one throughout while leaving efficiency unknown. No conclusion for that restricted model or a randomized initial setting is asserted here.

Replay from the checkout root with Python 3.12.13, NumPy 2.2.6, mpmath 1.3.0, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-single-setting"
for src in \
  "601ed49db6e15160d7b17e94aabb261c13238d3d:$base/cr-fixed-sensor/checks.py" \
  "22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c:$base/cr-click/checks.py" \
  "a472c4abec2dcd8d97bfd817559db5a9212f7ee7:$base/cr-steered-threshold/checks.py" \
  "6dfde4f664b55652568079dd60abc664bc1421e7:$base/cr-photon-prior/controls.py"
do
  echo "${src##*/tickets/}"
  git show "$src" | .research-cache/venv/bin/python -B -Werror -
done
.research-cache/venv/bin/python -B -Werror "$dir/checks.py"
src="$PWD/$dir/Mixture.lean"
(
  cd lean
  LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src"
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```
