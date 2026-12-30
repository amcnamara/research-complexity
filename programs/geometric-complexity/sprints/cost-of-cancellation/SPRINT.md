# What survives geometric cancellation?

[Program](../../README.md) · [Exact target](../../CONTROL.md) · [Prior results](../../STATE.md) · [Literature](../../LITERATURE.md) · [GLₙ comparison](../../GLN.md) · [Search gaps](../../SEARCH.md) · [Strategy](../../STRATEGY.md) · [Frontier](../../FRONTIER.md) · [Proof register](../../OBLIGATIONS.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/cost-of-cancellation/sprint.json)

**Proposed window** · 16 hours · 32 researchers in eight groups of four · one supervisor · new claims stop at hour 13. This brief starts no run. Only an explicitly authorized window with its own ID may start the team.

**Main question.** Can a uniform polynomial-time construction give two rational extended formulations whose projected polytopes satisfy $C_n+Q_n=R_n$ for every correlation polytope $C_n$? The December equivalences and ordinary extension lower bound are prior results. The sprint should change what is known about the cost of a common representation after cancellation.

**Opening priority.** How much depth must survive when the two terms can share every intermediate computation and the designer can change both descriptions? One pair must serve all scores. Keep the construction and obstruction questions separate. Use tractable families such as matching for constructive comparisons. The opening assignments concern structural bounds, counterexamples and verification. The unrestricted question is open. No result below establishes a complexity-class separation or priority.

## The comparison every group should use

Write $h_P(u)=\max_{x\in P}u\cdot x$. Then $h_{C_n}=h_{R_n}-h_{Q_n}$. A large cost for evaluating a supplied term can disappear from the difference. For example, adding the same polytope $H$ to both terms preserves the difference for **every** score. A proof that needs to remove $H$ must still bound the costs of the remaining descriptions.

The [independent depth review](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) gives a quantitative starting point. Suppose $C_m+Q'=R'$, $R'$ has a real lift with $b\ge1$ inequalities and $h_{Q'}$ is computed exactly on all real directions by one acyclic network of signed affine gates and maxima. Let $d$ be the largest number of maxima on any path from an input or constant. For each physical maximum of arity $s_g$, count all its input slots, including repetitions. With $B\ge1$ an upper bound on $\sum_g\binom{s_g}{2}$, the reviewed bound implies

```math
m\le d\left\lceil\log_2(2mB+1)\right\rceil+\log_{3/2} b .
```

