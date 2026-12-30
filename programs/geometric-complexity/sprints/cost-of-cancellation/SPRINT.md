# What survives geometric cancellation?

[Program](../../README.md) · [Exact target](../../CONTROL.md) · [Prior results](../../STATE.md) · [Final prior-art review](PRIOR-ART.md) · [Literature](../../LITERATURE.md) · [GLₙ comparison](../../GLN.md) · [Search gaps](../../SEARCH.md) · [Strategy](../../STRATEGY.md) · [Frontier](../../FRONTIER.md) · [Proof register](../../OBLIGATIONS.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/cost-of-cancellation/sprint.json)

**Proposed window** · 16 hours · 32 researchers in eight groups of four · one supervisor · new claims stop at hour 13. This brief starts no run. Only an explicitly authorized window with its own ID may start the team.

**Main question.** Can a uniform polynomial-time construction give two rational extended formulations whose projected polytopes satisfy $C_n+Q_n=R_n$ for every correlation polytope $C_n$? The December equivalences and ordinary extension lower bound are prior results. The sprint should change what is known about the cost of a common representation after cancellation.

**First priority.** Force a cost on the scalar answer after arbitrary sharing and redesign. How many different restrictions can **one physical maximum** serve? In parallel ask how much **one common factorization** can explain on the same prices. A pair must work for every objective. Pursue both lower bounds independently. Keep constructive controls on established tractable families such as matching. Neither spike settled the full identity, a class separation or priority.

### What would change the program?

Put $D=n(n+1)/2$. Measure $G$ in physical binary maxima of a signed scalar circuit and $b$ in inequalities of a real lift of $R_n$, with $Q_n$ arbitrary. A result in either column stands on its own.

