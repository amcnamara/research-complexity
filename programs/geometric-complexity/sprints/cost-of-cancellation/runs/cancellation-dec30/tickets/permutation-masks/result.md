# What overlapping permutation tests charge

**BOOLEAN · [signed circuits](../../../../../../OBLIGATIONS.md) · author candidate, 30 December 2026.** A minimum binary support circuit can reuse a positive fraction of its physical maxima in disagreements with equivariant predictions on exponentially many overlapping permutation slices. These are actual forward and backward responses. Adding up the disagreements as fresh operations fails. A separate lower bound measures the rank by which the internal coefficients of a cheap correlation circuit must vary from fixed choices.

## Results and boundaries

Use $b$ selectors, $b$ left labels and $q=b$ right labels. The correlation price dimension is $`D=3b(3b+1)/2`$. Count a binary maximum once, allowing arbitrary signed affine reuse, fan-out, skips and depth. All graphs and dictionaries are fixed before the prices. Uniform permutations are used to measure coverage, with no random choices or error needed in the circuits.

| Evidence | Guarantee | What remains free |
|---|---|---|
| [Paired paths](paths.md) · `8777da155117510eb35591b46a47f46dc76840d0` | One minimum all-price binary path graph with $`G=\Theta(b^2\log b)`$ and exact $`(A-B)X`$ differences on every partial permutation. A constant fraction of the same gates give live disagreements across many slices. | This hull has dimension $G$ and uses route-dependent test prices. Identifying paired prices fixes ambient differences per address at less than twice optimum. |
| [Original prices](local.md) · `02bf5c3436730c40963a637714a421576c5ece83` | At $`O(D\log D)`$ maxima one global real support graph contains all correlation words with true individual slacks and actual winner continuations on the original partial-matching prices for independent $`W_{aj}\in[1,1+1/1024]`$, $`P=4b^2`$. | Added real vertices and extra tied completions of same-side bits. Exact binary agreement on an open neighborhood of the convex test hull uses a projection. |
| [Backward coefficients](sections.md) · `e9ba44f97ea2cb2385c1fb8bb493d55a9ed8f394` | At that budget, versus any fixed linear right inverse of the raw gradient map, the rank of the actual correction is at least $`(1-o(1))b`$ on typical repeated binary matrices and $`(1-o(1))b^2`$ on typical alternating orders. | The kernel of the raw map may supply many changes. A linear section can be chosen after the graph, before sampling. |
| [Many pivot lists](trim.md) · `c0d83c1eac21cad8d51a8a18cea258ac4fe7bb5f` | On permutations of $m$ labels with $`m=\Theta(b)`$, the improved bound is $`(1-o(1))m`$ versus a fixed linear section. For arbitrary fixed address lifts the more general inequality below applies. | The two measures are ranks of defects, with no general bound on amortized gate cost. |

**Quantifiers.** For the path result fix a comparison on each square whose multiset of membership functions is invariant under independent row and column relabelings. Take one uniform full permutation, restrict to every set of at least half the rows and its image, and set the rest to zero. With probability $`1-2^{-\Omega(b\log b)}`$, each restriction has $`\Omega(G)`$ live disagreements against its comparison. Averaging gives many physical labels disagreeing on a constant fraction of these restrictions. The same argument permits any preselected list of $`2^{o(b\log b)}`$ comparison systems. A prediction chosen after seeing just one permutation could agree there by taking constant membership functions. For arbitrary cheap redesigns of these controls the general robustness argument gives order $`qb`$ disagreements per large slice. The stronger fraction is for the displayed minimum implementation.

**Conditional cost for the actual target.** In a genuine signed graph, take any fixed preimage of each matched endpoint difference under the raw gradient map. On each active list, $c$ is the rank of rectangle defects in the selector and left label, and $d$ is the rank of matched evaluations on the part of the span with zero defects. For $`G=O(D\log D)`$, typically

```math
d+c\frac{\log\log m}{\log m}\ge (1-o(1))m .
```

The estimate holds for all realizing open patches and choices of incident continuations. A fixed linear section gives $c=0$. For lifts valid unchanged on every matched context, $d=0$ and $c$ must be superlinear. If $`d\le\alpha m`$ and $`c\le\beta m`$ on even a constant fraction, with fixed $`0\le\alpha\lt1`$ and $`\beta\ge0`$, then $`G\ge m^{2+(1-\alpha)/(1+\alpha+\beta)-o(1)}`$. In particular zero defects and zero changes force $`\Omega(qm^2)`$. The proof counts many encodings of one matrix using one list of slot labels. The same labels can appear in distinct encodings. These necessary bounds apply after taking the recession graph for bounded absolute error on all real prices.

**First gap and next test.** There is no unconditional gain in gate count beyond $`D\log D`$ here. The product in the second row admits a concrete spurious continuation. At an empty-right winner it can set a right-right pair to one with both endpoints absent. A distinct test would require the whole incident gradient set to obey the pair implications at each tied face. Can these implications bound the dimension of the changes available from a common kernel on many slices, even when arbitrary consistent continuations are selected? A proof must charge the original labels only once. Individual correct slacks, fixed endpoint differences and presence of every required continuation all survive the second control.

