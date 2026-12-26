# Review of the late balanced partition theorem

**Confirmed with one normalization correction.** This checks the [historical proof at d27f426d35af5163930612aee2e0b325535e9bec](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-report-check.md) for the [partition obligation](../../../../../../OBLIGATIONS.md). The linked parent `cr-early` identifies the receiving investigation only. I did not review its work. The verdict excludes the general VC extension.

There was no earlier exposure to this claim or proof before the statement-only assignment. I froze the sparse cap objection, balanced fine rounding, matched nuisance shifts and saturation tests before accessing the research records. The source and its historical calibration, inversion and information arguments were unchanged at the revision check. I used the exact files at the pinned commit.

## What changes

For sufficiently large $n$, $`3\le T\le n`$, $`d=10q`$, $`1\le q\le n/40960`$, $`0\lt\varepsilon\le1/20`$, set $`k=d/\varepsilon^2`$. Use the [specified response equation](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-coins-pool-duration-cap.md) and pay each integer duration once for both counts. The masses sum to one with site cap $`n^{-1/2}`$, unknown damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$. The partition can depend on the input but is independent of measurement and protocol randomness given the input. Success means simultaneous additive accuracy on **every union of that one partition**, with probability at least $`2/3`$ for every allowed input and partition.

| Quantity | Verdict and evidence |
|---|---|
| Blind acquisition, even with unlimited storage | [Worst expected duration](exposure.md) is $`\Theta(n^3 d/(T^2\varepsilon^3))`$, allowing adaptive choices and stopping. |
| Disclosure after the report | [Fixed bits](storage.md) cost $`\Theta(k\log_2(1+n/k))`$ for $`k\le n`$ and $`\Theta(n\log_2(1+k/n))`$ otherwise. The converse allows exact input, independent public coins and arbitrary joint decoding. |
| Joint achievability | [One probability vector](construction.md) attains both hard caps in two batches with private coins. Work and temporary space are free. |
| Disclosure after acquisition, before encoding | [Cell encoding](storage.md#disclosure-between-acquisition-and-encoding) costs $`\Theta(d\log_2(1/\varepsilon))`$ bits at the same optimal exposure order. |

The first incorrect literal equality is in the sparse address test. A changed address moves $`1/r`$, giving coefficient two in units of $`1/(2r)`$. The needed separation uses only a lower bound of one. Padding does not leak other bits. No unresolved premise remains for the stated orders.

The exposure proof keeps the hidden permutations out of the acquisition channel. It bounds the prior mass of inputs compatible with a fixed transcript instead of relying on a codebook, and bounds a pool change by isolating equal-mean sites. For storage, two posterior draws test the information retained per column. For achievability, the zero-mass inverse follows from the differentiated equation, and cell variances replace general class concentration. These checks address the physical inverse left as a premise in the historical audit.

**Decision.** Retain the late case as a baseline. The first missing implication for disclosure before the first shot is a bound for designs that can depend on the hidden partition. The likelihood in [the information inequality](exposure.md#side-information-and-the-probability-of-success) may then vary between worlds with identical physical input. The storage separation alone gives no such bound. The result transfers directly to one-way messages with the same exact input, side information and joint error test. No application to other observation protocols follows here.

## Verification scope

Run from the repository root with the pinned Lean 4.19.0 toolchain and mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
dir=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-late
python3 -B "$dir/check.py"
node graph/github_math.cjs "$dir"/*.md
file="$PWD/$dir/Hidden.lean"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file")
```

* [Lean](Hidden.lean) checks the finite one-transcript entropy inequality under a physical pushforward, a common acquisition likelihood, the marginal identity and a success-set mass bound. `#print axioms LateDisclosure.hidden` reports `propext`, `Classical.choice` and `Quot.sound`. Establishing those hypotheses, adaptive stopping, the analytic inverse and the rest of the rate proofs are hand arguments.
* [Independent Python checks](check.py) cover 94,080 exact address flips including changes in untested bits. Decimal calculations cover 210 one-sided ratio Jacobians, 29,700 two-pool comparisons with physical responses and 16 screen bias envelopes mixing zero, near-threshold, bulk and capped masses. The last diagnostic inserts an allowed in-range error and a bounded adversarial off-range output. These tests do not simulate the entire protocol or certify uniform estimates.
* Replaying the pinned Python blocks in the historical proof and [positive construction](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-positive-report.md) reproduced the reported counts, including 8,200 layouts, 60 storage grids and 88,572 correction paths.

## Attribution and limits

[Scarlett and Cevher, NIPS 2017](https://papers.nips.cc/paper_files/paper/2017/file/1700002963a49da13542e0726b7bb758-Paper.pdf), [arXiv v1, sections 1.1 and 2](https://arxiv.org/pdf/1710.06766v1#page=4), treat nonadaptive pooled label observations and recovery, with fixed label proportions in the basic model. Their observation and loss assumptions differ from adaptive paid shots and late union masses. [Cohen et al., SIAM Journal on Computing 2011](https://doi.org/10.1137/10079817X), [arXiv v2, section 1.4](https://arxiv.org/pdf/0803.0473v2#page=3), optimize average subset variance for a reservoir of weighted items. The available weights, sample count resource and average variance objective do not imply the fixed-bit converse.

I compared the local hidden-partition and positive-report records, public subset-sum sketch matches and the offline academic graph (arXiv updates through 23 December 2026, S2AG CS snapshot 10 November 2026, selected OpenAlex updates). Citation coverage was incomplete, including no S2AG resolution of the journal DOI above. Primary-text and correction searches do not settle priority. Neither paper is a premise of the mathematical verdict.
