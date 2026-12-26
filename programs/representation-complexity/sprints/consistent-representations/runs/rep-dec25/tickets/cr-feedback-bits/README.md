# Feedback to choose a second measurement list

MIX · cr-feedback-bits · rep-dec25 · [partition obligation](../../../../../../OBLIGATIONS.md) · **candidate hand proofs**

**Subpolynomial feedback cannot retain the two-batch duration.** At $`T=n`$, $`d=10`$, $`\varepsilon=n^{-1/4}`$, the required number of bits has exponent $`1/2`$. I obtain the following bounds at worst expected total duration $`O(n^{3/2})`$. The necessary constant may depend on the duration multiplier.

| Experiment with early disclosure | Necessary feedback | Sufficient feedback |
|---|---|---|
| Original, arbitrary two lists | $`\Omega(\sqrt n/(\log n)^2)`$ | $`O(\sqrt n)`$ |
| Original, bounded size of the smaller pool in every first shot | $`\Omega(\sqrt n)`$ | $`O(\sqrt n)`$ |
| The nine-site prior of cr-rounds, or the small-mass class in [controls](controls.md) containing it | $`\Omega(n^{1/4})`$ | $`O(n^{1/4})`$ |
| Direct Bernoulli or oscillator with known nuisances | Zero | Zero, even at duration $`O(\sqrt n)`$ |

The exact order for arbitrary first pools is open within a factor of $`(\log n)^2`$. Any little-oh improvement over square-root feedback would **require growing smaller pools during the first batch**. An optimal-duration algorithm can already use first shots isolating a single site. The earlier posterior bound is attainable with a finite menu on its own witness, but its communication price fails on the full class.

## What is charged

