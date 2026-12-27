# Scope, sources and replay

**Cost candidate.** The [one-bit proof](proof.md) and [oracle tradeoff](oracle.md) concern the listed signals. The [private-sign](signs.md) and [second-bit](two.md) results concern their image. The [decision redesign](decision.md) tests extraction of lists. None of these establishes the unrestricted decision premise in the [proof register](../../../../../../OBLIGATIONS.md). The first five evidence files delivered at `fb41cc11190a8a411968676a5741a6e71ac2cea1` are the one-bit proof, signs, second-bit theorem and the two Lean files on lines and separation.

## Attribution

* The [supervisor's construction](../../reports/2026-12-27-070944-lines.md) at `384e2760d51dc202b439488e86b91ebcd7a257c2` proposed both marked groups, the involutions, the two order comparisons and a common fixing for the gate charge. The present check uses the eligible-input version, charging three per omitted row and four per listed signal. The variant bounds, sign controls, rank test for the decision guard and matching proof for oracle answers are separate deductions here.
* [Li, *On the size of Nikodym sets in finite fields*](https://arxiv.org/abs/0803.3525v3) uses the punctured-line condition at points outside the set. The even-characteristic construction in [Saraf and Sudan, Section 3, Theorem 8, page 4](https://people.csail.mit.edu/madhu/papers/2008/kakeya-full.pdf#page=4) uses images of $`x^2+\beta x`$. The authors credit Kopparty's contribution to this case. For $`\beta=1/c`$ multiplying the image by $c$ gives exactly the coordinate image used here. We take their rescaled nonzero-parameter slices in one common space and union them. This elementary geometry should receive no novelty credit by itself. [Tao's construction](https://arxiv.org/pdf/2511.07721#page=1) concerns fixed dimension and odd prime powers, and [Chao et al.](https://arxiv.org/pdf/2612.02415#page=1) give a prime-field result and use a condition at every point. Our dimension grows, the field has characteristic two and only unmarked anchors matter.
* [Zhang v1, Sections 3, 4.4 and 5.2](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) gives the path-cut method, a theorem for a total dimension and the chunk idea. Here the varying dimension must also obey simultaneous block caps. [CHECK](../mag-check-cap/review.md) at `ea153363ac3a2d9434405ecfdfe2cf52a7269195` confirmed the Boolean cut (5) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`. That check excludes the new applications.
* For the oracle comparison, ordinary gate elimination can simplify all gates reading a fixed input, as illustrated with a modular predicate in [Golovnev, Hirsch, Knop and Kulikov, page 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=2). Equation (12) needs a single cheap background suppressing many input effects for **every** simultaneous assignment of the disconnected answers. The raw-input matching and bounded local control sets supply this requirement. The [recent work on convergent rewrites](https://arxiv.org/abs/2602.17942) and [constructive separations](https://arxiv.org/abs/2604.23958) were also screened.
* The [direct decision comparison](decision.md#direct-decision-comparison) uses [Thistlethwaite v3](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2). On 27 December 2026 both Zenodo latest-version endpoints returned the cited deposits, dated 20 and 6 December respectively. The checked PDF SHA-256 hashes are `16a6d92edea237a47eb31c4714e008c741de3417b4556b814847c7fe3c560f24` for Zhang and `b750bd3f97bd62556e0c58eca111cee9682891c34298b4001b394d56e41cf60a` for Thistlethwaite. Only the relevant statements and methods were compared. Neither preprint has been independently audited here.

The program and historical searches covered exterior selectors, sparse injection, Nikodym and Kakeya lines, and matching in gate elimination. The local history shard reported stale vectors. The academic snapshot had partial S2AG CS data through 10 November 2026, Crossref-to-arXiv links through July and arXiv metadata through 25 December. The MFCS paper resolved to a citation neighborhood. Both directions of citation lookup were incomplete for the Nikodym and Kakeya papers, including checks under the Saraf–Sudan and Tao published identifiers. The recent Zenodo items had no usable S2AG neighborhoods. The web and offline searches leave priority unresolved.

## Reproduction

From the repository root, using the installed Lean 4.19.0 and matching Mathlib build,

```sh
set -e
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-monotone
python3 -B "$dir/controls.py"
python3 -B "$dir/pins.py"
for f in Lines Cylinder Blocking; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$dir/$f.lean"
done
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

**Formal coverage.** The three Lean files compiled at trust zero with warnings treated as errors.

* [Lines.lean](Lines.lean) verifies the two-preimage lower bound in characteristic two, the union size upper bound, inclusion of the punctured line, distinctness of the parameters and preservation of the paired orbit by the swaps. The declarations `pairs`, `density`, `punctured`, `distinct` and `normalize` report only `propext`, `Classical.choice` and `Quot.sound`. `read_out` uses only `propext`. The field, binary basis, pairing and additive mask interpretation are inputs to these lemmas.
* [Cylinder.lean](Cylinder.lean) proves `separate` from sufficiency, monotonicity, the marked exterior, an accepted seed, small accepted cardinality and permutations preserving the copies and acceptance. This checks the exterior comparison and induction over every substitution subset. Its axioms are `propext`, `Classical.choice` and `Quot.sound`.
* [Blocking.lean](Blocking.lean) proves `no_return` and `all_differences_reachable` without axioms. These require a topological order, uniqueness and the earlier-use property of the matching, a differing predecessor for each differing nonsource and forcing at the specified gates. The exchange argument, component and incidence counts and simultaneous labeling are hand proofs.

The gate implementations, numerical budgets, connection to the exact decision set, graph extraction and asymptotics, probability bounds and counterexamples remain hand arguments. There is no independent verdict on this ticket.

**Finite evidence.** Both Python scripts use the standard library.

* [controls.py](controls.py) checked binary span against the union of images for all tuples in dimension three over two and four elements, and dimension four over eight elements. It checked 28, 672 and 161,280 ordered translations, with reversed spare positions. For two and four increasing bits it checked all 256 inputs of one four-block toy catalog, 768 ordered selector comparisons in each case, simultaneous endpoint constraints and reconstruction of messages given the recorded data. It also checked 36,875 grid gaps, 16,384 guard inputs and all twelve single omissions.
* [pins.py](pins.py) took all 900 normalized topologies on three data rows, one answer and three binary gates, ten selected output lists each. Another 5,000 cases varied sizes and allowed up to two formal answers. Gate signs were sampled with a fixed seed. Across the two runs, 141,322 and 10,892,868 restricted assignments were checked by whole truth tables, varying the candidate row with all formal answer settings. These counts include repeated tests across graphs. Matching a source to the later gate of $`x\lor(x\land q)`$ would incorrectly cut the other path from $x$. The earliest matching avoids this failure.

**Next discriminating test.** Check the matching charge independently with the arbitrary pins held fixed before varying a target. To extend it past $`2N`$ one would need a new way to force many rows invisible when the unmatched gates can connect every component to an output. For the two-bit question, a positive gate result must exploit how the graph chooses the face, or charge the threshold tests themselves. Equation (10) allows the messages to be built after the face is specified.
