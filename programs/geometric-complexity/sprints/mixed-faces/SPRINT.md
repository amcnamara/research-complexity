# The Cost of Mixed Faces

[Program](../../README.md) · [Exact target](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Parent handoff](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-pause-handoff.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/mixed-faces/sprint.json)

**Proposed window** · Six hours · six authors, one independent reviewer and one supervisor. Admissions close at hour five. Launch only on explicit authorization with a fresh run ID and eight fresh sessions. Use the published evidence from `cancellation-dec30`. Leave that run paused, with its roster, tickets, reviews and remaining time intact.

**Can one small formulation preserve every mixed product on all the prescribed winning faces, even when the designer chooses the entire formulation?** For each selector, a test fixes one of two groups of bits and leaves the other free. The scores never ask for a cross product directly. The cost comes from requiring every optimizing point to display all those products correctly.

The first objective is to verify the proposed lower bound and close the gap to the upper bound. The second is to determine which part of the argument survives changing the optimizing point of an arbitrary added polytope. Keep the two conclusions separate. Both unrestricted costs in the [parent sprint](../cost-of-cancellation/SPRINT.md) still have the [reviewed counting bound](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) of order $`D\log D`$. An improvement by any diverging factor in either unrestricted model takes priority.

## The common experiment

Let $`n=p+2m`$ and $`D=n(n+1)/2`$. Use $`p=m`$ for asymptotic comparisons unless a test explicitly varies the aspect ratio. In the correlation polytope $`C_n`$ retain the following coordinates of the binary words $`(s,X,Y)`$ with $p$ selector bits and two banks of $m$ bits each.

* Keep all singles, all distinct selector pairs and every product of a selector with a bank bit.
* Keep the full matrix of products $`X_aY_b`$. Omit products between two bits in the same bank. Otherwise a single free bank could already expose a smaller correlation polytope.

Call this coordinate projection $P$. For each label $j$ independently choose $`B_j\in\{X,Y\}`$ and $`q_j\in\{0,1\}^m`$. Minimize the penalty

```math
 L=\left(\sum_{j=1}^p s_j-1\right)^2+
 \sum_{j=1}^p\sum_{a=1}^m s_j\big(q_{ja}+(1-2q_{ja})(B_j)_a\big).
```

Replace binary squares by singles before evaluating on the projected space. Write $w$ for the linear part of $-L$ and $`F_K(w)`$ for the entire maximizing face of $K$. At a binary optimum exactly one selector is on. At label $j$ the chosen bank equals $`q_j`$ and **every** word of the opposite bank ties. The winning face is the convex hull of these words over all labels.

**First falsification test.** With two labels and one bit per bank, fix $X=0$ at the first label and $Y=1$ at the second. The four winning atoms have $XY$ values $0,0,0,1$. Start with the winning atom with only the first selector on, $X=0$ and $Y=1$. Change just its $XY$ coordinate to one. The penalty stays zero although this point lies outside the correct face. Matching the minimum value at this test does not ensure face equality. Check convex combinations of winners as well as atoms.

### Three decisions

| Model | What the designer chooses | What counts as progress |
|---|---|---|
| Projected outer formulation | Any polytope $`K\supseteq P`$ with $`F_K(w)=F_P(w)`$ at every prescribed price. Count inequalities in any real lift of $K$. Free equations, affine output and unbounded fibers are allowed. | Verify or refute the [two-bank candidate](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md). Improve either end of the proposed $`\Omega(D^{5/4}/\sqrt{\log D})`$ to $`O(D^{3/2})`$ range. Aim for matching order without a norm premise. |
| Positive formulation after cancellation | Fix $`C_n+Q=R`$ with any nonempty real polytope $Q$. Count inequalities of a lift of $R$. Permit replacement of both terms and their descriptions. | Seek $`\omega(D\log D)`$ even if $Q$ is free. Identify the weakest restriction needed if the proof fails. State separately any result that charges both lifts. |
| Signed scalar computation | One acyclic graph evaluates $`h_{C_n}(w)=\max_{x\in C_n} w\cdot x`$ on all real inputs. Allow arbitrary real affine operations, biases, signs, depth and reuse. Charge each physical binary maximum once. | Seek $`\omega(D\log D)`$ after summing all signed contributions. For bounded absolute error on all real inputs identify precisely which claims apply to the homogeneous limit. |

