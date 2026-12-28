# Evidence for sparse recovery

DECIDE · [Claim and proof](batch.md) · [Table costs](table.md) · [Walk](walk.md) · [Finite controls](controls.py)

**Status.** Conditional hand proof with selected formal and finite checks. Independent review and priority remain open. The change to the [decision obligation](../../../../../../OBLIGATIONS.md) is a sufficient conversion from per-table shell errors to every promised answer on sparse blocks at a smaller target deadline. The conversion is uniform even for short varying descriptions. No algorithm satisfying the starting premise is constructed. The finite limit (17) has a more restricted observation model than the decision problem.

## Exact earlier tests

* [Per-table errors and direct repetition](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#limitation-of-direct-repetition) count a slot for just one label. The new rows share a bit across many labels and charge all repetitions to one table within each group. They need a bound on the number of potential distractors, including intermediate fractions.
* [SYNTH's short increments](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias) give a fixed-power intersection estimate. The original list can be large on unrelated halves. Here the event depends on a growing count. Equation (5) controls the next joint success mass at each count, allowing two fresh increments to give the summable error (6).
* [SYNTH's finite scale check](https://github.com/amcnamara/research-complexity/blob/d13218b8196cb20c058d86a8e760588f893aba67/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/limits.md#how-much-can-a-row-learn-from-arbitrary-half-sets) uses $`\log_2 N+2`$ independent full draws for one empty or full outlier. The direct sampler needs $`\Theta(N\log N)`$ bits. This ticket uses $`4N`$ bits for a true count threshold, handling fractions down to $`2/3`$ on the high side and any fixed threshold below that on the low side. The growing simulation cost is paid from the strict deadline slack.
* [The earlier reference theorem](https://github.com/amcnamara/research-complexity/blob/d13218b8196cb20c058d86a8e760588f893aba67/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/reference.md#scope) assumes only density-zero promised errors per fixed table at $`16\cdot2^{\lceil\log_2(r+1)\rceil}`$, and uses shared structure to estimate positive deviations. Here numerical centering suffices for **gap decisions** with a polynomial error rate, a common onset for eligible descriptions and a superlinear deadline. Density zero alone would allow corruption of every incident slot of a label of vanishing relative weight. The clock comparison in [the controls](table.md#what-can-go-wrong) shows why one cannot just reinterpret a source at a later deadline.
* [The literal interpreter](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) checks one common row list across projections. This ticket accounts separately for the guessed variable length, generation of primes and all sampled prefixes, the outer group payload and the exact threshold. No comparison to a cost of finding a witness is used.

## External comparisons

These methods have substantial precedents.

* The binary expansion of a polynomial evaluation code by one unit vector per symbol is the [Kautz–Singleton construction](https://doi.org/10.1109/TIT.1964.1053689). I checked the map and the overlap proof in [Barg and Mazumdar, section II.B, Proposition 2 and the following construction, version 2](https://arxiv.org/pdf/1510.02873v2#page=5), also [published in IEEE Transactions on Information Theory](https://doi.org/10.1109/TIT.2017.2746564). The disjunctness argument there controls worst-case sets by pairwise overlap. The average-case guarantees for particular codes elsewhere in that article are unnecessary here. I verified metadata for the 1964 paper and did not check its complete text.
* Error correction itself is classical. For example [Ngo, Porat and Rudra, Corollary 19, extended abstract](https://cse.buffalo.edu/faculty/atri/papers/coding/npr11.pdf#page=10) gives $`O(d^2\log n+rd)`$ tests for $d$ defectives and $r$ errors. Listing a whole matrix externally does not yet pay for a query inside a short CLOCK table. [Aldridge, Johnson and Scarlett, Theorem 1.5, version 4](https://arxiv.org/pdf/1902.06002v4#page=24) give the classical Bassalygo bound with a minimum against the number of labels. For linearly many rows the latter term alone can be uninformative. In (17) we count labels that cannot have enough singleton protection, and use deletion with separate budgets per collection. No priority claim for either counting argument.
* [Vadhan, Theorem 4.23](https://people.seas.harvard.edu/~salil/pseudorandomness/expanders.pdf#page=22) already gives logarithmically many samples for inverse-polynomial failure at constant accuracy and only logarithmic extra randomness beyond a first sample. [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://www.math.tau.ac.il/~nogaa/PDFS/aghp4.pdf#page=10) use a polynomial root count for small parity bias. Our application needs sequential one-sided tape costs under (16). The window argument uses formal monomial shifts, a larger but linear seed and a direct proof of the count estimate. The [Bertrand interval in Mathlib](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/NumberTheory/Bertrand.lean#L211) suffices for the integer sizes.

**Coverage.** Checked the shared semantic and research indexes and offline scholarly records under sampling, disjunct codes, group testing and expander walks, then inspected primary statements and additional web records. The [offline sources](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) included S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 with metadata through 25 December 2026 and July 2026 Crossref-to-arXiv links. Sampled references and citations by preprint and publication identifiers where available. Examples include both identifiers for Barg and Mazumdar, the survey, and [Cheraghchi's noise-resilient group testing](https://arxiv.org/abs/0811.2609) with its [conference DOI](https://doi.org/10.1007/978-3-642-03409-1_7), and the [Ngo et al. DOI](https://doi.org/10.1007/978-3-642-22006-7_47). The local S2AG lookups returned 14, 262, 28 and 30 citing links respectively, with substantial gaps in outgoing references. The [Gillman conference DOI](https://doi.org/10.1109/SFCS.1993.366819) had matches where the [journal DOI](https://doi.org/10.1137/S0097539794268765) did not resolve locally. The 1964 DOI search was also incomplete. Counts describe index coverage only. Editions and forward citations were sampled, without an exhaustive priority or correction audit.

## Verification boundary

[Count.lean](Count.lean) checks the seed inequality, coefficient estimate given the spectral and norm bounds, pointwise count recurrence error, its event sum and the union estimate. [Pools.lean](Pools.lean) checks the prime interval, polynomial agreement bound, existence of an outer point with bounded load, the majority implications, packing and budget inequalities. These 12 declarations checked with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The `#print axioms` outputs for `high` and `noise` list `propext` and `Quot.sound`. The other ten also list `Classical.choice`. No extra axioms were declared.

The parity argument, derivation of the conditional recurrence from the walk, independent-tail estimate, coding of the labels, compilation, asymptotic fit, uniform decoding and (17) remain hand arguments. All mathematical controls use integer counts or exact rational arithmetic.

* Enumerated the 256 parity masks of a miniature two-chunk walk and four prefix count laws through five observations. A half set has consecutive double-hit mass $`5/16`$ versus $`1/4`$ for independence. The miniature model checks the transition law. Separately checked (2), thresholds and bounds through (6) at $`n=256,512,1024,2048`$ for both trial schedules with $`\theta=1/2`$.
* Checked six shell packings at $`b=\gamma=1/3`$, $`A=3`$, $`c_0=2^{36}`$, plus small packing boundaries at five primes. For 16 labels and five evaluation points, all 13,338 cases with at most one exceptional label, arbitrary supported replies and up to one edit passed. The masking example covers all five incident rows through zero.
* For 64 labels with fields of sizes 11 and 13 and three repetitions, concentrating the error allowance could fool one local vote. Every final conjunction on the low labels survived, and all highs survived every containing group. These small matrices test the incidence arguments with their actual overlap counts. They do not use the deliberately conservative asymptotic constants in (10).
* For three labels, exhausted unordered rows with multiplicities within each collection for $`(m,W,E)=(1,4,0),(1,9,1),(2,3,1)`$, excluding empty rows. Of 36,813 layouts with support caps, 2,315 passed the pairwise distance test and all obeyed (17). Also checked a 16-label layout with $`h=d=2`$, no singleton rows and one edit. The remaining controls cover the integer clock exponent, frame padding and scaled positive squares. No source acceptance computation is implemented.

## Replay

From the checkout root with the shared built Mathlib available, use

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch
python3 -B "$here/controls.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Count Pools; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Seek independent checks of the conditional law in (5), the literal deadlines in (16), and the table-dependent error accounting in (14). A distinct follow-up would test whether several collections at $`0\lt\gamma\lt1/2`$ can close the exponent gap between (8) and (17) with the same literal description bound. An argument would need to price per-table robustness, including masks by intermediate fractions. The proof leaves both dense unrestricted recovery and recovery from the original density-zero, fixed linear test premise unresolved.
