# PRICE decision · choose the target before choosing the multiplier

**Author candidates for [slack](../../../../../../OBLIGATIONS.md).** The optimized numerical price fails multiplicativity. Regularizing by tensor powers still detects exponential cost at positive entries on the cube, even with different optimizing vertices on every selected row. The regularized price is the *maximum* of genuine multiplicative prices under the stated calibration, using Bugár–Vrana. One maximizer works for the chosen target and all rank-two wires. There need not be one maximizer for two different targets.

## What changed

| Test | Result | Scope |
|---|---|---|
| [Optimize over every law](square.md) | On a positive matrix of order 320, $`c(X)\ge163840/1029`$ and $`c(X^{\otimes2})\le24320`$. The ratio of squared price to square price can diverge. | The [opening example](../../../../TRANSFER.md#4-a-numerical-obstruction-at-a-fixed-law) at `4529bbda0f9b89ce95cd552baaf13095d3828b3b` tested a single diagonal law. Here a cover pays the entire square. |
| [Pay all tensor powers](power.md) | For $m$ free labels, a fixed uniform component $`2^{-12m}`$ allows $`c_\infty\ge(3/2)^m/(m^2+2^{-m})`$ on the cube. A common distribution and a cross-product inequality charge arbitrary atoms at each power. | One version uses the brief's fixed optimizer. A second has $`2^m`$ distinct unique optimizers. Both pay actual deficits. The exponential bound also applies to asymptotic nonnegative rank. |
| [Test the margins](patterns.md) | A lower bound $`\beta`$ on all triple probabilities caps the price by $`a+1+k+\binom k2+6/\beta`$. On the cube every two-bit pattern can have probability at least $`1/(64r^2)`$ and the price can still be exponential. | Upper bound for every body. Lower bound on the specified singleton-dependent family. With a uniform component $`\beta`$ the upper bound improves to $`a+504/\beta`$. |
| [Approach ties](limit.md) | Lower semicontinuity of the regularized numerical price at arbitrary support changes. Full-support probes recover the entire price at every fixed $Q$. | No exchange with a varying body. In a fixed singleton slice, any radius retains the smaller problem at size ratio tending to $`1/3`$ even at an all-pairs-positive center. |
| [Mix different matrices](mixed.md) | The regularized price can lose an unbounded factor on mixed products and on tagged sums. No fixed finite list of multiplicative lower prices approximates it everywhere within a constant. | The two matrices in a mixed product can be strictly positive. The sums use block zeros. |
| [Use one spectral point](spectrum.md) | All values from support to regularized numerical price occur at each target. One can calibrate an entire continuum of prices by prescribing the value on each noisy binary wire. | BV, an external published theorem, is used for existence. No effective construction of the maximizing point is asserted. |

Here $c$ charges total nonnegative weight of rank-one payments, each individually bounded by the actual table. Overpayment is allowed only after summation. No conclusion about multiplicativity of the Fawzi–Parrilo equality gauge or of exact nonnegative rank is drawn from the price examples.

## Where the proof stops

For each real body $Q$ chosen first, take the complete table $`S_Q`$ including all paired columns and all optimizer-cell vertices. Let $`a=\mathrm{xc}(Q)`$. The chain of costs is

```math
 \inf_Q\{a+c_\infty(S_Q)\}\le\inf_Q\{a+c(S_Q)\}\le B(n)\le V(C_n).
```

The all-powers estimate in [the direct implication](power.md#direct-cost-implication) applies to any product of $t$ independent row and column pullbacks with cost at most $`c_\infty(S_Q)^t`$. To improve the unrestricted bound one still needs large witnesses **after every affordable redesign**, or a separate charge for avoiding them. Neither cheap support nor a cheap cover pays the exact residual summands. No new bound on the two minima on the right, compiler, or class conclusion is claimed.

A concrete next decision is whether pair-dependent winners can suppress *all* large weighted sets of positive entries in [inequality (1)](power.md#a-weighted-bound-for-all-powers) by making the crossed ratios large. The premise to monitor is the geometric mean of both crosses relative to the demanded entries. Independent review of the spectral assertion should separate the tensor-specific product identity from the external envelope theorem.

## Prior art and checks

The [sprint comparison](../../../../SOURCES.md) and the individual proofs give locators. [Fawzi–Parrilo](https://arxiv.org/pdf/1404.3240v1#page=5) and the [earlier diagonal tests](../../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/cycles.md) are antecedents for dominated rank-one duals. [Chee–Le–Ta, v3, Sections 3–4](https://arxiv.org/pdf/2308.07187v3) study asymptotic nonnegative rank and exhibit ordinary rank and fractional support cover as spectral points. The table in (3) of [the power proof](power.md) separates the regularized numerical *cover* from both. [Braun, Jain, Lee and Pokutta, TR13-158](https://eccc.weizmann.ac.il/report/2013/158/) study common information, amortization with small perturbations and robustness on unique disjointness. This comparison uses exact entrywise atom bounds at all powers and permits excess in aggregate. The [KW valid-set bound](https://arxiv.org/pdf/1307.3543v6#page=3) is the established combinatorial input. [Alon's different-field method](https://web.math.princeton.edu/~nalon/PDFS/shann3.pdf) is the template for the mixed obstruction. [Bugár–Vrana, Proposition 3.15 and Corollary 3.24](https://doi.org/10.1007/s00023-024-01486-3) supply the abstract spectral result. The conditional dependencies of unrelated sprint comparisons are unused.

I searched the program and historical indexes, including semantic matches, and checked the offline academic graph and external primary statements on 1 January 2027. Terms included self-scaled rank, fractional rectangle covers, tensor products, asymptotic nonnegative rank, Shannon capacity of unions, common information and upper functionals. The historical index warned of staleness. Offline coverage included S2AG CS of 10 November 2026, July 2026 Crossref links and arXiv changes through 29 December 2026. Citation and reference lookups included the arXiv and journal identifiers for FP and KW, CLT and its ISIT record, BV v2 and the journal DOI, and the Alon and common-information DOIs. The two CLT lookups each surfaced only one local S2AG citation. The BV journal DOI had no local S2AG match. Full edition reconciliation, material outside this coverage and priority are unresolved.

[Power.lean](Power.lean) proves the weighted recurrence and [Wire.lean](Wire.lean) proves the two product-envelope inequalities. Both were replayed with the pinned Lean 4.19.0 at trust zero and report only `propext`, `Classical.choice` and `Quot.sound`. [Square](square.py), [cube](cube.py), [patterns](patterns.py), [local](local.py) and [mixed](mixed.py) use exact small tests or symbolic parameters. The remaining arguments are hand proofs. No independent verdict on these extensions is claimed.
