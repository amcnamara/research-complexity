# Evidence and replay

**Status.** These are candidate bounds for the [local obligation](result.md). The main dichotomy at inverse-cubic miss probability remains open. No independent review or priority determination for this extension is claimed.

## Comparison and attribution

* The supervisor proposed isolating the unique distinct list on the [submask cube](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/result.md) and testing several planted collisions. The exact orientation retains the same isolation degree if every collision is covered at every seed and even one seed rejects the special list. Here the permitted errors have the opposite direction. [Chistopolskaya and Podolskii, v2, p. 2](https://arxiv.org/pdf/1810.08668v2#page=2) record the parity degree comparison. The [exact component bound](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/gates.md) motivates the separate [cut test here](gates.md).
* [FIBER](https://github.com/amcnamara/research-complexity/blob/6834c6d366f40fe5f3cc71faa2977f30c83aca84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber/fiber.md) studies a small image on **distinct** lists. Its weighted partition and the [LOCAL pair argument](https://github.com/amcnamara/research-complexity/blob/8d2c5199d2bb239e643176c0c4353a743c1bcb76/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length/result.md) yield the [length-free comparison](bounds.md). The [reviewed forward construction](https://github.com/amcnamara/research-complexity/blob/023df3eddef9444c2b40475385804af9ee0959cb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-error/review.md) rejects repetitions without error. Negating that decision does not place the collision images in a small accepted set.
* [FIBER's published intermediate calculation](https://github.com/amcnamara/research-complexity/blob/9d02e7ee747f63be8b8cd618ee0882ebdd8b6f0f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber-width/spectral.md) supplied the Fourier norm and placement method. [The reverse argument](spectral.md) uses the union of all accepted fibers. It needs pointwise error control on colliding lists to handle every repeated-symbol pattern. [FIBER's thinning test](https://github.com/amcnamara/research-complexity/blob/625dc5353dd59137633724179f55f167e7f1a1dc/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber-width/thinning.md) needs an extra moment bound, including on errors, for a different transfer. Here a sparse support count alone need not control the high-order moments.
* The external degree input is [Sherstov and Thaler, 16 September 2019, Theorem 3.3](https://arxiv.org/pdf/1909.07498#page=8), published in [CJTCS 2023](https://cjtcs.cs.uchicago.edu/articles/2023/3/contents.html). The exact one-hot domain and allowed error range enter at the last step of [the spectral estimate](spectral.md). For the AND upper bound see [de Wolf, v2, 15 February 2008, Theorem 1](https://arxiv.org/pdf/0802.1816v2#page=2) and the [journal record](https://doi.org/10.26421/QIC8.10-4). These published results are external to the formal checks.
* [Byramji and Impagliazzo, APPROX/RANDOM 2025, Proposition 15 and Remark 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol353-approx-random2025/LIPIcs.APPROX-RANDOM.2025.55/LIPIcs.APPROX-RANDOM.2025.55.pdf#page=12) give the simulation with a balanced gadget. [Here](planting.md) four pairs realize the gadget in the specified word alphabet. We use a geometric tail and the alternating sum over several switches. The simulation is for each short test separately.
* [Wigderson and Yehudayoff, Theorems 1.6 and 1.7](https://www.ias.edu/sites/default/files/math/csdm/11-12/awigderson_population_recovery_and_partial_identification.pdf#page=8) use partial identifiers for recovery of distributions on a known finite population. See also [Machine Learning, 2016](https://doi.org/10.1007/s10994-015-5489-9). Our [interpolation](scores.md) instead needs a whole-cube partition of unity, exact rejection outside the support and a trade between adaptive reads and absolute coefficient sum.
* [Špalek, 31 March 2008, Section 3](https://arxiv.org/pdf/0803.4516#page=3) uses square layers for the OR dual polynomial. [The example here](obstruction.md) uses a consecutive initial segment followed by translated, spaced squares. The initial segment puts almost all the negative mass on a set small enough for the arbitrary decoder. The example supplies output laws alone.

The 27 December UTC comparison used published program records, history, lexical and semantic matches, the local academic graph, public searches and primary statements. Topics included randomized parity lifting, disjointness, sparse distribution recovery, low-order marginals, vanishing-error degree and dual polynomials. The local history graph reported staleness. The S2AG CS v2 snapshot was dated 10 November 2026, with citing years from 2020 and abstracts from 2018. The arXiv snapshot had updates through 25 December and Crossref to arXiv through July 2026. Inbound and outbound S2AG counts were $`5/33`$ for the 2025 lifting DOI, $`21/20`$ for the earlier stifling paper, $`8/0`$ for the population recovery DOI, $`7/0`$ for arXiv `0803.4516`, $`5/0`$ for `1909.07498`, $`11/0`$ for `0802.1816` and $`6/0`$ for `1810.08668`. Up to three records per direction were sampled for the first and two for the others. The journal and preprint identifiers are not always merged. Missing references and late updates limit coverage.

## Verification boundary

The following nine declarations check on Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Each axiom report lists only `propext`, `Classical.choice` and `Quot.sound`.

* [Plants.lean](Plants.lean) checks `ManyPlants.cancel`, `prefix_bound` and `transfer`. They prove alternating cancellation, the unnormalized prefix bound and the score comparison from the layer assumptions.
* [Scores.lean](Scores.lean) checks `SparseScore.correction`, `vanishes` and `detects`. They prove the imbalanced correction identity and both sides of the squared-distance test from the interpolation hypotheses.
* [Recovery.lean](Recovery.lean) checks `SparseRecovery.contexts`, `private_count` and `flip`. These are the common-context injection, private-switch encoding count and involution estimate.

The probabilistic simulation, joint laws in the gate argument, score recursion and budgets, Fourier approximation, degree comparison and asymptotics remain hand proofs. The coupling argument and first-moment growth estimate are also hand proofs. The finite tests below do not prove the asymptotic claims.

[checks.py](checks.py) uses exact arithmetic. It generates $36$ small parity trees with a fixed seed. The shared-transcript check uses another fixed seed. The remaining tests use enumeration or exact counts.

| Test | Result |
|---|---|
| Direct three-block law and simulated output, with tail bounds | $288$ comparisons |
| All Boolean functions of prefixes of lengths zero through three on seven switches | $1946$ function and order pairs |
| First moment from nonzero singleton activity on five through ten switches, prefixes of length at most four | $1387755$ rule and layer cases, aggregated by the number of active singletons |
| Two groups of three blocks, random adaptive shared prefixes | $658$ assignments on good groups in $512$ trials, including $10$ trials with both groups good |
| All nonempty subsets of three-bit strings | $2040$ membership tests and $765$ adaptive extensions for $`T=2,3,5`$, including probability padding |
| Placement of two symbols into four slots over four labels | $1024$ character and input checks, with survival probability $`1/8`$ on distinct symbols for this toy alphabet |
| Signed layers, $`7\le w\le14`$ | $2641$ exchangeable prescriptions including normalization. The checked tail was below $`m^{-5}`$ |
| Five switches with one possible interfering neighbour per switch | $32768$ private-switch counts |
| Variable masks in five slots, then individual pair contexts | $2048$ assignments for the second moment and $320$ comparisons of the control bit |

The first coupling test failed when the dictionary of remaining assignments retained the order inherited from before pivot substitution. Iterating in that order could change the next choice using an unconsumed switch. The corrected test uses the lexicographic order of the **remaining** block coordinates for both pivot selection and completion. This implements the proof's requirement that unconsumed switch values play no role in the prefix simulation.

Run from the repository root with assertions enabled, Python 3.14 and the indicated sibling mathlib build.

```sh
D=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-error
python3 -B "$D/checks.py"
export LEAN_PATH="$(python3 -B -c 'from pathlib import Path; print(":".join(str(p.resolve()) for p in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if p.is_dir()))')"
for file in Plants Scores Recovery; do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -t0 -DwarningAsError=true "$D/$file.lean"
done
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Test encoders whose accepted images have a bounded number of ones, permitting many distinct-side reference strings and unrestricted activity on misses. The single-reference version is covered by [the activity bound](activity.md). The signed layers show that a proof treating only the marginal laws of short output tests misses the central difficulty. One possible further test is to compare observations of the same encoded input under several correlated changes to planted positions.
