# A scalar value need not select a common lift witness

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Candidate · 30 December 2026

**Decision.** Reject the implication from polynomial scalar work to one joint maximum for translation witnesses. For a prescribed lift even a one-gate matching value can coexist with arbitrarily many necessary joint features. After arbitrary polynomial redesign the negative conclusion for perfect matching uses **V3** for polynomial scalar size. The section bound itself is independent of V3.

| What must be returned | Cost and quantifiers |
|---|---|
| [Earlier matching transfer](controls.md#first-test-on-the-earlier-matching-graph) | Either direction, arbitrary separate preprocessing, total error below $1/2$. A free list of $L$ whole-vector rules with one binary maximum each still needs $`(2L)^2 3^n\ge4^n`$. Even one arbitrary joint real per rule leaves an exponential list. |
| [Repeated matching switches](controls.md#a-sharp-control-using-independent-matching-components) | The value uses $k$ maxima. The designated lift requires $k\ell$ joint scalars in one rule. With $\ell=6k+2$ the exact minimum number of rules with one arbitrary joint scalar each is $`2^k`$ on endpoints, even with free guards and projected error below $1/2$. The product redesign has zero joint cost. |
| [Any polynomial positive lift](prices.md) | For correlation or complete perfect matching, some rectangle in any polynomial rectangular partition needs $\Omega(n/\log n)$ joint directions at fixed total error. One near-optimal negative point per price and rectangle suffices for the test. No negative size bound is needed. |
| [Every signed graph](prices.md#what-a-scalar-graph-does-imply) | For $G$ physical binary maxima and target dimension $d$, some exact pair with $2G$ inequalities per lift admits a table with at most $G-d$ arbitrary joint directions. This does not bound the work to compute their values. Even identical tie decisions on both lifts can select a spurious slope. |

The [new step](span.md) restricts dual multipliers to the span of the mixed differences of the **chosen lifted vectors**. This can be much smaller than the lift dimension. The exact argument counts projection-cone rays. At positive error, nets on all supports give a uniform shift of $11\epsilon$ before accounting for a near-optimal summand. [Repeated prices](prices.md) then tolerate growing errors at unit coefficient norm. The priced operation is an affine readout with fixed output directions for all joint features. An unrestricted joint vector decoder can hide the entire answer.

**First missing implication.** The comparison for arbitrary lifts tests every column, including vertices that lose the row. A scalar graph can avoid supplying those witnesses. At a tie one common perturbation realizes each exposed target vertex, while unrelated choices can subtract to a point outside the target. Winner-only requirements and freely guarded nonrectangular pieces are outside the general lower bound. The supplied example tests even a family of full ties. No superlinear improvement over counting physical gates follows.

**Proposed next decision.** Test a partition indexed by a common comparison record on the *winning pairs only*. A useful transfer would bound its cost for every graph and still exclude a polynomial budget on the target. Challenge it first with the two-gate false slope and the product redesign. If it implicitly requires every translated loser or a constant number of joint channels for polynomial scalar graphs, the matching comparison already defeats that step under V3.

## Provenance and checks

The earlier sign and grouped-label arguments are credited at the relevant steps. Their [closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) and the [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md), read at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`, supply no verdict on these results. [The sprint comparison](../../../../PRIOR-ART.md) distinguishes scalar evaluations from paired choices. The exact cone count, the McCormick inequalities, the slack lower bounds and the scalar-to-pair size scale are prior mathematics. The registry [V1, V3 and C1](../../../../../../LITERATURE.md) gives the model and edition context. Only the claim of polynomial matching circuits here imports V3, an unaudited preprint of 13 December 2026. The fixed-shift ingredients are [Braun et al., v3, 16 May 2014](https://arxiv.org/abs/1204.0957v3) and [Braun–Pokutta, v6, 5 August 2015](https://arxiv.org/abs/1403.6710v6), using the stated published results without auditing their proofs.

[Hertrich–Loho, v4, Theorem 3.9](https://arxiv.org/pdf/2411.03006v4#page=11) bounds monotone or input-convex scalar approximation on nonnegative scores. [Sinha, v1, equation (3.1) and Theorem 3.3](https://arxiv.org/pdf/1711.10145v1#page=11) treats a restricted odd-set slack matrix. The argument here uses all odd sets on a smaller complete graph, arbitrary signed readouts and additive error on supplied witnesses. The shift comparison in [Braun et al., Section 1.2](https://arxiv.org/pdf/1204.0957v3#page=4) cites stronger growing-shift results. The amplified tests use only fixed shifts.

Local retrieval used the programs and historical indexes, semantic and academic searches on separate features, affine policies, containment, projection cones, shifted disjointness, matching approximation and bilinear envelopes. Checked preprint and publication citation neighborhoods where indexed, including `1307.3543`, `1204.0957`, `1903.05214`, `1403.6710`, `1711.10145`, `1311.2369`, `1702.04813` and `2411.03006`, and the preprint `2612.21167`. [Coverage](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) includes arXiv 316 updated through 29 December 2026, S2AG CS v2 of 10 November 2026, July 2026 Crossref links and selective live updates. Many earlier references and non-CS endpoints are missing. Some DOI searches had no exact match. Primary texts were checked at the linked versions. The shared queue received PDF requests for `1702.04813` and `1403.6710`, both pending at drafting. Edition differences, later corrections and priority remain open.

[Shift.lean](Shift.lean) checks the nonnegative split, slack identity with budget and remaining coordinate factors under the stated numerical premises. Lean 4.19.0 with zero trust reported only `propext`, `Classical.choice` and `Quot.sound` for each. The cone representation, nets, matching tests, geometry, imported ranks and scalar conversion remain hand arguments. No independent review is claimed.

[Finite replay](test_joint.py) checks 512 local gaps and 2,728 historical paths, 729 matching prices including 665 ties and 16,640 incompatible pairs, 228 fractional sign cases, 682 mixed sign vectors, 3,840 chart outputs, 108 shifted cells, three boundary-net failures, 1,300 replicated correlation cells, 506 repeated odd-set cells and 81 signed triangular prices. It uses exact arithmetic. It does not certify the asymptotic estimates.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature
python3 -B "$t/test_joint.py"
node graph/github_math.cjs "$t"/*.md
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Shift.lean")
```
