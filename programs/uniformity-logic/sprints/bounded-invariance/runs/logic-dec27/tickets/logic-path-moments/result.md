# What changes when the second moment of calls is bounded?

**PATH candidate.** The optimal worst-case relative error scales as $`q^{-4/3}`$ up to logarithmic factors. Adaptive stopping leaves this exponent unchanged. It does allow at most two calls per rank on every invariant table, at the same rate.

## Statement

At each $`u\ge2`$ a uniform labelled digraph with loops allowed and its uniform relabelling have unequal table bits with probability $\Delta$. Write $`N=2^{u^2}`$ and let $k$ be least with $`k!\ge N`$. Run the same deterministic compiler separately on two independent uniform orders of a directed path with $`k+3`$ vertices. Only its own traversal rank supplies randomness to each run. The source is accessed solely by charged bit calls at size $u$. There is no shared information, source inspection, advice or extra coin. Maximum calls and bit cost are polynomial in $u$. Unused sizes and structures other than directed paths give zero.

Let $`T_r(f)`$ count calls on rank $r$ and table $f$, including repetitions. Let $D$ be the probability of unequal path outputs. Require $`D=0`$ iff $`\Delta=0`$ and write $`\epsilon=\sup_{\Delta\gt0}|D/\Delta-1|`$ over tables at each size. Take a polynomial-time computable integer budget $`q=q(u)\ge2`$ on unary inputs, tending to infinity with $`q=O(\log u)`$. Under the root mean square bound

```math
\left(\mathbb E_r T_r(f)^2\right)^{1/2}\le q
\qquad\text{on each fixed table } f ,
```

every adaptive compiler incurs $`\epsilon=\Omega(q^{-4/3})`$. A compiler choosing all its queries from the rank achieves $`\epsilon=O(\log^{8/3}(2q)/q^{4/3})`$. On any given rank and table the early-stopping and fixed-list versions return identical bits.

| Budget on each table | Necessary error, allowing adaptation | Achieved error with a predetermined list for each rank |
|---|---|---|
| Maximum $q$ | $`\Omega(1/(q\log(2q)))`$ | $`O(\log^2(2q)/q)`$ |
| Root mean square $q$ | $`\Omega(q^{-4/3})`$ | $`O(\log^{8/3}(2q)/q^{4/3})`$ |
| Mean $q$ | $`\Omega(q^{-2})`$ | $`O(\log^4(2q)/q^2)`$ |

