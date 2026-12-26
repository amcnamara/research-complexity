# Reuse across counts and spectral levels

DEPEND · `rep-dec25/cr-reuse` · 26 December 2026 UTC. Started at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1`. Candidate evidence for [reuse](../../../../../../OBLIGATIONS.md). The general obligation remains open.

## Decision

The full count histogram, geometry of every count level and the number of components needed on each level can all agree while the global label cost varies from one to order $`\sqrt n`$. This occurs inside positive K-pairwise models. A single list can serve many levels. A lower bound must test what a term contributes **across** them.

* [Equations (1)–(6)](reuse.md) give the matched family and a general clipped likelihood test. At fixed $`0\lt\epsilon\lt\rho/2`$ the cost with $m$ fair coordinates in the reference is $`\Theta(\sqrt m)`$ labels. The coefficient of $`\log_2\sqrt m`$ in the minimum label entropy is $`\rho-2\epsilon`$, even though fixed addresses pay coefficient one. One component suffices at and above the threshold.
* [Forest theorem (11)–(14)](forest.md) replaces $m$ by the mean number of components containing an odd number of marks under independent edge retention on a reference forest. It computes this number in linear arithmetic work. One weighted count chosen in advance achieves the upper bound. This is a criterion for alternating potentials with a specified reference, including bounded likelihood changes to that reference.
* [Joint test (7)–(9)](composition.md) gives a rule for composing with the checked two-scale spectral source. With one hidden label, unrestricted cross interactions and error $`0.27`$, two sources that separately fit with one component can together require order $`\sqrt n`$ labels. The joint error differs from both the maximum and the sum of separate errors. The proof imports the earlier dense fluctuation argument and checked upper construction.

All lower bounds allow arbitrary strengths, complete graphs and limits. All fixed positive error upper orders use finite coefficients. The quantity charged is representation size. Sampling, precision and learning require separate accounting. The construction changes no class-program claim.

### The same composition rule for forests

In [the joint rule](composition.md#source-and-rule) replace the count law by [the forest source](forest.md) and $m$ in the prices by $`R_F`$, its expected odd-component count tending to infinity. Then (8) and the ordered regime table still hold with that substitution. For the upper, keep $A'$ when ignoring parity. Under $A'$ parity is asymptotically fair and the likelihood is uniformly $`1+\rho\chi+o(1)`$ by the bound on $`\mu`$ in the forest proof. Otherwise (11) fits to fixed slack for $`O(\sqrt{R_F})`$ labels. For the lower, smooth and clip relative to $`A\otimes U`$ since the full target is bounded by a constant times that product. The conditional divergence of the spectral word is controlled exactly as before. For the signed term fix the spectral word and noise, then use the forest random coloring in $A$ to replace $`b_m`$ by $`\mathbb E b_F=O(1/\sqrt{R_F})`$. No randomness from that proof is given to the list. This corollary needs independent source registers. It is a deduction after formulating the forest theorem.

## Verification and dependencies

The first decisive test tried to defeat per-level addition with an oscillating count and a single quadratic spanning its levels. Later predictions recorded before calculation included varying the number of fair bits at the same histogram, interleaving the three bit scales in the spectral product and the odd-component test. These are within-model tests. They do not constitute independent replication or a prediction in a second research program.

| Evidence | Coverage |
|---|---|
| [Lean](Clipping.lean) | `CollectiveReuse.mixture` proves (3) for arbitrary finite arrays from the signed threshold bound. The input densities already include the label probabilities. The proof includes the finite layer sum, clipping error and individual mass charges. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero, warnings fatal. All four declarations use only `propext`, `Classical.choice` and `Quot.sound`. No formal proof of the Gaussian, forest or asymptotic statements is claimed. |
| [Finite checks](check.py) | Exact fractions for 120 finite list cases on 5,772 cells, 6,096 words with dense mixtures and forced concentration, and 336 two-sign event comparisons. Cells group identical head words only by their counts. Rational Taylor bounds enclose all six example thresholds to width below $`10^{-9}`$, including $`0.29788\lt D(1/2,1)\lt0.29789`$. Forty conjugate-pair polynomial comparisons are floating point, maximum observed TV about $`5.4\cdot10^{-15}`$. |
| [Forest checks](forest_check.py) | Exact enumeration of 873 increasing parent arrays up to six sites, 2,619 marking cases, 34,392 edge sets and 50,362 word probabilities. Independent enumeration checks the recursion and minimum join, the assigned signs and the cycle failure. |
| Spectral inputs | Replayed [the checked thresholds](../../../../../../../../metrics/information-dec20b/j20-check-spectral-profile-limit.py) and [the dense controls](../../../../../../../../metrics/information-dec20b/j20-mix-dense.py) with Python 3.14.0, NumPy 2.3.4 and warnings fatal. The older NumPy 2.2.6 environment emitted arithmetic warnings on matrix products and was excluded from this verification. Neither finite replay proves the imported limit. |

Run from this ticket directory. Point `MATH_PROJECT` to a built checkout of the indicated Mathlib revision using the pinned toolchain.

```sh
python3 -B -W error check.py
python3 -B -W error forest_check.py
file="$PWD/Clipping.lean"
(cd "$MATH_PROJECT" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The proofs and scripts are restricted evidence. Seek independent review first of the selection of a single statistic in (14) and the two different conditionings of one list in (9). Failure of the earlier dense coupling would affect the spectral converse alone. A different discriminator is needed for nonalternating count potentials without a parity contrast.

## Prior work and search limits

* [Tkačik et al., equation (20)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003408) supplies the K-pairwise model. The [pinned constructor](https://github.com/orimaoz/maxent_toolbox/blob/82b4528675fed43beb1d90a1c06b43189afe023e/%2Bmaxent/createModel.m#L48-L63) has $`n+1`$ synchrony entries in addition to fields and pairs. This was a source and digest check, with no fitting to neural data. [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) concerns exact coverage by exponential families. It does not itself charge approximation of a prescribed positive law.
* [ABFR, Theorem 3.1](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf) supplies the classical parity threshold comparison, rederived in the count proof. The [indexed formal comparison](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Foundations/BooleanAnalysis/ParityPTFCorrelation.lean#L260) uses Lean 4.37.0 and was not imported. The random coloring, variance inequality and spectral comparison dependencies are named where used. Clipping and pricing the same list across the two tests require additional arguments.
* Searches included the program index, cumulative records, the semantic index, the December 23 comparison and screening ledger, the academic graph and public text under parity threshold correlation, Gibbs mixtures, K-pairwise counts, Ising forests and odd clusters. Some local vector indexes were stale. The offline sources include S2AG CS through November 10, arXiv metadata updated through December 23 and Crossref-to-arXiv through July 2026. The local citation lookup found 23 citing records for the ABFR conference DOI and 67 for the Tkačik seed, with the latter checked under both identifiers. Coverage of the 1994 journal edition and older random-cluster papers was missing or sparse. The Montúfar preprint had seven OpenAlex citation entries in the December 23 update. This was targeted screening only. Priority and independent correctness review remain open.