Use the [original early model](../cr-rounds/moments.md#model-and-physical-inputs) at `7ffde1e5db965ea69be7d7b0c58b1a3478b3367e`. Nonnegative masses sum to one with each at most $`n^{-1/2}`$. Site damping and efficiency are arbitrary unknown values in $`[1,2]`$ and $`[1/2,3/4]`$. Each fresh shot costs its integer duration once and returns the two pooled oscillator counts. The balanced partition is fixed independently of the experiment tape given the input. It and the independent tape are free at both list decisions. The first list is preset. Its observations can influence the entire second list including times and length only through one string of at most $b$ bits. All unions must be correct simultaneously with probability at least two thirds for each input and partition. The decoder can keep both full records.

A public random tape can specify long tables of labels, times and coins. The [coded construction](coding.md) sends only signed integers in tape order. It checks a deterministic length cap **before** transmission, including an abort flag on rare records. There is no address channel or extra observation of a stopping time. The final histogram costs $`O(\log n)`$ bits. That storage bound concerns reporting the answers after acquisition. The [same-input comparison](controls.md#observation-and-reporting-losses) separates posterior disagreement, squared risk, reporting and computation. This is a structural result for the stated experiment.

## Proof map

Write $`N=n^{1/4}`$.

* [Small-mass menu test](menu.md) · `0bd874deb2dbf78447792e3f525e878bd8151077`. For expected duration $D$, $`D(1+b)\ge c nN^3`$ by a maximum over lists on the earlier hidden subsets. Long lists are charged in testing distance under both endpoints.
* [Groups](groups.md) · `5d226e72316fa23ad5af103dd8cba81677251406` and [code](coding.md) · `ad8fa2f40031bf8bdde1dd88963e03f9fc2d4173`. A single random level estimates the difference of the two child values and their parent, with a second moment bounded by the product of the two small-mass factors. Disjoint groups remove the diagonal. This eliminates the need to send hit locations for large masses. For small masses, rounding before aggregation preserves the requisite moments.
* [Curvature](curvature.md) · `d17818157bcdec5b026656b0c4f27859513101bf` and [angles](angles.md) · `1d89f2f3a7bbf33feb3c8efc464b33eb7bea4ec2`. Pair masses across two cells with continuously varying imbalances. A centered direction transports their prior. The selected list can use a regularized projection of that direction in the score identity. The remaining divergence must be integrated against the **actual first posterior**. Equal frequencies within each row give a sign in the second derivative estimate. This yields (5) without imposing a bit limit on decoding.
* [Calibration and witness](controls.md) · `fd8462ca61df58ce9387d7ad5d5c06b4897e6eef`. On active sites of mass at most a constant times $`1/(nN)`$ with known complementary totals, only constantly many windows near $N$ are needed. The original prior fits this restriction. A known physical slope instead permits preset thinning at duration one.
* [Bounded smaller pools](singleton.md) · `096b5daaf7654f7a062ca3ab4d0cea8b71426718`. The first list can expose both individual probes and their dense complements. The exceptional probe set is determined by the record and signs and has entropy proportional to total charge. A separate maximal estimate works for the dense counts. The upper bound simply moves the independently preset group measurements to the second list.

I developed cr-rounds and knew its adaptive price and hidden-block test. The initial rivals here were $`N`$ feedback via sparse masks and a larger $`N^2`$ sample requirement for intermediate masses, with possible address overhead. The second prediction wins at the level of powers. The first one is correct for the earlier witness. The upper bound uses the [small-argument physical chart](../cr-prefix/calibration.md#small-arguments) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe`. The original count argument is [cr-early](../cr-early/converse.md) at `f811b73867047803d167a13f3fec04392fc4fefd`. The [calibrated comparison](../cr-tolerance/calibrated.md) is at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1`. Earlier checks do not review these new claims.

## A failed way to remove the logarithms

In (7) of the angle test, one cannot simply keep $w$ constant and raise the first exposure threshold to one while still requiring a bounded **maximum** gradient. Here is a legal countertest at fixed parameters. Set all signs positive and angles $`\pi/2`$ in that family. Select $`\lfloor n^{1/4}\rfloor`$ distinct first-cell active sites. For each, take a singleton and its complement at

```math
 t=\lfloor nw/\sqrt{\log n}\rfloor,\qquad v=t/(nw),\qquad
 m=\lfloor1/(4v^3)\rfloor
```

with $m$ repetitions. Eventually $`t\le n`$ and duration is $`O(n^{5/4}w\log n)=o(n^{3/2})`$. Each selected first charge is at most $`1/4+o(1)`$, counting also the dense side pools. At the fixed angles $`q_t\asymp v`$ and $`q_t'\sim (4c_i a/\gamma^2)v^2`$. Indeed [the slow exponential formula](../cr-prefix/calibration.md#split-by-two-observable-ratios) gives $`q_t/c_i=2v/\gamma-4(1+a\cos x_i)v^2/\gamma^2+O(v^3+1/(nw))`$ through one angle derivative. The singletons' independent coordinate scores have variances $`m(q_t')^2/(q_t(1-q_t))`$ tending to a positive constant, and maximal individual summand $`O(v)`$. Each normalized sum therefore tends to a standard normal by the bounded triangular-array central limit theorem. Across the growing number of independent sums their absolute maximum diverges in probability. The dense contributions at all these coordinates together have expected sum of squares $`O(n^{1/2}/n)`$ by (3), so do not repair that maximum.

This challenges a proof step, without showing a communication advantage from large scores. The [exceptional-set argument](singleton.md#labeled-observations-give-a-cheap-exceptional-set) deals with it for bounded probe sets. For general first pools the log-likelihood derivative of one coordinate depends on the other unknown angles in its pool. Selecting a bad set using those angles and then holding it fixed in (9) would miss derivatives. Revealing every bit in a growing pool can lose a growing factor in total charge.

## Outside results and priority

The closest communication comparison I found is [Hadar, Liu, Polyanskiy and Shayevitz, Theorem 2, equations (7)–(8)](https://arxiv.org/pdf/1901.09100#page=7), also indexed under the [STOC DOI](https://doi.org/10.1145/3313276.3316332). Their binary and Gaussian correlation problem has an inverse-bit squared-risk lower bound even with infinitely many samples. Here one decoder gets **both** records and only the choice of future observations is compressed. Their theorem supplies no bound on that operation. The hidden correlation in the angle test is a construction for this measurement problem. For concentration we use [Tropp, Theorem 1.4](https://arxiv.org/pdf/1004.4389#page=4) with a [journal version](https://doi.org/10.1007/s10208-011-9099-z).

The random level and antithetic difference are established tools. See [Blanchet and Glynn, Theorem 1 and preceding construction](https://web.stanford.edu/~jblanche/papers/wsc15B_G_5_Revised.pdf#page=6), [conference record](https://doi.org/10.1109/WSC.2015.7408524), [Wang and Wang, Algorithm 1](https://www.jmlr.org/papers/volume24/22-1468/22-1468.pdf#page=8) and [preprint](https://arxiv.org/abs/2204.04808). The disjoint-group product estimate and the actual code budget are additional requirements here.

The December 26 UTC screen included repository comparisons, semantic search, primary statements, web searches on adaptive pooled estimation and feedback, and local reference and citation neighborhoods. The local S2AG CS snapshot dates to November 10, with arXiv metadata through December 25 and partial July Crossref coverage. Both IDs for the correlation paper led to 23 S2AG citing entries and two Crossref references. The Tropp records returned 833 S2AG citing entries and three Crossref references. The conference DOI for multilevel estimation gave 57 S2AG citing entries and no references there, the Wang preprint 15 and 64 respectively. These are partial discovery counts. Editions and later work have not been exhaustively compared. Priority remains open.

## Replay and coverage

Use Python 3.12 with NumPy 2.2.6 and mpmath 1.3.0, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout. From the repository root run

```sh
R=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25
F="$R/tickets/cr-feedback-bits"
py=.research-cache/venv/bin/python
for script in "$F/checks.py" "$R/tickets/cr-rounds/checks.py" \
  "$R/tickets/cr-prefix/checks.py" "$R/tickets/cr-late/check.py"
do
  "$py" -B -Werror "$script"
done
for file in "$F/Check.lean" "$R/tickets/cr-rounds/Check.lean" \
  "$R/tickets/cr-prefix/Check.lean" "$R/tickets/cr-early/Counts.lean" \
  "$R/tickets/cr-timing/Selection.lean"
do
  src="$PWD/$file"
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
done
node graph/github_math.cjs "$F"/*.md
```

[Python](checks.py) and [Lean](Check.lean) are at `5c798e8c62b248e8672d6e39afe30cf2c4e3e21b`. Exact checks covered 6,972 ordered disjoint pairs, 401 rounding points, 13,122 code outcomes including abort and 6,048 count curvature comparisons. The 297 schedules round error upper bounds upward on a dyadic grid with absolute multipliers set to one. Exact sums gave the same decisions. On two physical angles a periodic grid compared the projected and directly differentiated scores on 28 outcomes with a first-count-dependent second list, maximum absolute discrepancy below $`3\cdot10^{-16}`$ in this run. The check uses a five-frequency test matrix for the integration identities. It does not certify a truncation bound. The three earlier programs also passed.

The five new Lean declarations check the disjoint mass identity, rounding moments, anchor difference, frequency sign and prior drift cancellation. The five files report 19 declarations with only `propext`, `Classical.choice` and `Quot.sound`. The probability estimates, physical chart, full posterior comparison and protocols are hand arguments. No independent verdict is claimed.

**Next decision.** Prioritize independent review of (3)–(10), especially the change of velocity under the selected posterior, the signs in (9) and the use of the full first record. Challenge the group product estimate with one large and one very small group. A separate structural question is whether any optimal-duration protocol using growing first pools can be converted to bounded smaller first pools at constant factors in both duration and feedback. Such a conversion would resolve the gap.
