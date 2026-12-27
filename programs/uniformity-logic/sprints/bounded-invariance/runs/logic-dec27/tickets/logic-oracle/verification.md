# Oracle comparison checks

The [one-query proof](oracle.md) uses Egidy’s full second oracle. The [query length test](length.md) changes the oracle by a sparse extension and proves the access boundary there. Retain the latter as a control when a lower-bound argument limits queries by the evaluator’s largest address. To apply that lower bound to arbitrary inspectors one would need to justify the restriction. A general reduction preserving polynomial time per description and relativizing to this extension would contradict the control. The [single-change test](edits.md) instead leaves lengths unrestricted and requires a common machine across different oracles. It identifies the quantifier that a uniform compilation into ordinary tautologies would have to address.

## Replay

From the repository root run

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle
python3 -B "$d/checks.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Diagonal.lean")
node graph/github_math.cjs "$d/oracle.md" "$d/length.md" "$d/edits.md" "$d/verification.md"
```

* [Finite checks](checks.py) enumerate the padded graph and permutation fields at bounds zero, one and two. At two, the 1,024 payloads cover all 35 pairs through that bound. There are 256 invalid size fields counted with their continuations and 352 invalid permutation fields after a valid size. The checks compare the decoded set to an independent enumeration by vertex count.
* The script enumerates suffix permutations through nine vertices, checks every marker payload and flag exchange, and verifies disjoint summary addresses and the cumulative probe budget. At five vertices the first trial touches the larger column. An update avoiding only the second trial’s probes can overturn the first answer. Protecting both leaves exactly the site `10011` in the larger column for this example.
* [Lean](Diagonal.lean) checks the adaptive tree and infinite sequence argument with the [stated formal boundary](length.md#verification-and-provenance). The script tests the address and permutation conventions outside that argument. Neither check constructs the infinite oracle or audits the source paper.

## Attribution and search limits

At initial revision `f65c4dacc7d22c2024841aa15e24883c920fb073`, the [program guide](../../../../../../LITERATURE.md) already identified the hierarchy counterexample for proof systems. The program and historical graph searches used p-optimal proof systems, oracle query length, bounded invariance and sparse relativization. The earlier [path test](../../../../../../BASELINE.md) uses disjoint pairs. Consecutive comparisons in this ticket need only realize each word, with no uniform density claim.

The [Egidy preprint](https://arxiv.org/abs/2602.02294v1) is the main external premise. The indexed PDF has SHA-256 `6098a164c19b6ecd781604c8aafc110918d287c70975963351c207138325627f`. The references and citation lookups used arXiv 2602.02294, its DataCite DOI and the [Chen–Flum conference DOI](https://doi.org/10.1007/978-3-642-14162-1_27). The [author copy](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf) supplies the theorem numbers in the comparison. For the marker argument compare the [classical sparse diagonal](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=6).

Coverage on 27 December 2026 included the November 10 S2AG CS snapshot, July Crossref-to-arXiv links, and arXiv release 316 with changes through December 25. The local historical semantic vectors were stale, the paper vectors were available, and the OpenAlex citation refresh was rate limited. The broader scholar search was interrupted. Targeted publication and reference checks did not settle priority. The relative implication fails irrespective of priority. The ordinary inspector and the class question remain open.
