# What was established and checked

DECIDE · [Masking argument](cover.md) · [Matching design and CLOCK costs](attain.md) · [Width-two separation](pairs.md) · [Finite controls](controls.py)

## Proof status

The supervisor proposed excluding difficult labels, averaging over a trial set, then combining separate covers. [Equation (1)](cover.md#the-supervisors-masking-argument) verifies this suggestion with integer budgets. It closes the exponent gap after [the earlier finite bound](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#a-matching-exponent-for-one-collection-of-disjunctions) for fixed disjunctions. The matching construction [specializes the earlier evaluation pools](attain.md#finite-construction-at-specified-budgets). The other deductions here are the singleton reduction for arbitrary monotone interval reports and a width-two counterexample for exact supports. All await independent review.

The [decision obligation](../../../../../../OBLIGATIONS.md) remains open. The machine consequence in (7) assumes the per-table bit guarantee and the [previous short implementation](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#literal-bits). The finite upper bound on recoverable sparsity cannot be transferred to an unrestricted size algorithm by counting its calls. The algorithm might know the source, exploit its description or use different observations. The width-two example supplies no CLOCK algorithm. Also, [the earlier positive-certificate test](https://github.com/amcnamara/research-complexity/blob/b62eebe7c1b4bce5ae627d1ab0669d9bd1b90427/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-groups/threshold.md#observation-model) concerns probabilities of certificates on individual word incidences with shared half populations. In (11) the bits are whole labels on an exact support. A positive certificate here counts distinct label requirements, with no assertion about verification time for those requirements.

## Prior work

* [Barg and Mazumdar, section II.B, Proposition 2 and the following map](https://arxiv.org/pdf/1510.02873v2#page=5) explain the Kautz–Singleton expansion of codes and how limited column overlap gives disjunctness. The previous [record of source checks](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/checks.md#external-comparisons) covers this and the standard global counting arguments. Here the same label may rely on different collections against different competing supports.
* [Ngo, Porat and Rudra, Corollary 19](https://cse.buffalo.edu/faculty/atri/papers/coding/npr11.pdf#page=10) gives error-correcting disjunct matrices for a total error budget. [Cheraghchi and Nakos, section 3.3, Theorems 3.8–3.9](https://arxiv.org/pdf/2006.08420v2#page=11) study constructions with fast decoding for false positives and false negatives. Separating error directions is different from enforcing an independent cap on the **number** of errors in each group of positions. Here no stochastic independence is assumed.
* [Alon and Hod, Optimal Monotone Encodings, Theorem 3 and its proof](https://web.math.princeton.edu/~nalon/PDFS/moncode11.pdf#page=4) give short monotone encodings by recursively encoding elements that cannot be identified at the preceding level. Thus leaving singleton unions for general monotone encodings has a clear precedent. Their theorem does not require width two or robustness to the separate budgets here. In (11) membership in the residual set has an explicit two-label certificate within one partition. All partitions are used and one is guaranteed to have few residual labels.
* [Lee, Pedarsani and Ramchandran, SAFFRON, sections 3.2 and 4.1](https://arxiv.org/pdf/1508.04485v1#page=11) use complementary binary signatures to identify singletons. Theorem 4.2 gives a high-probability recovery guarantee. Here the signature is used only to read singleton buckets exactly after repetition. The union bound (10) gives one fixed family for every sparse support, and the residual reports and final intersection handle non-singleton buckets.

**Search coverage.** Checked the shared program and academic indexes and searched public sources under disjunct matrices, superimposed codes, separate or local error budgets, monotone encodings, bounded positive certificates and singleton group testing. Some semantic shards reported stale vectors and fell back to lexical retrieval. The [offline academic graph](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) included S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 with updates through 25 December 2026, and July 2026 Crossref-to-arXiv links. Checked both directions under the [Alon–Hod DOI](https://doi.org/10.1109/TIT.2008.2011507), [SAFFRON preprint](https://arxiv.org/abs/1508.04485) and [conference DOI](https://doi.org/10.1109/ISIT.2016.7541824), and the [Cheraghchi–Nakos preprint](https://arxiv.org/abs/2006.08420) and [conference DOI](https://doi.org/10.1109/FOCS46700.2020.00115). The S2AG lookups returned respectively 1, 44 and 31 citing records, sampling the forward links. The first two had no outgoing references in this snapshot, while the third returned 96. Compared the indicated preprint versions and manuscript directly. I did not audit every edition, reference or correction. Priority remains open.

## Verification coverage

[Cover.lean](Cover.lean) checks shrinking uncovered sets, unique-row counting, the difficult set bound, averaging, the entire simultaneous masking lemma (1), splitting errors between two inputs, and the singleton inclusion for monotone functions. [Pairs.lean](Pairs.lean) checks (11), the charge of colliding members to repeated positions, the good-map inequality from the aggregate budget, the two implications of the decoder (3), and the intersection (12). All 13 declarations checked at trust zero in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Each `#print axioms` output lists `propext`, `Classical.choice` and `Quot.sound` only. The interpretations as complete recovery problems, the asymptotic comparisons, parameter choices, signature detection, the probabilistic existence argument (10), and CLOCK application are hand proofs. [The previous formal file](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/Pools.lean) checks the polynomial agreement and prime interval lemmas.

**Finite checks.** All examples use supplied sets or integers.

* Exhausting nonempty row multisets for three labels at $`(m,W,E)=(2,3,1),(1,6,1),(2,2,0)`$ gave 26,292 layouts with support caps, 734 with exact recovery. There were 65 applicable tests of the bound across those successful cases. Private repetition also succeeded at $`N=mL`$.
* The initial randomly selected layouts never forced the addition of a separate cover. The final 256 cases include prescribed difficult labels and examples with two distinct exceptional collections per chosen label. The proof removed 512 labels in total and added 128 covers. In 64 cases the constructed mask reached $`h(p)=7`$ for $`p=4`$. This tests the procedure for that choice of labels. It does not claim this size is necessary over all choices.
* For two labels, two collections of three rows each, and one edit each, exhausted multisets of all monotone Boolean rows, including constants. Among 6,272 cases with support caps, four allowed interval recovery and 16 more allowed exact recovery only. Testing the actual sets of permitted replies agreed with (2) in every case.
* Tested 4,608 separation counts for two small evaluation designs. The original assignment of polynomials left more than $`2E`$ rows even with every other label present. A different injective assignment reached equality at six rivals, while both succeeded through five. A larger arithmetic check uses $`N=131072`$, $`Q=13`$, $`q=53`$, $`W=2809`$ and $`E=5`$, giving $`d=11`$ from (6).
* Three coordinate matchings on eight binary names give a miniature example of (12). Through support size four one matching has at most two colliders. The second layout there uses all complements of pairs with majority repetition. It admitted 18 local overestimates. The final intersection was exact for all 163 supports. Separately the occupancy recurrence for 66 parameter pairs verified the exponential moment $`\mathbb E\,4^T`$ and the union estimate of (10) using integer counts.

## Replay

From the checkout root with the shared built Mathlib available, use

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections
python3 -B "$here/controls.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Cover Pairs; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Request independent tests of (1) with incompatible choices of competitors, (2) with all middle bits free, and (9)–(12) on an overcrowded map. A distinct successor would ask whether the finite two-label gain survives if each collection uses one completion between the mandatory and possible supports, with different completions allowed in different collections. A proof would need to justify both the observation promise and a short uniform description.
