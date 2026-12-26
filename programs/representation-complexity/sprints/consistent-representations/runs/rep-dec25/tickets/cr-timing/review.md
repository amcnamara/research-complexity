# Disclosure before measurement can save duration

**Confirmed for the assigned timing claim.** This is a CHECK of [cr-early at f811b73867047803d167a13f3fec04392fc4fefd](https://github.com/amcnamara/research-complexity/tree/f811b73867047803d167a13f3fec04392fc4fefd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early) for the [partition obligation](../../../../../../OBLIGATIONS.md). I find no unsupported implication in the assigned bounds. The calibrated experiment, external thinning application and any subsequent extensions are outside this verdict.

## Claim checked

Each fixed unknown site has mass $`0\le p\le1/\sqrt n`$, damping $`1\le\gamma\le2`$ and efficiency $`1/2\le\eta\le3/4`$, with masses summing to one. One shot pays an integer $`1\le t\le T`$ once and sees both counts on a chosen bipartition, using independent fresh bits with probabilities $`q_t=\eta(1-Z(t))/2`$ and

```math
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad Z(0)=1,\quad Z'(0)=0.
```

Allow adaptive shots and stopping, independent coins, arbitrary storage, computation and joint decoding. One partition into $d$ cells with sizes differing by at most one may depend on the input, independently of experimental randomness given that input. For **each** input and partition the answers for **all** its unions must be within additive $\varepsilon$ simultaneously with probability at least $`2/3`$. Let $E,B$ be the infimal worst expected sums of durations for disclosure before and immediately after acquisition, respectively.

For fixed $`0\lt\varepsilon\le1/4096`$, all sufficiently large $n$, $`d=10j`$ with integer $`1\le j\le n/40960`$ and integer $`3\le T\le n`$,

```math
 B=\Theta_\varepsilon(d n^3/T^2),\qquad
 E/B=\Omega_\varepsilon(\max\{d,T\}/n).
```

| Cap | Upper bound on the ratio |
|---|---|
| $`T\ge24\ln n`$ | $`O_\varepsilon(\max\{d,T\}/n)`$, matching the lower bound |
| $`T\lt24\ln n`$ | $`O_\varepsilon(d/n+T/\sqrt n)`$ |

The early constructions also have hard duration limits of the corresponding orders and give one $`O(d\log_2(1/\varepsilon))`$-bit histogram. In the short range $`T/\sqrt n=o(1)`$. Thus $`E=o(B)`$ holds exactly when both $d$ and $T$ are sublinear, even along sequences moving between the ranges.

## Evidence and adverse tests

* **Baseline.** I use [cr-late at e5bcd2f8108c159c16ca6eefec19f525bdfbf503](https://github.com/amcnamara/research-complexity/blob/e5bcd2f8108c159c16ca6eefec19f525bdfbf503/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-late/review.md), checking the historical source at `d27f426d35af5163930612aee2e0b325535e9bec`. Its [duration bound](../cr-late/exposure.md) is $`\Theta(d n^3/(T^2\varepsilon^3))`$ on this range and up to tolerance $`1/20`$. The model, input, partition quantifier, two counts, cap and stopping match. The blind policy cannot condition shots on the partition. The lower bound gives the decoder the record and partition, and the [construction](../cr-late/construction.md) can aggregate after measurement. Hence disclosure before encoding is covered with unlimited storage. The earlier sparse address correction concerns storage.
* **Can adaptive selection or higher moments defeat the converse?** My [seven-site proof](lower.md) matches whole-block expectations at every duration and leading site responses under sign reversal. It controls full count probabilities via a binomial score, charges posterior selection to the complete record and bounds the first over-quota subtrees. The two independent constraints are $`\Omega(d^2n^2/T^2)`$ and $`\Omega(d n^2/T)`$. The proof includes zeros, integer block rounding and arbitrary joint answers. It agrees with the pinned nine-site argument.
* **Can heterogeneous cells defeat the upper bound?** My [pilot check](upper.md) controls concentration failures by fourth and second moments. Tiny sites can have large relative error. Their total mass, the screening probabilities and the expected noise of fresh masked counts are the quantities that control joint accuracy. The masks use the partition to keep each weighted sum within one cell. The survivor cap and deterministic shot budgets give the hard bounds directly.

**Prior exposure.** Before this statement I had reviewed the blind theorem in this session, including the oscillator inverse, matched nuisance changes, sampling, both report prices and an adaptive information converse. I had seen the sprint, the high-level early question and its initial test. I also reviewed the unrelated cr-amplify. I had seen no early proof, proposed rate or result before the statement. I froze the heterogeneous-cell, extreme-duration, adaptive-history and all-union tests before opening the pinned evidence. This is an independent check with explicit reuse of the blind baseline.

## Verification and limits

Run from the repository root. I used Python 3.12.13, NumPy 2.2.6, mpmath 1.3.0, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the sibling checkout.

```sh
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-timing"
pin=f811b73867047803d167a13f3fec04392fc4fefd
.research-cache/venv/bin/python -B -Werror "$dir/check.py"
git show "$pin:$base/cr-early/checks.py" | .research-cache/venv/bin/python -B -
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
file="$PWD/$dir/Selection.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
  git show "$pin:$base/cr-early/Counts.lean" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
)
```

* [Selection.lean](Selection.lean) proves the posterior inequality and its sum under a fixed transcript-dependent quota given finite laws, normalization, a positive prior and exponential moment bounds. The pinned Lean replay checks `observe`, `twoDeletion`, `anchor` and `charge`. All six axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The count-law estimates, information and tail hypotheses, stopping and testing arguments, analytic expansions and acquisition bounds remain hand proofs.
* [check.py](check.py) uses a finite variant with fixed fillers, one hidden block, a binned first complement count, adaptive choice and stopping. For each of 35 layouts per orientation it enumerates 16,081 leaves. Both signs show positive selection bias, charged scores below 44 against upper bounds above 59 and first-excess probabilities near $`1.34\cdot10^{-5}`$. Direct joint squared Hellinger distance is about $`0.000201`$ against a subtree bound of $`0.000228`$ rounded up.
* At 54 short settings halving the damping perturbation reduces its isolated effect by factors between 3.999 and 4.001. The 108 long settings use truncated, renormalized binomial pilot laws and interpolated damping inversion. The tiny component can lose essentially its full mass. The illustrative pilot constants do not deliver worst-case target accuracy. Separately, for three long caps on matched heterogeneous blocks with zeros and near-cap sites, **population** pilots give summed absolute cell error below $`1.5\cdot10^{-5}`$. These are numerical diagnostics, with exact rational checks of the block parameters.
* Replaying the pinned Python produced 2,790 deletion comparisons, the mask check, 648 short and 1,458 long cases including 225 individual branches, and the 126-assignment, 18-leaf control. No finite calculation certifies the asymptotic result.

## Related work and next decision

The information step has a close precedent. [Russo and Zou, version 3, Proposition 2 part 2 and Proposition 9](https://arxiv.org/pdf/1511.05219v3#page=14) bound the second moment of a selected centered sub-Gaussian statistic using mutual information. See also the [journal record](https://doi.org/10.1109/TIT.2019.2945779) and [conference Proposition 1](https://proceedings.mlr.press/v51/russo16.pdf#page=2). One can sample a kept occurrence with probability equal to its charge divided by the quota, assigning spare mass to zero. Its information about the prior score vector is then bounded by the full record's information about the assignments. This explains the selection bound independently. Controlling the information gained per unit duration and the loss on exceeding the quota requires the physical experiment.

[Tan, Pascual Cobo, Scarlett and Venkataramanan, version 4, equations (1.2)–(1.3)](https://arxiv.org/pdf/2309.15507v4#page=2), [journal record](https://doi.org/10.1137/23M1604928), model sums of fixed category vectors with optional additive noise. Here even a repeated singleton has fresh randomness with input- and duration-dependent mean and variance. A transfer of duration bounds would require a simulation with those laws, disclosure timing and cost.

I checked repository and semantic search, public papers and sampled citation and reference lists under the preprint and DOI identifiers. The S2AG CS snapshot of November 10, 2026, arXiv metadata through December 25, July Crossref links and selected December 23 OpenAlex updates have gaps, including empty reference lists. The cited locators use the indicated preprints. Journal-edition equivalence and priority remain open.

**Decision for the register.** Retain the fixed-tolerance timing separation alongside the late baseline. The first missing estimate for a uniform tight rate is a matching short-cap bound when $`d=o(T\sqrt n)`$. Sharp tolerance dependence for early disclosure is separate. A distinct structural follow-up would measure how much partition-dependent exposure is necessary after a blind prefix of prescribed cost, keeping the observations and joint error test fixed. This review supplies no intermediate-disclosure or external transfer theorem.
