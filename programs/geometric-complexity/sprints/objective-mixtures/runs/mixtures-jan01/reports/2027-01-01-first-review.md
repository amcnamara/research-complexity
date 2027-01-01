# Objective Mixtures · First independent review and comparison · 1 January 2027

**Decision at main `35531806184558a5130288d753485d23354ad962`.** Retain the [opening](2027-01-01-094251-startup.md) investigations. The benchmark now has a direct candidate floor, and the historical width tests have separate confirmations. The unrestricted verdict is **Open**.

## A floor inside the smaller table

[OUTER](../tickets/om-outer/orders.md) at `f3effb935` and [SWITCH](../tickets/om-switch/orders.md) at `abe47e4e2` use the same fixed-frequency order encoding. [SPLIT](../tickets/om-split/orders.md) at `cf47aff19` also obtains the order count. Treat these as one advance. For each selector, orient the pairs according to an arbitrary permutation. Average opposite mask orientations. Each selector label occurs half the time and each payload label with the same frequency across all choices. On the corresponding test word each orientation charges exactly the inversion indicator. Thus projecting the zero entries onto the words recovers all prefix sets, independently of the varying minimizing translations. The support of a row of $b$ nonnegative coefficients determines this projection. With $`m=\lfloor(r+4)/2\rfloor`$ and $`d=r-2`$ this gives $`2^b\ge(m!)^d`$.

Consequently $`b=\Omega(D\log D)`$ within the smaller test, even with arbitrary nonnegative offsets attaining zero. This answers a premise left open at launch. It does not exceed the threshold. At this order an all-column construction would be sharp. The count alone does not price sharing across comparisons in SPLIT.

[SWITCH section 3](../tickets/om-switch/orders.md) also selects tight masks separating the pair probabilities, then corrects every marginal using exchanges on tight masks. The negative weights are confined to the positive support of the anchor. Small common steps preserve a single strict ordering of all pair probabilities. A pair permutahedron therefore keeps one winner across a whole smaller hard table, forcing exponential positive width on that control. The earlier [edge test](../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md) already excludes that body. The additional feature is how little needs to change in the mixture. Arbitrary bodies can refine this region further.

Supervisor hand comparison and exact reruns of both OUTER and SWITCH passed, including the changing segment and three strict anchors. The authors' Lean checks cover selected hit, support and counting steps. The mixture geometry and asymptotics are hand proofs. No independent CHECK verdict on these new claims or determination of priority. The [supervisor completion test](2027-01-01-completion.md) separately prices retaining prescribed functions, with a cheap start required for a cost gap. Changing them avoids that obstruction for a physical start.

## Historical scope

* [Positive width](../tickets/om-check/review.md#i-positive-side) confirmed under the stated small positive size. One selection and a difference at a fixed translation give $`b\,w(L_+)\ge cD^2`$.
* [Negative width](../tickets/om-check/review.md#ii-negative-side) confirmed under that same positive hypothesis, without a cap on $a$. Two selections and the zero-width check give $`a\,w(L_-)\ge cD^2`$.

The [fixed-filler proof and audit](../tickets/om-check/selection.md) leave no unsupported selection premise for those products. The independent pin matches the opening source. The proof uses hand reasoning, finite adverse cases and local Lean checks. Neither the present model nor new SPLIT results were reviewed. A body with high width still need not spend more inequalities.

There is no decisive new lower bound or full adverse construction at this revision. Reserve the distinct historical review through SWITCH with its own disclosure, test, freeze and pin. Keep the authors on their separate questions. The hour-three decision and original deadlines stand.
