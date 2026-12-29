# Verification, comparison and limits for many cuts

[Result](proof.md) · [Selection rule](pairs.md) · [Finite checks](check.py)

## Exposure and initial prediction

I wrote the four earlier WIDTH candidates on [selector width](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md), [signed cancellation](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md), [exact sums on several cuts](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md) and [approximation on two cuts](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/proof.md). I had seen the opposite-mask obstruction for three coordinates, the permutation-block method of Blaschke, Ball's matrix theorem and the unbalancing work of Alon, Kumar and Volk. This is a continuation with that exposure.

Before new comparisons I recorded an independent prediction of exponential rank for three and every fixed number of balanced cuts at the specified error. I planned to pick different crossing pairs for each cut, mix and round them respecting capacity one per group, then sum out all other positions before charging the final overlap. The first failure test was a group with no opposite pair across three cuts, including the case when different cuts rely on the same groups. I subsequently recorded a polynomial avoidance approach on two independent position choices per group. Minimizing the number of positions changed from a preferred choice reduces that argument to the familiar almost-cover theorem on a cube.

The [twelve-centre control](proof.md#three-cuts-without-a-common-crossing-pair) has no opposite pair in any stratum. On the other hand the [rotating packets](proof.md#what-the-bounds-do-and-do-not-settle) put a ceiling of order $`k/q+\log q`$ on what separate necessary rank inequalities of form (6) can force on their own. The candidate improvement is the selection and averaging for **given unrelated cuts** with unlimited signed cancellation, including a bound uniform in their number. An independent review is still needed.

## Prior work

* [Alon and Füredi, Theorem 1 and Lemma 1, page 79](https://web.math.princeton.edu/~nalon/PDFS/Publications/Covering%20the%20cube%20by%20affine%20hyperplanes.pdf#page=1), [1993](https://doi.org/10.1006/eujc.1993.1011), give the established cube fact underlying the [distance statement](pairs.md#how-far-is-a-feasible-choice-from-a-preferred-one). There is also a [formalization of the affine statement in PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Combinatorics/Polytope/CubeCover/AffineHyperplane.lean#L602). Our Lean proof expands integer products of arbitrary unary tests directly, without importing that library. We claim no novelty for the non-covering argument.
* For the related support principle see [Ivanisvili, Klein and Vershynin, v2, Theorems 3 and 4](https://arxiv.org/pdf/2310.13277v2#page=2) ([published](https://doi.org/10.37236/12756)), attributing Theorem 4 to [Linial and Radhakrishnan](https://doi.org/10.1016/j.jcta.2004.07.012). The latter principle rules out a nonzero function of degree below half the dimension supported on a single hyperplane involving all coordinates. [Sauermann and Xu, Theorem 1.1](https://arxiv.org/pdf/2507.00773v2#page=2) ([published](https://doi.org/10.37236/14725)) impose coverage through each vertex in each variable. Our forbidden equalities can ignore many coordinates. On the minimal subcube we require coverage of all vertices except one, with no per-variable coverage condition.
* [Ball, Theorem 2′, 25 September 1990 version](https://arxiv.org/pdf/math/9201218#page=4) ([Inventiones Mathematicae, 1991](https://doi.org/10.1007/BF01245089), established) is the additional premise of the [stronger fixed-cut exponent](proof.md#a-stronger-fixed-cut-exponent), including the sharp three-cut bias on multiples of three. The signed matrix, offsets and weights are specified there. The earlier [fractional argument](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#fractional-paths-with-simultaneous-bias) used paths with shared vertex capacities. Here each slot has its own simplex. The tie case uses at most one forbidden binary rounding per signed inequality. Neither (4) nor (7) needs the plank theorem.
* [Alon, Kumar and Volk, Proposition 2.4](https://arxiv.org/pdf/1708.02037v3#page=9) ([Combinatorica](https://doi.org/10.1007/s00493-019-4009-0)) give the rank rules used in the [earlier product argument](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/routing.md#the-competing-terms). Their unbalancing Theorem 1.3 is used by the exact parent with specially linked terminals. Here arbitrary selector patterns can leave disconnected stars, without the freedom to route between chosen terminal sets. The new argument uses independent positions within a group. For the original diagonal estimate see [Fan and Hoffman, Theorem 1.3, equation (1.5)](https://doi.org/10.6028/NBS.RPT.2246) and the [parent proof](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/overlap.md).
* The [Blaschke preprint, v2, 4 November 2026](https://github.com/chrisblaschke/expander-spanning-trees/blob/08916fc5a2b2c9023f6488edfa0b5a036e4793bd/README.md), Section 10, has [overlap bounds on permutation blocks](https://github.com/chrisblaschke/expander-spanning-trees/blob/08916fc5a2b2c9023f6488edfa0b5a036e4793bd/paper/sec-signed.tex#L91-L155) and a [support-exact result for sums of structured circuits](https://github.com/chrisblaschke/expander-spanning-trees/blob/08916fc5a2b2c9023f6488edfa0b5a036e4793bd/paper/sec-signed.tex#L380-L414). The latter can adaptively choose nodes of several trees and uses a complete bipartite minor of a spanning-tree instance. The paragraph immediately before that theorem already identifies three fixed balanced splits without jointly separated sets. Here the splits are inputs to the rank comparison, and a retained pair may contribute zero or the wrong sign to some of them.
* [Marosi, December 2026 manuscript on different variable trees](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex) works with an interaction model and in the signed case controls a sum of product norms. [Zhang, 25 December 2026, Theorem 7.2 and Proposition 7.3](https://zenodo.org/api/records/25632540/files/Zhang2026_Unstructured_SoS_PC_Euclidean_Tensor_Geometry.pdf/content#page=22) treats a graph consistency law, mixtures of squared amplitudes of low cut rank, and cancellation **inside** an amplitude at a cost in Frobenius norms. Our summands add directly to a law. There is no squaring of amplitudes and no bound on their norms. These manuscripts are comparisons only. For the uniform upper construction the [priced compilation](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#a-priced-representation) uses [Korhonen, v3, Theorem 1.1](https://arxiv.org/pdf/2104.07463v3#page=3) ([published](https://doi.org/10.1137/22M147551X)) to find bags.

I searched the program and historical collections, the semantic and literal public indexes, the offline academic graph and current web sources. Terms included unbalancing, approximation on permutation blocks, different variable trees, signed partition rank, cube covers, skew hyperplanes and planks. I checked both directions of the citation index for the Alon–Füredi and Linial–Radhakrishnan DOIs and the preprint and journal identifiers of Ball, Ivanisvili–Klein–Vershynin and Sauermann–Xu. Neither the Blaschke repository DOI nor the two Zhang releases resolved to a local citation corpus ID. I compared the indexed manuscript sources, including Zhang's later text. The local historical shard flagged staleness. The academic graph includes S2AG CS v2 of 10 November 2026, arXiv release 316 with updates through 25 December and July 2026 Crossref to arXiv links. The CS citation subset has citing years from 2020. Coverage of earlier mathematics, newer revisions and editions outside arXiv is incomplete. **Priority is open.**

## Replay

From the repository root with Python 3, the checkout history, pinned Lean 4.19.0 and the existing Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-many-cuts
python3 -B "$base/check.py"
(
set -e
build=$(mktemp -d "$PWD/$base/lean-XXXXXXXX")
git show 2392e9e1f409c0037d816b05db27f1476da3b1aa:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/Overlap.lean > "$build/Overlap.lean"
git show d36b88dc56c9ab85332ce5bc8b879b16b914b8dc:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/Routing.lean > "$build/Routing.lean"
cd lean
dir="../$base"
export LEAN_PATH="$build:$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Overlap Routing; do
  ~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true --root="$build" \
    -o "$build/$f.olean" "$build/$f.lean"
done
~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true --root="$dir" \
  -o "$build/Avoid.olean" "$dir/Avoid.lean"
~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true --root="$dir" "$dir/Prices.lean"
for f in Overlap.lean Routing.lean Overlap.olean Routing.olean Avoid.olean; do
  unlink "$build/$f"
done
rmdir "$build"
)
node graph/github_math.cjs "$base"/*.md
node --test graph/test_markdown_math.cjs
```

### Formal coverage

The temporary build uses the exact versions of [Routing.lean](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/Routing.lean) and [Overlap.lean](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/Overlap.lean) above. The nine declarations in [Avoid.lean](Avoid.lean) are described in [the selection proof](pairs.md#formal-coverage). [Prices.lean](Prices.lean) adds seven checks.

| Declaration in `Prices` | Verified step |
|---|---|
| `affordable` | Arithmetic of the rounded threshold in (2), including zero |
| `individual` | One common pair assignment gives each cut its own threshold determined by its certified count of split groups |
| `discounted` | (5) from products on the common matrix with the stated cross-dependence dimensions, applying `Routing.productSum` |
| `summed` | The overlap inequality before subtracting the exceptional term in (6), given rank bounds, normalized absolute masses, credits and the overlap lower bound |
| `average` | Removal of the cap for the separate weighted moments of the ranks |
| `rounded` | The integer inequality relating the hit count and its rounded threshold |
| `moment` | The upper moment calculation in (7) summed over Boolean assignments on the crossing matching, for a nonnegative root at most one satisfying the stated power equation |

`#print axioms` lists `propext`, `Classical.choice` and `Quot.sound` for each new result except `rounded`, which uses only `propext` and `Quot.sound`. The formal checks cover individual implications. The graph and mark choices, label decomposition, identification of successful selectors with distinct split groups, construction of matrix indices and products from the physical cuts, verification of the credit and normalization hypotheses, probability interpretation, fractional rounding, final estimates, circuit arguments and limits still include hand reasoning.

### Finite tests

[check.py](check.py) uses exact integer and rational arithmetic. Its matrix elimination follows the [two-cut replay](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/check.py). The triangle uses the explicit endpoint characterization. See the [original tests](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/checks.md#replay) for the printed maps. These tests sample or enumerate the specified finite cases only.

| Test | Observations |
|---|---|
| Three ternary slots and up to three forbidden equations | For the seven coefficient vectors in `check_distance` and all attained levels, 1,694,925 feasible old and preferred assignments passed the restricted repair bound. Equality occurred at every tested cost. |
| Three cuts, one through five groups | Start with all 255 nonempty mask sets. For a fixed split mask discard supersets of other sets of possible contribution vectors. This leaves 17 nontrivial minimal types. All 26,333 multisets passed 305,643 budget checks. |
| Three through seven cuts, six prescribed families per cut count | Of 145 positive-target additions, 37 required a nonzero repair. Five zero targets were skipped. Every final assignment met its own rounded thresholds. |
| Cyclic batches of two groups | The best minimum absolute bias was two for each cut count from three through seven, using all possible signed totals per batch. |
| Rounded moments | The integer bounds were checked through 32 cuts and 512 hits. Exact binomial averages passed the power version of (7) at eight matching sizes up to 256. |
| Triangle, both colours and both source conventions | The exact law, removal of an enabled selector and phase pattern, removal of the disabled labels and noise of mass $`1/10`$ at an illegal point gave 16 laws and eight empty bins. Ranks of the three signed terms were $`(14,1,1)`$, $`(14,1,12)`$ or $`(14,1,13)`$. |
| Twelve-centre clique, three different matchings | All 4,096 settings of their twelve selectors supplied distinct group choices with sorted absolute imbalances $`(2,2,4)`$. The other selectors and the phase may be arbitrary. |

For the three-cut enumeration, any contribution vector available in a reduced type is also available in the original. Group order does not matter. The checked targets include the individual rounded vector and all coordinatewise maximal nonnegative integer vectors $t$ with $`\sum_{j:h_j\gt0}t_j/h_j\le1`$ and zero targets on unsplit cuts. These follow by taking $`\lambda_j=t_j/h_j`$ on split cuts and using strict rounding loss below one. The counts include repeated targets.

In the triangle tests write $X,Y$ for distinct illegal atom indicators and $`Z=2^{120}`$. The terms are $`U+ZX`$, $`-ZX+ZY`$ and $`Q-U-ZY`$. After choosing the common projection in each pattern, the test checks the rank bound for each summand, additivity, the full uniform diagonal target, the mass estimate and the aggregated overlap. The cap in (6) can be one in these small high-rank examples. The twelve-centre example separately checks a case where ranks all equal to one cannot pass (6).

**Next decision.** At $q$ of order $`k/\log k`$ the rotating cuts already allow polynomial *numerical* ranks in all individual projection inequalities. The next test would require consistency among the actual factors on distinct projections of the same output, or a construction attaining small rank on those rotating cuts. This is separate from any reason a colour rule would have to produce a label distribution.
