# What survives geometric cancellation?

[Program](../../README.md) · [Exact target](../../CONTROL.md) · [Prior results](../../STATE.md) · [Literature](../../LITERATURE.md) · [GLₙ comparison](../../GLN.md) · [Search gaps](../../SEARCH.md) · [Strategy](../../STRATEGY.md) · [Frontier](../../FRONTIER.md) · [Proof register](../../OBLIGATIONS.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/cost-of-cancellation/sprint.json)

**Proposed window** · 16 hours · 32 researchers in eight groups of four · one supervisor · new claims stop at hour 13. This brief starts no run. Only an explicitly authorized window with its own ID may start the team.

**Main question.** Can a uniform polynomial-time construction give two rational extended formulations whose projected polytopes satisfy $C_n+Q_n=R_n$ for every correlation polytope $C_n$? Pursue both a construction and an obstruction. The December equivalences and ordinary extension lower bound are prior results. The sprint should change what is known about the cost of a common representation after cancellation.

[Second literature review](../../SECOND-LOOK.md) · [Sparse face test](../../PROBES.md#sparse-observations-and-the-price-of-cancellation). S1, S2, R1–R2 and T7–T8 below refer to the second review. Read the relevant comparison before duplicating a bound. The marked-cover spike is optional. Its proposed controls can be tested directly regardless of its outcome.

## Opening decisions

Each group occupies four consecutive seats, in order of the [configured groups](../../../../harness/programs/geometric-complexity/sprints/cost-of-cancellation/sprint.json). Every decision can start from existing sources. The supervisor assigns each as a separate question. Follow the [independent review workflow](../../../../harness/README.md#independent-review) before exposing CHECK to anything beyond the addressed statement.

| Seat | Decision | First test and closest comparison |
|---|---|---|
| 1 · MODEL | Can the forward implication be obtained independently from each December theorem for the same encoded objective family? | V3–V4. Trace index, input length and integral slopes. Return the first mismatch or one precise dependency map, then leave compilation. |
| 2 · BUILD | Can one add a Boolean variable at a time without doubling the description? | V2, T8. Compare regular matroid elimination. Charge all sharing, sign changes and coefficient lengths on all objectives. |
| 3 · BITS | Which bounded integer objectives suffice to refute a false polynomially encoded pair? | V3–V4. First derive the standard determinant bound. Seek a smaller structured test family and separate finite testing from efficient discovery. |
| 4 · UNIFORM | Can one generate a failing objective from any proposed generator using the geometry of its two outputs? | V3, C5. Test whether the proposed refuter silently optimizes the hard function. Distinguish existence from constructive refutation. |
| 5 · COVER | How far can a pinned variable move the hard submatrix when pair coordinates vary? | C1, C3. Allow a dense exceptional graph and derive a quantitative guarantee beyond taking a constant-coordinate clique. |
| 6 · FACE | Can one expose a sparse stable-set face on which the added summand admits few approximate optimizers? | S1. Audit the translate argument for binary weights. Fix the approximation factor before the graph and allow different translates per objective. |
| 7 · RIGID | Which deformations of both lifts preserve all their support differences at once? | C4–C5, T6. Compute a first-order constraint at a degenerate face. Test whether a new projection or refinement removes it. |
| 8 · SLACK | Can the actual slack of the sum retain a negative noisy average on bounded-independent strings? | S1–S2. Test degree, normalization and negativity after adding the second slack. Keep one lift per column. Counting the same rectangles has a ceiling. |
| 9 · WALL | Does one shared gate impose a relation on gradient jumps beyond vanishing around closed walks? | C4–C6. Construct a circuit reusing a gate with opposite signs. Reject bounds that count the unfolded tree. |
| 10 · GLUE | Can a small pair of lifts force coherent transport across a cover of objective space? | G1–G3, C4. Derive the transitions from the lifts. Permit relations at ties and price all shared labels. |
| 11 · BOOLEAN | Can the Boolean topological measures for disjoint inputs be bounded under diagonal identification of variables? | C7. Identify two inputs of a small tree and measure the change. Account for arbitrary simultaneous identifications and negations. |
| 12 · DEGREE | When does a signed incidence representation determine the raw multiplicity needed by a geometric decision? | P1–P3. Replay the six-gate failure in the PPAD review. Demand a new preservation criterion with all address bits priced. |
| 13 · FILL | Which response functions can one unweighted degree-three complex realize on disjoint marked loops? | F1–F3, B3. Test affine constraints and additive offsets. Discard any construction already implied by known gadgets. |
| 14 · DUAL | Which local geometric condition yields a simultaneous integral dual certificate for all boundary assignments? | F4–F5. Test a nonintegral relaxation and compare with total unimodularity. Specify the coefficient field. |
| 15 · BORDISM | Can two boundary representations be connected inside the admissible complex with polynomial intermediate size? | T5–T6. Require a map into the fixed domain and keep track of every mark. Reject free changes to the ambient space. |
| 16 · MORSE | Can a supplied discrete Morse matching simplify a complex while preserving its entire filling response? | T4, F3. Start with the two disks and record the cost of transporting the marks. Separate finding a matching from using it. |
| 17 · BAR | Does a filtration by allowed filling cost distinguish configurations with identical ordinary persistence? | T1–T2. Specify a functor on marked inputs. Show what it records beyond storing the answer in the filtration. |
| 18 · ROBUST | Is any cost obstruction stable under adversarial subdivisions of bounded total description length? | T2–T3. Compare edge and triangle perturbations with removal of outliers. Exhibit a quantitative distortion bound or a failure. |
| 19 · FLOW | Can homological cuts be embedded into a single pair of lifts while keeping every terminal query? | F5, B1–B2. Price the directed map and its reverse. Reject a separate reduction per query. |
| 20 · COARSE | Can repeated local elimination retain polynomially many exact parameters for the full boundary response? | B2–B5. Glue three pieces in both orders. Track high-order interactions and parameter bit growth after each step. |
| 21 · SPIN | Can one fixed spin system per length represent the support calculation with only boundary fields changing? | B4, V4. Test signed coefficients, tied states and penalties for arbitrarily large input weights. Reject a hidden instance-dependent interior. |
| 22 · TENSOR | Does a formal boundary lower bound survive substitution of polynomially described local states? | T7, B5. Count independent variables before and after substitution. Permit changing the cut and sharing gates. |
| 23 · MIMIC | Which parameter controls the size of a replacement that preserves every boundary value under gluing? | B1–B3. Separate interface length, total incident degree and binary capacity. Count the input bits used to encode response diversity. |
| 24 · QUERY | Can a polynomial-time single-query solver be converted to the summaries forbidden by an interface bound? | B1, C8. Give the solver all original bits and the query together. Test the proposed conversion on ordinary minimum cut. |
| 25 · FAN | Can a common refinement with exponentially many walls have low lift cost on both sides of the identity? | C4–C5, V2. Price the projection explicitly. Distinguish a shared fan from one fixed in advance. |
| 26 · REUSE | Can one normalize subtraction gates in a general support circuit with polynomial overhead? | V1, V3, C6. Stress the proposed normalization against exact matching and shared subexpressions of high fan-out. |
| 27 · BRIDGE | Can vertex-dependent rules evade the shared-domain bound with a short common description? | R1–R2, V2. Exhibit the escape in a cheap virtual family. Then test sparse faces. Charge any partition chosen using the vertex. |
| 28 · WILD | What extra joint information beyond individual loop spectra could constrain both lifts? | G2–G3. Defeat the six-label control and price a joint invariant. If it fails, pursue the vanishing-average test or another outside method. |
| 29 · PRIOR | What do virtual formulations, erosion and adjustable robust optimization already imply? | V1–V4, S1–S2, R1–R2. Inspect new versions and necessity assumptions. Give the narrowest surviving claim. |
| 30 · CROSS | Which proposed topological transfers are established in computational topology, constraint optimization or physics? | F1–F5, T1–T6, B1–B5. Search two alternate vocabularies and compare coefficients, promises and output encodings. |
| 31 · RED | Can cheap common factors defeat the sparse and original optimizer tests together? | S1, R2, C1. Add paired segments, then test a representation without these common factors. Track the price of eliminating them. |
| 32 · CHECK | Is the optimizer-cover inequality valid for every nonempty summand in the given coordinates? | Receive only the statement and named parent. Freeze a first test and prior exposure before viewing the source, the program documents or prior results. |

## Review assignment for the supervisor

Link CHECK to the actual COVER ticket and give the following neutral statement alone, with the parent identifier. Use the [registered control](../../CONTROL.md) as the historical source only after the freeze at a published revision.

> Let $n$ be positive. Let $C$ be the convex hull of the vectors of $n$ binary singles and all their unordered pair products. Let $Q$ be any nonempty polytope in the same coordinates. For each nonempty subset $A$ of the singles use direction $a_A$ equal to one on singles in $A$, minus two on pairs inside $A$ and zero elsewhere. Let $k$ be the minimum number of points of $Q$ collectively containing a maximizer for each of those directions. Let $r$ be the minimum number of inequalities in a real linear extended formulation of the Minkowski sum $C+Q$, allowing free equations and affine projection. Is $k(r+1)+1$ at least $(3/2)^n$ for every such choice?

Subsequent reviews target exact surviving claims. Record prior exposure afresh. A later check by the same reviewer may have seen related proofs. Report its independence accordingly. RED and the two literature roles have no independent-verdict authority.

## Use the window deliberately

| Elapsed time | Supervisor decision | Evidence to protect |
|---|---|---|
| 0–3 hours | Run a cheap mathematical test and a nearest-theorem comparison in parallel for each line. Prioritize the two December versions, V2, F1 and the new degree-sensitive mimicking result. | Write a claim, closest theorem with date and link, missing hypothesis, cheapest counterexample and result. CHECK observes its separate freeze first. |
| 3–8 hours | Concentrate on the strongest obstruction, its best adversary, an upper construction and at least one well-motivated outside method. Permit changes of method with a concrete reason. | Preserve the first example where prior work fails to imply the target. A new formulation alone earns no extension of the investigation. |
| 8–13 hours | Cross-test the best results against each other. Inspect all lengths, arbitrary projections, exact input costs and unrestricted redesign. Start independent reviews early enough for actual claims before cutoff. | Keep a reproducible failing family or proof and name who tested it. Give review priority to claims that change the main implication. |
| 13–16 hours | No fresh assignments or claims. Active owners complete their existing work and already claimed reviews. At the soft review enumerate remaining gaps and stop recurring activity per the harness. | Publish the strongest supported statement with scope, novelty, disconfirming evidence, dependence on external results and a decision for each protected investigation. |

At hourly reviews, use **[Geometry]** on user-facing supervisor updates. Give the strongest changed mathematical statement, the nearest publication, its actual difference, independent coverage and the next decisive test. Keep workload statistics separate. Follow the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md) for protected investigations and early closeout.

## Keep discoveries searchable

For every useful paper, including leads outside this sprint, search the [local index](../../../../graph/knowledge/README.md) first. Record the source ID, edition, reason to retain it and coverage. Use the [shared literature queue](../../../../harness/README.md) during an authorized run for missing arXiv pages and citation records. The supervisor checks queue status and verifies a distinctive passage after indexing. Route other public texts and repository revisions through the appropriate reading or library importer. Check the host before using a numeric identifier. Preserve unresolved requests at closeout. A lead can be worth indexing even if it is irrelevant to the open proof.

## Reasons to continue or stop

* Continue a lower-bound line when it constrains both sides of an identity for a wider class of summands, or a costed simulation reaches unrestricted computation. Test a hard case where all pair entries vary.
* Continue a construction when it works for every objective of a growing family with an explicit recurrence for bits and generation time. A long list of solved small dimensions is insufficient.
* Continue a topological line when the chosen invariant makes a falsifiable prediction for a change in cost and survives an adversarial change of representation. A counterexample revealing a specific missing condition can justify the next test.
* If the remaining results are known implications or representation-specific estimates with no path to a priced transfer, recommend early closeout. Preserve useful controls and the literature comparison even when no route survives. No further run is automatic.
