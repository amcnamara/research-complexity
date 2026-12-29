# Failure at an exact length under graph and predicate invariance

**Candidate answer for [uniform](../../../../../../OBLIGATIONS.md).** Yes, failure still realizes every disjoint tally $`\Sigma_2^{\mathrm P}`$ pair up to common polynomial padding. In the [shared binary layout](length.md#charging-the-full-print), fix the two polynomial-time tests once for the language pair. At each bit length their replies agree across all prints computing the same labelled maps $S,P$ and the same predicate $C$ on every raw word. This includes mixed instances. Every eligible predicate print is allowed. One test works throughout each length, and which test works may depend on length.

The domain is ordinary End-of-Line with $`P(0)=0\ne S(0)`$, forward failures including at zero, and reverse failures away from zero. It includes simultaneous failures. Use at most $`(M+2)^3`$ invalid names at length $M$. The construction uses a forward failure at zero. Transferring the statement to the stricter endpoint graph with a reciprocal source, or to different bit encodings, would require a further argument about exact lengths and accessible gates.

## Evidence

1. In the [previous graph](https://github.com/amcnamara/research-complexity/blob/39fac30d14077b94d3ae469ddd1ef2e3f7d6e532/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space/scope.md#a-one-line-change-in-the-graph-implementation) the equal-size distributed rewrite makes both orientations' singleton predicates fit unconditionally. Applying the previous response rule there would violate the menu assumption. The [positive criterion](comparison.md#a-positive-criterion-and-its-failure-in-the-new-graph) gives polynomial calibration on that generated family if these are the only possible exceptional functions.
2. In [the new graph](outputs.md) every gate, including the actual verifier, computes a distinct required map output. Extra tag bits distinguish the gate functions while vanishing at the words used to force a choice of columns. Inverse checks leave exactly $2(1+tp)$ invalid names for $p$ row bits and $t=p+2$ blocks. All are known. The two tests compare the given predicate on that list with its value at one known valid name. Only a singleton or its complement can make a prediction miss.
3. [Exact cost](outputs.md#exact-predicate-cost) is $p$ additional binary gates for side $i$ if some row satisfies its matrix on every challenge, and $p+1$ otherwise. Any fitting $p$-gate implementation of either polarity reveals a good row. It must tap one column per index. The one remaining tap must distinguish both a change of side and a change of control.
4. [The length calculation](length.md) charges header changes, all references, arbitrary gate sharing and a complete graph plus predicate. At the supported length the output count and header arithmetic force a minimum prefix and exactly $p$ new gates. A [polynomial-time check of gate identities](recognition.md) recognizes every equivalent graph implementation so the programs can use a common correct fallback on all other eligible graphs. Even [a list of graph evaluations](checking.md) chosen before seeing the candidate suffices under this gate bound. No timing information, advice or oracle for equivalence is assumed.
5. [Stronger invariance](comparison.md#stress-test-with-a-stronger-identification-of-graphs) gives an adverse control. If the maps may change as long as the valid-name relation stays fixed, remove some successor outputs and use a single freed gate to restore the shortcut. This is outside equivalence of implementations of both labelled maps.

## Consequences and limits

A general tally $`\mathrm{NP}`$ upper bound for these length events is equivalent to every tally $`\Sigma_2^{\mathrm P}`$ language being in $`\mathrm{NP}`$. Choosing a good index uniformly from unary length for every such pair of tests is equivalent to polynomial separability of all disjoint tally $`\Sigma_2^{\mathrm P}`$ pairs. It would imply $`\mathrm E=\mathrm{NE}`$. [The proof](length.md#classification-and-limits) separates existential certificates, certificates marking a failed query and deterministic production. No strict class inequality follows.

One bit of advice per length always picks a good test. A single polynomial-time machine on full descriptions is free to use neither test. In this domain direct evaluation at the first valid name works uniformly. The proof supplies no menu for arbitrary inputs of the full canonical pair, nor any necessity for an unrestricted separator to perform length-based selection. The unrestricted obligation stays open.

## Verification

From the repository root with the pinned sibling math checkout, run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-graph-invariance
bash "$ticket/replay.sh"
python3 -B "$ticket/audit.py"
node graph/github_math.cjs "$ticket"/*.md
```

[Lean](Visible.lean) passed the [pinned replay](replay.sh) with Lean 4.19.0, trust level zero and warnings as errors. The source and invalid-name calculation assumes the stated two padding inequalities. Output labelling assumes distinct functions realized by gates. Private support equality assumes a binary gate identity. The topological induction assumes coverage of false equations by the comparison set and matching named signals on that set. The axioms reported are `propext` for `source`, `Quot.sound` for `checking`, and `propext`, `Classical.choice` and `Quot.sound` for `invalid`, `exposed` and `support`. The application to the actual gates, comparison list construction, row extraction, lengths, complexity and class implications remain written arguments.

[The finite audit](audit.py) checks the hash of the [prior serializer and distributed test](https://github.com/amcnamara/research-complexity/blob/39fac30d14077b94d3ae469ddd1ef2e3f7d6e532/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space/printed.py), reruns the old two orientations at row widths one and two, and builds new gate lists at widths one and three with one challenge bit. It compares a second implementation reordering gates, swapping inputs, using NAND for the control flip and replacing three masked operands by raw inputs justified by their other operand. It recomposes the maps, tests the actual verifier and both suffix sizes, and checks tap coverage on the single-block and control comparisons directly from wire values.

| Row bits | Matrix pairs | Neither condition | Only side zero | Only side one | Both |
|---:|---:|---:|---:|---:|---:|
| 1 | 256 | 81 | 63 | 63 | 49 |
| 3 | 21 | 2 | 9 | 9 | 1 |

This covers all one-bit matrix pairs and selected three-bit pairs. The last column is a control outside the disjointness promise. For five pairs per width the larger panels also separate all wires and both reprints round-trip through the serializer. These examples use the header condition directly, without the uniform language padding envelope.

| Row bits | Raw bits | Prefix gates | Distinct wires | Sampled names | Bits at $p$ gates | Bits at $p+1$ gates |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1,300 | 2,571 | 3,873 | 1,643 | 103,293 | 103,321 |
| 3 | 12,608 | 25,131 | 37,741 | 13,145 | 1,308,379 | 1,308,415 |

These samples do not enumerate the new cubes or implement the full polynomial checking list. See [comparisons and prior exposure](comparison.md#primary-comparisons). Priority and independent review remain open.

**Decision.** The constructive proof warrants handback within the protected interval. A distinct next question is whether invariance under **all** maps with the same validity relation restores a tally $`\mathrm{NP}`$ bound at tight lengths, or a different realization survives. The one-slot adverse rewrite rules out reusing this construction unchanged. Any positive argument would have to charge the proof of eligibility as well as a faithful replacement.
