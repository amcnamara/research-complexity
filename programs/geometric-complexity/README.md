# Geometry and Topology of Computation

**What information survives when an efficient computation can add a complicated geometric object and then subtract its entire contribution?**

[State](STATE.md) · [Decision and controls](CONTROL.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Literature](LITERATURE.md) · [Search record](SEARCH.md) · [Opening sprint](sprints/cost-of-cancellation/SPRINT.md)

## One mathematical target

Take every subset of $n$ labels. Record its membership bits and every pairwise product. Their convex hull is the correlation polytope $C_n$. Maximizing a linear score on it includes finding a largest clique. A single linear program with extra variables needs exponentially many inequalities to represent this polytope. **Can two efficiently constructed linear programs do it by subtraction?**

For the same $n$, both feasible sets must work for every objective. In geometric terms we want $C_n+Q_n=R_n$ under Minkowski addition. A compact description of the second summand can hide a huge number of different optimizing faces. Two December manuscripts [V3 and V4](LITERATURE.md#virtual-formulations) connect this freedom to general polynomial-time computation. The [exact implication](CONTROL.md) distinguishes uniform construction from mere existence and records which directions rely on preprints. The equivalence itself is prior art.

## Why topology belongs here

The [PPAD closeout](../ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-131748-closeout.md) showed how much information can disappear when local contributions cancel. A grid and a smaller graph can even disagree about the majority. Here the candidates for cancellation are entire support functions. Fixing one direction at a time loses the requirement that **one pair** answer them all.

The program asks whether local optimizing faces fit together globally at low cost. Follow these faces around loops, measure the cost of filling a specified boundary, or simplify a complex while retaining all boundary responses. Each approach needs a theorem pricing an operation available to a general solver. [Two controls](CONTROL.md#controls-for-the-first-review) show both the potential and the limitation of a first attempt. This program concerns Boolean computation, polyhedra and topology. Its title does not refer specifically to the orbit-closure approach in algebraic complexity.

The [GLₙ comparison](GLN.md) turns one idea from the new Lean release into a finite test. Two systems can agree on the spectrum of every individual loop yet disagree about whether one choice works around all loops.

The [three-hour spike](sprints/marked-covers/SPRINT.md) uses [five-sheeted covers](PROBES.md) to encode every pairwise score at once. It asks for a single hyperbolic space and a transfer of the earlier planted-cover problem. The [second literature review](SECOND-LOOK.md) adds sparse tests, affine containment certificates and the limits of circuit bounds for formal boundary data. Neither sprint depends on completion of the other.

The [second spike](sprints/cancellation-boundary/SPRINT.md) asks what changes when a score can use a third interaction per bit. Its [opening experiment](sprints/cancellation-boundary/EXPERIMENT.md) compares matching and correlation on the same marked space. The [final review](sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) separates the confirmed optimization transition and depth tests from the candidate bound on shared computation after cancellation. A common addition can make both supplied terms deep while leaving a difference that needs one maximum.

## What would count

1. A uniform construction or obstruction for the fixed family, with all integer input lengths accounted for.
2. A new necessary condition for **every** cheap pair that distinguishes an explicit hard family from efficient matching or odd cuts. A quantitative simulation in the other direction also counts.
3. A sharp counterexample that kills a proposed transfer and identifies the missing hypothesis. Keep the counterexample even if the technique is retired.

The [16-hour design](sprints/cost-of-cancellation/SPRINT.md) has 32 research positions and one supervisor. It creates no roster, clock or run. The [project objective](../../GOAL.md) governs both directions.
