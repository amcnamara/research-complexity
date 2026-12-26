# Proof comparisons and verification

## What is used

The [parent simultaneous test](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/aggregate.md#model-and-scope) allows any number of tests and charges every fair pass. The [cyclic proof](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/neighbors.md#a-forced-decrease) controls jumps around an ordered list. Here the [sufficient hypothesis](partners.md#vector-and-deterministic-hypothesis) controls empty rectangles at several scales. Its consequence is a lower bound on **ordered pairs sharing a deficient partner**. [The earlier per-label example](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/ranks.md#a-separate-family-for-each-possible-broken-position) has a different high distribution for each designated position. In [the full obstruction](construction.md) one distribution works for all tests, with a constant upper likelihood ratio on every fixed multiple of the arity in raw bits.

Relevant primary comparisons are as follows.

* [Hoory, Linial and Wigderson, Lemma 2.5](https://www.math.ias.edu/`avi/PUBLICATIONS/MYPAPERS/HLW06/hlw06.pdf#page=16) give the spectral mixing estimate for regular graphs. For the analogous bipartite matrix of the top $h$ matchings a second singular value at most $`C_1\sqrt h`$ would suffice for (1). Subtract the constant component from the indicators on both sides and apply the norm bound to obtain $`h|A||Q|/b\le C_1\sqrt{h|A||Q|}`$ for an empty rectangle. We prove the weaker property needed here directly. The estimate must hold for a whole sequence of suffixes.
* Compare [Explicit two-sided unique-neighbor expanders, Definition 1.1](https://arxiv.org/pdf/2302.01212#page=3) for expansion of small sets in a biregular graph. We use random matchings with growing right degree, ask only for row sets up to a specified size, and need two vertices of multiplicity one at a **common** row in each nonempty subset. The counting proof of (6) gives this directly. The resulting [two-color independence statement](patterns.md#conditioning-on-a-small-set-of-sign-products) is used after conditioning on row products.
* [Kothari, Mori, O’Donnell and Witmer, Definition 5.10 and Theorem 5.12](https://www.cs.cmu.edu/`odonnell/papers/csp-sos-lower-bounds.pdf#page=21) define distributions on small constraint subgraphs and prove equality of certain marginals after closure. Our law is one actual distribution on full high words. We need a pointwise upper bound even for very unlikely bit patterns, including many partial block observations. Independent selection of the affected rows, a bound on the large-set tail and the paired count estimate (12) establish that distinction.
* [Kaniewski, Lee and de Wolf, Theorem 9](https://arxiv.org/pdf/1411.7280#page=6) give the characterization by nonnegative literal degree for query complexity in expectation. The conversion of a decision tree to a nonnegative sum along paths is standard. The support of the scored conjunction adds to each path width here. The uniform density bound applies before averaging the test randomness or noise.

Other searches covered ordered induced matchings, dispersers, monotone comparisons, conical juntas and local conservation. The local graph reported stale lexical matches. The academic index reports S2AG CS dated 2026-11-10 with citing years from 2020, Crossref to arXiv through 2026-07, and arXiv metadata through 2026-12-25. Preprint and published citation lookups included 1411.7280 and `10.1007/978-3-662-47672-7_62`, 1701.04521 and `10.1145/3055399.3055485`, and separate DOI lookups for the mixing survey and the conical junta composition paper. The S2AG reference lists for those lookups were empty locally. For the expansion comparison both 2302.01212 and `10.1145/3618260.3649705` returned 45 S2AG references and 18 citing works. Citation matches and the selected linked versions are partial coverage. No priority claim or independent verification is recorded.

## Replay

Run from this ticket directory. Use an already compiled Lean 4.19.0 project in `$mathlib_project`. A temporary loss of the shared compiled Mathlib dependency had been reported during the run. All required imports and the pin were present before the Lean checks here. No restoration or dependency update was performed.

```sh
set -e
python3 -B scores.py
python3 -B phases.py
python3 -B middle.py
ticket="$PWD"
(
  cd "$mathlib_project"
  lib=".lake/packages/mathlib"
  test "$(git -C "$lib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test "$(cat lean-toolchain)" = leanprover/lean4:v4.19.0
  for dep in Data/Real/Sqrt Algebra/Order/BigOperators/Ring/Finset \
    Tactic/Linarith Tactic/Positivity Tactic/Ring
  do
    test -s "$lib/.lake/build/lib/lean/Mathlib/$dep.olean"
  done
  export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
  for module in Partners Phases
  do
    lean --trust=0 -DwarningAsError=true "$ticket/$module.lean"
  done
)
```

[Partners.lean](Partners.lean) checks three finite implications for the rank bands. [Phases.lean](Phases.lean) checks the two colors lemma for every nonempty subset, a numerical estimate for the signed count tilt, the Cauchy bound and the score comparison. The seven axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The full proofs, in particular the binomial likelihoods, probability laws, existence of the incidence graph, asymptotics, circuit accounting and host graph application, are by hand.

* [scores.py](scores.py) checks 2,088 lists of matchings after normalizing the first permutation, including repeats. The small sizes in blocks and ranks are $`(3,4),(3,5),(4,3)`$. It covers 87,936 tight lists, 77,088 occupied bands, 672 instances meeting the density test, 1,344 ordered pairs and the exact weighted law of the deficient set. It also checks 18,737 pattern bounds and 9,162 noise windows with fixes.
* [phases.py](phases.py) uses a smaller four-part wiring for exact checks. It tests both colors on 130 row sets, a four-row square violating independence beyond that size, the thinning identity at all 4,096 sign assignments, 3,324 off-promise insertions and 12,288 selected ranks with 6,144 breaks. It also tests 209,049 pairs of count patterns in mirrored bands on blocks of length 256, using a rational linear bound on the root mean square for the sampled lengths.
* [middle.py](middle.py) checks 932,093 instances of the filling atom ratio for even lengths from 8 through 128 and the rank, capacity, shift and three-partition margins at 1,001 sizes of the actual construction. These arithmetic checks use exact integers.
