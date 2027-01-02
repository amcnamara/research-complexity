# When can one weighted comparison cover a group of rare labels?

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [signed promise](../../../../MODEL.md) · 2 January 2027 UTC

**Decision.** Two choices per selected count suffice at polynomial cost on growing families of dependent groups with distinct pair profiles. The proposed tree cannot reach quasipolynomial cost on all genuine inputs. A lower bound survives arbitrary real intercepts and crossing profiles as long as records retain the outside pair terms and are safe on the designated neighboring cuts. The unrestricted separator problem remains open.

## What to retain

[The tree](tree.md) uses both the true internal cost and the actual pairs to the outside. Interpolate two choices on an observed outside coordinate, subtract their worst excess on every other outside label and include the internal cost difference. The subtractions add through the tree. One successful test proves all cut signs simultaneously. There is no need to guess a compatible hidden law. The signed circuit pays for its group selection, every internal comparison, all final tuples, the bit lengths of accumulated fractions and generation of its gates. A failed sufficiency test may leave a genuine input undecided.

Two families separate the mechanisms. On the [paired groups](tree.md#a-family-with-many-split-ties) interior weights give exact bounds, including split ties and their strict unit defects. On the [rank-one family](rank.md) each of $`\binom st`$ choices can be uniquely cheapest at an outside cut of mean near $3/2$. A convex lower comparison by actual choices must then keep each one. The corrected tree handles all those tests with two per count at $t=s/2$ and even at $`t=\sqrt s`$ on even squares. Here a proved positive margin pays for the subtractions.

## What fails

* [Sparse splits](fixtures.md) hide a strict unit defect from all intact tests on a group. The same happens inside a group with identical external profiles and nonconstant internal pairs. All pairs are positive and no cell gives exactly one mask member for free.
* [Pooled means](pools.md) face a quantitative exposure bound. A pool with no weight greater than $1/b$ must almost avoid each tied cut on which it carries substantial charge. Covering the surviving fraction $`1-\delta`$ this way takes at least $`(1-\delta)\exp(b/(2q))`$ pools for cells of size $q$ under the given error bound. Reproducing the individual miss weights accurately on $g$ labels already costs at least $g(1-1/q)$ independent dimensions.
* [Moving partitions](views.md) still require exponentially many balanced records on a genuine family when their downstream zeros admit common tight completions. The proof counts components seen from either side and permits overlap.
* [Outside flips](slopes.md) remove the completion hypothesis for records with arbitrary affine terms and unchanged outside pairs. At $`s=3^d`$ slots a tree with polylogarithmically many roots must have a node needing at least $`\exp(\Omega(2^d/d^{11}))`$ records. This holds even for a positive perturbation with every cut loss strictly positive. The general bound permits partitions and weights to change per test and counts each distinct record only once. A short implicit description of many different profiles is outside this count.

The next decision is whether a comparison can change the **outside pair terms** while preserving a single paid certificate of the lower bound on all survivors. The first adverse test is to keep both settings of the designated outside flips in [equation (3)](slopes.md#one-coordinate-can-expose-an-inside-choice). If the change to each finite difference still fits the error allowance, the same obstruction applies. A direct screen removing those tests would need a coverage and cost proof on the remaining genuine inputs.

## Evidence and limitations

Run `python3 -B` on each linked script from this directory. The files use exact integers and fractions. These are author checks.

| File | What passed |
|---|---|
| [splits.py](splits.py) | Both defect constructions and 1,135 diagnostic partitions |
| [sections.py](sections.py) | Equal inputs from both parity laws, cancellations, zero and a negative entry. Fourteen block encodings include the $t=2$ tie, losses $`-2^{-b}/8`$ for $b=0,1,37,257,2048$ and the free $t=5/2$ reading $1/16$. Cap 16 alone gives all 27 exact fixed-mass readings, including the four-bit changes. |
| [varied.py](varied.py) | At 12, 24 and 40 slots the trees make 40, 42 and 112 interior interpolations respectively, accept the ties and detect the neighbors |
| [exposed.py](exposed.py) | Incidence sorting, 251 strict section comparisons and positive corrections at 8, 12 and 16 slots |
| [toggles.py](toggles.py) | 1,692 local tests, 22,104 slope pairs, 24,429 small sets for the line bound and 20 simultaneous toggles in dimension seven |

The [sprint controls](../../../../controls.py) and [coupling checks](../cc-marginal-coupling/coupling.py) passed separately. [Pool.lean](Pool.lean), [Section.lean](Section.lean) and [Slope.lean](Slope.lean) passed Lean 4.19.0 with the checkout mathlib path and `--trust=0 -DwarningAsError=true`. The ten printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. They cover the finite charging inequalities, two-endpoint arithmetic, propagation, square cancellation and opposing slope inequalities. The constructions, tree induction, entropy and probability bounds and physical costs are hand proofs. No large circuit was generated and no independent review is claimed.

## Attribution and priority

The [previous cost rules](../cc-design-screen/capacity.md) at `1e0400586ca4e2fef9ebd9362662940b068cd817` motivate changing what is grouped. The [face layouts](../cc-marginal-coupling/faces.md) and [fixed-mass change](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) are from `40d790857fd93590e367000b2fee15cab73212bc`. The [earlier crossing proof](../cc-parabola/crossing.md) at `8e0e8a490df74adb630cbaf6ea7848e506cade30` supplied the comparison with balanced partitions.

For background compare [Oum, Sæther and Vatshelle, Section 2.2](https://arxiv.org/pdf/1311.0224#page=5) on capped neighborhood counts, [Bova et al., Theorems 4 and 5](https://arxiv.org/pdf/1411.1995#page=10) on expansion and [their IJCAI Theorem 6](https://ijcai.org/proceedings/2016/147) on varying balanced partitions. The proceedings text was available through its extracted version. [Krotov and Potapov](https://arxiv.org/abs/1812.00419) treat the zero-or-two restriction on ternary lines. The deductions here use real pair sums, the signed loss and a simultaneous distribution of local flips. The arguments are self-contained.

Program and cumulative searches covered group comparisons, profile compression, saturated cuts, split partitions and outside flips. The local history index reported staleness. The academic graph used S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref to arXiv and arXiv changes through 29 December 2026. Reference and citation checks included `1411.1995`, the IJCAI paper, `1311.0224` and its journal DOI, and `1812.00419` and both listed DOIs. Several reference lists were empty. One ternary article identifier did not resolve and published versions were incompletely indexed. Priority remains open.