## Dependencies and prior comparison

* The [Hamming report, (4)–(5)](../../reports/2026-12-30-075327-hamming.md#a-quantitative-cost-of-breaking-symmetry) at `ff6899888e36814958d2dd2fe5b50cc579904cb4` supplies the small-orbit and robustness argument. Its set-separation examples allow arbitrary masks. The paths here realize the numerical map by actual continuations. The external support input is [Kaibel, Pashkovich and Theis, v3 Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15), also [journal](https://doi.org/10.1137/110839813) and [proceedings](https://doi.org/10.1007/978-3-642-13036-6_11). The [later packing comparison](../../reports/2026-12-30-082327-binary-packing.md) at `3d09dd07652d38b3fa65768b52fa40952a18f76f` measures nonlinear dimension of patterns on **all** binary matrices.
* [Beneš routing](https://doi.org/10.1002/j.1538-7305.1964.tb04102.x) and [Kannan, v4, pp. 3–4](https://arxiv.org/pdf/cs/0309006v4#page=4), [journal](https://doi.org/10.1109/TC.2005.84), give the classical rearrangeable network. See also the [earlier comparison](../third-batch/comparison.md#sources-and-attribution) at `3f7e98bd5c274248c804e565821504243e3adb65`. The steps here are to pair routes in a minimum binary graph, evaluate each fixed pair across all rows and decode permutations from mistakes on the routes actually traversed.
* The [two-slot calculation](../ordered-residuals/residuals.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` and the [split graph](../ordered-residuals/controls.md) at `80d0df1767671facd1e319a1d6ae21d9fc8e574b` motivate the numerical requirement. [Gradient fibers](../gradient-fibers/fibers.md) at `358b4370d8d081932f363181945bc82311a326cb` counts words over one endpoint with outside choices fixed. [Marked slots](../aligned-columns/marks.md) at `017b171e3526ab4643b08206705f2b14f763c5eb` measure rank after partly removing cancellations. Here all coefficients remain available, and the same active span must carry an entire graph of a linear transformation. [Asymmetric exceptions](../broken-symmetry/result.md) at `99aafda93981300a3951a9304f5c920f38526d2a` concerns nonnegative lift decompositions. Its remainder rank is a different resource.
* The [classical packing criterion of Edmonds, Theorem 2](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p73_A1b.pdf#page=2) describes the density inequality in [the refined count](trim.md). That note proves the needed direction from minimization, counts ordered pivot choices and decodes a partial action from the remaining payload. The [Ajtai–Komlós–Szemerédi network](https://doi.org/10.1007/BF02579338), also [STOC](https://doi.org/10.1145/800061.808726), supplies the sorting budget. [Goemans, Theorem 3](https://math.mit.edu/%7Egoemans/PAPERS/permutahedron.pdf#page=4), [journal](https://doi.org/10.1007/s10107-014-0757-1), gives a lifted sorting relation. The [earlier histogram](../dense-mixtures/histogram.md) at `bcc45c9f1a86fdc5ef9403eb651c5b9d101dba35` uses witnesses for band totals. The present disjoint-interval case recovers them with gates by reversing the network on a Lipschitz prefix.

**Priority open.** Searches on 30 December 2026 included permutation routing, symmetry of extended formulations, linear data structures, sparse dictionaries, sorting with Lipschitz tags and matroid packing. The academic index included S2AG CS v2 of 10 November 2026 with CS-to-CS links for citing years from 2020 and abstracts from 2018, Crossref-to-arXiv July 2026, and arXiv snapshot 316 with selected updates through 29 December. Reference and citation searches used the linked preprint and publication identifiers where available. Coverage is incomplete. For example the Beneš and Edmonds journal seeds lacked resolved local S2AG records. The two AKS identifiers gave very different citation coverage. Preprint checks do not certify final edition numbering. Live metadata for the Kannan and symmetry journal identifiers failed in the shared queue and several further lookups remained pending. The cited theorem locations refer to the inspected versions.

For reproducibility the late programs search with lexical and semantic matching had digest prefix `f73a01c7c6053e`. Its top three for `backward rank` were `bit-two-orientations/checks.py`, `ordered-residuals`, `aligned-columns`. For `equivariant permutation` they were `framed-period`, `broken-symmetry`, `permutation-masks`. For `Lipschitz sorting` they were `sim-band-interior/Order.lean`, `permutation-masks/Gather.lean`, `permutation-masks/local.md`. Self-hits come from intermediate publications. The earlier search already located the histogram calculation. The pinned evidence above controls the comparisons.

## Verification

Replayed the four Python files and eleven Lean lemmas. The separate notes identify the hypotheses and outputs of each check. No independent verdict. The general graph, rank and counting arguments are hand proofs. For the Python checks run the following from this ticket directory.

```sh
for test in paths sections local trim; do python3 -B "$test.py" || exit 1; done
```

In the checkout with the pinned sibling Mathlib build, run from the repository root.

```sh
ticket=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/permutation-masks
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Routes Sections Gather Trim; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file.lean" || exit 1
  done
)
```