The maximum row uses [the adaptive tail bound](../logic-path-adaptive/tails.md#individual-tails-over-all-tables) at `b5f12be903c6d2586144eb46bf44a5dc012ab2ef` and [the fixed-list sampler](../logic-path-random/scales.md) at `57ec46dd757477e73fbe2b4f2c3fa9a4d5b78a0d`. The mean row uses [the one-table lower bound](../logic-path-adaptive/coupling.md) and [the new bit accounting](sampler.md#rank-budget-and-second-moments). It extends the earlier upper comparison from $`q\le\sqrt{\log_2 u}`$ to the range here. Each relaxation strictly improves the error rate. The ratio of each successive upper bound to the preceding lower bound tends to zero.

## Why the exponents differ

* **Necessity.** [The four-point test](endpoint.md) charges discarded runs on the individual table before using the two orders. The one-order sign mean has to approximate a square root in absolute value. After freezing frequently accessed orbits, switch the others from almost balanced to constant with probability $x$. For a cutoff $t$, group the remaining leaves by actual cost. At each length scale $m$ charge their Taylor remainder using the second moment at switch probability $`1/(2m)`$. On $`0\le x\le1/(2t)`$ a single quadratic then suffices to error $`O(q^2/t^2)`$ for the truncated sign mean. Four points force error of order at least $`1/\sqrt t`$ against the square root, for either output sign at each point. Taking $t$ a large constant times $`q^{4/3}`$ gives the result.
* **Sufficiency.** [The compiler](sampler.md) uses the earlier bounded correction between two sampling levels. A level of resolution $`1/M`$ needs order $`M\log^2 M`$ calls on the longest list but its weight is of order $`1/\sqrt M`$. The second moment is of order $`M^{3/2}\log^4 M`$. [Recycling the transition seeds](recycling.md) reduces the extra bits to $`O(\log^2 M)`$. Each move permutes the graph indices. At any cut the current graph is uniform independently of the seeds, so conditioning on it costs no factor depending on $N$. Each fixed subset payoff requires only polynomially many memory states in $M$. A fresh first comparison and a separate fresh mixing gap preserve relative error even for a single changed entry.
* **Stopping.** A failed comparison allows immediate rejection. Equation (9) in [the cost calculation](sampler.md#rank-budget-and-second-moments) gives the exact second moment for both modes on each table. At an invariant input the stop always occurs by call two. Conversely [the invariant leaf inequality](../logic-path-adaptive/invariant.md) forces at least $`2-o(1)`$ calls even averaged over uniform invariant tables and ranks. Thus the worst invariant root mean square cost is also at least $`2-o(1)`$. A list length fixed by rank spends a diverging mean on all invariant inputs by the one-table lower bound.

The increasing [unary map](sampler.md#path-interface-and-clock) preserves the inclusive test in both directions. A positive path exposes an unequal source pair. This answers a query-cost question for the path encoding. It gives no running-time obstruction for an unrestricted order-invariance inspector.

## Evidence and remaining questions

Run the following in this directory.

```sh
python3 -B endpoint.py
python3 -B recycling.py
python3 -B checks.py
```

[Endpoint tests](endpoint.py) compare adaptive leaf counts with direct enumeration. [Seed tests](recycling.py) include a failure without the permutation condition. [Schedule tests](checks.py) include the one-defect, balanced-orbit and invariant tables, a rare long level, tight budget boundaries and symbolic accounting with the true step bounds. In [moments.py](moments.py), `evaluate` defaults to the integer logarithmic cap with minimum two and `adaptive=False`. Set `adaptive=True` for the invariant guarantee. The actual constants are enormous. Only the fallback and reduced schedules were executed end to end.

Lean 4.19.0 checks truncation and the quadratic obstruction in [Endpoint.lean](Endpoint.lean), and reindexing and the cut inequality under a mixing hypothesis in [Cut.lean](Cut.lean). The proof notes give replay commands and axiom reports. The probabilistic estimates, field and expansion inputs, uniform clock and full compiler require independent review. In particular check the use of different switch biases for different costs and the separation of the fresh trigger gap from the compressed score.

[The lower comparison](endpoint.md#prior-methods-and-checks) credits Holtz, Nazarov and Peres on coin simulation. [The level method](../logic-path-adaptive/levels.md#comparisons-and-formal-checks) uses [Nacu and Peres, v5, pp. 7–9](https://arxiv.org/pdf/math/0309222v5#page=7) and [Rhee and Glynn, 2015, p. 1030](https://web.stanford.edu/~glynn/papers/2015/RheeG15.pdf#page=5). [The seed comparison](recycling.md#why-the-hypotheses-matter) distinguishes the INW communication argument from a single-accepting-vertex permutation program. The compiler inherits [the stated Kassabov inputs](../logic-path-density/generators.md#source-and-what-is-being-imported) at `c19951696a22f903c88b2ed672190cfbea6974ee` and [the indexed step analysis](../logic-path-fidelity/walk.md) at `867341d17871d6552ca64d5765f11ceae3d906cc`.

Local lexical, semantic and academic searches covered stopping tails, positive Bernstein approximation, Bernoulli factories, permutation branching programs and recursive expanders. The S2AG CS snapshot of 2026-11-10 restricts both endpoints to CS and citing years to 2020 onward. Crossref to arXiv data were dated 2026-07 and arXiv metadata ran through 2026-12-25. The legacy local vectors were stale. Reference and citing searches linked INW with the ITCS 2021 permutation result, but coverage for the probability papers was sparse under both journal and preprint identifiers. Direct primary-paper checks supplemented those searches. Priority is unresolved.

The remaining rate question is whether the logarithmic loss in the root mean square upper bound is necessary. In this construction it enters through the number of scales and the confidence of each pilot. A useful next test is whether a uniformly bounded correction can retain [the accuracy in (6)](sampler.md#payoff-and-ideal-samples) with a linear call count in $M$.
