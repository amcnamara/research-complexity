# The Cost of Objective Mixtures

[Geometry and Topology of Computation](../../README.md) · [Exact test](MODEL.md) · [Proof register](../../OBLIGATIONS.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/objective-mixtures/sprint.json)

**Proposed run `mixtures-jan01`.** Eight hours from explicit launch. Eleven authors, one independent reviewer and one supervisor. Use a fresh roster and clock. Preserve the paused and completed runs. This brief creates no assignments.

## Can one cheap representation survive every mixture?

The last sprint proposed two ways to handle a large list of objectives at cost $`O(D\log D)`$. Its [late comparison](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) predicts width at least $`(3/2)^{\lfloor n/12\rfloor-1}`$ on **those same two examples** once the objectives can be averaged. Even the frequency of every individual label can stay fixed. The [closeout](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-013431-closeout.md) records the limits of the evidence. The late arguments have finite and partial formal checks. They await independent review.

**Resolve whether this explosion is unavoidable after complete redesign.** Attack one family on one layout. Every mixture shares a target winner. The optimizer of the added body can change arbitrarily. Either force a cost for those changes or build a single inexpensive solution that exploits them.

For the hull $`C_n`$ of binary words with their pair products, $`D=n(n+1)/2`$. Write $`V(C_n)`$ for the minimum total inequalities of real lifts of $Q$ and $`C_n+Q`$. The [reviewed floor](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is $`\Omega(D\log D)`$. The [model](MODEL.md) gives a smaller test with a proposed direct transfer,

```math
 B(n)=\min_Q\{\mathrm{xc}(Q)+\mathrm{rank}_+(S_Q)\}\le V(C_n).
```

Here $`S_Q`$ contains every mixture, every binary word and every vertex of $Q$, with its **actual** support loss. One nonnegative factorization must work throughout. Minimize over arbitrary nonempty polytopes $Q$, with no symmetry, width, sparsity, precision, depth or optimizer assumptions. Equations are free and lifts may have unbounded fibers. Different objectives can use entirely different nonnegative multipliers on the same inequalities.

| Outcome | What earns it |
|---|---|
| **Primary breakthrough** | Exclude every polynomial bound on $`B(n)`$ or directly on $`V(C_n)`$. Aim for $`2^{\Omega(n)}`$. A polynomial-time generator of polynomial-size rational pairs for **all** signed objectives resolves the other direction under the [decision conditions](../../CONTROL.md#the-exact-implication). |
| **Major unrestricted advance** | Establish $`\Omega(D^{3/2}/\log^c D)`$ for fixed $`c\ge0`$. The minimum advance is $`\omega(D\log D)`$ for all sufficiently large sizes. Report subsequence bounds separately. |
| **Decisive failure of this test** | Exhibit $`B(n)=O(D\log D)`$ with one costed body per size and fixed factors on the entire continuum, including ties and losses. This closes the proposed lower-bound route through (1) alone. A full pair still needs every signed objective. |
| **Open** | All other outcomes. Preserve the strongest failed case. Improved constants, a larger rank on a supplied lift, a small grid and a conditional estimate with an unpaid hypothesis earn no change to the unrestricted verdict. |

State any implication for the [shared maximum model](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) separately. Keep external compiler premises, uniform bit costs and class conclusions explicit. A polynomial improvement in a lower bound alone settles no class question.

## First attack

The key operation is subtracting one number from **every column** of a weighted average of the original rows. The number is the loss from having to choose one negative optimizer for the whole mixture. [Equations (2) and (3)](MODEL.md#the-exact-subtraction-problem) let the designer vary the correction by any signed kernel vector. Any proposed lower bound must survive that freedom.

The [candidate partition bound](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md) would force a small solution to share many independent changes across every tree of its factors. Assume from the outset that the designer can afford high branchwidth. Try to break that solution with a different mixture on the **same columns**. A [linear-cost example](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-hidden-cuts.md#6-a-linear-cost-control-even-after-redesign) already defeats charging generic hidden width. Never add the ranks of overlapping tests without proving a lower bound on the number of distinct inequalities used.

## Opening decisions

Register `om-split` first. Link `om-check` with `--verifies om-split`. Each author owns one decision. Give each a concrete adverse case at admission. The common benchmark is (1) in [MODEL.md](MODEL.md).

| Seat | Dashboard question | First decision and failure test |
|---|---|---|
| 1 · SPLIT | Can an inexpensive lift sustain the required large cuts at incompatible mixtures? | `om-split` · Attack the high-width case of the historical product bound. Force different mixtures to require disjoint resources, or exhibit the same subspace serving them all. Test the [interval example](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md). |
| 2 · GROUP | Can a small pair avoid every large table with a common near-optimal translation? | `om-group` · On a subset cube of growing dimension, choose one translation per column per group. Make [the grouped estimate](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) beat the budget after charging group count and normalized loss. Challenge the argument by adding the positive body to both sides. |
| 3 · SWITCH | Can frequent changes of optimizer conceal all disjointness witnesses cheaply? | `om-switch` · Allow every minimizing face to split. Force the cost of realizing all changes with one negative lift by tracking intersections of its normal cones. A permutahedron can change winners exponentially often. |
| 4 · DESCENT | Can successive mixtures force a hard restriction without a decomposition of the added body? | `om-descent` · Remove the depth and input-space hypotheses of [successive restrictions](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md). Preserve the scale, column identities and dimension at every step. Test a pyramid over a cube before iterating. |
| 5 · DUAL | Can one signed combination of columns expose a failing mixture for any cheap factorization? | `om-dual` · Find the separating vector in the [dual test](MODEL.md#the-exact-subtraction-problem) after seeing the full dictionary. Require nonnegativity against all its factors at once. Separate witnesses per factor are insufficient. |
| 6 · KERNEL | Can a small set of factors absorb every required subtraction? | `om-kernel` · Attack (3) simultaneously over the optimizer cells. Charge the dimension or geometry of feasible corrections to actual factors. Allow arbitrary signed changes along the kernel, including those from redundant factors. |
| 7 · OVERLAP | Can the same inequalities carry all mixed changes between tied winners? | `om-overlap` · Seek incompatible constraints on the same indices across neighboring cells. Defeat the [linear-cost winning-swap table](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-tied-swaps.md#7-a-restricted-table-with-linear-cost-and-width-one) using the missing losses. A rank estimate alone leaves reuse free. |
| 8 · DENSE | Can a cheap body with dense coupled coordinates defeat the mixture test? | `om-dense` · Construct a single high-width $Q$ by sections or projections with arbitrary real readings. Supply its lift and the joint factors. Try to escape the obstruction to sums of relabeled boxes. |
| 9 · GLUE | Can local factorizations on all optimizer cells use a single small dictionary? | `om-glue` · Build factors at vertices of the exact cells and interpolate. Count the union after sharing, including all columns at boundaries. A new dictionary per cell fails the test. |
| 10 · OUTER | Can one inexpensive outer lift give every mixture the correct support? | `om-outer` · Construct $Q$ and a lifted set containing $`C_n+Q`$ with support exactly $`h_Q`$ on the mixture cone. Prove containment on losing sums too. Count both lifts. Extra optimizers can pass (1) but preclude a full-pair conclusion without further proof. |
| 11 · REVERSE | Can a cheap mixture table be converted back into a full cancellation pair? | `om-reverse` · Attempt a converse of polynomial cost on $`C_m`$ with $`m\ge n^\epsilon`$ for fixed $`\epsilon\gt0`$. Recover arbitrary signed prices from a common system. Test the obstruction that the target support vanishes on the entire original cone. Charge any added charts and compatibility constraints. |
| 12 · CHECK | Do the two proposed size and width implications hold for all the stated tables? | `om-check` · Return separate verdicts on the statement below. Later findings require their own linked reviews. |

**Supervisor's separate decision.** Can every cheap abstract offset table from the review below be realized with a cheap physical $Q$ and a common factorization on **all** its vertices? Try projecting the factors for the common word. Extra projected points can introduce missing columns. Bound the cost of completing them or separate the abstract and physical tests. The receiving decisions are DENSE and DUAL. Preserve REVERSE as a high-risk attempt at the further step to all signed objectives.

## First independent review

Before the [freeze](../../../../harness/README.md#independent-review), send only the CHECK dashboard question and the following mathematical statement. Use inline math in the ticket. Withhold parent identity, evidence, hints, controls and the rest of the brief.

> For sufficiently large integer $n$, put $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor`$, $`k=3r`$. Let $`\lambda`$ range over all probability distributions on the $r$-subsets $A$ of $`[k]`$. For $`V\subseteq[k]`$ write $`G_\lambda(V)=\sum_A\lambda_A(\lvert A\cap V\rvert-1)(\lvert A\cap V\rvert-2)/2`$.
>
> Take a nonempty finite set $Z$. Let $`T_\lambda(z)\ge0`$ have minimum zero over $Z$ for every mixture. Each difference between two columns is affine in $`\lambda`$, and at point masses is a polynomial of degree at most two in the membership bits of $A$. Suppose $`G_\lambda(V)+T_\lambda(z)=c_\lambda^\top f(V,z)`$ and $`T_\lambda(z)=d_\lambda^\top j(z)`$ identically, with nonnegative real factors of lengths $b$ and $a$ respectively. The columns are fixed across mixtures.
>
> On each side take any linear space $`L_+,L_-`$ respectively containing the span of differences of its column vectors. For each vector of either space its pairing with the corresponding row vector is affine in $`\lambda`$ and at point masses has degree at most two in the membership bits. For $L$ on $N$ coordinates write $`L_J`$ for vectors supported in $J$. Define $`w(L)`$ by minimizing over trees with these coordinates as leaves and all internal degrees three the maximum over edge cuts $`J,J^c`$ of $`\dim L-\dim L_J-\dim L_{J^c}`$. Set the width to zero for at most one coordinate.
>
> Are there absolute $`\delta,c\gt0`$ such that $`b\lt 2^{\delta n}`$ implies (i) $`b\,w(L_+)\ge cD^2`$ and (ii) $`a\,w(L_-)\ge cD^2`$? Give separate verdicts. No size cap is imposed on $a$.

After freeze send only revision `37eca07c921aacacf8b7458c253a48b0ae2c019b` and the registered [historical source](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md) path as `--source`. Check which invoked selection statements are justified. Mark any conclusion relying on an unresolved step conditional. This pin excludes the current SPLIT argument and this sprint's model.

Prioritize a decisive new lower bound or complete adverse construction next. Otherwise test the original two examples separately, linked to `om-switch`, with the [price-mixture argument](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` as the historical source. Require a new statement, exposure record, freeze and immutable pin before each review proceeds to the proof. Keep any dependence on the [fixed-order comparison](MODEL.md#comparing-the-two-layouts) explicit.

## Eight hours from launch

| Time | Decision |
|---|---|
| Opening through hour 3 | Protect distinct approaches. Verify the direct price and transfer first. Seek a real opponent that survives (2) and test the first missing inequality on it. Do not rotate owners to collect interim lemmas. |
| Hour 3 | Retain at most two lower-bound arguments. Each must name the implication that charges unrestricted reuse and a concrete test that could break it. Assign an adversarial construction to each survivor from the existing seats. Preserve a promising converse or upper bound independently. Park exhausted lines. |
| Hours 3–6 | Attack arbitrary redesign. If a complete cheap table survives, prioritize checking coverage and the converse. If the lower team succeeds, try to break the transfer on ties, hidden fibers and extra columns. If neither route survives, document the obstruction and stop derivative assignments. |
| Hour 6 | Select the strongest eligible result for independent challenge. Preserve an active review. Seek a published parent and a fresh freeze before cutoff. Record any coverage gap. |
| Hour 7 | End admissions, new claims and reassignments. Existing owners finish and hand back. |
| Hour 8 | Close with **Unrestricted advance**, **Full construction**, **Mixture test defeated** or **Open**. Record exact scope, first missing implication, verification, prior art and any late work separately. No automatic extension. |

Use the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Verify the nearest prior theorem before investment. Prioritize Lean for consequential lemmas and exact arithmetic for adverse cases. Publish evidence and handbacks to the run. Apply the [coordinator notification rule](../../../../harness/README.md#coordinator-notifications) for significant findings only. Keep this plan independent of any active or paused run.
