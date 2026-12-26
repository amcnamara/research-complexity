# How many thinned counts determine all cell unions?

CHECK · `rep-dec25/cr-counts` · [partition](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Confirmed** for [`cr-channel`, General statement (1)](https://github.com/amcnamara/research-complexity/blob/3fadfa61516fcc0cdf6b49c22926f2cd976c7774/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-channel/precision.md#general-statement). After freezing I used the linked parent's completed handoff on main, `3fadfa61516fcc0cdf6b49c22926f2cd976c7774`. The assignment gave no separate hash. The pin includes the whole parent directory and result. The verdict covers the designated statement and the two inputs below.

## What the rate measures

For a known partition of $n$ sites into $`d\ge2k`$ nonempty cells and any support of size $k$, put mass $`1/k`$ on each marked site. Fix the number of binary masks in advance. Their law can depend on the partition but is independent of the support given that partition. Each paid row gives one count, independently across rows conditional on masks and support, with law $`\mathrm{Bin}(S,\theta)`$ for $S$ tested marks and known $`\theta=1-p\in(0,1)`$. There is no extra observation of the complementary set. Random coins, storage and computation are unrestricted.

Require one list of answers within additive $`\varepsilon`$ over **every union at once**, with probability at least $`2/3`$ for each partition and support. As $`k\to\infty`$, uniformly for $`0\le\varepsilon\le1/20`$ and all admissible sizes and miss probabilities, the minimum number of rows satisfies

```math
 m_*=\Theta\!\left(\frac{k\ln(d/k)}{\ln(1+k/v)}
                +v\ln(k/u)\right),\quad
 v=1+kp/\theta,\qquad u=\max(1,\varepsilon k).
```

* A fresh independent fair bit per cell per row and maximum likelihood over feasible integer histograms suffice. The probability of any error beyond tolerance tends to zero uniformly, including the randomness of the design. This need not give one realized matrix that works for every support at once.
* The converse allows different columns within each cell and even inconsistent answers. In the singleton case with zero tolerance it holds for success averaged over a uniform support. No balance or divisibility assumption enters either argument.

For $`d=2k`$ and fixed $p$, the first term costs order $k$. Fixed positive tolerance keeps the total at that order. At zero tolerance, learning which cells differ by just one mark forces order $`k\ln k`$ even when no answer has to identify sites within cells.

## How the checks could have failed

Before seeing this proof I knew the partition loss from four previous checks and the broad early thinning comparison, including a varying-detection claim. I had seen pooled-data references and a feedback commit title. Earlier searches may have exposed summaries. The [result record](../../results/cr-counts.json) preserves the full exposure declaration and first test. The checks target concentrated changes, empty or rare hits, unequal likelihood supports, and the transition near one mark of error.

[The converse](converse.md) uses two independent experiments with **randomly permuted groups**. In one, add a mark in each group. In the other, hide one deletion per group. Both generate a uniform support on one representative per cell. In each case a nearest feasible word to the decoded list has few symbol errors on success, so Fano applies even at the smallest alphabet. To price a deletion, restore it first. The likelihood ratio to the restored law is finite, including at the top count. Reversing this comparison would give infinite divergence.

A sparse row exposes a conditioning pitfall. With $`r=10`$ groups of three, $`k=20`$ and one tested site per group, the expected number of tested deletions divided by one plus the number of tested survivors (ratio formed **before** averaging) is $`29524/59049`$. This exceeds $`r/(k+1)=10/21`$ but stays below the parent's fixed-group cap $`1/2`$. The sharper charge in my proof averages over the permutation. The missing site is uniform within the restored set when only that set and the design are fixed. Conditioning on the full grouping can destroy this symmetry.

[The upper bound](fair.md) counts rivals by the number of changed cells alone. A swap of two large cell counts has small support, so an estimate depending only on that support can lose the tolerance saving. The squared magnitudes of the changes supply the missing separation. For many changed cells, Fourier inversion and Hölder bound every atom of the random occupancy difference. These estimates control the entire likelihood sum even with exponentially many cells and detection or miss probability approaching zero.

## Input lemmas checked separately

I used [`cr-early/thinning.md` at `f811b73867047803d167a13f3fec04392fc4fefd`](https://github.com/amcnamara/research-complexity/blob/f811b73867047803d167a13f3fec04392fc4fefd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early/thinning.md) for the statements of these two inequalities. Both were rederived.

1. **Information (1).** For any occupancy $`0\le S\le k`$ with $`\mathrm{Var}(S)\le\mathbb E S`$ and the specified count $Y$, $`I(S;Y)\le\min\{\ln(1+k),-\ln p+\theta\}\le4\ln(1+k/v)`$. This includes empty rows. The proof in [converse.md](converse.md#one-mark-in-each-group) derives the equal-probability case of [Dümbgen and Wellner, Theorem 1](https://arxiv.org/pdf/1910.03444v4#page=2) by comparing binomial and Poisson densities. The variance premise holds for the conditional group prior and for uniform supports by nonpositive inclusion covariances. There is no assertion for arbitrary posteriors.
2. **Affinity (2).** For two distinct nonnegative integer histograms of total $k$, let $s$ count the changed coordinates and $R$ be their squared Euclidean distance. For the joint law of a fair cell row and its count under each histogram, the affinity $`\rho`$ satisfies $`-\ln\rho\ge c\max\{\min(1,R/v),\ln(1+s/v)\}`$ for an absolute positive constant. The [finite variance step](fair.md#one-row-separation-with-arbitrary-capacities) specializes [Nishiyama, Theorem 1 (8)](https://arxiv.org/pdf/2010.13548v2#page=2). Product testing requires independent rows. Arbitrary within-cell capacities cause no change.

## Comparison and limits

[Li, Sangwan, Li and Mazumdar, v2, equation (3)](https://arxiv.org/pdf/2601.11797v2#page=5) use this single count with independent misses. For singleton cells at fixed miss probability and $`k=n^\alpha`$ with fixed $`0\lt\alpha\lt1`$, the order here reduces to $`k\ln(n/k)`$, in agreement with their [Theorem 3](https://arxiv.org/pdf/2601.11797v2#page=7). Their converse assumes a rowwise bound $`\mathbb E[1/\max(S,1)]\le c/k`$. A singleton row violates it. The converse here needs no such restriction. Their least-squares upper bound concerns exact site recovery. The proof checked here uses likelihood.

[Scarlett and Cevher, Theorem 2 and Appendix C.4](https://arxiv.org/pdf/1710.06766v1#page=14) already use side information leaving one unknown label among the sites of another label in a Gaussian example. Their [Theorem 4 (71)](https://arxiv.org/pdf/1710.06766v1#page=16) treats approximate label recovery. What requires checking here is the information per thinned observation with multiple possible deletions and the conversion from arbitrary simultaneous union answers to symbol errors.

The comparison uses the research index, semantic and terminology searches for noisy quantitative group testing, pooled labels and thinning, and primary texts. The local literature coverage included November 10 S2AG computer science, July Crossref, December 25 arXiv metadata and selected December 23–26 OpenAlex records in 2026. Citation searches included preprint and publication identifiers. I could not verify equivalence of the [ISIT edition](https://doi.org/10.1109/ISIT62367.2026.11653730) with the 20 April preprint v2, or inspect a [Zenodo citation lead](https://doi.org/10.5281/zenodo.25536025). Priority remains open.

**Scope for reuse.** This closes the stated structural check with a known partition, known detection rate and a fixed nonadaptive budget. It gives no verdict on other claims in the pinned files, including blind disclosure, feedback, least squares, or the physical observation model. Applying the rate to a decoder with bounded running time would require an efficient estimator with the same error guarantee. No efficiency claim follows from the finite likelihood search.

## Replay and assurance

The asymptotic statement is a hand proof. [Affinity.lean](Affinity.lean) proves `CountAffinity.separation` and `CountAffinity.average` for finite inputs given the stated moment constraints. The parent's `ChannelDeletion.split` and `ChannelDeletion.budget` cover the survivor and averaging algebra under their hypotheses. All four report only `propext`, `Classical.choice` and `Quot.sound`. Neither formalization covers the prior construction, derivation of all moment inputs, information argument, Fourier estimate or final counting.

[check.py](check.py) enumerates 5,040 and 151,200 layouts with deletions for small groups. All 70 and 252 supports respectively have equal weights. It verifies 15,232 restricted row charges, the fixed-group example, three inconsistent-answer boundaries, and 2,064 integer difference and noise cases with exact arithmetic. Floating point tests cover 14,560 affinities, 15,008 density ratios and 50,724 counting inequalities, including $`d=k2^k`$ and $`k=10^8`$. These are finite controls. The two source replays also passed, including 1,311 deletion profiles and 89,230 histogram comparisons. Running other controls in those files does not extend this verdict.

From the repository root with Lean 4.19.0 and a built sibling Mathlib dependency at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-counts"
src=3fadfa61516fcc0cdf6b49c22926f2cd976c7774:$base/cr-channel
mx=f811b73867047803d167a13f3fec04392fc4fefd:$base/cr-early
git show "$src/deletion.py" | python3 -B -
git show "$mx/thinning.py" | python3 -B -
python3 -B -Werror "$dir/check.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
file="$PWD/$dir/Affinity.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
  git show "$src/Deletion.lean" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
)
```