**Transfer test for the supervisor.** Try the intermediate minimum of $`\mathrm{xc}(K+H)`$ over the admissible outer bodies $K$ above and arbitrary nonempty polytopes $H$ in the displayed coordinates. A lower bound uniform in both choices passes to the positive model by taking $K=P$ and projecting $Q$ and $R$ by the same coordinate map. An inexpensive example for one outer body demonstrates a limitation of this transfer. It does not supply the full identity. If an argument requires $`H=\{0\}`$, mark the first step that uses it.

## Opening assignments

Register `mf-intersect` first so CHECK has a local parent. Use the following ticket names for the opening decisions. Protect promising work until the hour-three review unless settled earlier. Keep the named owner through sublemmas and ordinary audits. Each author can start from published material while the opening verdict is pending.

| Seat | Decision | First experiment and required evidence |
|---|---|---|
| 1 · INTERSECT | Can intersections of several winning fibers strengthen the lower bound for every outer formulation? | `mf-intersect` · Reproduce the one-block estimate as an author. Track the cost of discarding frequent inequalities once across a sequence of labels. After two opposite choices meet at a word, test whether the same reading vectors can realize the intersections at every remaining label. Give a bound as a function of $p,m$ or an explicit saturation example. |
| 2 · NORM | Can a small outer lift always admit low-norm recovery of mixed averages on its available supports? | `mf-norm` · Minimize over joint decompositions on a fixed support and then over choices of atom preimages. Test the sign-block example and unused auxiliary coordinates. Give a size versus minimum-norm inequality or a family that violates it after those choices. |
| 3 · PAYMENT | Does the cost of actual optimal multipliers persist after replacing all block inequalities? | `mf-payment` · Hold the projected body fixed. Permit a new lift and new preimages. Test one common affine choice of nonnegative multipliers on a neighborhood, including fractional feasible points. Separate the cost of augmenting an existing lift from the minimum total cost of a replacement. |
| 4 · SWITCH | Can the same factors pay for every new translated point when the optimizer changes? | `mf-switch` · Start with the four-vertex addition per label in the two-bank example. Compare old and new optimizers at two mixed perturbations. Include the sums created by the repair and keep a single column per distinct sum. Exhibit a cost or a second repair that works simultaneously. |
| 5 · RED | Can an outer formulation use fewer inequalities than separate product constraints at each selector? | `mf-red` · Start with the upper construction in §6 of the two-bank report. Try sharing constraints across labels with opposite fixed sides. Test fractional selector mixtures, the inactive-selector piece and every mixed entry. Return a uniform size estimate or the first spurious winner and the class of constructions it rules out. |
| 6 · BRIDGE | Does the mixed-face argument charge distinct physical comparisons after signed recombination? | `mf-bridge` · Use one generic price preserving the whole face and one execution per word fixed earlier. Test simultaneous dense competitions with a growing number of close modes. Record the net coefficient before applying the shared slopes. Supply a transfer with explicit loss or a cheap graph falsifying the proposed charge. |
| 7 · CHECK | What inequality count is necessary for the stated family of exposed faces? | `mf-check-banks` · Link to `mf-intersect`. Use only the neutral assignment below until the independent test is frozen. |

The supervisor owns the intermediate minimum and the transfer decision. Compare candidate lower bounds with RED's cheapest valid example and SWITCH's cheapest additional term at the **same** coordinates and prices. At hour three select at most two lines for new work. Reserve one independent challenge to the strongest surviving result in time for a claim before cutoff.

