# What precision would transfer to BALANCE?

SYNTH · [Realization](../../../../../../OBLIGATIONS.md) · [Named transfer](transfer.md) · [Failure controls](limits.md)

## The square alone also bounds absolute errors

One can use the earlier [scalar inequality and budget](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#budget-and-quantifiers) with [CHECK's strip analysis](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/potential.md) in place of the newer mean ceiling when the small quantity is the square. Use the same $h$ and assume the cited schedules, size restrictions and $`bt+h+2\le K`$. For the input functional let

```math
 P=L[(n-2B)(n+1-2B)],\qquad Q=L[(n-2B)^2].
```

On any positive full ordered observation $E$ through $`bt+1`$ centres form the residual law as in [the pairing lemma](pairs.md#the-available-positive-measure). With the older inequality alone,

```math
 0\le P_E\le3Q_E,\qquad
 -Q_E\le g_E=P_E-Q_E\le2Q_E .
 \qquad (1)
```

Thus even if the sign of $`\Delta(E)=L[{\bf1}_E(n-2B)]`$ is unknown, it is dominated on each refinement by the nonnegative measure

```math
 |\Delta(E)|\le D_2(E)=2L[{\bf1}_E(n-2B)^2].
```

Consistency follows termwise, with two extra ballot names including the diagonal. Its mass is $2Q$. This positivity uses the residual inequality. A general positive semidefinite moment matrix was never given.

**All upper bounds of (2) in [the transfer](transfer.md#result-and-metric), and the normalized bounds, hold with $2Q$ in place of $g$.** Here are the precise substitutions.

* Apply the finite exchangeable comparison (2) of [pairs.md](pairs.md#why-a-balanced-pattern-is-cheap) to $`D_2`$. For $4r$ positions the two extra names fit. At each shift of (5) there, expand the remaining nonnegative factors into local events including all centre votes and the supplementary draws. Take the triangle inequality on these refinements before using (1). Then (6) follows with $2Q$. The signs of the shift terms after integration need not be constant in this version.
* Apply the same domination to (7) of [the transfer](transfer.md#removing-one-name) and then sum the placed $`D_2`$ charges. Averaging over the stabilizer remains valid because $`D_2`$ is invariant. In the two stages of restoring children and changing weights, apply the stabilizer sum to the positive expressions **after** domination. On a discarded ball the separate incidence argument gives $`g_E\ge1`$, so its mass is bounded by $`D_2(E)`$ as well.
* The normalization, re-averaging and fallback arguments use just these upper bounds. Exact sign identities for the literal method in [limits.md](limits.md#where-the-literal-rule-loses-accuracy) still use the newer mean argument. They are unnecessary here.

[Limits.lean](Limits.lean) checks (1) and the finite sum domination. Neither earlier proof is independently reverified here.

## Sufficient implication and its direction

At the physical schedules $`n=2c_0 S(j)^2`$ fix $`t=C(j+1)`$ at a sufficiently large fixed effective multiplier for the [exact named theorem](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#tests-and-scope). For large $j$, choose a fixed larger multiplier $`C'`$ so $`K=C'(j+1)`$ satisfies (1) of [the transfer](transfer.md). This is possible since $b$ is fixed and $`h=O(\log n)`$. Also $`bt\le n/4`$. Any input laws may first be averaged over all permutations fixing one, preserving both scalars and the ordered local conditions.

Suppose every normalized family passing the exact local tests with prescribed winners on a rejected schedule has at least one one-name restriction with total variation at least $`\tau(n)\gt 0`$. It suffices to prove this for the invariant output class of the transfer. Then every admissible input at level $K$ on that schedule satisfies

```math
 Q\ge \tau(n)/12 .
 \qquad (2)
```

Indeed the global normalized bound is $`6(2Q)`$. In the sparse range, either $`20tQ/n\gt 1/2`$ or every edge has error at most $`60Q/n`$. This gives the more explicit minimum of $`n/(40t)`$ and $`n\tau(n)/60`$ as a lower bound. With the newer ceiling and $g$ one similarly obtains $`g\ge\tau(n)/6`$. An effective threshold $`\tau(n)=2^{-n^A}`$ would suffice at polynomially many fractional bits, after increasing the exponent to absorb constants. Initial schedules can be handled with the full level by increasing the fixed multiplier, with the input level capped at $n$. The full graph then gives the integral separation on rejection.

This is a **sufficient** implication. A robustness theorem for named tables would still be needed for this route. Exact infeasibility rules out zero error only. A proof using rare conditional branches must pay for the loss of mass through those branches or avoid conditioning on them. Even a constant number of queried names can give [near-unit conditional error](limits.md#conditioning-can-still-lose-one-unit-of-total-variation). I do not deduce a rejection bound here.

**Receiver status.** [BALANCE at 5f91cedb0](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/result.md) has since proposed $`Q\ge2^{-n^{40}}`$ directly for the sole-isolate laws, preserving exact restrictions and carrying unconditional masses in its [loss analysis](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/loss.md). Their candidate uses no reduction to noisy named tables. It neither requires nor supplies the named threshold in (2). I have not independently reviewed their direct proof. The [rare order control](limits.md#conditioning-can-still-lose-one-unit-of-total-variation) concerns the different step of normalizing every conditional comparison.

## Rejected arithmetic comparison

Assume [BALANCE's correction](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md) at multiplier $`C'`$. On its rejected sequence with

```math
 0\lt Q\le2^{-\gamma_{C'}(\log_2 n)^2}
```

the construction gives normalized, locally legal prescribed-winner answers through $t$ with **every** one-name restriction error at most $`60Q/n`$. The re-average error on any $r$ queried nonisolates is at most $`20rQ/n`$. These families cannot satisfy every restriction exactly under the exact named theorem and compiler soundness. Thus the proposed precision threshold cannot in general be inverse polynomial, even for the worst restriction. The conclusion is conditional on that construction and leaves a polynomial number of bits possible.

Check the distinction on the original corrected input itself. [The three-centre event](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#where-conditioning-loses-the-estimate) retains a corner and a tied pair of distinct noninitial first-column roots. It has positive mass at most the correction coefficient and receives no signed contribution on any extension. Every graph in the correction has $`n-2B\ge2`$ by the one-isolate vote bound and rejection. Hence even a **full** positive answer refining the event has $`g_E\ge2`$ and $`Q_E\ge4`$ with the extra readings. This is separate from the two-copy test in [limits.md](limits.md), which changes the law to demonstrate a conditional TV loss after placement.

All size controls admit direct arithmetic recognition. Divide by $`2c_0`$, test an exact square, recover $j$ by monotone inversion of $`S(j)=2j+4+(j+2)^d`$, and test $`j+1`$ for the corresponding fixed prefix integer times a power of two. The [actual framing tests](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#arithmetic-controls-at-the-identical-compiler) give disjoint initial-accept, stuck and rejecting stream prefixes. This costs polynomial time in the binary length at fixed constants. The restriction comparisons address a representation of ordered laws. They give no lower bound on existence decisions by other means.
