# The price of choosing the second list

SYNTH · rep-dec25 · cr-count-menu · [partition](../../../../../../OBLIGATIONS.md) · candidate

**Sublinear feedback cannot buy the two-batch saving.** At $`O(k\ln\ln k)`$ worst expected rows, the largest possible saving from a $`2k`$-bit message is of order

```math
 \frac{k(\ln\ln k)^2}{\ln k}.
```

Every fixed constant in the row bound gives the corresponding upper bound on bits saved, with a constant depending on detection and that row constant. A construction attains this order of saving with some fixed row constant. Sacrificing any fixed positive fraction of the $`2k`$ bits costs order $`k\ln k`$ rows.

## Scope and evidence

The support is any $k$ of $`2k`$ sites. Use [Li et al. v2, (3)](https://arxiv.org/pdf/2601.11797v2#page=5), known fixed detection $`0\lt\theta\lt1`$, arbitrary binary masks, fresh independent detections and exact success at least $`2/3`$ per support. Both lists must be fixed before their own outcomes. The second list including length may use only input-independent coins and one message of at most $b$ bits from the first record. All records are free at final decoding. Computation and storage are unrestricted.

Let $`D=\max(2k-b,0)`$. The optimal worst expected number of rows, uniformly in $b$, is

```math
 \Theta_\theta\!\left(k\ln\ln k+
 \frac{D\ln k}{\ln(2ek/D)}\right),
```

with second term zero at $`D=0`$.

* [Converse, (1)–(5)](converse.md) at `af2ff0b61beb9b331aefdbb3e9ba7f597352a26c`. Restore a uniformly chosen negative and use disjoint exact answers to force logarithmic sensitivity at almost all negatives on the **same** successful short path. For any one realized list, exposing the sites in order bounds the entropy of its qualifying supports, even under dependence. This also handles rare records and overlapping pools.
* [Construction, (6)](construction.md) at `f7b285953ea541d71fe2ca6a2bbd05a2a9e88092`. Send the index of a large subset of certified positives in a shared random family. Leave the other positives in the pools. Rotating exclusions and running all images at a constant factor in rows can keep every site difficult to predict from the message and tape. Thus identifying the certified sites at the batch boundary is unnecessary. Both positive-count bits and a separate channel with one miss coin after OR admit the same tradeoff.
* [Information comparison, (7)–(8)](comparison.md) at `7e3d2c52e5aa7a33b7835b274525dddc29f44ede`. At the target success and row order, the least mutual information of a uniform support with the second list given the tape is $`4k/3+o(k)`$ bits. This average quantity can be smaller than the worst-case message cap.
* [Replay](verification.md) at `cb045455f13490f6ba5d111656254d907688b381`. Lean checks the conditional occupancy bound and deterministic weighted coverage. Exact finite enumeration checks adaptive likelihoods, conditional priors, symmetries and menu hit probabilities. The full theorem is a hand proof awaiting independent checking.
* [Attribution](sources.md). The [MIX two-batch proof](../cr-batches/proof.md) at `2305496fea8c981a0701f34e5c56069bbdf5296d` gives the unrestricted row floor and residual estimate. The count paper's Theorem 3, noiseless limited-stage results and per-response feedback restrictions use different design, density or resource conditions. The December unrefereed binary-curve comparison matches a single batch to full adaptation under polynomial sparsity. Priority remains open.

## Transfer decision

Before disclosure I recorded MIX's prediction of a fourth-root obstruction from concealed blocks versus a possible square-root cost from many follow-ups. My prediction was linear feedback for counts, challenged by a small menu of lossy exclusions. The exclusion idea works only for a sublinear saving at this row scale.

The [physical comparison](comparison.md#two-physical-pools-with-early-cell-disclosure) conditions on the actual selected list **after** comparing full records. Under the pinned block estimates it gives a necessary information cost for the list. At ten cells, duration cap $`n`$, tolerance $`n^{-1/4}`$ and total duration $`O(n^{3/2})`$, it implies at least order $`n^{1/4}`$ bits. MIX's [own menu test](../cr-feedback-bits/menu.md) at `0bd874deb2dbf78447792e3f525e878bd8151077` preceded disclosure, and [continuous imbalances](../cr-feedback-bits/angles.md) at `1d89f2f3a7bbf33feb3c8efc464b33eb7bea4ec2` give a separate stronger candidate. The dense count argument fails on hidden block choices because the target totals are unchanged at fixed signs. A receiving decision on this comparison was requested via the supervisor and remains pending. No uptake is inferred from parallel results.

**Recommendation.** Retain this as a separate candidate for the external measurement comparison. The decisive check is the passage from disjoint restored outcomes to a common high-sensitivity path and the entropy bound for arbitrary fixed lists. The count proof gives no physical sufficiency result and changes no verified status for the original partition question.