## Quantitative tests and counterexamples

**Intersection.** Use one preimage for each projected binary atom across all prices. A slot is one inequality slack. At a test, an available slot vanishes on all winning atoms. For example, the following reading vanishes on the prescribed face even though its first coordinate has zero price in the original test.

```math
 A_{ab}=X_aY_b-\sum_{j:B_j=X}q_{ja}s_jY_b-\sum_{j:B_j=Y}q_{jb}s_jX_a .
```

Test both signs of a small perturbation. Distinguish a slot vanishing at the chosen preimages from one vanishing on the entire lifted face. Review the [one-bank comparison](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-180002-bank-rows.md) before assuming any degree bound.

**Stability.** For a label, take independent uniform bank words $x,y$, $`d=m^2`$ and $`Z=\mathrm{vec}((2x-1)(2y-1)^\top)`$. For each selected slot $i$ let $`U_i,V_i`$ be the two projections of its support on these words. The relaxed question allows functions and vectors chosen jointly per label and test, with $`\gamma\ge1`$.

```math
 \sum_i v_i\,\mathbb E[f_i Z^\top]=I_d/4,\qquad
 \mathrm{supp}(f_i)\subseteq U_i\times V_i,\qquad
 \sum_i\lVert v_i\rVert_2\left(\mathbb E f_i^2\right)^{1/2}\le\gamma d .
```

The [mixed-readings candidate, §4](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-184502-mixed-readings.md) bounds cost below by order $`D^{3/2}/((r+1)\gamma\ln(2e\gamma))`$ under its joint premises. Here $r$ caps the number of labels at which a selected feature is nonzero somewhere on a winning fiber. Require the cap and the norm bound together on a fixed positive fraction of tests, with the norm bound on at least half the labels there. The available slots of the outer model have $r=0$. For either unrestricted model a penalty $`(r+1)\gamma\ln(2e\gamma)=o(\sqrt D/\log D)`$ would suffice if the transfer and these premises hold. Test that implication separately from the estimates on the parameters.

**Actual payments.** The [available-slots example](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) allows auxiliary variables that can supply averages without changing any output. In the [paid-cells experiment](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md) the multiplier of slack $F_i$ has the form $`w_i+\langle\theta,v_i\rangle`$. Require nonnegativity on a common open box around zero and equality of the weighted sum to $`L+\langle\theta,A\rangle`$ on the entire lifted set. The claimed $`\Theta(D^{3/2})`$ extra cost assumes a retained block lift, growing blocks and bounded norm. Test the [equal-size replacement example](../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/result.md) before transferring any charge.

**Changing optimizers and sharing.** The [reviewed repair](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) adds $`O(D)`$ inequalities for a specified list of changes. Test all the new sums and allow optimizer ties. On the signed side the [bounded-cluster review](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-modes/review.md) charges copies of the supplied graph. Preserve that cost. The [triangular correspondence](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) covers a particular pair of lifts. A transfer to arbitrary pairs requires its own argument. The [common-price candidate](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-183002-common-price.md) already allows heavy reuse. Counting appearances across labels alone cannot settle the charge.

## Independent review

