# How much can a circuit gain by sharing negations?

[Program](../../README.md) · [Obligations](../../OBLIGATIONS.md) · [Lift2 closeout](../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md) · [Counting test](CONTROL.md) · [Team and sources](../../../../harness/programs/complexity-transfer/sprints/shared-negation/sprint.json) · [Workflow](../../../../harness/README.md)

**Lift3 · Sharing negations.** Determine whether a polynomial-size circuit can save a growing number of NOT gates when it is free to redesign and share all computations. Extract a statement that another lower-bound argument can use.

For `lift3-dec28` use the [revised targets and assignment criteria](#remaining-work-in-lift3-dec28) for the remainder of the run.

[Logic3](https://amcnamara.github.io/research-complexity/#archive/sprint/logic3-dec28) stopped during startup. Record the proposed comparison as unavailable. No mathematical result from Logic3 is a premise here.

## One fixed comparison

Use Lift2’s [ordered split family](../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). Freeze the labelled four-regular graph, split link trees, request order, matching, constants and first-core-vertex singleton charge at every sufficiently large order $v$ before any circuit or budget. With $P=16v$ ports accept every superset of a coherent global binary edge-address assignment and reject every subset of a word from common two-entry edge tables satisfying the prescribed local parity tests. Other answers are free. Require zero error on both closures. Count physical binary AND, OR and unary NOT gates once, including input complements and shared producers. Inputs, constants, wires, fan-out and depth are free. Circuits are nonuniform.

Write $`\ell=\log_2 P`$ and let $K_a(P)$ minimize NOTs subject to size at most $P^a$, with infinity if infeasible. At launch the reviewed Lift2 comparison was

```math
 \ell-\log_2\ell-O(1)\le K_8(P)\le\lceil\ell\rceil-16.
```

Retain the [induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises](../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) on the lower side. The [upper side](../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) uses the supplied host. For a fixed description depth $H\ge3$ the [shallow restriction](../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/review.md) gives $k\ge\ell-O(1)$ when the first $`j=\lceil H\log_2\ell\rceil\le k`$ inputs of the NOT gates admit the specified polynomial total size positive descriptions of depth $H$ after **every** setting of previous NOT outputs. The objective is to remove that assumption.

## What would change the bound?

1. **Lower.** For every fixed polynomial degree $a$, seek $`K_a(P)\ge\lceil\ell\rceil-O_a(1)`$. At eight first try to replace the coefficient of $\log_2\ell$ by any fixed $\beta\lt1$. Report even a smaller unbounded improvement with the hypotheses explicit.
2. **Upper.** Give one fixed $a$ with $`K_a(P)\le\lceil\ell\rceil-s(P)`$ and $s(P)$ tending to infinity on every sufficiently large order. An unbounded subsequence alone refutes a universal constant gap at that degree. Track that weaker outcome separately. A degree depending on the desired saving does not qualify.
3. **Transfer.** State the resource charged on every correct implementation. Check a second problem chosen before reading its outcome. The present promise has polynomial-size unrestricted solutions. A lower bound here alone yields no separation of P from NP or E from NE.

The new [partial agreement test](CONTROL.md) counts distinct NOT-input transcripts on one descending sequence extracted from a single hard product. With $m$ copies and a nonnegative score of uniform word mean $W$, a selected-sequence average of at least $\alpha\gt0$ gives $`2^k\ge\alpha(m+1)/W`$. The central question is whether the map and score can be justified together, for every proposed cheap separator. On the upper side, try a common monotone decision circuit on an increasing number of consecutive Hamming weights. Require the complete host, every required answer and all gate costs in the same calculation.

## Remaining work in `lift3-dec28`

From 01:31 UTC on 29 December 2026, prioritize unbounded gains at one fixed polynomial degree. Write $`L=\log_2\ell`$. The [reviewed window construction](runs/lift3-dec28/tickets/l3-review-windows/review.md) improves the Lift2 upper bound for every sufficiently large order. On the same family, with the same three lower-bound premises, the current interval is

```math
 \ell-L-O(1)\le K_8(P)\le\lceil\ell\rceil-17.
```

Challenge each side to halve the leading gap. Pursue matching bounds up to an additive constant wherever plausible. The two endpoints below are competing possibilities.

| Direction | Halfway target | Matching endpoint |
|---|---|---|
| Upper | $`K_8(P)\le\ell-\tfrac12 L+O(1)`$ | $`K_8(P)\le\ell-L+O(1)`$ |
| Lower | $`K_8(P)\ge\ell-\tfrac12 L-O(1)`$ | $`K_8(P)\ge\ell-O(1)`$ |

Count even a gain of order $`\log_2\log_2\log_2 P`$. Report other fixed exponents, subsequences and restricted hypotheses separately. Keep the graph, charge, zero error on both closures and all physical gate costs fixed throughout.

### One decision on both closures

Concentrate substantial effort on the residual decision. [PRODUCT's reviewed circuit](runs/lift3-dec28/tickets/l3-review-projections/review.md) computes two outputs together with $`O(P^{7/2})`$ gates and $`k_0=\ell-L+O(1)`$ NOTs. It guarantees $`F_+=1`$ on all positives and $`F_-=0`$ on all negatives. The two outputs already decide every promised word on which they agree.

* **Construction.** Build a raw-input circuit $G$ correct on both closures inside $`Z=\{x:(F_-(x),F_+(x))=(0,1)\}`$. The answer $`F_-\lor(F_+\land G)`$ is then correct on the full promise. Under [MERGE's reviewed assumptions](runs/lift3-dec28/tickets/l3-review-residual/review.md), a residual circuit of size $`s=o(P^8/L)`$ with $`k\le\lceil\ell\rceil`$ NOTs suffices for the literal cap and at most $`\max(k,k_0)+3`$ NOTs. This transfers either upper target for $k$. Supplying $G$ remains open. Other constructions can qualify by pricing the complete circuit directly.
* **Growing widths.** Price the entire construction as the width $w$ grows. For example, if selection and all other work together use at most $`\log_2(P/w)+O(1)`$ NOTs within the gate cap, then $`w=\Theta(\sqrt{\ell})`$ reaches halfway and $`w=\Theta(\ell)`$ reaches the upper endpoint. The reviewed fixed-width proof has a degree that grows with width. Include selection, overlap, shared producers and every required output in a new size estimate.
* **Adversarial research.** Keep a distinct group testing whether the residual cases prevent the saving. Any full separator restricts to $Z$ at the same cost. A lower bound there transfers if it covers arbitrary shared producers and redesign at the full cap. Identify exactly which restrictions remain if an attack only excludes a class of constructions. Keep CHECK independent of both groups.

### Hour six focus for `lift3-dec28`

From 05:37 UTC on 29 December, concentrate the constructive work on the **positive span test** in [the proposed reduction, equations (1) and (2)](runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement). The reduction awaits independent verification. The test remains open.

Set $M=16P$ and $h=g$, with $g$ growing through $\ell$. For every fixed binary matrix $[B\mid t]$ satisfying all three hypotheses there, build one binary AND/OR circuit on the mask $T$ of ordinary columns. It must decide both signs of

```math
 t\in\mathrm{span}_{\mathbb F_2}(B_T)
 \quad\text{for}\quad M\le |T|\lt M+g,\qquad
 g\le |T|-\mathrm{rank}(B_T)\le 7g.
```

The circuit receives no validity flag, rank or witness. Seek $O(M^6)$ gates per test, or more generally $o(P^6g^2)$ at a fixed polynomial degree. With $D=1+\lfloor P/g\rfloor$, the proposed reduction charges $O(D^2(s+1)+D^3+P^2)$ gates for tests of size $s$. At $s=O(M^6)$ this is $O(P^8/g^2)$, leaving room under the literal cap for growing $g$. Verify the full conversion to both closures before crediting the saving $\log_2 g-O(1)$. Try $g$ of order $\sqrt{\ell}$ and $\ell$ while preserving any slower unbounded gain.

PRODUCT tests advantage for every pair of required input distributions. GUARD tests deletion and counting. MERGE combines decisions across nullities. CERT seeks shared bases after contraction. WINDOW tests one circuit across adjacent weights. PRIOR studies the space of dual witnesses. STRESS challenges coverage separately.

Keep the second approach on the lower midpoint. PREFIX, SPREAD, SPAN and REDESIGN seek $\Omega(P/\sqrt{\ell})$ disjoint hard intervals on the actual NOT inputs of one circuit, allowing arbitrary bypasses and reindexing. CHECK retains independent review. Keep the existing family, charge, clocks and review milestones.

### Assignment and review decisions

For every new assignment or follow-up, state the bound implied by success or the substantial class of arguments it would eliminate and why. Analyze new constructions as the relevant parameter grows, with the degree independent of the desired saving. Accept constant gains only as diagnostics for a named mechanism that could yield unbounded improvement. Prefer a serious attempt at a stronger theorem and a precise account of its failure over a sequence of constant refinements. Record the stakes of a CHECK assignment on the supervisor side so the reviewer receives only the neutral statement before freezing.

Apply these decisions at the existing scheduled reviews. Keep the original milestones below, including verification, admission cutoff and closeout.

| Elapsed | Decision for this run |
|---|---|
| Hour 3 | Require explicit scaling arguments and identify the strongest two or three approaches. |
| Hour 4 | Concentrate most researchers on those approaches, with distinct questions for each owner. |
| Hour 6 | Retain at most two approaches. State each unresolved lemma, the resulting bound and the strongest counterevidence. |
| Hours 6–10 | Attempt the strongest bounds, challenge the proofs independently and send consequential claims for linked review before cutoff. |

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · PRODUCT | How many independent hard copies survive one positive wire substitution? | Fix the graph before the circuit. Give one map working for every promised completion and quantify the retained copies after the first cuts. |
| 2 · CERT | Can arbitrary early NOT inputs have inexpensive certificates on the same positive product? | Replace the shallow bound with a charged description of the fixing process. Compare the cost on nested tests and a producer shared across all pieces. |
| 3 · GUARD | Can a guard handle a small set of exceptional prefix outcomes without a separate circuit per outcome? | Prove the guard on every early mismatch with shared internal gates. Price a physical implementation and exhibit the smallest conflicting continuations if it fails. |
| 4 · PREFIX | Can short prefixes capture a useful fraction of the certified descending sequence? | Bound the gain in the weighted inequality on the actual selected positives. Start with the uniformly spaced list and identify which property of a real circuit breaks that example. |
| 5 · SPREAD | Can a correct separator spread its transcripts on every eligible projection? | Distinguish arbitrary extra signals from signals needed for the output. Remove irrelevant gates and reoptimize. One circuit defeating only one preselected layout is a limited counterexample. |
| 6 · WINDOW | Can growing intervals of weights be handled at one polynomial degree? | Price all monotone tests, rank selection, shared memory and NOT producers. State the savings on every large order and any exact eighth-power slack separately. |
| 7 · MERGE | Can two outputs share the negation budget while retaining enough room for the final separator? | Reconstruct the quantified two-output bound. Then test one application to two subsets covering the negative side with common positives. Pay for the output and all selector gates. |
| 8 · SPAN | Can a random shared-vector guarantee yield a worst-case span test at the required size? | Freeze a prediction for a common matrix before comparison. Match binary inputs, all receivers, sampling and zero error. Price any derandomization or give a separating example. |
| 9 · REDESIGN | What must a separator retain when it can discard every auxiliary report? | Compare two implementations with the same legal outputs and different internal records. State an extraction from any cheap decision or exhibit the cheapest evasion. |
| 10 · STRESS | Does the leading restriction survive outside the ordered construction? | Predict a quantitative test on a second host and the known cheap row-edit example. Check every allowed output. Keep the fixed-family claim separate from general graphs. |
| 11 · PRIOR | Which part of the strongest proposed gain survives comparison at equal gate cost? | Match the antecedents for inversion complexity, weight intervals and proof lifting. Separate an old NOT count from a new size theorem and check dependence on the graph. |
| 12 · CHECK | Does the simultaneous output construction meet both budgets for every pair of circuits? | Take a statement-only assignment, freeze exposure and an adverse test, then issue a scoped verdict. Test the later application on its own revision if assigned. |

## Opening independent review

Issue a local MERGE parent first. Link CHECK using `--verifies`. Give the reviewer only the following statement and normal independent review instructions. Withhold the other assignments, history, tests, evidence and status until the freeze.

> Two finite Boolean circuits on a common input cube have at most $k$ unary NOT gates each and respectively $u,v$ binary AND or OR gates. Count every use of an input complement as a physical NOT gate if it requires a new gate. Reuse is free. Inputs, constants, wires, depth and fan-out are free. Count any common original gates in the separate budgets of both circuits. Is there always one circuit computing both outputs exactly on every input, with at most $k+1$ unary NOT gates and total physical gate count at most $`(k+2)u+((k+2)(k+1)+1)v+100(k+2)^3`$, including those NOT gates?

After a frozen test and exposure, use MERGE’s historical `--source` in the manifest at `376173076427d400927457c27e42f0d2fa67efbf`. Identify any supporting files used at the same revision. The earlier two accounts overlap. Treat them as one construction. Review the exact cap application and any new theorem separately. A failure of this construction does not validate an additive lower bound.

## Twelve hours after separate authorization

Use a fresh run ID, one supervisor and twelve distinct researchers. Follow the [current harness](../../../../harness/README.md) and its reporting cadence. Prefix supervisor updates with **[Communication Complexity and Proof-to-Circuit Lifting]** and the run ID. STRESS supplies adversarial research. Only CHECK supplies linked independent verdicts. Hold at most one waiting review behind the active one and list other candidates in reports.

| Elapsed | Decision |
|---|---|
| Hour 1 | Record exact family, external inputs, opening freeze and the cheapest surviving implementation. Record both cross-program predictions before comparison. |
| Hour 3 | Combine PRODUCT, CERT and PREFIX on one circuit. Publish $m,j,k,W,\alpha$ with quantifiers. Require WINDOW and MERGE to itemize size before and after sharing. |
| Hour 6 | Continue new assignments on at most two approaches. Prefer an improved asymptotic bound or a lemma removing an assumption on general producers. Record the strongest evidence against each. |
| Hour 8 | Send the most consequential new result to CHECK. Test it on the full closures and the cheapest known redesign. A conditional theorem must name the missing input and the cost of supplying it. |
| Hour 10 | End admissions and new claims. Preserve active owners and their review pins. |
| Hour 12 | Publish the best same-family comparison, independent verdicts, surviving counterexamples, novelty limits and transfer decision. Stop recurring work. |

Do not renew for another fixed saving alone, an unfolded tree charge, or the cost of reporting an optional witness. A transferable negative result must name a class of arguments and an explicit correct low-cost implementation escaping all of them.
