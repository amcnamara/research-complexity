# Extensional tests at the last available gate

**Candidate for [uniform](../../../../../../OBLIGATIONS.md).** With a jointly printed graph and predicate, including access to the paid verification gates, the possible pairs of failure languages are **all disjoint tally $`\Sigma_2^{\mathrm P}`$ pairs** up to a common increasing polynomially bounded length map. The tests use only values of the predicate. One graph per supported length suffices and all its invalid names are known and polynomially enumerable.

Thus a universal tally $`\mathrm{NP}`$ bound for these events is equivalent to putting every tally $`\Sigma_2^{\mathrm P}`$ language in $`\mathrm{NP}`$. This conclusion does not assert a strict separation of those classes.

## The change from the earlier result

The [parent](https://github.com/amcnamara/research-complexity/blob/4128eea6056f6998d40494e911a0a90b56beac7b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-calibration/invariance.md#reprinting-a-forced-function) allowed replacing the printed predicate by a list of exceptions at **the same length**. Here even the name of the sole target exception is given. The difficulty is fitting that truth table into the remaining gates.

* [Exact threshold](gap.md). For two polynomial-time matrices on $p$ existential and $k$ universal bits, print one ordinary End-of-Line graph. The predicate can read any intermediate graph or verifier wire and has $p$ more binary gates. Test $i$ fails somewhere if and only if the matrix for $i$ has a row true on every universal input. Selecting either polarity of its target point costs exactly $p$ new gates in the positive case and $p+1$ otherwise.
* [Why arbitrary gate reuse still obeys the bound](gap.md#lower-bound-against-arbitrary-suffixes). A trimmed cone has at most $p+1$ distinct external inputs. Guard comparisons in an unused block force a choice for each of $p$ columns. Two more comparisons must use the same remaining input. They force that input to ignore the data. A falsification of the selected row would then give a valid vertex indistinguishable from the exceptional word. Every successful print at the tight budget exposes a successful row.
* [Exact bit counts and clocks](length.md). Formula (3) charges gate addresses, verification, all output fields and the entire predicate. Formula (4) also prints both test readouts. One fixed polynomial clock covers recognition and all evaluations. The argument admits all fitting suffixes, including unanticipated implementations. An extra gate strictly increases the length. Padding cannot be used to infer a reply at the original length.
* [Graph implementation and separate predicate fields](scope.md). Distributing one control expression at equal total size makes both target indicators fit, for the very same graph functions. Extensionality is at a **fixed graph print**. When the whole predicate cone including every used ancestor has at most $`n+O(\log M)`$ gates on $n$ raw bits at length $M$, a separate positive result recovers a tally $`\mathrm{NP}`$ proof under polynomial-time typing. Only the external proof has to contain the list. For larger stand-alone fields without shared graph references, sparse truth-table representability remains a separate question.
* [Proof requirements and prior work](comparison.md). With the matrices supplied as data, the gate threshold is second-level complete. Merely checking a given miss is $`\mathrm{coNP}`$-complete in that model. A fixed program on unary lengths has different quantifiers. The comparison also separates proofs of existence from proofs marking a query and deterministic production.

For the disjoint tally pair, a single coordinate is good throughout each length. Choosing one consistently in polynomial time for every such menu is equivalent to polynomial separability of all the indicated pairs, hence would imply $`\mathrm E=\mathrm{NE}`$. One nonuniform bit per length trivially suffices. On the constructed graph **one uniform separator already exists** by evaluating at the known valid witness $e$. On the bounded-invalid-name domain, testing the first polynomially many names finds a valid one. No unrestricted separator lower bound, advice removal or full-pair menu is asserted.

## Verification and limits

From the repository root, with the pinned sibling math checkout, run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space
bash "$ticket/replay.sh"
python3 -B "$ticket/printed.py"
node graph/github_math.cjs "$ticket"/*.md
```

[Lean](Columns.lean) passed [the pinned replay](replay.sh) with Lean 4.19.0, trust level zero and warnings as errors. `source` and `graph` report `propext`. `row_iff` reports `Quot.sound`. `tap_count`, `sensitivity` and `extract` report `propext`, `Classical.choice` and `Quot.sound`. These establish the graph calculation, the one-block condition, the counting inequality given coverage by gate ports and the row recovery under the stated wire conditions. The classification of the actual gates into those conditions, the printing, the clock and the class implications are written arguments.

[The finite audit](printed.py) builds both graph implementations and reads the actual truth values of **all** their wires. For the lower bound it groups wires by the changes they make on one low comparison and one guard for each index in distinct blocks. It verifies the groups are disjoint and tests coverage by one member of each group, without relying on the claimed column labels. The table reports lengths in bits from the serialization and parsing checks, with $k=1$ and no uniform padding buffers beyond the two used to match the alternate implementation.

| $p$ | Raw width | Prefix gates | With $p$ new gates | With $p+1$ | With $p+1$ and both readouts |
|---:|---:|---:|---:|---:|---:|
| 1 | 15 | 346 | 7,957 | 7,979 | 200,378 |
| 2 | 23 | 785 | 19,405 | 19,431 | 1,049,464 |

At $p=1$ the audit used all $256$ matrix pairs and every one of the $`32{,}768`$ names per print. It independently recomposed both maps on four pairs. At $p=2$ it used $256$ complementary matrix pairs and $166$ names per print, including every singleton block counterexample position and both controls. There were $207$ and $146$ disjoint pairs respectively. All $`1{,}024`$ wire-coverage decisions agreed with the quantified conditions. Finite tests give no general complexity conclusion on their own. This is an author result with priority and independent review open.

**Decision.** The exact gate theorem justifies handback. A distinct next test is to require the same test replies across equivalent graph implementations as well as equivalent predicates. Can the graph be reprinted at the same length to expose a short checked replacement for every relevant set of exceptions, or can a failure encoding survive all such implementations? The distributed rewrite already breaks this example under that stronger invariance.
