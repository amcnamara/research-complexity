# What survives geometric cancellation?

[Program](../../README.md) · [Exact target](../../CONTROL.md) · [Prior results](../../STATE.md) · [Literature](../../LITERATURE.md) · [GLₙ comparison](../../GLN.md) · [Search gaps](../../SEARCH.md) · [Strategy](../../STRATEGY.md) · [Frontier](../../FRONTIER.md) · [Proof register](../../OBLIGATIONS.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/cost-of-cancellation/sprint.json)

**Proposed window** · 16 hours · 32 researchers in eight groups of four · one supervisor · new claims stop at hour 13. This brief starts no run. Only an explicitly authorized window with its own ID may start the team.

**Main question.** Can a uniform polynomial-time construction give two rational extended formulations whose projected polytopes satisfy $C_n+Q_n=R_n$ for every correlation polytope $C_n$? The December equivalences and ordinary extension lower bound are prior results. The sprint should change what is known about the cost of a common representation after cancellation.

**Opening priority.** How much depth must survive when the two terms can share every intermediate computation and the designer can change both descriptions? One pair must serve all scores. Keep the construction and obstruction questions separate. Use tractable families such as matching for constructive comparisons. The opening assignments concern structural bounds, counterexamples and verification. The unrestricted question is open. No result below establishes a complexity-class separation or priority.

## The comparison every group should use

Write $h_P(u)=\max_{x\in P}u\cdot x$. Then $h_{C_n}=h_{R_n}-h_{Q_n}$. A large cost for evaluating a supplied term can disappear from the difference. For example, adding the same polytope $H$ to both terms preserves the difference for **every** score. A proof that needs to remove $H$ must still bound the costs of the remaining descriptions.

### First decision — what survives in the scalar difference?

