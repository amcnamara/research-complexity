# A shorter depth on the centered table

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · direct application and formal checks.** In the [full centered bound (49)](cap.md) at `a2ef4e669`, assume the same retained comparison premise. The [third-hit charge argument](../om-switch-outer/charges.md) at `59c816729` now gives, for $`1\le s\le k-2`$,

```math
            D\le J\le k^{O(s+\lceil 7k/s\rceil)},\qquad
                   J\le \exp(O(\sqrt r\log(r+2)))                      \qquad (58)
```

where the final bound uses $`s=\lceil\sqrt{k}\rceil`$. This pays every word and every vertex on the whole actual mixture simplex with one dilation of the same $L$. It does not decide polynomial width.

## Why the cap preserves the new charge

Only property 2 of [the capped trace condition](cap.md#2-a-capped-trace-condition) uses a depth estimate. Fix the cardinality, the binary prefix, its earlier integers and one cap. If (51) admits a positive multiple of an actual row, keep that **one** array and the same representing law in the proof for every node of the trace system at this cap. The constraints in (51) do not depend on any node or mandatory set. This is available in particular at each cap in the premise of (53).

Consequently, if a leaf rejects on its final optional set, the [split-block inequality (2)](../om-switch-outer/charges.md#extra-mass-pays-for-splitting-an-intersection) holds there. The same positive multiplier scales both budgets. All alternatives for the child bits are forced at this fixed binary input. Thus a rejecting root gives the same path of rejected children. Summing the two kinds of charges as in [the two counts](../om-switch-outer/charges.md#two-counts-on-the-same-path) forces fewer than $`4k/(s+1)+3k/s`$ steps, contradicting depth $`\lceil7k/s\rceil`$. This supplies property 2. The sign implication in property 1 holds at every depth. Neither the true representative in (53) nor the comparison errors in (56) require a shared array **between** different caps. Thus (54)–(57) and the common scale argument apply unchanged.

## Further formal checks

[Chain.lean](Chain.lean) on Lean 4.19.0 at trust zero with warnings as errors verifies three statements.

* `unique` proves existence and uniqueness of the bound from the nested dyadic relations for any cap predicate. The intervals are indexed by their first integer and bit length. The half containing the bound is fixed by the bit on the last integer of the lower half. This is the interval form of the simultaneous digit equations in [section 3](cap.md#3-adjacent-bounds-with-polynomially-many-bits).
* `adjacent` proves both implications (54), with no monotonicity assumption and both extreme cases allowed.
* `contact` proves the whole sign induction (57) through any positive number of live scales. Its hypotheses are the starting bound, contraction, terminal zero, the lower inequality in (56), the residual estimate from unrolling (50) and the integer digit and upper inequalities while earlier digits tie. Assuming negative loss, the theorem propagates the ties and remainder domination inductively to a contradiction at the final zero.

All axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The polyhedral interpretation, charge transfer, unrolling, real scale choices and resource estimate use the hand proofs and their existing controls. The earlier [independent review of the trace proof](../om-check-trace/review.md) covers the original depth and uncentered transfer only. Independent review of the centered argument and priority remain open.
