# Ordinary named observations can have more than half the votes

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof · [checks and prior comparison](checks.md)

**Both proposed implications fail.** In the first counterexample every positive observed tuple even has an extension to a balanced graph on the same names. In the second, mean balance coexists with a positive split penalty.

Use the [one-isolate universal compiler](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) at
```math
 s=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad k=\lceil C\log_2 n\rceil .
```
For **every** fixed positive $C$, both examples exist at all sufficiently large **accepting** schedules. Keep the sole isolate at name one, the common subcubic graph extension of each tuple of named induced balls through the prescribed radius, and normalized nonnegative laws under restriction. No inventory, row comparisons, other winner classes or scalar constraint is supplied. Write $B$ for the formal vote count evaluated termwise by $L$ and $`P=L[(n-2B)(n+1-2B)]`$. For some $`0\lt\varepsilon\lt1`$ depending on the target, the two outputs are

| Family | Mean | Split |
| --- | --- | --- |
| Excess | $`n/2+\varepsilon/2`$ | $0$ |
| Equality | $`n/2`$ | $`\varepsilon(n-2)(n-1)/(n-2+\varepsilon)`$ |

## How the extra votes arise

1. [Continue the number of copies](continuation.md). Begin with ordinary random names on an integer number of copies of a large torus cut from a headless, unmarked array, plus one isolate. Exact probabilities of visible injections are rational functions of the copy count. Continue that count to hold the number of names fixed as the torus grows. Inclusion and exclusion on **collisions of names** gives bounded terms and removes the closing seams in the limit. The signed limit has vote mean $`(n+1)/2`$ and zero split. It preserves the full restriction equations, even when a dropped query leaves its name visible.
2. [Pack its support](patches.md). Each overlap component of a nonzero entry lies in a small rectangle from the array. The carry slack on doubling steps permits a separate intercept for every singleton or division pair. A logarithmic form estimate gives short enough gaps between admissible starting rows to place all the rectangles in distinct windows of one actual Return phase. The windows reproduce whole induced balls. The square may depend on the tuple.
3. [Take two mixtures](continuation.md#nonnegative-laws-and-two-distinct-failures). Every negative entry is covered by an honest law on balanced squares. The table is finite, so adding a sufficiently small fraction of the signed family preserves nonnegativity simultaneously. Retaining any corner sees only the honest part. The missing corner mass at the empty observation is exactly $`\varepsilon`$. For the second example mix with the genuine graph consisting of the isolate and a cycle on the remaining vertices.

This locates a failure **even with no broken strips** in the excess family. No corner need appear in a specified observation, and although a genuine completion can always supply one, the mass of joint corner extensions need not sum to one.

## What changes with row ties

[The ties test](ties.md) uses just the observed equivalences and step conditions from [LOCAL](https://github.com/amcnamara/research-complexity/blob/354893a58a6e655c1118b5063c4f043848118d2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-ties/ties.md). There are still no population equations or individual winner prescriptions. At an effective logarithmic level the following hold.

* Under any retained first-row root the proposed mean bound and its equality implication both hold. The near-cut case stops at the entering edge. A predecessor broken at the last tested height is charged once by the inverse tie test.
* With zero split, the unconditioned mean is exactly half. The excess family cannot be lifted to such ties. Simultaneous vertical transport excludes distinct first columns in one class. A nonnegative subtraction of small tables then normalizes the first-column mass. Mere pair exclusion would not justify that step.
* The equality family also cannot be lifted. Condition on name two lying in a checked cell. This is certain in the excess family, by its balanced extensions, and impossible on the cycle. A putative tied lift would give a lift of the excess family on one fewer name by restriction and conditioning. Take the original level with one spare name.
* A single weighted score on pairs is nonpositive, with equality exactly at zero split. In the notation of [the proof](ties.md), this is $`L[(W_Y+U+2F)(2B-n)]`$.

There is also a feasibility consequence for the **ordinary mean with a fixed first-row root** in the tied model. Let $`S_k`$ denote feasibility of zero split and $`J_k`$ feasibility of $`L[B]\ge n/2`$ with name two required to be a first-row root. At sufficiently large logarithmic levels,
```math
 S_{k+1}\ \Longrightarrow\ J_k\ \Longrightarrow\ S_k .
```
Indeed the unit corner mass supplies some positive first-row reading. Condition on it, losing at most one name, and rename that root as two. The conditional split is still zero and the conditional mean is half by the proof. For the reverse implication use the mean bound and equality test at that root, then forget the requirement on its name. This sandwich uses no inventory. For unrestricted tied laws with **positive** split the unweighted mean ceiling and its equality case remain open here. Repeated heights can defeat the specific inverse count away from a first row.

## Scope at the complete instance and control

There are arbitrarily large accepting schedules, for example the [initially accepting one-state frames](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md). For the fixed blank-preserving two-state wait from the same source, use its own compiler and every sufficiently large odd side. Its legal times are precisely even and the image test is arithmetic. The same mean and split failures hold there.

The existence question for ordinary laws already has a different obstruction. In the [reviewed exchanged-join example](https://github.com/amcnamara/research-complexity/blob/bc9d0d4f3c6bcc03b3f37e89d51429bb19a45817/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans/review.md#check-of-named-balls-at-the-universal-scan-schedules), even rejected stuck frames admit consistent laws through a constant times the side, with designated winners and hence exact mean and zero split. Forgetting the designations retains those equations. The new result concerns the **value** of the relaxed objective at yes instances. It gives no lower bound on the cost of representing an optimized test or on an unrestricted size algorithm. No lower bound on the usable perturbation size is claimed. Independent review and priority are open.
