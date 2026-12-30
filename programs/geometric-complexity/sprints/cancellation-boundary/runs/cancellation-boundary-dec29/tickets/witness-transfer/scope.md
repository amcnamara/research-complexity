# Which witness transfers survive redesign?

RED · [Redesign](../../../../../../OBLIGATIONS.md) · Candidate results · 30 December 2026

**Decision for BRIDGE.** A short program converting either matching representation into the other does not justify a cheap family of common affine translation rules. Test the conversion after substituting **every** translated vertex. A common cover where those rules are affine suffices, with the [priced overhead](groups.md#resources-and-transfer-decision). Without that extra step the following matching counterexample applies.

## What changes mathematically

Use $m=4n$ independent triples on the [specified face](../redesign-control/result.md#a-face-with-independent-exits). The two observations have the same perfect matching graph and all the same maximizing labels at every signed objective, including zero. Only the switch dictionary changes. The earlier [RED candidate](../redesign-control/scope.md) at `50b02167bf015a294ce7e9576c52c88058311f53` separated the costs of the receiving lifts. It did not price changing between them.

| Demand | Finding on this control |
|---|---|
| A relation mapping onto both lifts | A [synchronized flow](squares.md#matching-upper-bounds-with-reuse) with $O(m)$ arcs retains every joint label sequence. |
| A rule in either direction on supplied witnesses | Exact conversion uses $`\Theta(m)`$ binary minima with affine wiring. A list of whole-vector affine formulas needs $`2^{\Theta(m)}`$ entries at each fixed total absolute output error below $1/2$. At $1/2$ one formula suffices. [Proof](squares.md) |
| Arbitrary nonlinear features of each argument separately | [The sign test](separate.md) still forces $`L^2 3^n\ge4^n`$ for $L$ joint formulas, even with free guards. Common additions preserve this under the stated support or separate-label conditions. |
| A single affine conversion | For complete deterministic path controls, exactly [prefix-state refinement](splice.md#deterministic-path-presentations) suffices and is necessary for path preservation. The synchronized network maps affinely onto each endpoint. Each reverse section is expensive in pieces. |
| Simultaneous affine rules on common lifted domains | With no added blocks, [the best intermediate lift](groups.md) with affine readouts to both endpoints costs order $`m+2^{m-k}`$ per largest group when $k$ bits may select the group, at fixed error below $1/2$. The actual R2 condition has $k=0$. Adding the same block copies can collapse the cost through exchange. The depth sum prices every placement. |

**First unsupported step.** A free joint lift choice can encode the answer. A min circuit can make different choices for different vertices on the same column. Counting the resulting logical pieces as separately printed gates would contradict the exact linear conversion. Conversely counting the circuit as one common affine chart would contradict the sign table. No conclusion follows about arbitrary lifts with only the summed observation, or about competing row pairs on the unrestricted three-port hull.

**Next adverse test.** For a proposed transfer require the branch predicates after substitution to have a common cover. Try exchanging the added copy of $P$ while insisting on the original tied labels separately. For independent review, test the stacked depth signs in the presence of added copies and the routing after the first free active bit on fractional flows. These are the main unformalized steps.

## Attribution and verification

The [R2 starting point](../../../../../../SECOND-LOOK.md) and [paired probes](../../../../../../PROBES.md) are pinned at `e2d86019319622f0f8f2edfc7eb2894c1a0682f3`. The linked notes identify the section, automaton and adjustable-policy precedents. The scalar splice theorem belongs to Çela and coauthors. The spectral estimate is Forster's. Only the optional improved sign exponent uses Ambainis's Theorem 1 as an external preprint premise. The [supervisor's edge-price rank comparison](../../reports/2026-12-29-185116-edge-prices.md) at `e0f525851b3d3e122363a452c917007d5ad25067` concerns how objectives are supplied. The present bounds count witness conversion and shared domains.

Search covered program and historical records, semantic and [academic indexes](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution), with terms including shared witnesses, affine sections, common refinements, adjustable policies, state quotients, path readings, radial position and repeated sign tests. The arXiv 316 supplement ran through 29 December 2026. S2AG CS v2 from 10 November 2026 filters both endpoints and starts citing papers in 2020. Crossref links use July 2026 data. Compared preprints and published identifiers where available, including both editions of the symmetry paper and `arXiv:2303.00569` with its journal version. OpenAlex supplied selected incoming lists only. The Forster journal PDF was inaccessible in this check, so the spectral statement was checked against the cited later text and proved in the note. Corrections, unmatched citations, later editions and priority remain open.

All four notes are author arguments. [Transfer.lean](Transfer.lean) verifies only the separate-feature counting theorem and its supporting lemmas. Use the [pinned Lean invocation](separate.md#verification). Replay the finite controls from the repository root.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer
for name in squares couple separate splice groups positions; do python3 -B "$d/$name.py" || exit 1; done
node graph/github_math.cjs "$d"/*.md
```

Counts and the tested ranges appear with the proofs. Independent review is outstanding.
