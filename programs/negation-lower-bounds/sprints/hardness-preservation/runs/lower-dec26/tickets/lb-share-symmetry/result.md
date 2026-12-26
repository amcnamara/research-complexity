# When vertex symmetry recovers HALF-CLIQUE

**Decision for [transfer](https://github.com/amcnamara/research-complexity/blob/979228086523ccaad0c5a89fc1dc19689cf21f43/programs/negation-lower-bounds/OBLIGATIONS.md).** Exclude controls with a common graph profile and a second class allowing 64 graph rules. In the fully mixed case, any cheap control must have exponentially many labeled failures of a single vertex identification on a specified mass of tree assignments. A small table realizes the failure phenomenon but misses the pins. **Existence of a polynomial-size positive control satisfying all pins with unrestricted mixing remains open.** These are candidate deductions for review. The K3 negation budget is unchanged.

## What is being matched?

Use [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) and the [fixed seed and padding](https://github.com/amcnamara/research-complexity/blob/979228086523ccaad0c5a89fc1dc19689cf21f43/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). The output is majority of two disjoint branches and the presence of a $`k=\lceil w/2\rceil`$ clique on $`w=\lfloor\sqrt{n/8}\rfloor`$ vertices. The control is one increasing Boolean function on exactly the same labeled cube, including the ignored suffix. Fixing all tree bits gives a graph section. Only its output must be invariant under all vertex permutations.

* A **local profile** counts accepted graphs at each edge count in one section.
* The **global pins** count all positive words at each remaining Hamming weight after setting any one named bit to either value. They aggregate many sections, forcing the padding to stay irrelevant.
* **Word agreement** specifies every individual answer. Even recovering all nonconstant graph sections need not recover the full control. The example at the end of [the six-group proof](six.md#from-a-sum-of-profiles-to-all-the-words) changes tree labels.

Count every physical binary AND and OR and unary NOT once, including input negations. Constants and wires are free. Allow unlimited depth, fan-out and redesign. Positive means no NOT. A small control here means a nonuniform family with size polynomial in the original $n$, correct on every input for its own function.

## Findings and limits

| Additional condition | Consequence of matching the pins |
|---|---|
| The nonconstant graph sections have one common local profile | [The profile is forced, then the graph words are forced](rigidity.md). On all sufficiently large lengths every such section is HC. A single graph ballot is a special case. |
| Each of the four large child blocks and two local seeds of the root branches enters by one arbitrary bit | [All 32 nonconstant graph sections out of 64 are HC](six.md) on sufficiently large odd prime powers and powers of four in the vertex count. This also holds whenever the HC mean has full degree, or the six input profiles have been retained. The original branch outputs can be discarded. |
| Arbitrary mixing of tree bits and edges | [At one high bias](folds.md), a set of tree words of probability at least $`(16w)^{-jm}/(32w)`$ has a large orbit of minimal graph winners. At polynomial positive size each such word also has exponentially many distinct labeled graphs witnessing failure of a fold. A subexponential bound on their number per section excludes the control. |
| Every graph rule is a threshold on the edge count, selected arbitrarily by the tree | [Both ends of the graph crossing counts](ends.md) require large contributions from the tree, and the number of distinct graph cutoffs is at least logarithmic in $w$. This leaves open a shared table using sufficiently many cutoffs. |

In the first two cases restricting the **same** proposed circuit to a nonconstant section computes HC without increasing any gate count. The [separator lower bound (5)](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/packing.md#a-direct-separator-restriction) already rules out polynomial positive size on those lengths. The second case excludes a family required to work at every sufficiently large length, since the indicated subsequences are infinite. For an individual length outside those subsequences it needs one of the stated extra conditions. This uses neither a conjectural seed lower bound nor the optional sparse matching premise.

The earlier [comparison of signed costs](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md#two-prices-with-and-without-semantic-certificates) minimizes support and absolute coefficient mass separately for exact real sums of literal cubes for each output color. A cheap control of at least the same prices would obstruct any lower bound nondecreasing in those prices at fixed observations. The exclusions above apply before making the price comparison. The direct extrema counts in [equation (6)](ends.md#two-counts-forced-by-the-global-pins) also lower bound both prices when each cube forces its color. They do not establish domination of the actual K3 minima or extend to unsound cubes. Expanding a shared circuit can create exponentially many terms.

**Next decision.** A concrete residual case is whether there is a decreasing integer cutoff function of the tree words satisfying the full two sets of pin equations, for the graph and each named tree bit, using the original active coordinates. A construction must pay for computing all threshold selectors as well as for the shared counting table. The [polynomial example](folds.md#why-counting-failures-is-insufficient) pays for both, attains the required failure mass and fails the very first graph coefficient. Ruling out this whole subclass would still leave vertex-dependent graph shapes.

## Attribution and checks

The [prior pin result](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/result.md) supplies the conditional inverse, influential bias and separator bound. The latter uses the classical [Alon–Boppana separation, Theorem 3.11](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=13) with the exact parameters and reduction pinned there. [Transporting a circuit by relabeling](https://github.com/amcnamara/research-complexity/blob/979228086523ccaad0c5a89fc1dc19689cf21f43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/orbits.md) addresses a different cost question.

For twin-free graphs the determining-set estimate is known, see [Garijo, González and Márquez, Theorem 5.6](https://arxiv.org/pdf/1401.3686#page=14) and [journal record](https://doi.org/10.1016/j.amc.2014.10.034). For fixed points in alternating graph enumerators see [Döring, Marx and Wellnitz, equation (1)](https://arxiv.org/pdf/2311.08988#page=10) and [STOC record](https://doi.org/10.1145/3618260.3649644). The single-layer identification, bounded multiplicity argument, mixture deductions and fold counts are derived here. Priority is open.

I searched the program index and academic graph for graph orbits, vertex symmetry, determining sets, prime-degree groups and alternating enumerators, and checked primary statements. The local coverage reports S2AG CS of 2026-11-10, citing years from 2020 and abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv metadata through 2026-12-25. The determining-set journal DOI gave 21 S2AG citing items with no indexed references, and its preprint lacked an S2AG match. Both identifiers for the alternating-enumerator work gave 13 S2AG citing items and 18 references. Kardeş lacked S2AG coverage. One broad local full-text search ran out of temporary space. The identifier searches and primary-source checks succeeded. Coverage is incomplete.

**Verification is partial.** [Orbit.lean](Orbit.lean), [Mix.lean](Mix.lean) and [Boundaries.lean](Boundaries.lean) cover ten local statements with printed axioms contained in `propext`, `Classical.choice` and `Quot.sound`. Their scopes are detailed in the respective proofs. The 324-case enumeration in [mix.py](mix.py) is part of the six-group proof. The other enumerations check examples. The graph and probability arguments, asymptotics and handling of physical circuits are hand proofs or external dependencies.

Run from the research checkout with the pinned sibling math checkout.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry"
for f in orbits mix ends
do
  python3 -B "$ev/$f.py"
done
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for f in Orbit Mix Boundaries
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
