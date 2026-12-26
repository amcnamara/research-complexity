# Lean build and coverage

**Passed on 2026-12-26 UTC.** This updates the source-only status of the [audit](audit.md) for the pinned CF dependency. The target `CslibFrontier.Computability.Circuit.Boolean.HalfCliqueMatching` built locally from the December 25 revision `377e003c2f0a2316cacab66131eab604dc40ad76`. Lake reported 8,527 jobs, including 272 Frontier modules and 28 cslib modules built from source. The build used the mathlib cache (3,950 files), no Frontier binary download and an initially empty isolated Lake artifact cache. No full-library build, independent kernel replay, or build of the separate MM repository is claimed.

* Apple arm64, Lean `v4.38.0-rc2`, compiler `f0762daa887268d43a6198ba4c4eed7f8e3ad59b`. Use CF's toolchain for these imports. The host project's `v4.19.0` was untouched.
* cslib `b4c4db6e49352b4aafc625fd2a1e793002aca4dd`, mathlib `3b556f815b813d7d43e156c4ffc2c07abb413ce0`. [Replay](replay.py) checks the manifest digest, package revisions, Frontier source fingerprint and axiom lists.
* From this ticket directory run `python3 replay.py /path/to/fresh/scratch` with Python 3.12 or later, curl, Git and elan on PATH. Use a new, trusted scratch directory with several GB free. For this run the isolated cache used about 9 GB. The script downloads the pinned source and packages, installs Lean in the scratch directory, fetches the relevant mathlib cache, builds the target and runs the three local files. The initial run used the individual preparation and build commands. The assembled script was run with `--warm` against those sources to repeat the Lake build check and elaborate all three files again.

## Axiom receipt

Every listed declaration printed only `propext`, `Classical.choice` and `Quot.sound`, with `Classical.choice` absent for `paired`. No `sorryAx`. The four external checks are `exists_hard_graph`, `degreeThree_lower_bound`, `clique_negations` and `halfClique_negations`. The private seed is used inside those last two proofs. It has no public uniformity theorem.

| File | Local declarations | What was checked |
|---|---|---|
| [Blocks](Blocks.lean) | `paired`, `common_blueprint` | One fixed blueprint, all sufficiently large torus areas, maximum degree three, exponential separation on the split graph and a specified bijection of its shores along edges. |
| [Slots](Slots.lean) | `round_trip`, `slot_cost`, `randomized_slot_cost` | Any nonempty vertex type, fixed optional slot map covering the host, exact decoding on every promised subgraph. With separation through size $t$ and $`\ell`$ slots, exact size $s$ forces $`t\lt\ell+s`$. A finite pointwise two-thirds mixture with zero NOTs forces $`t\lt\ell+V(\ell,s,0)`$ using the vote cost from the audit. |
| [AndTransfer](AndTransfer.lean) | `dual_pack`, `bound_of_and`, `bound_in_band` | Given an AND projection, a seed accepting all ones and its exact test lower bound at the vote cost, obtain $`b\le6(2^q-1)`$ under the same per-outcome size and NOT bounds and pointwise success. Includes the gate and probability transport. The band version only assumes success on the promised weights. It requires one fixed projection into those weights on the full block cube, adding two constants before applying the vote bound. |

The local code verifies these finite interfaces. An infinite layout, space complexity, restrictions realizing the packings and resulting asymptotic estimates require further arguments. Slot coverage alone suffices for hardness. To identify the entire function with matching on the advertised host also require every occupied slot to name a host edge.