| Target | Scalar answer | Positive lift |
|---|---|---|
| Secure the spike result | Test the proposed $\Omega(D\log D)$ under unrestricted reuse, even with bounded error on all real scores. | Verify the count with unbounded fibers, free equations and any common summand. |
| Break the counting ceiling | Force $G=\omega(D\log D)$, even by a slowly diverging factor, by bounding how often a surviving gate can be charged. | Force $b=\omega(D\log D)$ using numerical constraints on the **sum** of the two slacks. |
| Stretch | Seek $\Omega(D^{1+\epsilon})$ for fixed $\epsilon\gt0$. An explicit benchmark is $D^{3/2}/\mathrm{polylog} D$. | Aim at the same benchmark. The near-cubic spanning-tree estimate in [the search](PRIOR-ART.md#numerical-slack) motivates the scale. Its hypotheses need a new proof here. |
| Decisive | Exclude every polynomial gate budget in the stated model, spelling out any additional hypotheses for a transfer to lifts. | Exclude every polynomial positive lift even with arbitrary $Q_n$, or exclude two polynomial lifts together if the argument needs both budgets. |

**Before assigning credit**, compare the [marked-cover closeout](../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md), [cancellation closeout](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) and [publication comparisons](PRIOR-ART.md). Each author names the closest result, the hypothesis changed and an example that would invalidate the transfer. A result already implied by a published theorem counts as a baseline. Preserve a serious failed attack if it eliminates an entire proposed route. CHECK receives the neutral procedure below.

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

If the last claim holds, counting more exposed faces of any binary hull in $D$ coordinates can improve constants only. Even an exact leading constant leaves the asymptotic targets above open.

### A test that cheap outer polytopes pass

The [follow-up audit](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-audit.md#the-next-obstruction-must-use-more-information) gives a second candidate limit. All prefix rows for **one** selector and payload split, against all original binary generators, may have nonnegative rank only $O(tm\log(2m))$. Even a bounded number of such tables can be stacked at the sum of their costs. SLACK and COVER should vary the split over a growing family and test compatibility on one lift. With $p(x)$ the singles and products of $x$, keep one column $p(x)+q_x$ with $q_x\in Q_n$ across all price rows $w$. Its slack is

```math
\big(h_{C_n}(w)-w\cdot p(x)\big)+\big(h_{Q_n}(w)-w\cdot q_x\big).
```

Use one preimage in the lift for each column across all rows. Both terms are nonnegative. Their sum can have much smaller nonnegative rank than the first term. Neither the zero pattern nor the rank of the first table is a certificate for the sum.

**Adverse test for any preselected list.** The spike's [outer polytope](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) is an author candidate. For a split $s$ with $t_s\ge1$ selectors and at least two payload bits it gives $C_n\subseteq T_s$ at $O(t_s n^2)$ inequalities. All prefix prices for that split, including their open unit balls in the sum norm, have the correct supports and entire winning faces. The single-split proof allows additional winners at radius one.

Here is a further conditional deduction for launch. For any nonempty list $S$ of splits fixed in advance, intersect the $T_s$ in the original coordinates. Use separate auxiliary variables and equate their outputs. Then

```math
C_n\subseteq T=\bigcap_{s\in S} T_s\subseteq T_s,\qquad
\mathrm{xc}(T)\le O\!\left(n^2\sum_{s\in S}t_s\right).
```

At a tested direction for $s$, the two outer values in $h_{C_n}\le h_T\le h_{T_s}$ agree. The maximizing faces are nested at that common value and the two endpoints agree as sets. Thus **one** $T$ and $`Q=\{0\}`$ pass every such test with all ties. This deduction has no separate verdict. A polynomial list alone cannot rule out polynomial size or force many negative optimizers on these restricted prices. A lower bound below this intersection cost is still possible. The argument gives no identity on all prices.

**Small check.** For four labels, take all six choices of two selectors. Relabel the [control generators and prices](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.py) in singles-then-pairs order. Each of the 24 central prices had six winning generators. Perturb each of ten coordinates by either sign of $1/2$, one at a time. All 480 tests had only original generators as winning vertices of the corresponding outer polytope, with 432 ties. This checks the endpoints of the inclusion argument at these prices. The intersection itself may have fractional vertices.

**Next experiment.** Fix the pair first. Challenge one common factorization with overlapping splits and the [conflict rows, equation (6)](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md). Track slack values at adjacent rows even when their zero patterns agree. Test loose right sides, nonunique optimizers and a new shared addition. RED tries the intersection on the expanded family. SLACK specifies how many splits the proof actually uses and the cost of stacking them. COVER tests the separate [negative face candidate](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/result.md). Under a polynomial positive budget, a fixed price and projection are claimed to force log vertex count $\Omega(n^2/\log\log n)$ on one projected negative face. The quadratic variant needs a further preprint. A product of segments has exponentially many vertices with a linear lift.

### What depth adds

Here $m$ denotes the number of bits retained by a restriction and can vary independently of the split above. The [independent depth review](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) gives a quantitative starting point. Suppose $C_m+Q'=R'$, $R'$ has a real lift with $b\ge1$ inequalities and $h_{Q'}$ is computed exactly on all real directions by one acyclic network of signed affine gates and maxima. Let $d$ be the largest number of maxima on any path from an input or constant. For each physical maximum of arity $s_g$, count all its input slots, including repetitions. With $B\ge1$ an upper bound on $\sum_g\binom{s_g}{2}$, the reviewed bound implies

```math
m\le d\left\lceil\log_2(2mB+1)\right\rceil+\log_{3/2} b .
```

Polynomial $b,B$ force $d=\Omega(m/\log m)$. The network allows arbitrary reuse. The lift allows real coefficients and free equations. Use the [corrected height argument](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md#repair-for-paths-that-skip-gates) for wires that skip comparisons. The step from a small formulation for $Q'$ to a shallow network is unproved. A deep network can have few gates.

**Separate rank from work.** The [ninth verdict](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md) confirms worst-execution incremental rank $D-o(n^2)$ for at most two adaptive batches, deterministic termination, unit error on all real scores, polynomial comparison and optional positive envelope budgets, and ordinary maximum depth $o(n/\log^4 n)$. Measure in raw prices and formal earlier maxima, modulo padded earlier readings. Test a third batch and then growing batch counts, preserving a common transcript and choosing the incoming radius before arbitrary answers. State the depth loss. Reading all prices immediately achieves rank $D$ and leaves processing uncharged. Any work claim must identify additional operations forced on that execution. The finite precision extension has a separate height assumption.

### Two tests for a stronger bound

**Select a face after seeing both lifts.** Fix $a$ and assume both descriptions cost at most $n^a$. Let $F_P(u)$ contain every maximizer over $P$. Choose $u$ and a linear projection $\pi$ with $\pi F_{C_n}(u)=C_m$. Then

```math
C_m+\pi F_{Q_n}(u)=\pi F_{R_n}(u).
```

RIGID and RED may choose the retained labels after seeing both descriptions. Account for the cost of removing a shared summand. Can they force $m\ge n^\alpha$ for some fixed $\alpha\gt0$, polynomial $b,B$ and $d=o(m/\log m)$, possibly after a change of pair whose cost they can bound? This would contradict the reviewed inequality. Identify a class of lifts for which the implication holds. RED should try to protect every allowed choice with **one** cheap addition fixed before the restriction.

**Count distinct gates across restrictions.** Allow a single directed acyclic graph with arbitrary fan-out, opposite signs, skip wires and raw inputs reaching late gates. Suppose each of $k$ restrictions requires a path through at least $L$ distinct original maxima. If each physical maximum belongs to at most $\rho$ of the selected paths, the graph needs at least $kL/\rho$ maxima. The open step for WALL and REUSE is to force $kL/\rho$ beyond the face-count scale under redesign, or exhibit one chain that meets every charge. Trace each gate back to the original graph. Copies introduced by restriction or by expanding a shared expression earn no extra credit.

**Scale check.** If a separate transfer really forces $L=\Theta(n/\log n)$ on each restriction of the scalar graph, this argument needs $k/\rho=\omega(n\log^2 n)$ to clear the counting ceiling. A polynomial gain of order $D^{1+\epsilon}$ needs $k/\rho=\Omega(n^{1+2\epsilon}\log n)$ at that path length. Give the incidence estimate and its adversarial example together. The reviewed depth of a supplied negative term alone does not provide these scalar paths.

Distinguish three models. One network can return both supports, a circuit can return only their difference, or the representation can consist of two arbitrary lifts. Moving a bound between these models requires a proof with explicit costs.

Report the order of choices, ties, uniformity assumptions and costs in inequalities, dimensions, gates, wires, depth and bits. A real size bound and a bit-time bound answer different questions. Record any restrictions on selectors, auxiliary variables or preprocessing. Test both the supplied representation and the cheapest alternative you can justify.

### What to keep fixed in the geometric tests

**Start from verified readings.** The [marked-cover classification](../marked-covers/runs/marked-covers-dec29/tickets/check-unique/review.md) supplies one closed hyperbolic integral homology sphere per length with exactly $2^n$ connected five-sheeted cover classes over the base and two-letter readings. [Short disjoint loops](../marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md) and [fixed-parameter hyperbolization](../marked-covers/runs/marked-covers-dec29/tickets/check-hyperbolic/review.md) give a separate sparse comparison under the ordered-host hypothesis. For the main test use the [reviewed common host](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) for even $a\ge4$, with $13\binom a2$ short disjoint marks for simultaneous bits and XORs in $\Theta(a^2)$ tetrahedra. Do not infer uniqueness on this host, glue two verdicts without a map, or assume a scalar circuit reconstructs a cover. Reopen homology, persistence or filling work only for a specified operation that a competing representation must pay for.

**Change one price on the same configurations.** The [sparse candidate](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/result.md) uses $N=4\lceil n(n-3)/4\rceil$ labels and a $9N$-dimensional display. The old side has a proposed $20N$ inequalities and at most $9N$ binary maxima. Pricing the single aggregate $U=\sum_i x_i y_{i3}$, with $y_{i3}$ the third own-exit flag, is claimed to force $\Omega(N\log N)$ positive inequalities after arbitrary cancellation. Audit the order of restrictions. [Deleting entries before imposing row equations](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/raw.md) admits $70N$ inequalities even with $U$. Test the primary multiplier $m^2+2$ and a false tie one unit below it. The [dense array](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-faces/result.md) instead compares logarithms of face counts at orders $N^2$ and $N^2\log N$. The old face count supplies no lift of that size. Separate one aggregate, independently priced products and total physical input size.

**Precision gets its own test.** The [finite work claim](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/result.md) proposes the same leading scalar bound for unit error on the integer cube of radius $65536(tm)^5m^3(m^2+1)$ for one copy, with real coefficients. Test parity on thin sections, biases, scale and ties. The earlier finite-depth claim below uses a different box and model. Neither follows by scaling on a fixed grid.

### Evidence to challenge

| Starting point | What the first test must distinguish |
|---|---|
| [Reviewed mixed configurations](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-boundary/review.md) and [common host](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) | Two interactions admit signed matching optimization. Three expose cubic stable-set polytopes. Keep the readings fixed. A projected point can have many tight completions. The host verdict covers the simultaneous readings. |
| [Reviewed edge prices](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-prices/review.md) | Count every priced edge in an alternative. On the tested slice unrestricted edge pricing with zero common summand recovers all ties in one bipartite graph. Any proposed transfer must explain this escape. |
| [Matching and a polygon](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) and [reviewed adaptive images](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-images/review.md) | The polygon candidate makes both terms deep while their difference uses one maximum. A separate review confirms that even adaptive images losing $O(\log n)$ bits can leave a specified addition deep. Removing that entire addition remains possible. |
| [Reviewed mixed face](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-transfer/review.md) | The construction uses $n(n-3)$ third products. An arbitrary affine face projection needs $n-O(\log^2 n)$ for polynomially many labels. Check the dimension of the actual readout before calling a transferred bound superlinear. |
| [Integer errors](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) and [coupled matching constraints](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-193616-matching-sections.md) | These extensions need their own verdicts. Bounded error on a finite box differs from bounded error on every real score. A matching support call has its own cost. |

The two closeouts record seven and nine scoped confirmations respectively. The cancellation reviewer disclosed earlier exposure on later tests. Preserve their exact pins. Keep the [source register](../../LITERATURE.md), [second review](../../SECOND-LOOK.md) and [sparse test](../../PROBES.md#sparse-observations-and-the-price-of-cancellation) beside the [new comparisons](PRIOR-ART.md). Credit the ordered-prefix idea once across the scalar, sparse, dense and grid arguments.

## Opening assignments

The supervisor issues one decision per role. Sixteen seats in groups 1–3 and 7 pursue the main comparison. Groups 4–6 test transfers on geometric and computational controls. Group 8 challenges assumptions and verifies results. Keep each initial test independent of unpublished work. Follow the [review protocol](#independent-review) before contacting CHECK.

### Formulation costs and precision

| Seat | Decision | First test |
|---|---|---|
| 1 · MODEL | Which constraints make the extra aggregate expensive? | Trace the $9N$ coordinates before and after row equations. Replay the first false tie, charge the affine inverse and compare the $70N$ early-deletion control. Audit the positive bound separately from the path circuit. |
| 2 · BUILD | Which price observations survive a shared signed matching implementation? | Use the fixed matching graph and cube correction as a control. On the negative prefix-pair score keep both size-four winners. Charge added edge readings, scalar calls and the cost of implementing each call separately. |
| 3 · BITS | Does the polynomial-radius scalar work bound survive arbitrarily thin activation cells? | Audit same-parity endpoints and tight rows in a lower-dimensional slice with real biases. Test shrinking the box after a change of coordinates. Price the older finite-depth restriction separately. |
| 4 · UNIFORM | Which stronger bounds would actually exclude a uniform polynomial pair? | Audit V3 and V4 under the new size targets. Separate integral slopes, rational bits, real extensions, advice and arbitrary biases. Locate the first missing implication to depth or to one scalar graph. |

### Faces selected after seeing the lifts

| Seat | Decision | First test |
|---|---|---|
| 5 · COVER | How much of the forced negative face survives loose row bounds and ties? | Test equation (6) on one point serving multiple conflict rows. Keep the exposing price fixed before the pair. Price a cover of optimizers, then compare a cube with exponentially many vertices and a linear lift. |
| 6 · FACE | Can arbitrary affine fibers close the gap between nearly linear and quadratic interaction counts? | Seek a superlinear necessity bound with polynomially many labels. Expose the first use of coordinate selection and challenge it with a many-to-one projection. Keep individual prices distinct from the sum $U$. |
| 7 · RIGID | Can an entire class of polynomial pairs be forced to leave a large shallow image? | Fix both lifts, then vary exposing prices and retained labels. Allow the designer to delete any shared term at its printed cost. Test the pyramid and the conflict face on the same criterion. |
| 8 · SLACK | Can one nonnegative factorization pay for all paired rows and conflict blocks? | Fix one lifted column per word. Compare adjacent numerical surpluses under the extra defect, allow arbitrary shared factors and quantify the cost beyond stacking. Confront the intersection control and the new spanning-tree bound. |

### Physical gates and joint witnesses

| Seat | Decision | First test |
|---|---|---|
| 9 · WALL | What forces distinct gates to carry surviving jumps on many restricted faces? | Track one reconverging maximum of opposite signs on the conflict face and several splits. Charge only jumps in the scalar output. Bound the multiplicity of this gate or demonstrate unbounded reuse. |
| 10 · GLUE | Which joint choices are forced by every representation on a cycle of tied faces? | Start with two lifts agreeing on scores and differing on their paired data. Allow relations at ties. Test whether a six-label loop imposes a scalar cost after replacing the readout. |
| 11 · BOOLEAN | Does a bound for disjoint expressions persist after arbitrary input identification? | Fold a growing set of signed leaves onto the same earlier comparisons. Trace the original gates through all ties. Quantify the loss or show why a formula argument overcounts by an unbounded factor. |
| 12 · DEGREE | Can the dense array gain survive after forgetting completions and allowing arbitrary cancellation? | Audit independent orders along anti-diagonals and the laminar bound on the old array. Test a cubic tie with 96 versus 8,975 completions. Require a change in a scalar resource before charging multiplicity. |

### Filling and boundary transport

| Seat | Decision | First test |
|---|---|---|
| 13 · FILL | Can both observation maps be pulled through one filling at controlled cost? | Use the reviewed host with one set of short marks. Transport the two matching winners and a correlation face through the same cells. Identify where uniqueness, an inverse or a new host would be needed. |
| 14 · DUAL | When does combining integral pieces force a new cost for all scores? | Test a fractional section of two pieces after row equations and after early deletion. Keep one dual system for every exposed face. Charge any restoration of integrality to actual inequalities. |
| 15 · BORDISM | Does the fixed-parameter transfer preserve the price of a boundary observation in both directions? | Start with the reviewed sparse replacement. Track the same short loops through one move and its inverse. Price all extra cells and score maps, including any hidden choice among tied lifts. |
| 16 · MORSE | Can repeated collapses force work after identical intermediate readings are merged? | Glue a growing chain of marked disks. Trace all marks across the common interface and test whether a different collapse order or a new shared description removes the proposed charge. |

### Refinement and shared responses

| Seat | Decision | First test |
|---|---|---|
| 17 · BAR | Is there a filtration statistic that every scalar representation must preserve? | Compare identical scores with different paired relations. Fix the filtration before prices, add and remove a cheap factor on both sides and vary its scale. Park the statistic if the cost disappears. |
| 18 · ROBUST | Which finite-price costs survive subdivision and recoding of the same marked host? | Specify the forward and inverse price maps, distortion and denominator clearing. Test a rational shrinking and a long subdivision keeping terminal answers fixed. State the surviving box and error. |
| 19 · FLOW | What survives the known quadratic terminal compression tests? | Match directedness, capacities, terminal deletion and every subset pair to the recent cut results. Use one graph on all tied directions and price any extra requirement for scalar evaluation. |
| 20 · COARSE | Does any interface cost persist under reassociation and redesign? | Glue three pieces in both orders. Merge identical gates and allow a new decomposition. Test a growing family against the affine witness separation and a cheap shared readout. |

### Boundary data and scalar computation

| Seat | Decision | First test |
|---|---|---|
| 21 · SPIN | Does one fixed spin observation preserve all exposed faces across unbounded signed fields? | Use the sparse test at its tie threshold. Rescale one boundary field while fixing internal penalties. Distinguish a bounded-box guarantee from one representation at all real scores. |
| 22 · TENSOR | Can a forced rank on a cut be converted to distinct operations after redesign? | Reuse one intermediate value on both sides, then optimize the cut. Test the reviewed aligned spans against cheap intervals. Identify the charged operation that remains after identification. |
| 23 · MIMIC | Can near-full incoming rank survive three and then growing numbers of adaptive batches? | Keep one transcript and several live blocks through the third reading. Fix the radius before arbitrary answers, charge rank modulo the old rows and quantify ordinary depth loss. Compare the independent matching menus. |
| 24 · QUERY | When does one scalar answer force more work than reading all prices once? | Give the full input and score directly to a shared graph. Test any inferred simultaneous summary on matching, then on separately priced copies versus their scalar sum. Charge only operations required on one input. |

### Depth under cancellation and redesign

| Seat | Decision | First test |
|---|---|---|
| 25 · FAN | Which adjacencies are forced after collapsing hidden walls in a signed graph? | Allow degeneracies and a change of projection. Track two normals exposing one face before and after adding and removing the polygon. Check any average-facet inference on the refined and merged cells. |
| 26 · REUSE | Can many deep restrictions force more work than the face count? | Mark distinct surviving original maxima on the same graph for overlapping splits and the conflict face. Target $kL/\rho=\omega(D\log D)$. Challenge it with a single reused chain including skip wires. |
| 27 · BRIDGE | Which face changes must a reused comparison distinguish after subtraction? | Replicate all four prefix claims separately. Test finite error scaling on rays, free equations, degenerate comparison records and skip wires. Then vary earlier outcomes and charge one physical comparison across adjacent faces. |
| 28 · WILD | Which shared witness requirements survive a cheap joint nonlinear feature? | Start with the affine witness separation. Give both sides separate preprocessing and one joint maximum. Test whether every scalar graph needs such a witness, including incompatible tied choices. |

### Attribution and adversarial review

| Seat | Decision | First test |
|---|---|---|
| 29 · PRIOR | Which parts of the proposed count follow from earlier height and circuit results? | Trace the triangular heights, staircase order, face pullback and signed network conversion separately. Compare the direct leading constant with the converted bound. Report theorem numbers, hypotheses and versions. |
| 30 · CROSS | Which earlier results already supply the claimed obstruction or control? | Check both versions of the spanning-tree paper, the sign of the matroid shift and terminal-cut hypotheses. Compare the matching and hyperbolic controls with the closest papers. Record the first failed implication. |
| 31 · RED | How many local price families can one cheap pair satisfy? | Challenge the outer intersection on the expanded rows. Test the radius-one boundary and arbitrary common additions. On the same display try both size-four matching winners and a cubic tie, then change the pair. |
| 32 · CHECK | Do the proposed face counts, lift bound and scalar comparison bound hold? | Receive only the neutral statement for the assigned parent. Freeze a first test and prior exposure before any citation or broader reading. |

## Independent review

Register **BRIDGE** first and link CHECK to that local ticket. Keep BRIDGE's own replication separate from CHECK's verdict. Follow the [independent review workflow](../../../../harness/README.md#independent-review). Send only the parent identifier and the neutral statement below. Freeze the reviewer's test and prior exposure before any citation, program documents or other evidence. Keep the assignment description neutral as well.

> Write $D=n(n+1)/2$ and let $C_n$ be the convex hull of the vectors of $n$ binary singles and all their unordered pair products. Let $N$ count nonempty faces including the whole polytope. For $n\ge2$ put $t=\lfloor n/2\rfloor$ and $m=n-t$. Assess the following claims separately.
>
> 1. $N(C_n)\ge(m!)^t$.
> 2. For every nonempty real polytope $Q$ in these coordinates, every polyhedron projecting affinely onto $C_n+Q$ requires at least $t\log_2(m!)$ inequalities, allowing free equations.
> 3. Suppose a family of finite acyclic circuits of arbitrary real affine gates and binary maxima returns the scalar support of $C_n$ within a fixed finite absolute error on all real inputs. Allow biases, arbitrary depth, signed combinations, unrestricted fan-out and shared intermediate gates. If $G_n$ counts each physical binary maximum once, must $\liminf_{n\to\infty}G_n/(n^2\log_2 n)\ge1/4$?
> 4. For every integer $k\ge1$ and nonempty polytope $P$ whose vertices are binary vectors of length $k$, is $N(P)\le(k+2)^k$?

Only after freeze supply [the historical report](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. Record a verdict on each assigned part. This pin covers the report alone. The finite integer box, simultaneous outputs, matching primitives, other transfers, later BRIDGE work and attribution are outside the assignment. The nine cancellation verdicts leave these four parts open. Check any subsequent review against the same pin before issuing a duplicate.

### Subsequent reviews

Reserve the next review for a new claim exceeding the count or refuting a proposed transfer. Prioritize the finite work bound, sparse aggregate or conflict rows if a leading route depends on them. For a new local proof require a separate statement and the complete dependency list. Keep the historical finite-depth assignment distinct.

The following are optional historical checks from the cancellation spike. Use a local parent of the named family. Supply a self-contained statement before freeze, with no proof hints. Only after freeze designate the selected file at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. Each historical pin covers **one** file. Record any cited lemma without its own verdict as a premise. For a new proof of several parts use the complete published local parent instead.

| Parent | Historical sources available separately | Scope to distinguish |
|---|---|---|
| BITS | [Thin sections](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/slices.md) and [finite work](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) | The lattice lemma, one scalar output and simultaneous copies need separate conclusions. |
| MODEL | [Old display](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/mask.md) and [one extra observation](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/count.md) | Distinguish the old cost, the exposed copy and the inequality lower bound. The sharper constant has additional dependencies. |
| COVER | [Conflict rows](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) | Separate the row estimate, the published graph input and the stronger preprint premise. |
| RED | [Local contacts](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) | This covers one split. The intersection deduction in this brief needs separate evidence. |

If the matching control still matters and lacks a verdict, use **BRIDGE** with the following separate statement.

> Let $A\subset\mathbb R^4$ be the convex hull of the two perfect matching incidence vectors of $K_{2,2}$. Does a family of rational polytopes $H_p$ in the same coordinates exist for integers $p\ge1$ satisfying both requirements below? First, $H_p$ and $A+H_p$ admit rational lifts of polynomial encoding length in $p$ with at most $2p+2$ and $2p+4$ inequalities respectively, with equations free. Second, for either support, every family of acyclic networks of real signed affine gates and finite maxima with polynomial comparison budget in $p$ needs depth $\Omega(p/\log(2p))$ to achieve absolute error at most one on all integer prices of infinity norm at most $3(2^p+1)$. Depth is the largest number of maxima on a path from inputs or constants. Charge $\binom{s}{2}$ per physical maximum of $s$ slots. Allow arbitrary reuse, including between outputs when approximating both supports to this accuracy.

After freeze supply only [the registered historical file](../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. Check lift costs and the two output claims separately. The verdict covers only that file. A circuit returning only the difference falls outside this test.

For the finite integer question, use **BITS** as the local parent and only the following statement if the claim still needs independent review.

> Let $C_n$ be the convex hull of the vectors of $n$ binary singles and their unordered pair products. Write $h$ for its support function. Take $G(w)=\max_{z\in Z}(c(z)+v(z)\cdot w)$ for affine $c,v$ on one polyhedron $Z$ with $b$ inequalities and free equations. Assume finite attained values on the tested inputs. Let $f$ be any acyclic network of real affine gates and finite maxima, with signed reuse, maximum depth $d$ counting maxima from inputs or constants, and integer comparison budget $B\ge1$ counting $\binom{s}{2}$ per maximum of $s$ slots. Set $K=4B+1$, $J=1+16(n+1)^2(nK)^2$, $T=16(n^2+1)(2+4n+2n^2)4^n$ and $m=n-d\lceil\log_2(4nB+1)\rceil$. For integers $n,m\ge1$, does $\lvert h(w)-G(w)+f(w)\rvert\le1$ on all integral $w$ with $\lVert w\rVert_\infty\le3TJ^d$ imply $b+2\ge(3/2)^m$?

After that freeze use the [registered integer proof](../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. Keep the [optimizer cover](../../CONTROL.md#a-cover-by-optimizing-faces) available under COVER for a separate check when a transfer depends on it. Give any new transfer across models first priority thereafter. Require a fresh freeze and immutable pin per claim. Record exposure to previous reviews. RED, CROSS and PRIOR cannot supply an independent verdict.

## Use the window deliberately

| Elapsed time | Supervisor decision | Evidence to protect |
|---|---|---|
| 0–3 hours | Register BRIDGE first. CHECK receives only its neutral statement. WALL and REUSE test the same gates across restrictions. SLACK and COVER confront RED's outer control. MODEL and BITS check the two new transfers. | By hour one identify the closest theorem per line, its exact cost model and the first missing implication. By hour three select the two or three attempts with the strongest scaling after redesign. Preserve proof defects and decisive counterexamples. |
| 3–8 hours | Concentrate most available research effort on those attempts and independent challenges to them. Keep existing protected work. Retain a geometry route if it forces a priced operation on the same response. | At hour six narrow new follow-ups to at most two approaches. At hour eight require a bound as a function of $D$, an explicit bottleneck lemma and a counterexample to the obvious shortcut. Preserve model distinctions. |
| 8–13 hours | Pursue the strongest bounds on all objectives. Challenge ties, a designer choosing both terms anew, changed projections, unrestricted fan-out and an arbitrary common addition. Give the best new claim a separate review before admission closes. | Record any diverging gain even if it misses the stretch target. If the breakthrough fails, state the precise class excluded, the surviving example and the first step requiring a new idea. |
| 13–16 hours | Close admissions. Existing owners finish proofs and already claimed reviews. At soft review follow the harness closeout procedure. | Publish the strongest statement per model, its proof dependencies, independent coverage, prior work and first remaining gap. No automatic renewal. |

Use **[Geometry]** for supervisor updates. At each hourly review give the strongest change, nearest publication, actual difference from it and next decisive test. Report workload separately. Follow the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md) for protected work and early closeout.

## Keep discoveries searchable

For every useful paper, including leads outside this sprint, search the [local index](../../../../graph/knowledge/README.md) first. Record the source ID, edition, reason to retain it and coverage. Use the [shared literature queue](../../../../harness/README.md) during an authorized run for missing arXiv pages and citation records. The supervisor checks queue status and verifies a distinctive passage after indexing. Route other public texts and repository revisions through the appropriate reading or library importer. Check the host before using a numeric identifier. Preserve unresolved requests at closeout. A lead can be worth indexing even if it is irrelevant to the open proof.

## Reasons to continue or stop

A follow-up should identify the asymptotic bound it would imply or the class of arguments a counterexample would eliminate. For a geometric or interface claim, specify the priced operation that every competing representation must perform. A fixed graph, individual term, prescribed witness or unfolded formula can supply a useful control. To extend its scope, identify and test the missing transfer. Recommend early closeout when every remaining line repeats a known implication or has lost its proposed transfer without a distinct next test.
