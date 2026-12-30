# Tied minimizing completions cannot rescue the original rounding

**SLACK · candidate for the [slack obligation](../../../../../../OBLIGATIONS.md).** Close this route with the original gate height. Even discontinuous choices of minimizing completions fail on the tied wing. With unrestricted redesign, a subcubic transfer across sizes exists exactly when the full box admits subcubic tables. The unrestricted width remains open.

## Decision and accounting

Use the full fractional assignment family with $n$ selectors and $n$ labels in each payload part, $N=3n$, $D=N(N+1)/2$. Keep $s=\lfloor cn\rfloor$ of each for fixed $0\lt c\lt1$. Each selector splits the shared edge weights independently. The contrast is fixed in $0\lt\delta\le1/128$ and the common penalty exceeds $n^2(1+\delta)$. Only visible prices are tested. The table has one nonnegative column per sum, including all losing translations, with free equations and possibly unbounded fibers.

* **Transfer is valid.** For a fixed legal polyhedral system of $g_0$ inequalities write $F(w)$ for the minimum of the larger added support over **all** its completions. One retained minimizer preserving the embedded word losses at each smaller price suffices. From a width $r$ table on the retained family and an addition with $b$ inequalities one gets width at most $r+g_0$ and added lift at most $b+g_0+1$. Every box coordinate costs two products. [Proof and all-column formula (12)](transfer.md) extend [the hidden payment calculation](../../reports/2026-12-30-093827-hidden-payments.md) at `1c7abd7e9dd893c5ed20c993b38329caf076f9e7`.
* **The required minimizer fails for the proposed height.** Use [the long-chord construction](../overlapping-columns/chords.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. On a tied wing with $d=\Theta(s^2)$ free copied totals, there is a price where every retained completion preserving the losses has excess at least $Md/2$ in its normalization, or no such completion exists. Here the support contains $M$ times the original checked height as a positive summand. Any extra common summand is allowed. High retained measure on **every** long segment and exact inclusion of arbitrary finite menus cannot supply the missing optimum.
* **Mechanism.** Vary the free totals together through one cell each at a fixed nonuniform matrix. Opposite ends require opposite patterns. A closed cover by good minimizers would force both patterns at one price. Mixing these witnesses charges at least half a unit of unscaled height at each differing check. [The diagonal proof (4)–(6)](height.md) also treats separate phases. [The carry test (23)](carry.md) survives deleting the validation gates if the original clipping maxima are still charged. [The fixed-record test (14)](records.md) handles fixed loss embeddings without requiring copied coordinates, using the earlier bare lower bound.

## The price of unrestricted redesign

Let $W(n)$ minimize full table width over all additions. Let $T(n,s)$ minimize $r+g_0$ over successful transfers using the same near-full retained set with arbitrary new addition and table. At the common penalty,
```math
                   W(s)\le T(n,s)\le W(n)+5n^2+4.
```
[The comparison (20)–(22)](redesign.md) resets one spare selector. All points on a long legal segment then minimize, and at least one is retained. An explicit cubic control has this property with an addition of two inequalities. A penalty change costs at most $3s^2+2$. There is a separate comparison charging both lifts.

## What to test under redesign

For a single common phase, **every** ordering of the $d$ coordinates in each product of whole grid cells requires a price with all $d+1$ successive prefixes realized among simultaneous minimizing completions. If a new support agrees with the original height on retained prices, even changing all other values cannot suffice when all minimizing fibers are one-dimensional and $d\ge2$. For several versions retaining their checked heights, at least $d+1$ versions are necessary at exact coverage. [These are restrictions on ties and support values](ties.md), with no charge per conceptual version in a shared implementation.

There is also a [numerical test (24)–(27)](means.md) under arbitrary redesign, downstream of the candidate estimates (26) and (31) in `overlapping-columns`. Use plain fixed embeddings. Under exact coverage, for every sufficiently low-rank linear reading of the smaller price, a particular finite experiment on one fiber forces
```math
 r\left(1+\log^3(2s)\big[\mathbb E F(w)-F(\mathbb E w)\big]\right)\space
                  \ge c_1s^3/\log^3(2s).
```
This charges the original width $r$ even for a large completion system. At counting cost the Jensen gap must be $\Omega(s/\log^7(2s))$. The conditional version permits a nonlinear label and subtracts common payments available in the same factors.

**First gap.** No general upper bound is known here for the conditional gap after those payments. Test whether the same nonnegative rows allow a larger common subtraction when all the ordered tied completions must coexist, or whether a cheap table can keep the residual large. A subcubic ceiling of the earlier exponent $(3+\log_2 7)/2$ on the full box would defeat the near-cubic benchmark on these prices while leaving room above $D\log D$. The present obstruction proves neither an unrestricted numerical lower bound above counting nor an upper bound for the full ambient sum.

[Comparisons, source status and replay](evidence.md) distinguish the direct proof, deductions using earlier numerical estimates, finite tests and partial Lean coverage. Independent review and literature priority remain open.
