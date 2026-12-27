# Does a bounded mean number of calls suffice?

**PATH candidate. No.** A bounded expected number of calls fails even with adaptive addresses, table-dependent stopping and rare long computations. Under the same effective budget convention as [the previous independent-order result](../logic-path-random/result.md) at `57ec46dd757477e73fbe2b4f2c3fa9a4d5b78a0d`, a polynomial-time computable cap $`q(u)\ge2`$ on the mean suffices **if and only if** $`q(u)\to\infty`$. The budget threshold survives. The error rate changes, and adaptivity has a separate benefit on invariant inputs.

## Model and main obstruction

At $`u\ge2`$ draw a uniform labelled digraph with loops allowed and an independent uniform relabelling. Their table bits differ with probability $\Delta$. Let $`N=2^{u^2}`$ and $`k=\min\{j:j!\ge N\}`$. Run a single deterministic compiler separately on two independent uniform orders of a directed path on $`k+3`$ vertices. It is zero off paths and at unused sizes. The only source access consists of charged bit calls at size $u$. All randomness comes from the order. There is no advice, extra randomness, table description or information shared between runs. Both worst-case bit time and maximum calls are polynomial in $u$. Let $T$ count calls on one order. Its expectation is over the rank on **each fixed table**. Require zero disagreement $D$ exactly at $`\Delta=0`$ and write $`\epsilon=\sup_{\Delta\gt0}|D/\Delta-1|`$ over tables at this size.

For a path acceptance fraction $p$, $`1-2D=(1-2p)^2`$. Meanwhile $`1-2\Delta`$ is the mean of the squared orbit sign biases. On a single explicit input $`f_0`$, compare the matrix in binary order with its relabelling by disjoint consecutive swaps. The squared orbit biases have mean at most $`b=2^{-\lfloor u^2/2\rfloor}`$. The [first different reply argument](coupling.md) proves

```math
\epsilon+b\ge\frac{1}{36\max(1,\mathbb E T(f_0))^2}.
```

Make selected orbits constant, always changing the less queried reply class on the original input. A small increase $x$ in the squared orbit mean forces a change of order $`\sqrt x`$ in the absolute output bias once $x$ exceeds the error. The price can be limited to order $`x\,\mathbb E T(f_0)`$ by choosing the orbits in order of cost per unit increase. The two executions at any rank agree until the first changed reply. This argument charges only the original transcript and allows either sign for the bias.

Diverging caps suffice already by the earlier nonadaptive construction. The new [finite rank compiler](sampling.md) also proves sufficiency directly, preserving both directions of the inclusive unary test with the same increasing size map and a polynomial worst-case clock independent of the bound.

## Separating a hard cap, a mean cap and adaptive stopping

For growing $`q\le\sqrt{\log_2 u}`$, the following are worst-table relative error bounds at the same call parameter. Both lower bounds allow adaptive decisions. Both upper bounds can schedule every call in advance from the rank.

| Cap per order | Necessary error | Achieved error |
|---|---|---|
| Maximum $q$ | $`\Omega(1/(q\log(2q)))`$ | $`O(\log^2(2q)/q)`$ |
| Expected $q$ on each table | $`\Omega(1/q^2)`$ | $`O(\log^4(2q)/q^2)`$ |

* **Maximum.** [Pruning adaptive trees](tails.md#individual-tails-over-all-tables) recovers the fixed-list obstruction even when addresses depend on answers. Counting every possible address would cost an exponential in depth. Instead allow only logarithmically many switched orbits on a branch, using a short interval of switch probabilities. Freeze popular queries in the resulting supports. The upper bound is the [previous orbit sampler](../logic-path-random/scales.md).
* **Expectation.** [Average over quarter samples](levels.md) to bound the correction between successive estimates for *every* array of replies. A rank selects a costly correction infrequently, so the mean drops while the output remains a single bit. [Walks within and between orbits](sampling.md#the-trigger-and-the-score) supply all samples. A comparison must disagree before any answer can be positive. A relative covariance estimate at this trigger keeps the error small even for a single exceptional graph.
* **Adaptivity.** [One comparison](invariant.md) suffices to reject at once on every invariant table, using at most two calls there with the same expected-budget rate. Conversely every successful adaptive compiler spends at least $`2-o(1)`$ calls even averaged over uniformly chosen invariant tables. Fix a reference transcript to pin the otherwise variable common output. Then count leaves consistent with random orbit bits under independent matrix bits. A rank-only schedule spends the same diverging mean on invariant tables as on $`f_0`$.

In particular the ratio of the mean-budget upper bound to the maximum-budget lower bound tends to zero in the stated regime. This advantage does not require reading answers to choose the call schedule. The logarithmic factors at each exponent remain open. [Further tail constraints](tails.md) include $`\mathbb E\min(T(f_0),t)\ge\sqrt t/4`$ for $`2\le t\le1/(16(\epsilon+b))`$, and $`\mathbb E\sqrt{T(f_0)}`$ must also diverge. These are limits on this oracle compiler. They imply no time lower bound for a general order-invariance inspector.

## Prior methods and evidence

[The coupling comparison](coupling.md#relation-to-previous-methods) distinguishes exact Bernoulli simulation, hitting sensitive blocks and computing a function in expectation. [The approximation comparison](tails.md#comparison) relates tails to regularity of coin simulation. [The sampling comparison](levels.md#comparisons-and-formal-checks) credits hypergeometric averaging and the randomized single term estimator. [The transition inputs](sampling.md#two-transitions) include the earlier costed permutation implementation. Trigger calibration, the charges on the two kinds of inputs and the application to independent path orders are the proposed results here.

Local lexical and semantic searches, academic title searches, references, citing records and direct primary-paper checks covered Bernoulli factories, symmetric influence, expected query cost and randomized multilevel estimation. The S2AG CS subset dated 2026-11-10 restricts both endpoints to CS and citing years to 2020 onward. The Crossref to arXiv snapshot was dated 2026-07, arXiv metadata ran through 2026-12-25, and legacy local vectors were stale. Preprint and journal identifiers gave incomplete citation coverage, in particular for the probability literature. Priority is unresolved.

## Reproduction and next decision

Use [levels.py](levels.py) with `single=True, adaptive=True` for the two-call invariant guarantee. Keeping `single=True` and setting `adaptive=False` gives the same answers with a rank-only schedule. The default uses two comparison pairs as in the first construction. Run the following in this directory.

```sh
python3 -B coupling.py
python3 -B tails.py
python3 -B level_checks.py
python3 -B invariant.py
```

The [fixed-input checks](coupling.md#checks) cover every size-two table on an adversarial toy tree. The [level checks](sampling.md#uniformity-fallback-and-rates) and [single-pair checks](invariant.md#comparison-and-verification) include actual fallback orders and reduced schedules. The true constants are too large to demonstrate the main regime end to end. Pinned Lean 4.19.0 checks nine finite results in [Coupling.lean](Coupling.lean), [Levels.lean](Levels.lean) and [Leaves.lean](Leaves.lean). Each proof note gives the command and axiom report.

Independent review should first challenge the adaptive pruning and leaf conditioning, then the subset correction and trigger covariance at vanishing disagreement. The analytic and probability arguments, uniform bit bounds and full implementation remain outside the Lean coverage. A further rate question is whether the inverse-square mean-budget bound can be attained without logarithmic losses.
