# Approximate readable labels with extra endpoints

**Conditional yes.** At $`r=\lfloor m/100\rfloor`$ errors per endpoint, the width must satisfy $`M=\omega(m\log(m+1))`$ under the tensor premises below. The stronger conclusion is about simultaneous physical reads. It holds for every fixed $`r=\lfloor\delta m\rfloor`$ with $`0\le\delta\lt 1`$. There is also an unconditional lower bound with $`\Omega`$ in place of $`\omega`$.

This addresses [local](../../../../../../OBLIGATIONS.md) under the [source conditions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. I wrote [the preceding projection argument](../bit-variable-projection/verify.md) at `4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b`. This is an extension with prior exposure, and supplies no independent review of that argument.

## Statement and costs

Use two ordered binary proposal lists with fixed arity, name and truth **positions**. Every target print bit is a constant or a fixed literal of one old print bit, including each bit of a target address. Repetition of old literals in either list is unrestricted. Count every genuine argument, even if ignored or repeated. Each target coordinate has at most three such occurrences jointly on each print. Use the usual entry-zero convention, a unique null code or a local activation header, and the same $m$ specified readable positions throughout. Preserve a valid zero source. For every nonzero target endpoint, of either type, require the exact first bit and at most $r$ disagreements with the old sink. Errors can be different everywhere. The old instances have just a two-edge path from zero and isolates.

Write $`W=m\log_2(m+1)`$ and let $R$ be the maximum of the sum of the two physical read counts on a **single** input from the synthetic blue family. The family can depend on $`\delta`$.

| Claim | What is charged | Status |
|---|---|---|
| [Direction by direction](physical.md) | On one common input, at least $`(m-7-r)_+`$ forward and $`\lceil(m-7-r)_+/3\rceil`$ backward reads, with distinct readable positions and entry zero | Elementary |
| [Arbitrary target width](live.md) | $`R=\Omega_\delta(W)`$ even with arbitrarily many never-read coordinates | Hand proof with formal sublemmas |
| [Robust obstruction](projection.md) | $`R=\omega(W)`$, hence $`M=\omega(W)`$, even allowing opposite directions and repeated readings | Conditional on the tensor inputs |
| [Colour control](boundary.md) | On the blue family, width $m$ and two genuine reads suffice for colour alone | Elementary |
| [Prefix control](boundary.md) | On both colours a prefix of order $`m/\log m`$ fits $M=O(W)$, allowing up to $`m-\Theta(m/\log m)`$ errors | Uses the earlier physical compiler and the cited uniform sorter |

Each map makes at most $2M$ reads and together they make at most $3M$. The larger conditional bound is on the sum, with no claim of superlinear use in each direction separately. In the reserved format the target print has $`4M\lceil\log_2(M+1)\rceil+12M`$ bits plus framing, giving a conditional length lower bound $`\omega(m\log^2(m+1))`$. The prefix construction can carry one positive copy per old print bit forward and zero backward, with fixed target names. These print occurrences are different from vertex reads.

**Path length is separate.** There is no bound on the target path, no need to follow it, and no subdivision assumption. The old path has two edges. Extra components may carry additional answers if they meet the label condition. The hard examples all have answer colour blue. They establish no obstruction to a separator allowed to return just that bit.

## Why approximate labels still suffice

I initially predicted a robust obstruction and proposed encoding a batch for deterministic decoding. The adverse tests were a single position hidden on every copy and errors moving between lifts. The proof instead corrects the **product of equality tests**. It never identifies a reliable copy or recovers an individual endpoint.

1. [Signed correction](correction.md), (1)–(3). The mass over all nonzero lifts, sink minus source, is one. With exact labels this already gives the product tensor. With errors, expand differences per lift and sum over subsets of at most $r$ records. Every larger term vanishes on that lift separately. Distinct lifts can have disjoint bad coordinates.
2. [Charging the subsets](routing.md). A deterministic circuit routes the selected records once each, including repeated values, with dummy tests in the spare slots. At one percent a fixed incidence list suffices. Replacing $t$ tests by $7t/8$ repeatedly uses at most $8N$ processed slots for $N$ records and one residual batch. The full additive table cost is retained. No smaller good projection is assumed.
3. [Counting real positions](restriction.md), (5)–(6), first gives a bound involving the possible name ranges. The sharper [support argument](live.md), (7), uses the source's first successor to limit all potentially nonzero coordinates. Fixing variables of high total incidence weight, then a few further bits, makes the charge for testing all attainable useful names $`O_\delta(R(1+R/W))`$ regardless of width. A parity array already forces the unconditional bound.
4. [Exact products](projection.md), (8). A common array can read a mask even after arbitrary pins on a small fraction of each surviving query. Program it before the restriction. At $R=O(W)$ this yields exact trivalent networks for $N$ independent tests of any one table on $`p=\Theta(\log m)`$ bits, in volume $`O_\delta(Np)`$ plus an additive constant depending on the chosen width. One good width suffices per fixed arity. A family with $R=O(W)$ on all these blue inputs must therefore have worst-case error fraction tending to one under the premises.

## Dependencies and scope of the decision

The first missing implication for an unconditional little-omega conclusion is a lower bound excluding (8) with a common linear coefficient on an unbounded subsequence of $p$. I use two cases of the parent argument over the two-element field.

* Without ports, assume [Uniform destinations, Lemma 4.1](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/list.tex#L40-L57). This case yields $`R=\Omega_\delta(W(\log\log m)^{1/4})`$.
* With ports, assume [Exact batches](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/model.tex#L38-L79) **and** the [fixed-reservation hypothesis](../bit-variable-projection/compression.md) at the cited parent revision. The latter must implement boundedly many tensor copies by one exact bounded-arity network with the full charge stated in [the application](projection.md). Its independent assessment remains separate.

The two OpenAI results are November 24, 2026 preprint inputs. I checked the statements used, without verifying their proofs. The fixed-reservation property is an outstanding candidate. The direct per-map bounds, the unconditional physical floor and the conversion through (8) at one percent do not require any of these inputs. At other fixed fractions (8) uses [Holmgren and Rothblum, CCC 2024, Corollary 19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=10).

**Next decision.** Keep the compression question separate. A distinct physical-use test is whether one list alone can carry the superlinear demand while the other has $O(m)$ genuine reads on every input, allowing larger width. The distance-three example shows why the simple distance charge cannot rule this out.

## Comparisons and priority

The parent [two-edge proof](../bit-variable-projection/sink.md) used orientation to deduce uniqueness and then exact equality. Here both requirements are removed. The [earlier error comparison](../bit-label-errors/checks.md) at `6881ae4197bfa83f9ca64b20d4a9de5d481a1c88` counts false positives and negatives over a whole enlarged domain for ordered scans. Its error metric does not bound the Hamming distance of each endpoint label.

* Signed balance is already in [the program control](../../../../../../CONTROL.md). [*Finding a Positive Index Nash Equilibrium is PPADS-Complete*, v3, Lemma 4.5, p. 28](https://arxiv.org/pdf/2609.23879v3#page=28) gives the two endpoint signs in an exact geometric correspondence. The new use here concerns signed mass with different label errors on each contributing word.
* Impagliazzo, Jaiswal, Kabanets and Wigderson, [*Uniform Direct Product Theorems*, SIAM J. Comput. 2010, p. 1637](https://cseweb.ucsd.edu/~russell/siam.pdf#page=1), discuss average success and approximate local list decoding. Equation (2) takes worst-case support on each input and gives exact field-valued products under contractions. It does not give a list decoder.
* [Asharov, Lin and Shi, v2, p. 1](https://arxiv.org/pdf/2010.09884v2#page=1) distinguish short comparison keys from the payload. That accounting matters even when the selection key is one bit. [Holmgren and Rothblum, Definitions 13–15 and Corollary 19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=9) give the needed deterministic routing result using Pippenger's self-routing construction. Here unordered selection is sufficient because the downstream product is symmetric in the records.

I searched the shared program evidence, local and paper indexes and public metadata for signed endpoints, approximate labels, direct products, loose compaction, multiselection, short keys, routing and physical reads. I checked references and citing records under the available identifiers, including `10.4230/LIPIcs.CCC.2024.11`, `10.1145/167088.167195`, `10.1145/1374376.1374460`, `10.1137/080734030`, `arXiv:2010.09884`, `10.1137/20M1380983` and `arXiv:2609.23879`. The academic snapshot uses S2AG CS v2 of 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 through 2026-12-25 and Crossref to arXiv matches from July 2026. Directed coverage is partial. The SIAM direct-product DOI lacked a resolved S2AG match, the recent signed-correspondence record had no local citation edges, and the November preprints were read at their release sources. Priority remains open.

## Verification

Run from the checkout root with Elan and the repository's pinned Lean 4.19.0 toolchain.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-labels
for proof in "$ticket"/*.lean
do
  (cd lean && ~/.elan/bin/lean "../$proof") || exit 1
done
for testfile in "$ticket"/*.py
do
  python3 -B "$testfile" || exit 1
done
```

All eight passed. The `#print axioms` reports contain at most `propext`, `Quot.sound` and `Classical.choice`.

* [Correction](Correction.lean) checks the integer expansion, arbitrary signed sums with common target and mass one, and the count of processed slots. [Replay](replay.py) includes 37,448 triples, 4,096 signed sums and 16,384 nested entries with repetitions.
* [Live](Live.lean) checks the incidence potential. [Live controls](live.py) cover 16,408 conditional systems, 2,223 partial assignments and 577 mask restrictions.
* [Peeling](Peel.lean) checks numerical, counting, contraction and rounding sublemmas. [Pruning](Prune.lean) checks the signed completion sum and counting inequalities. [Physical controls](physical.py) include 22,364 prescribed comparisons and 576 reduced-word sums. Simply excluding reduced zero failed 132 of those sums.
* [Boundary controls](boundary.py) check 107,752 short block lookups and 258 logical truncations. They do not implement the whole physical compiler.

The circuit layouts, probability arguments, extraction of free queries, tensor reductions and asymptotic deductions are hand proofs. The finite tests concern specified synthetic families. No claim here resolves the unrestricted decision obligation.
