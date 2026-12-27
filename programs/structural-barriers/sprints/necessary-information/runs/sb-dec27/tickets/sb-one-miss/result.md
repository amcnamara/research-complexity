# One wrong row still requires almost every table bit

**REUSE · author candidate.** Some regular linear request families force a report of $`h-o(h)`$ bits even with one wrong row allowed in every nonsingleton. The independently optimized exact deterministic pair and singleton cost is $`h/2+o(h)`$. This rules out a uniform positive fractional saving. See the [model, proof and finite inequality](proof.md).

Use [the same family](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md) for all three error criteria. There are $h$ rows, all singletons and $h$ distinct slots of common size and row degree $`D\to\infty`$, with no repeated pair. Any diverging cap on $D$ suffices. The supplier privately sends $h$ bits about the word before the request. The observer knows the message, the binary table and the request. The reader gets the request, the addressed entries and a fixed-length report including control. All three see the independent public tape. Every fixed input must meet the row allowance on one draw with probability at least $2/3$. Singletons allow zero mistakes. Optimize all maps separately for each allowance.

| Wrong rows allowed per slot | Optimal report on these families | Evidence |
| --- | --- | --- |
| Zero | $`h-o(h)`$ | [Earlier simultaneous converse](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md) |
| One | $`h-o(h)`$ | [This argument, (7) and (8)](proof.md#apply-the-regular-linear-family) |
| $`\lfloor D/16\rfloor`$ | $`(C+o(1))h`$ with $`0.19789002\lt C\lt0.19789004`$ | [Earlier fixed-fraction formula](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/proof.md) |

The one-error proof uses the construction, its uniform miss estimate and its exact pair bound. The fixed-fraction formula is included for comparison.

## Why the bound survives one error

Two tables giving the same report may disagree on an index used by some jointly successful word. Across all successful words, every disputed index may have such a witness. For each fixed tape, supplier message and slot, first select two sufficiently different tables with the same report as in the [zero-loss test](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md#two-tables-giving-the-same-report). For any word successful on both, at most two requested rows touch disagreements. Split $4k$ disagreements into four groups of $k$. At least half of the jointly successful words avoid one **common** group. Keep just those words for this message and slot.

Now label each permutation by its supplier message and its set of retained slots. These are proof labels, at most $`4^h`$ in total, with no field for exceptional rows. In a nonempty label class each retained slot avoids all the inverse-position supports of its selected group. This recovers the full input count for arbitrary supplier partitions. Counting for all slots together gives [inequality (3)](proof.md#a-finite-error-bound). It permits even a reader seeing the entire word. Sending the table verbatim gives the upper bound, including repeated entries and singletons.

For lift parameter $m$, the same proof handles every integer allowance $`1\le b=o(m)`$ by making $4b$ groups. At any fixed report rate below one, the probability of meeting the allowance tends to zero for an independent uniform permutation, table and slot, averaged over the tape. The fixed-fraction result uses a different fact. It can charge all off-block rows as mistakes when their *fraction* is small. Two mistakes outside the block already exceed the one-error budget.

## Exact controls

Run `python3 -B check.py` in this directory. The [script](check.py) needs only the standard library and was checked with Python 3.14.0.

**Off-block rows and repetitions together.** Take one core slot for $m=2$. Its base vertices are the 163 subsets of eight coordinates of size at most four. For each cyclic index $i$, put one letter on both $`\{i\}`$ and $`\{i,i+1\}`$ and a separate letter on $`\{i,i+1,i+2\}`$. This gives 16 distinct special letters. Use one protected letter everywhere else in the word.

This control isolates the ideal error law in the [fixed-fraction construction](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/proof.md#a-code-for-every-fixed-input). Project onto one public coordinate and use the block containing the center. Give each block independent activation probability $3/4$. Send 16 membership bits for each of the two core blocks and the remainder privately, padded to $h$. For an active pivot copy the bits of listed letters. For each unlisted special letter independently copy or guess fairly with equal probability. Under inactivity guess each special bit fairly. Copy all other table bits. Use a full $h$-bit reproduction table, with no private labels at the reader. This tests the loss calculation in isolation. It omits sampling compression and the activation cap.

Each of the eight projections leaves 64 rows outside the pivot block. One repeated letter straddles the blocks and is covered. Another is entirely outside, as are three letters of multiplicity one. An incorrect guess on the doubled letter costs **two** rows. The active error count has law $`2\,\mathrm{Ber}(1/4)+\mathrm{Bin}(3,1/4)`$ and the inactive count has law $`2\,\mathrm{Bin}(8,1/2)+\mathrm{Bin}(8,1/2)`$, with independent summands. All eight projections give the same probabilities of meeting each allowance.

| Allowance | Active only | Including inactivity |
| --- | --- | --- |
| Zero | $81/256$ | $62209/262144$ |
| One | $81/128$ | $124425/262144$ |
| Ten | $1$ | $108801/131072$ |

**Tight local test.** Use opposite constant tables on four indices. Try all six increasing two-entry words with common answer $`(0,1)`$. The answer is wrong once for each table. Every index is hit by three words and avoided by three, so retaining half for a common avoided index can be sharp. Of 64 subfamilies, 41 meet all four indices in union and seven nonempty ones give equality. A further 491,520 tests cover all ordered length-four words including repetitions, all answer vectors and every distinct unordered table pair. They check that the sum of the two error counts bounds the number of disputed rows.

**All slots together.** Use the seven Fano triples $`\{j,j+1,j+3\}`$ modulo seven with indices starting at zero. Check degrees and pair counts. Enumerate all $7!$ permutation words, seven slots and 128 binary tables. Use a padded constant supplier or send one bit per row for membership of its letter in $`\{0,1,2\}`$. The observer sends the three low table bits if two or more flags in the slot are set. Otherwise it sends three cyclically consecutive high bits starting at offset $`j\bmod 4`$. The reader can infer this choice from its entries and the public rule. It outputs zero on omitted indices.

Each report has 16 preimages. Resample over all ordered pairs within each class, check the square bound, then select a best jointly successful pair at distance four for each message and slot. Count a flag for each word and slot passing both tests, before and after keeping a common avoided index. The union column counts message and slot combinations in which every disputed index is hit before this selection.

| Supplier | Zero-error success | One-error success | Full union | Flags before | Flags after | Refined labels |
| --- | --- | --- | --- | --- | --- | --- |
| Constant | $12/35$ | $57/70$ | 7 | 25,200 | 16,128 | 128 |
| Row flags | $13/28$ | $131/140$ | 210 | 35,280 | 26,208 | 357 |

These averages test the argument on slots. They give no pointwise guarantee. The script checks the product of inverse supports, every retained avoidance, the incidence inequality, and the label entropy bound by exact integer products. The [proof for arbitrary suppliers](proof.md#count-all-supplier-partitions) does not rely on either test map.

**Scale check.** Fix $`m=2^{20}`$, $`n=2^{m^3}`$, cap $s=n$ and $`h\ge n^8`$ at this instance. The script bounds both $1/n$ and $`1/\sqrt h`$ by $`2^{-64}`$. Equation (6) then gives $`4(9\beta+1/h)\lt 1/4096`$. Use $`H_2(1/4096)\le14/4096`$ in (8). For [the pair bound (9)](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#one-common-decoder-for-the-pairs), use $`\ln h\le\sqrt h`$ and $`\lceil\log_2(1+h\ln3)\rceil\le 2\sqrt h+3`$. Keeping both ceilings, the one-error rate exceeds 0.9965 and the exact pair rate is below 0.50004. These are rational bounds on the formulas. The large incidence graph is not enumerated.

## Formal coverage

Run `sh replay.sh` from this directory with the repository Lean toolchain and the built sibling math checkout. [Replay](replay.sh) extracts [BatchError.lean](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/BatchError.lean) from the pinned revision into a temporary directory. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with `--trust=0` and warnings as errors. The `#print axioms` checks for the dependency and all seven lemmas and theorems in [OneMiss.lean](OneMiss.lean) used only `propext`, `Classical.choice` and `Quot.sound`.

* `disputed` bounds requested disagreements by the two actual error counts. `cheap_group` and `retain_half` find one common group using nonnegative hit counts.
* `trim`, `total_flags` and `refine_flags` keep at least half the total flags with a common group per message and slot. This includes empty cells.
* `converse` combines these with `BatchError.select_pairs` and `BatchError.label_bound`. It proves the fixed-tape version of (3) in terms of the report and table cardinalities, given the ball count and the uniform miss estimate.

For the hand instantiation, take all permutations with inverse-position map, injective on $h!$ words. An index is counted in `wrong` exactly when its unique row is requested and answered incorrectly. The reader in the lemma may use the entire word. Pad the supplier alphabet to $`2^h`$, use all $`2^h`$ tables and at most $`2^q`$ reports. The binary ball count, passage to public coins, family construction and pair guarantee, limits and finite numerical inequalities remain outside this Lean proof.

## Comparison with random access codes

Ben-Aroya, Regev and de Wolf [v2, 14 August 2008, Definition 1](https://arxiv.org/pdf/0705.3806v2#page=10) ([FOCS](https://doi.org/10.1109/FOCS.2008.45)) encode a uniform string before an independent uniform subset of $k$ positions is queried. Success requires the entire selected string. Wullschleger [v2, 15 July 2011, Corollary 2](https://arxiv.org/pdf/1012.2291v2#page=3) ([publication](https://doi.org/10.1007/978-3-642-54429-3_11)) proves success at most $`2^{-\Omega(k)}`$ at every fixed storage rate below one, including quantum storage.

For that model, **one error already follows**. From an output with at most one error, choosing uniformly among the output and its $k$ single-bit flips gives the exact answer with probability $`1/(k+1)`$. Thus success with one error is at most $`(k+1)2^{-\Omega(k)}`$. This is a deduction from the exact bound.

Here, a fixed slot of a random permutation does give a uniform subset before seeing the message. The encoder of the table, however, may depend on the supplier message and the slot. For example the supplier can privately flag every row whose entry lies in the first half of the table. When the flags are set for every row in a slot, the queried subset lies entirely in that half. Applying the uniform-subset bound to the resulting encoder would change the query distribution. Applying the flip deduction to [the earlier bound (9)](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md#apply-the-regular-family) would multiply its $`O(1/\sqrt m)`$ success estimate by $`D+1`$, which gives no decay. Choosing a common group costs at most a factor of two in the count of flags while dividing the selected distance by four up to rounding. This gives a one-error converse for this correlated query model. It leaves open the general question about other samplers in [Wullschleger, Section 6](https://arxiv.org/pdf/1012.2291v2#page=10).

Other comparisons give different hypotheses or guarantees.

* Dupuis, Fawzi and Wehner [v3, 15 June 2015, Theorem 6](https://arxiv.org/pdf/1305.1316v3#page=14) and [the application on p. 16](https://arxiv.org/pdf/1305.1316v3#page=16) ([journal](https://doi.org/10.1109/TIT.2014.2371464)) use collision bounds for a uniformly sampled subset. The conditional query issue above remains.
* Lin and de Wolf [v1, 2 June 2025, Theorem 3](https://arxiv.org/pdf/2506.01903v1#page=10) obtain a measurement recovering a string with expected Hamming distance at most $`2p(1-p)n`$ for each input of an $`(n,m,p)`$ quantum random access code. An expectation over the whole string does not bound the probability of at most one mistake on this dependent subset at the required scale.
* Suruga [v1, 13 September 2026, Corollary 5.1](https://arxiv.org/pdf/2609.14658v1#page=23) proves exponential decay for one-way protocols below threshold on parallel copies of a fixed finite total relation under Condition (C.I). We have one shared table and correlated addresses. There is no product input over copies in the present argument.

The 27 December 2026 search covered the shared program and historical indexes, semantic and full-text search, the academic graph and primary texts. Terms included random access codes, almost-all recovery, subset sampling, simultaneous errors, Hamming loss and one-way strong converses. Citation and reference checks used the preprints and available published identifiers. The local snapshot had arXiv through 25 December 2026 and S2AG CS v2 of 10 November 2026, restricted to CS endpoints and citing years from 2020. Some references were missing, some local vectors were stale and final-edition numbering was not verified throughout. Priority is open.

## Decision

Seek an independent check of the common choice before label refinement and of the miss bound after repairs and completion. This is a candidate obstruction for sharing a report across late demands under the stated timing. There is no complexity-class conclusion. A distinct remaining question is whether allowing $`b=m^2`$ mistakes permits a fixed fractional saving on this family. The two endpoints above do not determine that transition.
