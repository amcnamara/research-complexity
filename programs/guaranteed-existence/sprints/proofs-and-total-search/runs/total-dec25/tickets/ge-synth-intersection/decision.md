# Which intersection transfers to communication?

**Decision for the lift obligation.** Keep the communication separation as a quantitative consequence of published methods. Its proof needs additional degree information and an explicit construction for all legal outputs. Reject a cheap acyclic protocol on the unchanged dense prefix relation. Keep the integer simulation question separate. These are candidate deductions for independent review.

## What transfers

In [GKRS Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38), SoML requires acyclic directed lines with every sink correct. PPADS allows cycles. Each vertex has one fixed output. Charge log vertex count plus maximum deterministic local communication. In this convention the [contraction construction](intersection.md) gives, on each relation,
```math
1+\mathrm{SoML}^{cc}=\Theta(1+\mathrm{PLS}^{cc}+\mathrm{PPADS}^{cc}).
```
For the polylogarithmic classes the [direct construction](transfer.md) gives
```math
\mathrm{SoML}^{cc}\cap\mathrm{PPA}^{cc}\not\subseteq\mathrm{PPAD}^{cc}.
```
Thus the weaker intersection with PPADS in place of SoML also separates. On each row below all protocols see the same input partition and answer set. Write $N$ for logical bits and $L$ for total communication input bits. Costs in the third column apply to each named model.

| Relation and gadget | $L$ | Cheap protocols | Obstruction |
|---|---|---|---|
| [Grid or cube](transfer.md), equality | $`\Theta(N\log N)`$ | SoML and PPA $`O(\log^2 N)`$ | PPAD $`N^{\Omega(1)}`$ over the three-element field |
| [Dense prefix matching](prefix.md), full Index | $`\Theta(p^3)`$ | PPADS and PPA $`O(\log p)`$ | PPAD $`\gt p/3`$, also PLS and SoML $`p^{\Omega(1)}`$ |
| [Dense prefix or pyramid](matching.md), same alphabet | $`\Theta(p^3)`$ | SoML and PPA $`O(\log p)`$ | PPAD $`\gt p/3`$ |
| [Three independent blocks](scale.md), equality | $`\Theta(N\log\log N)`$ | SoML and PPA $`O(\log L)`$ | PPAD $`\Omega(L/\log L)`$ over the three-element field |

The field specifies the lower-bound witness. Both dense rows have polynomial partition size over **each fixed field eventually**, yet require more than $`2^p`$ terms over the field of order $p$. Adding the pyramid changes the relation. The [obstruction on the second row](prefix.md#a-local-embedding-for-every-incidence-order) embeds two smaller problems for every incidence order, allowing [GGKS Theorem 3.1](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=5) to apply at its actual alphabet. Dropping parity from row one or four gives the SoML versus PPA example of [de Rezende, Göös and Robere, Q4](https://arxiv.org/pdf/2202.08909v1#page=15). The associated comparator circuit converse remains outside the argument.

## Transfer test and receiving decision

[Li, Pires and Robere, ITCS 2024, Theorem 39 and Lemma 45](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) give the stronger query separation using SOPL. Their conference §7.2 stops after recalling the unary characterization in Theorem 46. A large unary proof cost alone need not supply a field degree lower bound. [Hubáček, Khaniki and Thapen, Theorems 18 and 32, proof item 5](https://doi.org/10.4230/LIPIcs.ITCS.2024.63) already use field disjunction for PPADS intersected with PPA against ternary parity. [Buss, Fleming and Impagliazzo, Lemma 12](https://doi.org/10.4230/LIPIcs.ITCS.2023.30) allow transcript coordinates for a partial monotone game. The first test here masks whole answer predicates and charges bit simulation. Simply keeping the grid fails on isolated vertices. Detouring isolates and counting the exceptional root restore the exact endpoint conditions.

The SYNTH prediction on 26 December at 04:56 UTC was that upper bounds would simulate, with either sink conventions or a missing target lower bound blocking direct transfer. Prior exposure included the query and protocol papers through [the earlier comparison](../ge-synth/status.md). The first test was [published at 05:07 UTC](https://github.com/amcnamara/research-complexity/commit/8abb5c034fb457ad626cabf64d9a27fe09d77b80) before inspecting LIFT.

LIFT had predicted at 04:23 UTC that the lower bound must charge every protocol and that wide forced clauses could dominate. At 04:44 it proposed testing parity ports and extra directed sources against simultaneous errors. It retained the original bounds at 04:49 in [its return](../../results/ge-lift.json) at `f7ab8a78912dbadd3921825716f27799f513d98a`. [Independent review](../../results/ge-check-four.json) at `66a32924df7e1305117473a3d6ec8a463bdbb74e` covers those three protocol bounds only. The successor predicted sparse bounded ports at 04:56 and [retained fixed-alphabet logarithmic versus linear costs](../ge-lift-alphabet/handoff.md) at `385decc0f0224d4d8a1fa94df4fa83d17b4a8354`, changing the graph and losing eventual ease. Both tickets closed independently.

**Receiving decision after disclosure.** As recorded in [the first hourly review](../../reports/2026-12-26-052058-hour-one.md) at `2f928da38e59c1289fb452411836b2be567077dc`, LIFT declined automatic reuse of the dense obstruction on the sparse relation. The embedding needs many copies inside the graph and room to package a polynomial alphabet. The sparse graph and its fixed alphabet supply neither guarantee. Retain the separate field test. This scope decision leaves the new proofs unverified. The next review should test the dense embedding and the all-sink composition separately.

## Implication for integer simulation

For [Göös et al., §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=9), take an exact integer identity with $s$ signed terms of width at most $w$ each fixing a violated clause. Reduce it over **any** field and split each term by its Index addresses. This gives at most $`s m^w`$ supported rank-one terms at alphabet $m$, even for binary coefficients. Thus either dense row requires $`\log_2 s+w\log_2(64p)\gt p`$ for both encodings. The cheap rational proof divides by $p$. The missing ingredient for a separation is a short binary proof together with a superpolynomial unary lower bound on the same CNF. No such comparison or general conversion follows. See [the simulation ledger](../ge-synth/conversion.md) at `30a066c64e2ea6202659cb24d140941ee52fb768`. There is no ordinary complexity class conclusion.

## Priority and verification

The constructions adapt the published query, contraction, degree and rank arguments cited at each proof. Priority of the precise quantitative statements is open. Shared public and historical searches used PPAD, PPADS, SoML, SOPL, PPA and communication lifting, including paper vectors and lexical fallback for stale sources. The S2AG CS slice of 10 November 2026 gave 42 incoming records for GKRS, 35 for Pitassi–Robere, ten each for the two ITCS 2024 intersection papers and 27 for the contraction preprint versus zero for its journal record. OpenAlex on 26 December gave 53 and 49 for the first two. July Crossref links and arXiv metadata through 25 December leave gaps, especially for [the December prefix preprint](https://arxiv.org/abs/2612.37676v1). These counts overlap. They cannot establish novelty.

All five Python checks and both Lean files replayed from [the proof revision](https://github.com/amcnamara/research-complexity/commit/70665e01efc6b4883750f64eb64cab94b116ba8e). See the individual notes for commands and bounds. Lean 4.19 at trust zero checks directed charge and the row graph given the two local relations. The degree, rank, width, protocol costs and external premises remain hand arguments or cited results. Finite checks exercise adverse inputs and do not certify the asymptotic claims.
