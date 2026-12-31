# Exact Apex Coverage

[Geometry and Topology of Computation](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Proposed transfer](TRANSFER.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/exact-apex-coverage/sprint.json)

**Proposed run `apex-dec31`.** Six hours from explicit launch. Seven fresh authors, one independent reviewer and one supervisor. Give this question its own roster and clock. Keep prior runs in their existing states.

## Does a small graph have to know which comparison matters?

Let $`p(x)`$ list the bits and all distinct unordered pair products of a binary word of length $k$. Put $`d=k(k+1)/2`$, $`e=(1,0)`$, $`c_x=(0,p(x))`$, $`C=\mathrm{conv}\{c_x\}`$ and $`K=\mathrm{conv}(C\cup\{e\})`$. For each $x$ require coverage of the entire generic part of

```math
 a=p(x)^\top y\gt p(z)^\top y\qquad\text{for all }z\ne x.
```

Choose a single acyclic graph before seeing $`(a,y)\in\mathbb R^{1+d}`$. Use only those coordinates, zero, binary addition and binary maximum. Count each physical gate once, with arbitrary depth, reuse, repeated inputs and discarded wires. Each wire has a slope polytope, starting at points, taking Minkowski sums and convex hulls of unions. Remove from each wall the equality hyperplanes between vertices of any one wire that do not contain the wall. At **every** remaining price some maximum must expose a nonpoint face. Identical child slopes do not qualify. No output value is required. Call the minimum cost $`L(k)`$.

**Target $`L(k)\ge 2^{\Omega(k^\delta)}`$ for some fixed $`\delta\gt0`$.** Win by excluding every polynomial bound, or by constructing a polynomial family with exact coverage. A uniform polynomial family with efficient extraction of a true winner has a separate algorithmic consequence. A polynomial family alone closes this obstruction. The proposed inequality $`L(k)\le S(k+1)`$ explains why failure of all polynomial families matters for [parity of optimization](../parity-of-optimization/SPRINT.md). Keep the compiler premise explicit on the lower-bound route.

## Three controls to run immediately

1. [Exact subtraction and approximation](../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md). If $P$ sums **all** physical maximum polytopes once, exact coverage is equivalent to $`P+C=Q+K`$ for $`Q=P\cap(P+C-e)`$. The cost of $Q$ is unknown. Arbitrarily fine prescribed accuracy can miss every generic wall of weight at least two. Test exact equality, including at arbitrarily small margins.
2. [One last maximum](../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md). In the stronger parity model a redesign can concentrate odd changes at one final comparison. Test charges against shared suppliers and against several witnesses at one price. Count actual gates paid by **one** graph.
3. [Extraneous breaks](TRANSFER.md). A small circuit can produce exponentially many irrelevant changes with the height. Test any decoder against this padding. State exactly why the useful crossings survive pruning. An escape from a particular decoder has no bearing on coverage unless a graph covers the full wall family.

## Opening assignments

Register `ac-transfer` first. Link `ac-check` with `--verifies ac-transfer`. Give each author one decision. Treat the table as a menu of independent attacks on the same target.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · HEIGHT | Can the correct height be found without listing all the breaks? | `ac-height` · Try a polynomial search for a verifiable winner from an arbitrary supplied graph. Handle spurious segments of the right direction at losing prices. Give an explicit witness if the search fails. |
| 2 · GLUE | Can one graph complete every neighboring wall at once? | `ac-glue` · Force consistency where several base words tie. Track the shared ancestors when a wall witness changes. Defeat the argument with a common completion or prove a recursive growth step. |
| 3 · SUBTRACT | Can the exact summand identity recover an expensive hull at low cost? | `ac-subtract` · Try to expose a hard face from the given wires, with a costed treatment of both the base and the intersection. Compare the [other sum model](../universal-winner-sets/runs/winners-dec31/tickets/uw-cones/cones.md). |
| 4 · BUILD | Is polynomial exact coverage possible even without an efficient decoder? | `ac-build` · Construct one graph for all signed prices. Attack the gap in the approximation example via exact comparisons. Supply a proof of coverage or an explicit missed open patch for the construction. |
| 5 · CHARGE | What must a reused comparison pay when its direction changes? | `ac-charge` · Test simultaneous restrictions against the [ordered approach](../parity-of-optimization/runs/parity-dec31/reports/winning.md). Require a size recurrence on distinct physical gates that survives arbitrary fan-out. |
| 6 · ESCAPE | Can a cheap graph pass the proposed lower-bound tests and still miss a wall? | `ac-escape` · Attack the common invariant of the leading approaches, allowing auxiliary maxima and full redesign. Return the smallest missing hypothesis or a fully covering counterexample. |
| 7 · TRANSFER | Which direction of the class argument survives forgetting the output? | `ac-transfer` · Own [the proposed implications](TRANSFER.md). Check the compiler interface separately. Try to remove the extra polynomial-break assumption by a costed transformation. |
| 8 · CHECK | Do the two stated implications and the sufficient condition hold? | `ac-check` · Give separate verdicts under the exact quantifiers. Keep any review of new work separate. |

## Statement for CHECK

Before the independent [freeze](../../../../harness/README.md#independent-review) send only the dashboard question and this statement.

> For $`k\ge2`$ let $`p(x)`$ list singles and unordered distinct products of binary words, $`e=(1,0)`$, $`c_x=(0,p(x))`$. A graph takes real coordinates $`(a,y)`$ and zero, with binary addition and maximum, unrestricted sharing and each physical gate paid once. Wire polytopes start at coordinate or zero points, adding by Minkowski sum and maximizing by convex hull of the union. Coverage requires some physical maximum with a nonpoint maximizing face whenever $`a=p(x)^\top y\gt p(z)^\top y`$ for all $`z\ne x`$ and every difference between equally priced vertices at any one wire is parallel to $`e-c_x`$. All wires count, with no output requirement. Write $`L(k)`$ for minimum size.
>
> Let $`S(n)`$ be the minimum size in the same gate model on the prices of $`p(x)`$ with output equal to the optimum modulo two on every signed integer input. Assume each valid output polytope is the correlation hull plus twice a lattice polytope. Must $`L(k)\le S(k+1)`$?
>
> A rational $y$ is regular if all word scores are distinct and, for each $x$, every within-wire vertex difference orthogonal to $`(p(x)^\top y,y)`$ is parallel to $`e-c_x`$. Does a polynomial-time generator on unary sizes of polynomial coverage graphs with polynomially many distinct slope-change heights across all wires on every regular line imply P = NP? Does bounding the first coordinate of every wire vertex by a polynomial suffice for that break condition?

After prior exposure and adverse test are frozen, give the full published pre-launch revision and [TRANSFER.md](TRANSFER.md) as the sole `--source`. Pin before evaluation. New mathematical claims need their own linked reviews.

## Six hours from launch

At hour one demand an exact construction or a quantified path to excluding every polynomial from each attack. At hour two retire inferences defeated by the controls. Protect promising live proofs through their review. At hour three keep at most two distinct attacks, with an adversary for each. By hour 4½ seek a published parent for independent review. At hour five end new admissions, claims and reassignments. At hour six record **Lower**, **Construction** or **Open**, the first unpaid step, scope of verification, attribution and any conditional class consequence. No automatic continuation.

Follow the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Prioritize Lean on the decisive lemma. Report each verified main handback once, grouping nearby returns. Keep rosters private. Changes of constants, sampled coverage and restricted escapes count as diagnostics. This brief starts no run.
