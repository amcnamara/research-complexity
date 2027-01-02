# The Clique–Cut Separator

[Geometry and Topology of Computation](../../README.md) · [Exact problem and test cases](MODEL.md) · [Three closeouts and source review](SOURCES.md) · [Proof register](../../OBLIGATIONS.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/clique-cut-separator/sprint.json)

**Proposed run `clique-cut-jan02`. Six hours from explicit launch.** Seven authors and one independent reviewer, plus a supervisor. Fresh roster under `geometric-complexity / clique-cut-separator`. No private board or reservation exists by virtue of this brief. Leave all earlier runs and their clocks alone.

## One decision

**Can a polynomial number of linear inequalities, with auxiliary variables, separate every genuine mixture from every provable violation on the fixed binary grid?** Either construct that separator or prove that no polynomial budget suffices. The input gives pair frequencies. The hidden distribution that generated them is unavailable. The designer can choose every coordinate and coefficient of the lift.

On $k=3r$ labels, the required inputs encode nonnegative combinations of the edge sets of cliques of size $r$. For nonnegative arrays of positive mass, normalize the edge weights to total $`\binom r2`$, call them $z$, and put $`h_i=\sum_{j\ne i}z_{ij}/(r-1)`$. Forbid the input if some set $S$ satisfies
```math
z(\delta S)\gt 2+(r-3)h(S).
```
Here $`\delta S`$ is the cut between $S$ and its complement. Also forbid every negative entry and require every encoding of zero. The region between the promises is free. Use the [exact grid, including duplicate encodings](MODEL.md#the-registered-test).

The [independent transfer](../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) makes polynomial cost here equivalent to polynomial cost for the *entire* simultaneous mixture problem $B(n)$. A superpolynomial obstruction transfers to the full cancellation price since $`B(n)\le V(C_n)`$. The [class consequence](../../CONTROL.md#the-exact-implication) requires a separate compilation theorem. Polynomial cost here would settle the mixture route while leaving arbitrary signed objectives open.

## Outcomes worth pursuing

| Decision | What the handback must establish |
|---|---|
| Resolve this route | Prove $`p(n)=n^{O(1)}`$ or disprove every such bound for the minimum separator size. State the quantifiers over sizes. A uniform algorithm giving a suitably priced separator is particularly valuable. |
| Transform the constructive regime | Give $`p(n)\le\exp((\log n)^{O(1)})`$ on the full test. This would escape the whole sequence of fixed positive powers in the exponent. Aim for polynomial first. |
| Break the lower barrier directly | A direct unrestricted $`B(n)`$ or $`V(C_n)`$ lower bound of $`\Omega(D^{3/2}/\log^c D)`$, $D=n(n+1)/2$, would also qualify. The polynomial overhead in the grid transfer cannot justify that conclusion from a comparable bound on $p$. |
| Close a method | A universal obstruction or simulation for an entire proposed approach is useful evidence. Report it separately. A change of constants, another fixed root, counting more examples, a new translation alone or confirming a historical candidate does not meet the sprint target. |

## Opening assignments

Register `cc-moment` first. Link `cc-check` with `--verifies cc-moment`. Use [the tests](MODEL.md#opening-controls) against each proposed implication. The two constructive pairs share the same output contract. The two lower investigations need no assumption about the fourth-root argument.

| Seat | Question | First decision and failure test |
|---|---|---|
| 1 · MOMENT | Can a small collection of conditional second-moment tests reach polynomial or quasipolynomial cost? | `cc-moment` · Replace the single dominating center by several local inequalities or shared conditional branches. Prove substantial residual mass gets a constant or polylogarithmic hit cap on genuine inputs. Keep a consistent surviving branch for each actual violation. Charge the entire computation across all stages, including bit lengths. Test the [marked facet](../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/cap.md). |
| 2 · RATIONAL | Can a family of rational square certificates prove all necessary cut signs from observed pairs? | `cc-rational` · Start from the pure identity in the model. Bound the degree, count and construction cost of jointly sound tests even with no common multiplier. Attack mixtures with the same pairs and different triples. Translate acceptance into a Boolean circuit or an explicit linear lift. |
| 3 · DESIGN | Can conditioning on a random clique member be compressed across all histories? | `cc-design` · Try the three-coordinate correction from [pair-marginal extension](SOURCES.md#pair-marginals-and-designs) with the weaker cut criterion. Test a polynomial library of conditional states reusable at every level. Require exact recovery of the parent pairs or a proved one-sided loss bound. Count the library and how the input selects it. |
| 4 · MARGINAL | Can pair data select a safe substitute for the hidden law in polynomial work? | `cc-marginal` · Seek an observable split into a part certified by the excess test, exposed tight pieces and a smaller residual. Control the total residual complexity under repeated splits. Attack the case of many nearly absent labels and exact zero losses. A sparse existential decomposition is already available. |
| 5 · PARABOLA | Does the prescribed partial coloring of a parabola force superpolynomial extension complexity? | `cc-parabola` · Work first with the shift optimized over all positive values. Try to obstruct one coherent lift across overlapping reflected intervals of this particular coloring. Any dimension, real coefficients and extra projected points are legal. Use the cheap entire polygon and the zero-shift identity as controls. |
| 6 · REFLECT | Can a single low-cost factorization pay for all directed bit disagreements simultaneously? | `cc-reflect` · Use the [shift-independent formulation](MODEL.md#pay-for-one-common-decrease). Seek a recursive factorization of the actual cut or prove a superpolynomial tradeoff against the nonnegative remainder. Test changes of scale and arbitrary alternative products. Compare both outcomes on PARABOLA's exact strings. |
| 7 · ADVERSARY | Which proposed certificate loses a forbidden input when its local choices are combined? | `cc-adversary` · Attack the strongest full-grid construction with a sequence of exact pairs straddling a tie. In parallel with the lower pair test whether a tiny common shift defeats a proposed transfer of the matching bound. Preserve either a general obstruction or the first uncharged operation with an explicit witness. |
| 8 · CHECK | Does the stated simultaneous upper bound hold for the full direct price? | `cc-check` · One statement-only review at a time under the [independent workflow](../../../../harness/README.md#independent-review). Judge the supplied statement separately from attribution and further claims. |

## First independent review

Before the freeze give the reviewer **only** the neutral question above and the following statement, using inline math. No parent, route, proposed counterexample, links, status, other assignments or prior result. The reviewer records previous exposure and an independent falsification test first.

> Let $`r=\lfloor n/12\rfloor\ge3`$ and $k=3r$. Write $p(w)$ for the $n$ bits and their distinct pair products. For $w$ with first two bits $s,t$ and next $k$ bits $x$, define the linear score $u_A$ on these coordinates by $`-u_A(p(w))=t(1-s)+(s-t)\sum_{i\in A}x_i+\sum_{i\lt j,\,i,j\in A}x_i x_j`$ for every $r$-subset $A$ of the $k$ labels. Let $u$ range over every convex combination of these scores. For any nonempty polytope $Q$ in the score space's dual, let $`S_{u,(w,v)}=-u(p(w))+h_Q(u)-u(v)`$ on every word and every vertex $v$ of $Q$. Count inequalities in an arbitrary real lift with equations free, affine projection and possibly unbounded fibers. Count nonnegative rank as the number of nonnegative products of a function of $u$ and a function of $(w,v)$ exact on this whole table. Is $`\min_Q(\mathrm{xc}(Q)+\mathrm{rank}_+(S))\le\exp(O(n^{1/4}\log(n+2)))`$ for all sufficiently large $n$?

After freeze give only revision `d96e29b52e1a715b8189caa67121f0ccb9baf156` and [the registered historical file](../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/centers.md) for `--source`. Use the checked grid implication at this revision if sufficient. Record the revision and hashes of any additional supporting files actually used. A one-file pin covers that file alone. Exclude the separate signed-payment estimate and any new MOMENT claim.

After handback and readiness, prioritize any decision on the complete test. Otherwise link a fresh review to `cc-parabola` for the historical [fixed-scale rank-three comparison](../tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-parabola.md) at `2c97e9081444a2b8d20db1fb2552dd55402dad00`. Ask separately about the optimized comparison and the claimed uniform scale. Freeze again before disclosure. New claims need their own published parent and pin.

## Six-hour allocation

| Elapsed time | Decision |
|---|---|
| Launch | Verify the eight owner checkpoints, protect CHECK, record each proof obligation and adverse case. Replay `python3 -B programs/geometric-complexity/sprints/clique-cut-separator/controls.py`. |
| Hours 0–2 | Protect the original arguments through hour four unless settled or invalidated. At hour two identify which steps can be paid for by a single separator. Redirect only settled work to the most consequential unresolved step. |
| Hours 2–4 | Test both constructive pairs on the same boundary examples. The lower pair has to tolerate optimization of the common shift. At hour four select one strongest complete argument and its strongest opponent. Retain a genuinely independent competing approach while viable. |
| Hours 4–5 | Seek the full transfer, publish adverse cases and arrange the strongest eligible independent review. Stop admitting new claims and reassignments at hour five. |
| Hours 5–6 | Existing owners finish. At hour six return the best proved cost, scope of each review, decisive counterexample, comparison with prior work and first missing implication. No automatic renewal. |

Follow the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md) and [workflow](../../../../harness/README.md) for recovery, regular staffing and hourly reviews, publication and coordinator notifications. Prioritize a short Lean proof of a step the live argument needs. Count distinct physical work, include coefficient and generation costs when claiming uniformity, and record attribution and verification separately. Do not manufacture extra follow-ups to fill idle seats.