Polynomial $b,B$ force $d=\Omega(m/\log m)$. The network allows arbitrary reuse. The lift allows real coefficients and free equations. Use the [corrected height argument](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md#repair-for-paths-that-skip-gates) for wires that skip comparisons. The step from a small formulation for $Q'$ to a shallow network is unproved. A deep network can have few gates.

### Two opening tests

**Select a face after seeing both lifts.** Fix $a$ and assume both descriptions cost at most $n^a$. Let $F_P(u)$ contain every maximizer over $P$. Choose $u$ and a linear projection $\pi$ with $\pi F_{C_n}(u)=C_m$. Then

```math
C_m+\pi F_{Q_n}(u)=\pi F_{R_n}(u).
```

BRIDGE and RIGID may choose the retained labels after seeing both descriptions. Can they force $m\ge n^\alpha$ for some fixed $\alpha\gt0$, polynomial $b,B$ and $d=o(m/\log m)$, possibly after a change of pair whose cost they can bound? This would contradict the reviewed inequality. Identify a class of lifts for which the implication holds. RED should try to protect every allowed choice with **one** cheap addition fixed before the restriction.

**Count distinct gates across restrictions.** Allow a single directed acyclic graph with arbitrary fan-out, opposite signs, skip wires and raw inputs reaching late gates. Suppose each of $t$ restrictions requires a path through at least $L$ distinct original maxima. If each physical maximum belongs to at most $\rho$ of the selected paths, the graph needs at least $tL/\rho$ maxima. The open step for WALL and REUSE is to force $t/\rho$ to grow under redesign, or exhibit one chain that meets every charge. Trace each gate back to the original graph. Copies introduced by restriction or by expanding a shared expression earn no extra credit.

Distinguish three models. One network can return both supports, a circuit can return only their difference, or the representation can consist of two arbitrary lifts. Moving a bound between these models requires a proof with explicit costs.

Report the order of choices, ties, uniformity assumptions and costs in inequalities, dimensions, gates, wires, depth and bits. A real size bound and a bit-time bound answer different questions. Record any restrictions on selectors, auxiliary variables or preprocessing. Test both the supplied representation and the cheapest alternative you can justify.

### Evidence to challenge

| Starting point | What the first test must distinguish |
|---|---|
| [Reviewed mixed configurations](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-boundary/review.md) and [common host](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) | Two interactions admit signed matching optimization. Three expose cubic stable-set polytopes. Keep the readings fixed. A projected point can have many tight completions. The host verdict covers the simultaneous readings. |
| [Reviewed edge prices](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-prices/review.md) | Count every priced edge in an alternative. On the tested slice unrestricted edge pricing with zero common summand recovers all ties in one bipartite graph. Any proposed transfer must explain this escape. |
| [Polygon on a matching pair](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) and [fixed selectors](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/survival.md) | The first candidate makes both supplied terms deep while their difference has depth one. The second protects prescribed retained labels against many exposures. Let the adversary change the labels, the normal and the representation separately. |
| [Mixed face transfer](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/result.md), [integer errors](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) and [coupled matching constraints](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-193616-matching-sections.md) | These extensions need their own verdicts. Separate exact real support, unit error on bounded integer scores, and a positive side with shared primal or dual matching constraints. |

At launch, reconcile this snapshot of the spike's first four reviews with subsequent verdicts at their pinned revisions. Keep the [source register](../../LITERATURE.md), [second review](../../SECOND-LOOK.md) and [sparse test](../../PROBES.md#sparse-observations-and-the-price-of-cancellation) beside the controls. Check the closest antecedent before crediting a new step.

## Opening assignments

The supervisor issues one decision per role. Sixteen seats in groups 1–3 and 7 pursue the main comparison. Groups 4–6 test transfers on geometric and computational controls. Group 8 challenges assumptions and verifies results. Keep each initial test independent of unpublished work. Follow the [review protocol](#independent-review) before contacting CHECK.

### Formulation costs and precision

| Seat | Decision | First test |
|---|---|---|
| 1 · MODEL | What does restricting a common pair to the mixed correlation face actually cost? | Audit the normal, selector and affine inverse with FACE. Charge both support heights, equations and bit lengths. Track what survives if only the difference is available. |
| 2 · BUILD | How cheaply can the two-interaction matching control share both signs? | Price the fixed matching graph and cube correction on all scores. Exhibit the tied negative-interaction case. Count matching calls separately from a circuit implementing them. |
| 3 · BITS | How small an integer score box still forces the depth bound at unit error? | Fix $b,B,d$ and track the radius after each restriction. Test an almost tied comparison and signed biases. Give a uniform radius or a family breaking the proposed scale. |
| 4 · UNIFORM | Which resource bound would exclude every polynomial generator under each compilation premise? | Audit V3 and V4 separately. Check whether either statement supplies depth, a common network or only size. Identify exactly where a nonuniform witness stops the implication. |

### Faces selected after seeing the lifts

| Seat | Decision | First test |
|---|---|---|
| 5 · COVER | Can an optimizer cover stay small on one large restriction chosen after the lift is known? | Test movable anchors against the projected cube and segments varying every pair. Quantify retained dimension versus cover size for one common set of maximizing points. |
| 6 · FACE | How many active third interactions are necessary for an arbitrary affine image onto $C_n$? | Check the proposed range $n-O(\log^2 n)$ to $n(n-3)$ for polynomially many labels. Try to force a superlinear lower bound with arbitrary fibers. Test the first step that uses a coordinate selector. |
| 7 · RIGID | How many different retained sets can a small lift protect against shallow restriction? | After fixing the lift, vary both the exposed face and the retained coordinates. Compare a polynomial menu with all deletions of $\lceil\log_2 n\rceil$ labels. Charge common inequalities once. |
| 8 · SLACK | Can many coupled matching constraints evade the depth bound on the other term? | Couple primal and dual blocks through a shared variable so that the section has a fractional vertex. Keep one joint lift per column. Bound the residual slack cover or exhibit where separate block decompositions lose compatibility. |

### Physical gates and joint witnesses

| Seat | Decision | First test |
|---|---|---|
| 9 · WALL | Which gradient jumps force distinct physical gates after subtraction? | Use one maximum on opposite signed paths that meet again. Follow its jumps on many restrictions. Bound how often it can account for a surviving jump, or build unbounded reuse. |
| 10 · GLUE | Can the same auxiliary choices satisfy every overlap of a family of exposed faces? | Start with the six-label loop control. Derive transitions from a single lift, allowing relations at ties. Test whether simultaneous choices cost more than all pairwise checks. |
| 11 · BOOLEAN | Does a depth obstruction for disjoint subcircuits survive arbitrary input identification? | Start with one reused comparison, then identify a growing set of leaves with both signs. Bound distortion by physical gates or give a family where the unfolded estimate diverges. |
| 12 · DEGREE | Can a signed multiplicity test force depth when only the final scalar is required? | Use the two exposures of the same five stable sets with 96 and 8,975 completions. State which multiplicities every circuit must preserve, or retire that charge. |

### Filling and boundary transport

| Seat | Decision | First test |
|---|---|---|
| 13 · FILL | Does one fixed filling complex preserve both the matching and correlation observations? | Test signed scores and a simultaneous tie on the same marked loops. Price every added cell and readout. Identify any step that requires a different complex per objective. |
| 14 · DUAL | When do different boundary assignments share one integral dual certificate? | Start with a fractional section of two integral pieces. Decide whether one system certifies every exposed face. Count reused inequalities and the cost of restoring integrality. |
| 15 · BORDISM | Does moving between two fillings preserve the cost of reading their common boundary? | Fix the ambient map and all marks. Test one move and its inverse on the two score projections. Bound accumulated distortion or show an unpriced auxiliary choice. |
| 16 · MORSE | Can a discrete Morse matching preserve the entire response without duplicating shared data? | Use the two marked disks, then glue many copies along a common interface. Charge the transport of every mark. Test whether the predicted growth survives a shared description. |

### Refinement and shared responses

| Seat | Decision | First test |
|---|---|---|
| 17 · BAR | Can persistence detect an obstruction after both terms gain the same extra summand? | Specify the filtration before scores arrive. Add an independent easy factor to both descriptions, then vary its scale. Demand a cost inequality or show why the statistic moves freely. |
| 18 · ROBUST | What portion of a depth charge survives subdivisions and new coordinates? | Hold the terminal responses fixed while refining a marked host. Price the forward and reverse maps. Test whether a long chain of subdivisions can simulate depth at constant response cost. |
| 19 · FLOW | Does a cut representation force joint computation across all terminal directions? | Keep one graph, allow shared capacities, and expose ties. Compare a single lift with one certificate per direction. Test the claimed price on ordinary minimum cut. |
| 20 · COARSE | How much sharing survives a change in the order of eliminating three pieces? | Glue both ways. Compare the two response descriptions after merging identical gates and allowing a new decomposition. Find a growing cost or a shortcut on a tractable family. |

### Boundary data and scalar computation

| Seat | Decision | First test |
|---|---|---|
| 21 · SPIN | Can one fixed spin system preserve the optimizing faces for every signed boundary field? | Vary only boundary fields. Try to break a fixed internal penalty by rescaling a score or forcing a tie. Charge dependence on the largest coefficient. |
| 22 · TENSOR | Does a rank obstruction survive shared local substitutions and arbitrary cuts? | Give the same intermediate value to both sides of a cut. Compare independent and identified inputs, then optimize the cut. Separate formal variable count from physical gate cost. |
| 23 · MIMIC | How many independent price observations must a shared replacement retain? | Test adaptive measurements on the growing exit menus. Bound the joint rank at one price and compare it with the same rank in a cheap matching pair. Allow a new interface. |
| 24 · QUERY | Does one scalar answer require the simultaneous summaries charged by the interface bound? | Give the circuit every input bit and the objective together. Use matching and minimum cut to test any inference to a common summary. Price copies across queries explicitly. |

### Depth under cancellation and redesign

| Seat | Decision | First test |
|---|---|---|
| 25 · FAN | Can changing the common refinement remove a depth obstruction on every large face? | Hold the difference fixed, alter the projection and add a shared factor. Compare two normals exposing the same target face. Charge only walls forced after the change. |
| 26 · REUSE | Can many deep restrictions force more physical gates than a single deep path? | Mark which original gates survive on each restricted path. Bound the incidence of one physical gate or realize all marks by a reused chain. Include opposite signs and skip wires. |
| 27 · BRIDGE | Can small lifts force shallow support on a large adaptively chosen face after cancellation? | Start with the polygon pair, then compare projected acyclic paths with general lifts. Allow a new pair for the same difference. Give a bound on $m,b,B,d$ or isolate the exact missing property. |
| 28 · WILD | Can a joint invariant survive when every separate readout is cheap? | Allow separate preprocessing of vertex and summand, then one maximum of two joint affine forms. Test what remains of the affine witness bound. Require a reason scalar evaluation needs such a witness. |

### Attribution and adversarial review

| Seat | Decision | First test |
|---|---|---|
| 29 · PRIOR | Which known depth results survive signed reuse and arbitrary projection? | Compare the quantifiers of V1–V4 and the closest restriction arguments. Check arity, bias, fan-out, signs, errors and whether the theorem concerns one term or a difference. Record versions. |
| 30 · CROSS | Which adversarial examples already follow from earlier geometry or matching results? | Independently trace the polygon lift, matching readouts and depth estimates. Match every hypothesis of the proposed counterexample against earlier results. Isolate what still needs checking. |
| 31 · RED | Can a cheap common addition defeat every proposed adaptive restriction at once? | Choose one addition before the face is chosen. Challenge BRIDGE and RIGID beyond a prescribed list, including a new selector. Try deleting the addition or changing both lifts. State exactly what still fails. |
| 32 · CHECK | Do the assigned depth and lift estimates hold with shared gates? | Receive only the neutral statement for the assigned parent. Freeze a first test and prior exposure before any citation or broader reading. |

## Independent review

For the first statement, register **BRIDGE** first and link CHECK to that local ticket. Use the [independent review workflow](../../../../harness/README.md#independent-review). Send only the parent identifier and the first statement below. The reviewer records a falsification test and prior exposure before seeing any proof, citation, program state or search result. The assignment description must also be neutral.

> Let $A\subset\mathbb R^4$ be the convex hull of the two perfect matching incidence vectors of $K_{2,2}$. Does a family of rational polytopes $H_p$ in the same coordinates exist for integers $p\ge1$ satisfying both requirements below? First, $H_p$ and $A+H_p$ admit rational lifts of polynomial encoding length in $p$ with at most $2p+2$ and $2p+4$ inequalities respectively, with equations free. Second, for either support, every family of acyclic networks of real signed affine gates and finite maxima with polynomial comparison budget in $p$ needs depth $\Omega(p/\log(2p))$ to achieve absolute error at most one on all integer prices of infinity norm at most $3(2^p+1)$. Depth is the largest number of maxima on a path from inputs or constants. Charge $\binom{s}{2}$ per physical maximum of $s$ slots. Allow arbitrary reuse, including between outputs when approximating both supports to this accuracy.

After freeze supply only [the registered historical file](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. Check lift costs and the two output claims separately. The verdict covers only that file. A circuit returning only the difference falls outside this test.

If an earlier review already covers that exact claim, start instead with **BITS** as the local parent and only this statement. Otherwise reserve it for a separate review if still open.

> Let $C_n$ be the convex hull of the vectors of $n$ binary singles and their unordered pair products. Write $h$ for its support function. Take $G(w)=\max_{z\in Z}(c(z)+v(z)\cdot w)$ for affine $c,v$ on one polyhedron $Z$ with $b$ inequalities and free equations. Assume finite attained values on the tested inputs. Let $f$ be any acyclic network of real affine gates and finite maxima, with signed reuse, maximum depth $d$ counting maxima from inputs or constants, and integer comparison budget $B\ge1$ counting $\binom{s}{2}$ per maximum of $s$ slots. Set $K=4B+1$, $J=1+16(n+1)^2(nK)^2$, $T=16(n^2+1)(2+4n+2n^2)4^n$ and $m=n-d\lceil\log_2(4nB+1)\rceil$. For integers $n,m\ge1$, does $\lvert h(w)-G(w)+f(w)\rvert\le1$ on all integral $w$ with $\lVert w\rVert_\infty\le3TJ^d$ imply $b+2\ge(3/2)^m$?

After that freeze use the [registered integer proof](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. If both historical claims are covered, take the strongest fresh local claim when published. Keep the [optimizer cover](../../CONTROL.md#a-cover-by-optimizing-faces) available under COVER for a separate check when a transfer depends on it. Give any new transfer across models first priority thereafter. Require a fresh freeze and immutable pin per claim. Record exposure to previous reviews. RED, CROSS and PRIOR cannot supply an independent verdict.

## Use the window deliberately

| Elapsed time | Supervisor decision | Evidence to protect |
|---|---|---|
| 0–3 hours | Put BRIDGE, RIGID and RED on the same proposed restriction. Have WALL and REUSE charge the same shared circuit independently. Exchange explicit examples with BUILD, FACE and MODEL after the first tests. | At hour one, publish the leading inequalities with quantifiers and a cheap counterexample to try. At hour three identify which steps need a shallow network, a fixed selector or separate outputs. |
| 3–8 hours | Concentrate most new work on the strongest restriction and sharing arguments and their adversaries. Keep an outside method if it predicts a distinct cost under redesign. | By hour eight, show how far the bound extends under sharing or give a family falsifying the proposed transfer. Give the first unproved lemma and the resource it would charge. |
| 8–13 hours | Cross-test the surviving claims on the same objectives with all pair entries varying. Permit all tied choices, shared inputs, arbitrary projections and complete redesign. Admit consequential reviews before cutoff. | Record exactly which quantifiers survive. Preserve examples where cheap computation defeats a proposed witness requirement. |
| 13–16 hours | Close admissions. Existing owners finish proofs and already claimed reviews. At soft review follow the harness closeout procedure. | Publish the strongest statement per model, its proof dependencies, independent coverage, prior work and first remaining gap. No automatic renewal. |

Use **[Geometry]** for supervisor updates. At each hourly review give the strongest change, nearest publication, actual difference from it and next decisive test. Report workload separately. Follow the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md) for protected work and early closeout.

## Keep discoveries searchable

For every useful paper, including leads outside this sprint, search the [local index](../../../../graph/knowledge/README.md) first. Record the source ID, edition, reason to retain it and coverage. Use the [shared literature queue](../../../../harness/README.md) during an authorized run for missing arXiv pages and citation records. The supervisor checks queue status and verifies a distinctive passage after indexing. Route other public texts and repository revisions through the appropriate reading or library importer. Check the host before using a numeric identifier. Preserve unresolved requests at closeout. A lead can be worth indexing even if it is irrelevant to the open proof.

## Reasons to continue or stop

A follow-up should identify the asymptotic bound it would imply or the class of arguments a counterexample would eliminate. For a geometric or interface claim, specify the priced operation that every competing representation must perform. A fixed graph, individual term, prescribed witness or unfolded formula can supply a useful control. To extend its scope, identify and test the missing transfer. Recommend early closeout when every remaining line repeats a known implication or has lost its proposed transfer without a distinct next test.
