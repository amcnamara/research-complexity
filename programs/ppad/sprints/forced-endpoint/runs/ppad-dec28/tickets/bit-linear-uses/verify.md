# Handback for the locality comparison

**Candidate.** A uniform rewrite achieves linear vertex width, binary output tables and at most three total named reads of each vertex bit across both lists. It preserves the zero source, all directions and every old label by a fixed coordinate selection. On the whole cube the only additions to a directed subdivision are isolates and one loop. If each printed bit has to be a literal or a constant even for variable wiring, the same read cap and readable answer labels already require $`\Omega(m\log m)`$ vertex bits. These statements address [local](../../../../../../OBLIGATIONS.md) under the [explicit conventions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`.

| Requirement | What is proved |
|---|---|
| Instance and quantifiers | Every source-valid pair of arity at most two, including mixed inputs, all components, deterministic and exact. The entire print is available before rewriting. |
| Vertex width | $M=O(m)$ for the rewrite. The injection of all words itself requires $`M\ge m`$. |
| Labels | First $m$ bits of the embedded word give the original word. Every nonzero answer has exactly one lift, with the same endpoint orientation and first bit. |
| Physical uses | $2M$ rows, at most two arguments each, at most three mentions per vertex bit jointly, at most $3M$ actual names and $8M$ truth entries. |
| Input print | $`O(m\log(m+1))`$ output bits including addresses. Each old truth bit occurs as a literal at most $20Q$ times for a bounded slot count $Q$. Placement depends on the old wiring. |
| Length | Each edge becomes $`(J+1)Q=O(\log(m+1))`$ edges. Length alone certifies none of the width, label or read bounds. There is no crossing normalization. |

## Reason for the change

Before comparisons I recorded the expectation that a branching copy tree could distribute a heavily used bit with linear work and reverse checks. I had written the earlier three-use construction and the follow-ups on excess uses and simultaneous rows. This is an extension by the same researcher. The adverse case was one input read everywhere, with a spare inconsistent step that could retain only one neighbour. The alternative was paying for a full history at every depth. Both problems occur in natural attempts.

* The [larger subdivision](../bit-occurrence/proof.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc` stores a full trace at every level slot. The explicit fan-out tree for the incoming flag alone has logarithmic depth because it supplies linearly many terminals. Even counting just the full input layers costs $`\Omega(m\log m)`$ in that layout.
* The [shared traces](../bit-agreement/traces.md) at `b0788d5989d3f34732c4eefdc782c913de70b683` and [linear endpoint bijection](../bit-agreement/two.md) at `20455b8deee95d020e8090c304735c0fcf5ca77c` give linear width at binary locality. The activity bits there feed many inactive-data tests. Its dedicated source has an extra launch edge to the ordinary source hub. Applying the larger subdivision to the printed pair would reintroduce logarithmically many full layers. It would also subdivide the existing blank loop into a detached cycle and introduce another blank loop. That exceeds the allowance here, even if the launch edge is absorbed in the first path.
* The [first step](interface.md) instead takes the shared registers before the final encoding, balances the clock copies against adjacent demands, and supplies many separate incoming indicators. The sum of the copy counts stays linear. It also masks truth parameters at zero. The [second step](compiler.md) needs only constantly many slots for the resulting bounded-depth, bounded-fan-out rules. The zero source uses its own central slot. Each failure gets a separate directed guard even when its trace is inactive. This gives a genuine graph embedding including old isolates.
* The [projection obstruction](names.md) uses independent unary addresses recovered from a set of blue labels. Deleting a field of minimum private demand improves the preliminary prediction based on sampling fields. A given name can appear only three times on every input. This bounds the number of independent variables available in the projected addresses, even with unrestricted literal repetitions. The earlier [variable-wiring obstruction](../bit-linear-subdivision/result.md) at `dd920eac518286780f7b67a218f8b4541a422786` uses a crossing requirement for its single-copy bound. Here the new hypothesis is a bound on physical uses, and the proof needs no stretch or crossing condition.

## Verification

[The synthetic checks](tests.md) distinguish inner words from actual printed coordinates. They count every row in two complete layouts and check both incidences on selected words. Removing the fourth family of guards creates a blue sink on an input whose only answer was red. Every one-bit corruption of a specified inner middle state failed on four controls. These checks leave the universal argument to the proof.

The following commands use the checkout's pinned Lean 4.19.0. From the repository root run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-uses
python3 -B "$ticket/fixtures.py"
python3 -B "$ticket/replay.py"
node graph/github_math.cjs "$ticket"/*.md
(cd lean && for file in "../$ticket"/*.lean; do lean "$file" || exit 1; done)
```

* [Clock.lean](Clock.lean) proves the two scan bounds, neighbouring ratios, shifts and prefix characterization. The demand and parse proofs use `propext` and `Quot.sound`. The others also use `Classical.choice`.
* [Links.lean](Links.lean) starts from the six link types **after** trace and marker exactness. It proves both port characterizations and the endpoint equivalence from inverse laws on valid ports, including the join with validity checked only at its forward input. It also proves the spare endpoint assertion under a failed reverse seed with the forward test passed. The latter uses `propext` and `Quot.sound`, the other results also `Classical.choice`.
* [Names.lean](Names.lean) proves the deletion budget from the integer inequalities with `propext` and `Quot.sound`.

The full construction, its compilation to those link types, the proof of the inverse laws from the two-register table, and the label-family and field arguments are by hand. The finite checks share the construction's conventions. There is no independent verdict here.

## Comparison and limits

* [Rubinstein, v2, Theorem 5.2, p. 22](https://arxiv.org/pdf/1606.04550v2#page=22) uses binary copy trees and two sets of computation traces in a linear reduction to LocalEndOfALine. That target has a separate membership condition. A bound on gate fan-out within one trace does not by itself bound joint uses across all printed rows.
* [Liao, Sotiraki and Zampetakis, v1, Section 3.2, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) treat exact search at a fixed constant locality. Local validity can be imposed through a fixed point. That theorem does not specify the three-use, labelled subdivision here.
* [Yoon-Jong Lee, v1.0.0, 16 December 2026, Lemmas 3.1, 3.3, 3.4 and Theorem 4.1(1b), pp. 9–12](https://zenodo.org/records/25293698/files/Main.pdf#page=9) supplies the binary-local endpoint bijection and the shifted slot and guard methods underlying both earlier comparisons. In the printed pipeline a full trace at each wire step and many checks using one activity bit exceed the two budgets studied here. I used the primary text indexed under DOI `10.5281/zenodo.25293698`, including page `77bb434b5b663ac9c9f7a725:11`. The live PDF fetch failed. I did not check the external formalization.
* [Bollig and Wegener, TR95-042](https://eccc.weizmann.ac.il/eccc-reports/1995/TR95-042/index.html) and the [journal abstract on read-once projections](https://www.sciencedirect.com/science/article/pii/S0890540198927109) concern Boolean function reductions and decision diagrams. The distinction here is between arbitrary repetitions of old print variables and simultaneous limits on **values of address fields**. I used the abstract comparison only. The full report download was unavailable.

I compared program and academic index results on shared traces, local exact endpoints, occurrence, labels, subdivision and projections. I checked citations and references under the arXiv identifiers above, the [FOCS](https://doi.org/10.1109/FOCS.2016.35) and [ACM](https://doi.org/10.1145/3055589.3055596) identifiers for Rubinstein, the December preprint identifiers and [conference](https://doi.org/10.1007/3-540-60922-9_40) and [journal](https://doi.org/10.1006/inco.1998.2710) identifiers for related projection work. The local snapshot reports S2AG CS v2 dated 2026-11-10, citing years from 2020 and abstracts from 2018, arXiv release 316 with updates through 2026-12-25 and Crossref to arXiv 2026-07. The two research indexes have different coverage. The FOCS identifier did not resolve in S2AG. Recent postings postdate the citation snapshot. Indexed abstracts, edition matches and the public search are incomplete. No novelty claim or external theorem assumption is needed for the proofs.

**Decision.** The structural comparison at three uses can retain linear width when the printer computes its routing. A lower bound on a separator would still need a reason it must retain these labels or expose such a representation. The projection family is blue throughout, so colour alone discards the distinction. A distinct follow-up within this scope is whether a literal projection on variable wiring matches the vertex lower bound with $`O(m\log m)`$ while keeping the physical cap and label embedding. A first test would be parallel lookup of the independently addressed bits in [the matching family](names.md), charging the lookup wiring and all auxiliary labels. The present rewrite uses computed routing, leaving that upper bound open.
