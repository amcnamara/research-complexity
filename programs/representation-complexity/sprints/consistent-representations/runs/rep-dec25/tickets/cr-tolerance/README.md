# Shrinking tolerance changes when disclosure helps

MIX · rep-dec25 · cr-tolerance · [partition obligation](../../../../../../OBLIGATIONS.md) · **candidate hand proof**

**Decision.** In the original two-count experiment, the ratio of early to blind duration tends to zero exactly when

```math
 d/n\longrightarrow0\qquad\text{and}\qquad \varepsilon T/n\longrightarrow0 .
```

This holds for $`d=10j`$, $`1\le j\le n/40960`$, $`24\ln n\le T\le n`$ and $`0\lt\varepsilon\le1/4096`$. With $`T=n`$ and $`d=o(n)`$, letting the tolerance tend to zero changes the answer. With fixed tolerance the criterion agrees with the [review of the earlier source](../cr-timing/review.md) at `ad669091d733719af0f0b925e857553f11587bcf`. Its verdict on `f811b73867047803d167a13f3fec04392fc4fefd` was for fixed tolerance. The [blind verdict](../cr-late/review.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` already gives the uniform blind duration $`\Theta(dn^3/(T^2\varepsilon^3))`$.

All comparisons charge worst expected duration, allow adaptive choices and stopping and give the decoder unlimited storage. One balanced partition may depend on the input and must be independent of experiment randomness given the input. One vector answers every union simultaneously, with probability at least two thirds for **each** input and partition. Disclosing the partition only after measurement still permits the blind encoder to see it. The positive results with a known partition at encoding permit $`O(d\log(1/\varepsilon))`$ report bits at the displayed exposure orders. If it arrives after the report, the blind fixed-length result and normalization correction are in the cited blind review. No bound on computing the real inverse is assumed. Given a vector, a union takes at most $d$ additions, while listing all answers costs at least $`2^d`$ entries.

## Proof map

| Evidence | Contribution |
|---|---|
| [Criterion and converse](threshold.md) · `3b5b557ec2b05d0c246d94d35ff3220cc91b347d` | With $`\delta=\max(d/n,\varepsilon T/n)`$, the duration ratio lies between $`c\delta`$ and $`\min(1,C\delta^{1/5}(1+\ln(1/\delta))^3)`$. The converse scales the two earlier duration constraints and retains the original number of sites. |
| [Small masses](small.md) · `27bf26df487fb0126b94257b2862a709f9a5344c` | Use the exact boundary Jacobian at the finite duration. Average pilot errors in absolute mass units. Only the final masks here need the partition. |
| [Combination](combination.md) · `c2e4d09e3e60fb6c0ce161d37bb2b94ca87524e9` | A separate dummy acceptance draws a coin with the same unknown normalization as the retained labels. Complementary screen probabilities reconstruct a single target. Signed telescoping controls larger labels at the same tolerance. |
| [Controls and loss](calibrated.md) · `be20897f5b3165157112486141eaffab8384ce65` | Both direct Bernoulli counts and the oscillator with **known** site parameters cost $`\Theta(d^2/\varepsilon^2)`$ early and $`\Theta(nd/\varepsilon^2)`$ blind. The latter uses two independent masked counts with shared signs and a random series tail. Posterior disagreement uses actual union loss. |

A diagnostic against simply extending the old long-duration estimate is $`n=65536`$, $`T=267`$, $`p=10^{-60}/n`$, $`\gamma=1`$, $`\eta=1/2`$. At $`L=\lfloor T/3\rfloor`$ the fast term of the [exact second difference](../cr-early/acquisition.md#a-screened-sample-with-paid-inclusion-probabilities) is about $`4.61\cdot10^{21}`$ times the slow term and enters with opposite sign. This tests extrapolating the signal approximation to that mass. The old algorithm may discard such a site at fixed tolerance. The new pilot discard threshold scales with $`\varepsilon/n`$.

## Reproduction

Run from the repository root with Python 3.12, mpmath 1.3.0, NumPy 2.2.6 for the timing replay and Lean 4.19.0 using mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
R=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25
F="$R/tickets/cr-tolerance"
py=.research-cache/venv/bin/python
"$py" -B -Werror "$F/checks.py"
src="$PWD/$F/Check.lean"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
node graph/github_math.cjs "$F"/*.md
git show f811b73867047803d167a13f3fec04392fc4fefd:"$R/tickets/cr-early/checks.py" | "$py" -B -Werror -
"$py" -B -Werror "$R/tickets/cr-timing/check.py"
"$py" -B -Werror "$R/tickets/cr-late/check.py"
```

* [Numerical and exact checks](checks.py) · `a5c25dd4d8f5ea68d78a8244c7a4da9450bdf690`. At 220 decimal digits, 1,920 tangent tests included caps from the logarithmic boundary to $n$, perturbed damping and tolerances to $`10^{-60}`$. The largest residual divided by the sum of squares in (2) was below 1.33334. Exact arithmetic checked 2,349 artificial screen and normalization cases, 1,092 sign averages and 180 rounded schedules with 11,470 scale levels, six schedules having an enlarged terminal scale. The schedule test sets absolute multipliers to one and checks inequalities for cost and geometric sums. It does not simulate the protocol or certify universal constants. The earlier three test programs also passed and the cited directories matched their pinned revisions.
* [Lean](Check.lean) · `613fdb01ec6c358cad77df2f77f7bba311c1fd0a`. `Tolerance.pilot` absorbs the four terms of (3) under the size and scale hypotheses, `Tolerance.quadratic` checks shared signs given orthogonality, and `Tolerance.cube` checks the cubic bound given the site cap. At trust zero each `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`. The physical inverse, probabilistic estimates, adaptive converse and overall theorem remain hand arguments.

## Attribution and next decision

The closest full model results are the two repository reviews above. The [earlier direct control](../cr-early/controls.md#calibrated-direct-observations-on-the-same-sites) and the [tolerance factors in the earlier converse](../cr-early/converse.md) are prior work. The main additional claim here is the uniform upper comparison with unknown site parameters. The control with known parameters is a separate deduction within this model.

The signed differences use the usual multilevel Monte Carlo principle. [Giles, author PDF, Theorem 1](https://people.maths.ox.ac.uk/~gilesm/files/acta15.pdf#page=6) prices a telescoping estimator given mean, variance and cost hypotheses. See the [Acta Numerica record](https://doi.org/10.1017/S096249291500001X). Here one must derive those estimates for selected labels, sum over mass scales and meet a joint cell error bound. The shared-sign calculation is the orthogonality identity in Hutchinson trace estimation, applied to an outer product. See [Meyer, Musco, Musco and Woodruff, v5, section 1.1](https://arxiv.org/pdf/2010.09649v5#page=2) and the [SOSA record](https://doi.org/10.1137/1.9781611976496.16). Our observations give noisy counts with separate masks. We prove their second moments directly. Neither comparison transfers a duration theorem to an external protocol.

The December 26 UTC check included repository history and semantic search, title queries for pooled counts and damping, web searches and the primary texts above. The graph has S2AG CS from November 10, arXiv updates through December 25 and partial July Crossref links. Citation and reference searches used arXiv `1304.5472` and `2010.09649` and both published identifiers. The index links the earlier Giles preprint to the review. The cited theorem locator uses the author's review PDF. The SOSA and original Hutchinson DOI lookups did not resolve local corpus IDs. Coverage and edition comparisons are incomplete. Priority remains open.

**Next decision.** Independently test the boundary estimate and the enlarged terminal scale together, particularly $`T=n`$ with tolerance much smaller than $`1/n`$ and the opposite case $`2^K\varepsilon\gt1`$ at small $T/n$. The two bounds decide whether the ratio vanishes. A matching early duration throughout the shrinking-tolerance range is open. A distinct follow-up would ask how much duration must occur after disclosure with a prescribed blind prefix as tolerance shrinks. The present argument makes no assertion for that intermediate timing or an external observation model.
