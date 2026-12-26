# What was checked

## Scope

The [exposure estimates](exposure.md), [incompatible partitions](separation.md), [several-partition theorem](overlap.md), [bound on total uses](reads.md), [transverse separation](transverse.md) and [native application](native.md) are hand proofs. In particular the induction over partitions, asymptotic simultaneous incidence bounds, arbitrary-word quantifiers, information inequalities and transfer to all graph inputs have not been formalized here. The proof of (8) for overlapping partitions uses the earlier [deletion profile, (6) and (7)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) at a polynomial cutoff. It would remain conditional on that estimate in any verification omitting its proof. Independent review and priority are open.

## Replay

Run the four Python files here with Python 3. The scripts use the standard library.

```sh
python3 -B blocks.py
python3 -B sampling.py
python3 -B transverse.py
python3 -B reads.py
```

* [blocks.py](blocks.py) checks 528 chunk subsets, 125 row selections, 102,400 count vectors and 675,840 insertions, with 65,860 high vectors and 11,512 breaks, 80 size checks and 6,404 affine row supports. The latter check uses the corrected cap $`9b`$ for the smaller auxiliary pool. The smaller finite instances test the wiring, ordered-pair bound and nonuniform list construction.
* [sampling.py](sampling.py) uses exact rational probabilities on three systems of three overlapping partitions of eight labels. The 758 positive outcomes include selection and extra retention coins. It checks 100 conditional pair probabilities, 738 surviving pivots, 12,496 fair fibers and 47,508 instances where a deletion certificate must survive maximizing the other live groups. It also checks the factorial inequality in (12). These are finite identities for the sampling step, independent of how one justifies discarding sparse double coverage.
* [transverse.py](transverse.py) checks the product bound for 609 sampling distributions by exact fractions and the scaled wiring on 12,000 individual insertions on random chains. It checks the two occurrence charges in 41,472 configurations covering all selections of at most one variant per row in a four-by-four array, with sampled zeros and partitions. The seed is fixed in the file. The finite ranks are adjusted to fit these arrays. The estimates in growing dimensions do not follow from these runs.

* [reads.py](reads.py) tests 5,670 restricted pairs of increasing functions, all 2,079 coarsenings for the integer partitions of 16 and nine cutoffs, and 1,000 rational parameter choices. A first check exposed a bad estimate for merging a short remainder into a kept large part. The proof now charges that entire part separately in each partition and the replay checks the corrected bound.

With this directory as the initial working directory, the formal checks used the shared checkout at its pinned revision. The following replay stops if the requested compiled inputs are unavailable. It does not invoke Lake or change dependencies.

```sh
set -e
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/../math"
lib=".lake/packages/mathlib"
test "$`(git -C "`$lib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat lean-toolchain)" = leanprover/lean4:v4.19.0
for dep in Data/Real/Sqrt Algebra/Order/BigOperators/Ring/Finset Tactic/Linarith Tactic/Positivity Tactic/Ring
do
  test -s "$`lib/.lake/build/lib/lean/Mathlib/`$dep.olean"
done
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
for file in Blocks Sampling Charge Reads
do
  "$`HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "`$ticket/$file.lean"
done
```

A temporary interruption of the shared build was reported earlier in the run. All required compiled imports were present for the checks on this ticket. All twelve declarations replayed together. No restoration or update was used.

* [Blocks.lean](Blocks.lean) verifies the success probability conversion in (2), the bound on eligible rows from the second moment of incidences and the conversion from repeats to shared occurrences.
* [Sampling.lean](Sampling.lean) verifies the product comparison on merging, one class of shared pairs in (11), pointwise truncation and the weighted probability estimate from (10) and (11) with $`r=\beta M/4`$ and $`b=AM`$.
* [Charge.lean](Charge.lean) verifies the total occurrence bound with large part size at least $`H^2`$ and light multiplicity cap, as well as the equalization inequality for the sampling product.

* [Reads.lean](Reads.lean) checks the simultaneous slack in the exponents, the sum of the individual mean bounds and the bound using the original pivotal counts after fixing some labels.

The axiom printouts list only `propext`, `Classical.choice` and `Quot.sound`, with `Classical.choice` absent for `CertificateBlocks.shared`. Repository rendering checks use `node graph/github_math.cjs` on the evidence and `node --test graph/test_markdown_math.cjs` with a temporary index for staging.

## Prior comparisons

* [Paturi, Pudlák and Zane, §2, Lemma 2 and Fact 3](https://cseweb.ucsd.edu/%7Epaturi/myPapers/pubs/PaturiPudlakZane_1999_cjtcs.pdf#page=9) give the coding comparison for a bounded-width CNF. Forbid the local zero patterns of each required position. With $`P/8`$ isolated directions and width $k$ the resulting direct bound is $`2^{-P/(8k)}`$ on the fraction of words. The new gains here require information about the arrangement of the labels. No result for an arbitrary width-$k$ CNF follows.
* [Lecomte, Ramakrishnan and Tan, §1.3, informal Lemma 1.2](https://arxiv.org/pdf/2205.02374#page=5), also [CCC 2022](https://doi.org/10.4230/LIPIcs.CCC.2022.19), relate the information a vector of local answers reveals about an input bit to how many answers query it when the vector determines weight. In (3) the extra information is in a choice of partition under a possibly conditioned law. Every required answer is already high.
* [Lecomte and Ramakrishnan, v2, §3, Theorem 2 and the preceding construction](https://arxiv.org/pdf/2609.34029v2#page=7) allow interactions between the weights of different blocks by testing distinct residues after shifts. Increasing one block weight can create a collision. The resulting test need not be increasing and does not furnish the monotone zero certificates required by the block predictor here.
* Within the program, [the earlier length estimate (12)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#short-certificates-in-blocks) already handles a short certificate under a single fixed grouping. [The earlier failure of local scores](https://github.com/amcnamara/research-complexity/blob/2c4469009bb0772185ea562d9e1609c88fa8e7eb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-scores/result.md) still allows that predictor. Here the fixed partition can incur another exponential loss inside the pivotal event even with a total size budget. [The earlier overlap criterion](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/overlap.md) groups **neighboring outputs** for a noisy observation. The theorem here covers **input labels** and samples them before revealing values. These criteria have different hypotheses.

Searches used the program and historical indices and the local academic graph for pivotal deletions, monotone CNFs, maximal independent sets in hypergraphs, minimal transversals, threshold conditions and composition complexity of majority. The local program search was lexical. The academic snapshot covers S2AG computer science through 2026-11-10 with citing years from 2020, Crossref to arXiv through 2026-07, and arXiv metadata through 2026-12-25. Reference and citation lookups included the coding lemma conference identifier `10.1109/SFCS.1997.646146`, `2205.02374`, its CCC identifier, `2412.20493`, `2601.04072` and `2609.34029`. The CCC identifier did not resolve in the local graph, and the conference coding record lacked outgoing references there. The linked primary versions control the comparisons. The search leaves possible earlier or independent results unresolved.