Start with the [ordered-prefix argument](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030dde`. Treat it as a **supervisor candidate** until an independent verdict covers the relevant part. For this count set $D=n(n+1)/2$, $t=\lfloor n/2\rfloor$ and $m=n-t$. Write $N(P)$ for the number of nonempty faces, including $P$ itself.

| Claim to replicate | Failure to test |
|---|---|
| $N(C_n)\ge(m!)^t$ | Recover each of the $t$ independent orders from a single tied face. Test zero, one and several active selectors. Merely counting normals overcounts faces. |
| Every ordinary real lift of $R_n$ has $b\ge t\log_2(m!)$ inequalities | Let $Q_n$ be arbitrary. Test whether two target faces can merge after addition or when normals are pulled back to an unbounded lift. No bound on the negative lift is assumed. |
| Every signed affine and binary maximum circuit for the scalar difference needs $G\ge(1/4-o(1))n^2\log_2 n$ physical maxima | Permit arbitrary depth, shared gates, constants and bounded absolute error on all real scores. Test whether a comparison record fixes the whole face. Three outcomes per gate give a weaker constant. Test the claimed refinement to at most $2^G\sum_{j=0}^{\min(D,G)}\binom Gj$ records on lower-dimensional cones. Audit the bounded-error step separately. |
| $N(P)\le(D+2)^D$ for every binary polytope in $D$ coordinates | Check the encoding of a relative-interior point of each face, including vertices and lower-dimensional examples. This would cap the logarithm of the face count at order $D\log D$. |

**Beyond the count.** Seek a lower bound of $\omega(D\log D)$ on either the number of physical maxima or the number of inequalities in a lift of $R_n$. A better constant in the count cannot meet this target. Even the proposed superlinear bound is polynomial.

The [follow-up audit](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-audit.md#the-next-obstruction-must-use-more-information) gives a second candidate limit. All prefix rows for **one** selector and payload split, against all original binary generators, may have nonnegative rank only $O(tm\log(2m))$. Even a bounded number of such tables can be stacked at the sum of their costs. SLACK and COVER should vary the split over a growing family and test compatibility on one lift. With $p(x)$ the singles and products of $x$, keep one column $p(x)+q_x$ with $q_x\in Q_n$ across all price rows $w$. Its slack is

```math
\big(h_{C_n}(w)-w\cdot p(x)\big)+\big(h_{Q_n}(w)-w\cdot q_x\big).
```

Account for the second term. A lower bound on the first table alone does not transfer to the sum. Keep a counterexample if changing the common addition or sharing factors across splits defeats the proposed charge.

### What depth adds

Here $m$ denotes the number of bits retained by a restriction and can vary independently of the split above. The [independent depth review](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) gives a quantitative starting point. Suppose $C_m+Q'=R'$, $R'$ has a real lift with $b\ge1$ inequalities and $h_{Q'}$ is computed exactly on all real directions by one acyclic network of signed affine gates and maxima. Let $d$ be the largest number of maxima on any path from an input or constant. For each physical maximum of arity $s_g$, count all its input slots, including repetitions. With $B\ge1$ an upper bound on $\sum_g\binom{s_g}{2}$, the reviewed bound implies

```math
m\le d\left\lceil\log_2(2mB+1)\right\rceil+\log_{3/2} b .
```

Polynomial $b,B$ force $d=\Omega(m/\log m)$. The network allows arbitrary reuse. The lift allows real coefficients and free equations. Use the [corrected height argument](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md#repair-for-paths-that-skip-gates) for wires that skip comparisons. The step from a small formulation for $Q'$ to a shallow network is unproved. A deep network can have few gates.

### Two tests for a stronger bound

**Select a face after seeing both lifts.** Fix $a$ and assume both descriptions cost at most $n^a$. Let $F_P(u)$ contain every maximizer over $P$. Choose $u$ and a linear projection $\pi$ with $\pi F_{C_n}(u)=C_m$. Then

```math
C_m+\pi F_{Q_n}(u)=\pi F_{R_n}(u).
```

RIGID and RED may choose the retained labels after seeing both descriptions. Account for the cost of removing a shared summand. Can they force $m\ge n^\alpha$ for some fixed $\alpha\gt0$, polynomial $b,B$ and $d=o(m/\log m)$, possibly after a change of pair whose cost they can bound? This would contradict the reviewed inequality. Identify a class of lifts for which the implication holds. RED should try to protect every allowed choice with **one** cheap addition fixed before the restriction.

**Count distinct gates across restrictions.** Allow a single directed acyclic graph with arbitrary fan-out, opposite signs, skip wires and raw inputs reaching late gates. Suppose each of $k$ restrictions requires a path through at least $L$ distinct original maxima. If each physical maximum belongs to at most $\rho$ of the selected paths, the graph needs at least $kL/\rho$ maxima. The open step for WALL and REUSE is to force $kL/\rho$ beyond the face-count scale under redesign, or exhibit one chain that meets every charge. Trace each gate back to the original graph. Copies introduced by restriction or by expanding a shared expression earn no extra credit.

Distinguish three models. One network can return both supports, a circuit can return only their difference, or the representation can consist of two arbitrary lifts. Moving a bound between these models requires a proof with explicit costs.

Report the order of choices, ties, uniformity assumptions and costs in inequalities, dimensions, gates, wires, depth and bits. A real size bound and a bit-time bound answer different questions. Record any restrictions on selectors, auxiliary variables or preprocessing. Test both the supplied representation and the cheapest alternative you can justify.

### Evidence to challenge

| Starting point | What the first test must distinguish |
|---|---|
| [Reviewed mixed configurations](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-boundary/review.md) and [common host](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) | Two interactions admit signed matching optimization. Three expose cubic stable-set polytopes. Keep the readings fixed. A projected point can have many tight completions. The host verdict covers the simultaneous readings. |
| [Reviewed edge prices](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-prices/review.md) | Count every priced edge in an alternative. On the tested slice unrestricted edge pricing with zero common summand recovers all ties in one bipartite graph. Any proposed transfer must explain this escape. |
| [Matching and a polygon](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) and [reviewed adaptive images](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-images/review.md) | The polygon candidate makes both terms deep while their difference uses one maximum. A separate review confirms that even adaptive images losing $O(\log n)$ bits can leave a specified addition deep. Removing that entire addition remains possible. |
| [Reviewed mixed face](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-transfer/review.md) | The construction uses $n(n-3)$ third products. An arbitrary affine face projection needs $n-O(\log^2 n)$ for polynomially many labels. Check the dimension of the actual readout before calling a transferred bound superlinear. |
| [Integer errors](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) and [coupled matching constraints](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-193616-matching-sections.md) | These extensions need their own verdicts. Bounded error on a finite box differs from bounded error on every real score. A matching support call has its own cost. |

At launch, reconcile these scope statements with subsequent verdicts at their pinned revisions. Keep the [source register](../../LITERATURE.md), [second review](../../SECOND-LOOK.md) and [sparse test](../../PROBES.md#sparse-observations-and-the-price-of-cancellation) beside the controls. Check the closest antecedent before crediting a new step.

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
| 5 · COVER | Can one small set of optimizers serve prefix rows from a growing family of different selector sets? | Test one point across all orders, then allow a cover. Vary the split after seeing the lift. Price the cover against projected cubes and account for the reviewed restrictions on low defects. |
| 6 · FACE | How many active third interactions are necessary for an arbitrary affine image onto $C_n$? | Start from the reviewed range $n-O(\log^2 n)$ to $n(n-3)$ for polynomially many labels. Try to force a superlinear lower bound with arbitrary fibers. Test the first step that uses a coordinate selector. |
| 7 · RIGID | How many different retained sets can a small lift protect against shallow restriction? | After fixing the lift, vary both the exposed face and the retained coordinates. Go beyond the reviewed logarithmic loss or allow removal of an entire common term. Charge common inequalities once. |
| 8 · SLACK | Can compatibility of slack across different splits force more inequalities than the face count alone? | Audit the proposed factorization for one split. Test many splits with one lift per column. Allow a shared factorization and changes of optimizer. Bound the joint cost after cancellation or give a family defeating the extra charge. |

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
| 27 · BRIDGE | Does the scalar lower bound survive arbitrary sharing, and what does one gate have to preserve across adjacent faces? | Replicate the lift bound with free equations and the scalar bound with the full tie count. Fix earlier gate outcomes and test how many changes of optimizing face one comparison can explain. Allow those outcomes to change under redesign. |
| 28 · WILD | Can a joint invariant survive when every separate readout is cheap? | Allow separate preprocessing of vertex and summand, then one maximum of two joint affine forms. Test what remains of the affine witness bound. Require a reason scalar evaluation needs such a witness. |

### Attribution and adversarial review

| Seat | Decision | First test |
|---|---|---|
| 29 · PRIOR | Which known depth results survive signed reuse and arbitrary projection? | Compare the quantifiers of V1–V4 and the closest restriction arguments. Check arity, bias, fan-out, signs, errors and whether the theorem concerns one term or a difference. Record versions. |
| 30 · CROSS | Which adversarial examples already follow from earlier geometry or matching results? | Independently trace the polygon lift, matching readouts and depth estimates. Match every hypothesis of the proposed counterexample against earlier results. Isolate what still needs checking. |
| 31 · RED | Can a cheap redesign defeat the proposed extra cost of preserving face incidences? | Give SLACK and BRIDGE the same matching example. Add a deep common term, remove it and compare representations at every tie. Challenge claims that a target incidence must lift unchanged. |
| 32 · CHECK | Do the proposed face counts, lift bound and scalar comparison bound hold? | Receive only the neutral statement for the assigned parent. Freeze a first test and prior exposure before any citation or broader reading. |

## Independent review

Register **BRIDGE** first and link CHECK to that local ticket. Keep BRIDGE's own replication separate from CHECK's verdict. Follow the [independent review workflow](../../../../harness/README.md#independent-review). Send only the parent identifier and the neutral statement below. Freeze the reviewer's test and prior exposure before any citation, program documents or other evidence. Keep the assignment description neutral as well.

> Write $D=n(n+1)/2$ and let $C_n$ be the convex hull of the vectors of $n$ binary singles and all their unordered pair products. Let $N$ count nonempty faces including the whole polytope. For $n\ge2$ put $t=\lfloor n/2\rfloor$ and $m=n-t$. Assess the following claims separately.
>
> 1. $N(C_n)\ge(m!)^t$.
> 2. For every nonempty real polytope $Q$ in these coordinates, every polyhedron projecting affinely onto $C_n+Q$ requires at least $t\log_2(m!)$ inequalities, allowing free equations.
> 3. Suppose a family of finite acyclic circuits of arbitrary real affine gates and binary maxima returns the scalar support of $C_n$ within a fixed finite absolute error on all real inputs. Allow biases, arbitrary depth, signed combinations, unrestricted fan-out and shared intermediate gates. If $G_n$ counts each physical binary maximum once, must $\liminf_{n\to\infty}G_n/(n^2\log_2 n)\ge1/4$?
> 4. For every integer $k\ge1$ and nonempty polytope $P$ whose vertices are binary vectors of length $k$, is $N(P)\le(k+2)^k$?

Only after freeze supply [the historical report](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. Record a verdict on each assigned part. This pin covers the report alone. The finite integer box, simultaneous outputs, matching primitives, other transfers, later BRIDGE work and attribution are outside the assignment. If the spike already checked part of the statement, request only the outstanding parts. For a replication of a fully checked claim, record exactly which independent argument or adverse case is new.

### Subsequent reviews

Reserve the next review for a new claim exceeding the count or refuting a proposed transfer. If the matching control still matters and lacks a verdict, use **BRIDGE** with the following separate statement.

> Let $A\subset\mathbb R^4$ be the convex hull of the two perfect matching incidence vectors of $K_{2,2}$. Does a family of rational polytopes $H_p$ in the same coordinates exist for integers $p\ge1$ satisfying both requirements below? First, $H_p$ and $A+H_p$ admit rational lifts of polynomial encoding length in $p$ with at most $2p+2$ and $2p+4$ inequalities respectively, with equations free. Second, for either support, every family of acyclic networks of real signed affine gates and finite maxima with polynomial comparison budget in $p$ needs depth $\Omega(p/\log(2p))$ to achieve absolute error at most one on all integer prices of infinity norm at most $3(2^p+1)$. Depth is the largest number of maxima on a path from inputs or constants. Charge $\binom{s}{2}$ per physical maximum of $s$ slots. Allow arbitrary reuse, including between outputs when approximating both supports to this accuracy.

After freeze supply only [the registered historical file](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. Check lift costs and the two output claims separately. The verdict covers only that file. A circuit returning only the difference falls outside this test.

For the finite integer question, use **BITS** as the local parent and only the following statement if the claim still needs independent review.

> Let $C_n$ be the convex hull of the vectors of $n$ binary singles and their unordered pair products. Write $h$ for its support function. Take $G(w)=\max_{z\in Z}(c(z)+v(z)\cdot w)$ for affine $c,v$ on one polyhedron $Z$ with $b$ inequalities and free equations. Assume finite attained values on the tested inputs. Let $f$ be any acyclic network of real affine gates and finite maxima, with signed reuse, maximum depth $d$ counting maxima from inputs or constants, and integer comparison budget $B\ge1$ counting $\binom{s}{2}$ per maximum of $s$ slots. Set $K=4B+1$, $J=1+16(n+1)^2(nK)^2$, $T=16(n^2+1)(2+4n+2n^2)4^n$ and $m=n-d\lceil\log_2(4nB+1)\rceil$. For integers $n,m\ge1$, does $\lvert h(w)-G(w)+f(w)\rvert\le1$ on all integral $w$ with $\lVert w\rVert_\infty\le3TJ^d$ imply $b+2\ge(3/2)^m$?

After that freeze use the [registered integer proof](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. Keep the [optimizer cover](../../CONTROL.md#a-cover-by-optimizing-faces) available under COVER for a separate check when a transfer depends on it. Give any new transfer across models first priority thereafter. Require a fresh freeze and immutable pin per claim. Record exposure to previous reviews. RED, CROSS and PRIOR cannot supply an independent verdict.

## Use the window deliberately

| Elapsed time | Supervisor decision | Evidence to protect |
|---|---|---|
| 0–3 hours | BRIDGE replicates the bounds. SLACK and COVER test joint slack across splits. CHECK receives the neutral statement alone. Have RED challenge both with the same cheap redesign. WALL and REUSE test whether repeated restrictions charge distinct gates. | At hour one, separate replication from review. By hour three, require a proposed cost beyond counting faces, a specific failure of the candidate proof, or a counterexample to the proposed extra charge. |
| 3–8 hours | Concentrate most new work on the strongest restriction and sharing arguments and their adversaries. Keep an outside method if it predicts a distinct cost under redesign. | By hour eight, show how far the bound extends under sharing or give a family falsifying the proposed transfer. Give the first unproved lemma and the resource it would charge. |
| 8–13 hours | Cross-test the surviving claims on the same objectives with all pair entries varying. Permit all tied choices, shared inputs, arbitrary projections and complete redesign. Admit consequential reviews before cutoff. | Record exactly which quantifiers survive. Preserve examples where cheap computation defeats a proposed witness requirement. |
| 13–16 hours | Close admissions. Existing owners finish proofs and already claimed reviews. At soft review follow the harness closeout procedure. | Publish the strongest statement per model, its proof dependencies, independent coverage, prior work and first remaining gap. No automatic renewal. |

Use **[Geometry]** for supervisor updates. At each hourly review give the strongest change, nearest publication, actual difference from it and next decisive test. Report workload separately. Follow the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md) for protected work and early closeout.

## Keep discoveries searchable

For every useful paper, including leads outside this sprint, search the [local index](../../../../graph/knowledge/README.md) first. Record the source ID, edition, reason to retain it and coverage. Use the [shared literature queue](../../../../harness/README.md) during an authorized run for missing arXiv pages and citation records. The supervisor checks queue status and verifies a distinctive passage after indexing. Route other public texts and repository revisions through the appropriate reading or library importer. Check the host before using a numeric identifier. Preserve unresolved requests at closeout. A lead can be worth indexing even if it is irrelevant to the open proof.

## Reasons to continue or stop

A follow-up should identify the asymptotic bound it would imply or the class of arguments a counterexample would eliminate. For a geometric or interface claim, specify the priced operation that every competing representation must perform. A fixed graph, individual term, prescribed witness or unfolded formula can supply a useful control. To extend its scope, identify and test the missing transfer. Recommend early closeout when every remaining line repeats a known implication or has lost its proposed transfer without a distinct next test.