Follow the [independent workflow](../../../../harness/README.md#independent-review). Create the opening review with `--verifies mf-intersect`. Use the CHECK question in the table for the short description and only the text below for the mathematical question. Withhold all source paths, proof suggestions, status and related leads until the reviewer records a first adverse test and prior exposure. The reviewer defers reading this brief until that freeze.

> Let $`p\ge1`$ and $`m\ge128`$ be integers. Let $P$ be the convex hull of binary words $`(s,X,Y)`$ of lengths $`p,m,m`$ lifted by all distinct selector products $`s_i s_j`$ for $i\lt j$, all $`s_j X_a,s_j Y_a`$ and all $`X_aY_b`$, retaining the singles and no other coordinates. For each $j$ choose independently $`B_j\in\{X,Y\}`$ and $`q_j\in\{0,1\}^m`$. Minimize $`(\sum_j s_j-1)^2+\sum_{j,a}s_j(q_{ja}+(1-2q_{ja})(B_j)_a)`$ after replacing each $`s_j^2`$ by $`s_j`$. Suppose a single polytope $`K\supseteq P`$ has exactly the same complete minimizing face as $P$ for every such choice. An arbitrary real polyhedron given by $b$ inequalities and free equations projects affinely onto $K$. Its fibers may be unbounded. Must $`b\gt p\,m^{3/2}/(1024\sqrt{\log_2(2b+2)})`$ hold? Assess separately the resulting asymptotic lower bound $`\Omega(D^{5/4}/\sqrt{\log D})`$ at $p=m$, where $`D=(p+2m)(p+2m+1)/2`$.

After freeze supply just the opening revision and its repository-relative file path below. Use `pin --source` with one authorized historical file per review, matching its local parent role. The opening scope is the one-block outer lower bound, excluding the changing-optimizer claim, upper construction and subsequent author work. For each further review require a distinct neutral question, a fresh exposure record and freeze, and a separate pin. Treat any unreviewed inputs as premises. For a new local proof use the complete published local parent pin.

| Local parent | Eligible historical proof after freeze | Published revision |
|---|---|---|
| `mf-intersect` | [Two banks, §§1–4](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) | `8e7b3be30e7f21f022d82383f89a891b633d44c5` |
| `mf-norm` | [Mixed readings, §4](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-184502-mixed-readings.md) | `29c0c5cb148a9b95a744984604b98397a033c986` |
| `mf-norm` | [Available slots, §1](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) | `906ca09701e3abdc9e94008b06079043e27dddc1` |
| `mf-payment` | [Paid cells, §§1–4](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md) | `00e4f45e80b0b3a2ce6fb05445173586aa57780b` |
| `mf-bridge` | [One price, §§1–5](../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-183002-common-price.md) | `827691fd793cdbde2a5b3d68d71a8fad996d5f1d` |

## Decisions on the six-hour clock

| Elapsed time | Supervisor decision |
|---|---|
| 0–1 hour | Register the local parent, freeze the opening CHECK before citation, verify owner checkpoints and agree on the coordinate list. Reproduce a complete small face. Compare each approach with the nearest theorem in the [parent survey](../cost-of-cancellation/PRIOR-ART.md) and its original source. |
| 1–2 hours | Compare the exponent gap against RED's strongest construction. Identify exactly which supports, norms and multipliers each proof needs. Give CHECK the next distinct scope after handback, prioritizing the norm and payment implications. |
| 2–3 hours | Test replacement of the lift and movement of the optimizing translate. At hour three keep at most two approaches for new assignments, based on quantitative gain, weakest premise and the strongest adverse example. Preserve protected work. |
| 3–5 hours | Concentrate on those approaches and challenge the best claim independently. Allow enough time for the final reviewer to claim and freeze before hour five. If a new review cannot start, record the exact missing coverage. |
| 5–6 hours | End admissions and new claims. Finish current arguments and checks. At hour six publish the handoff, identify any outstanding returns and end scheduled work. No automatic renewal or change to the parent run. |

Follow the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Use exact finite examples and Lean for supporting lemmas where useful. Preserve each proof, counterexample, source revision and reproduction command in this run. Separate hand arguments, finite checks, external premises, independent verdicts and attribution. A review of correctness leaves priority open.

Use **[Geometry · Mixed faces]** for supervisor updates. Report each verified handback once to the initiating session when notifications are enabled. Group nearby results. At closeout give the strongest bound per model, its quantifiers, the cheapest defeating example and the first missing implication. Recommend a specific follow-up or retirement for the parent team. No assignment, schedule change or resumption of that team follows from the recommendation.
