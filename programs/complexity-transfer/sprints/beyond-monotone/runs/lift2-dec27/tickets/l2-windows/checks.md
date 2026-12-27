# Verification and attribution

## Replay

Use the following from the repository root with Python 3.10 or later and the checkout's Lean 4.19.0 toolchain. No external package is needed for the finite test or Lean file.

```sh
D=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows
python3 -B "$D/check.py"
python3 -B "$D/finite.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Bases.lean")
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Windows.lean")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

[Windows.lean](Windows.lean) verifies the logical induction for the actual recursive test in [the boundary argument](boundary.md) and the final threshold over roots. In `Rules` the state includes the current subspaces, the chosen list and the used masks for a fixed input. The test is defined recursively. It uses an abstract monotone circuit in the second signs, a projected count for each nonzero literal, exact or one-extra rank loss under restriction, persistence of a protected witness on the chosen child and preservation of falsity. `Rules.window` uses the additive weight identity, common residual, capacity and one good list on positive inputs. Lean also checks the dimension equality forced by a strict guard and the pivotal dependency implication used on either side of [the response count](omissions.md). With warnings as errors and trust zero, the axiom reports contain only `propext`, `Classical.choice` and `Quot.sound` in total. The linear algebra, sampling, local prices, finite DAG size, mask count, combinatorial probability estimates and host connection remain hand proofs.

[check.py](check.py) builds actual binary monotone gates on two subdivided triangles with one shared core direction, two private subdivision coordinates and a target requiring both groups. It checks truths by all subset sums in this small example. The ordinary signed circuit is a disjunction of exact patterns, so the second signs are used. The test fixes lists that can cut both groups at once. All $256$ words are tested at every reached state for protected acceptance and unconditional rejection within their respective rank ranges. At the roots all intervals of one through four weights are tested in both orientations against the original span predicate on their promised words. This includes bottom, central and top adjacent layers. Structural sharing and constant simplifications are used, and circuit counts here have no minimality significance.

The scalar comparison checks every input for $`m=2,g=1`$. The neighbor checks build both specified inputs for every possible reverse set in the sampled family at the listed sizes. They then count pairs satisfying the necessary dependencies over **every** possible set of ignored data bits, for each $h$ through $g$. Finally every nontrivial split at a host vertex is tested after a change of basis. The expected output is

```text
Triangles: 60 oriented windows, 2240 states, 11630 shared binary gates, 50400 multi-loss checks.
Scalar answer: 4096 input sets.
Rows 3, gap 1: 96 neighbors, 96 pairs, 64 ignored sets.
Rows 4, gap 1: 384 neighbors, 512 pairs, 256 ignored sets.
Rows 4, gap 2: 384 neighbors, 384 pairs, 256 ignored sets.
Rows 5, gap 3: 1280 neighbors, 1280 pairs, 1024 ignored sets.
Vertex: 65534 nontrivial splits, minimum shared rank 1.
```

The reported multiple losses count state and word combinations admitting a mask that hits both current spaces at positive remaining depth. The tested lists depend only on the two small local vector spaces. No finite experiment verifies the asymptotic bounds or the sampling argument.

## Comparisons and coverage

* [Kardeş, Nearly Optimal Negation Bounds for Monotone Boolean Functions, v1, Lemma 5.1, page 10](https://arxiv.org/pdf/2612.00464v1#page=10) treats bounded consecutive layers by recursive replacements for the negative literals. The exponent in that estimate depends on the width. This is the motivation for testing simultaneous answers after choices of fixed coordinates. The omission condition is an added requirement on a computation.
* [CslibFrontier, SparseWindow](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.html) gives sparse Hamming windows with shared masks, including `exists_sparseBand`, using distance to a tail. The repository's [short witness result, equations (1) and (2)](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) already permits central windows with sufficiently short witnesses. In the new restriction, many physical columns can be needed even for one boundary vector. The charge is the dimension of an attainable subspace and a monotone residual. A cut must protect one vector in each active group while clearing an absent direction with a strict rank loss on the opposite side. Ordinary deletion on the membership bits fails the unit weight count even for a triangle.
* [Beimel and Nir, The Power of Multislices in Monotone Computation, TR26-213](https://eccc.weizmann.ac.il/report/2026/213/) uses width measured by the difference of extreme weights. Its abstract discusses formulas over multislice gates, peeling and monotone real computation. Access to the full ECCC report returned a server error in this pass, so the comparison is at abstract level. Gates here are shared binary Boolean gates.
* The [global-weight equivalence](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md) is taken as an earlier hand reduction. The conditional examples and cost consequence use the [recorded unrestricted source assumptions](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md#quantitative-inputs-and-scope). No independent verification of that release or priority claim is made here.

I searched the shared program and history index and the academic graph for Hamming windows, monotone span programs, rank, slices and multislices. Some local and DOI vectors were stale. Coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv changes through 25 December 2026 and selected OpenAlex updates of 26 December. Citation and reference checks for `arXiv:2612.00464` and `10.48550/arXiv.2612.00464` had no resolved S2AG entry, with five indexed OpenAlex citing records. Additional leads included `10.5281/zenodo.25224352`, `10.1145/3812798` and corpus entry `292804809` for the multislice report. Some editions and outgoing references remained unavailable. I checked the Kardeş and sparse-window statements directly. Priority remains open.

## Additional tests for the fixed matrix and rank profiles

[Bases.lean](Bases.lean) checks the choice of the rank branch, the surplus bound, the complementary guard including vacuous thresholds, preservation of independence under the modifications in [bases.md](bases.md) on true words and the dependence implied by a matching modifier on false words. For these last two implications the evaluations range over nonzero coefficient combinations and their linear representation is assumed. It checks the use of the $`17/64`$ threshold assuming the displayed sample counts with error $`1/128`$, endpoint extensions and monotonicity. It also checks the weight and rank arithmetic given the pivot identities. The same three standard Lean axioms as above suffice. The file does not formalize existence of those tests and samples, the matrix programming argument, the gate counts or the transfer to the earlier host. Those claims are hand proofs.

[finite.py](finite.py) uses [check.py](check.py) from this directory. The reproducible output is

```text
Modified lists: 525 independent cases in dimension three.
Surplus guards: 382515 branches over all binary 3 by 4 matrices.
Row completions: 296749 quotient trials for gaps one and two.
Tree substitutions: 256 cases checked on the actual 24 columns.
Rank flags: 2336 event comparisons and 61504 raw prefix comparisons.
```

The checks include every subspace, nonzero target and admissible independent **span of forms** in dimension three, using invariance under a basis change. They verify the exact fraction of modifiers that detect a missing target. For every binary three-row four-column matrix they enumerate the four-bit inputs, relation spaces and restriction to the complementary input, checking the surplus and the guard threshold. For zero through three added rows the test enumerates all choices in the quotient spaces at a basis and at a top input of the tested rank. The tree test uses two sources and two sinks, every two-by-two programmed matrix and every setting of its four input bits. It compares the actual spans before and after the substitution for weight offset, deficiency and every outgoing target, so it checks both choices of first row.

For [scores.md](scores.md), fixed-seed complete flags in dual dimensions six and ten are tested with exact rational probabilities for the two distributions. At dimension six the raw test takes all vectors except zero and the target. For each tested cost order it verifies the prefix inequality separately for every positive hyperplane against the average on the retained negative hyperplanes. The probability and counting proofs for arbitrary flags, real weights and orders remain hand arguments.

The claim in [bases.md](bases.md) is a reduction between **Boolean circuit** cost questions. Neither a cheap implementation of a rank probe nor an independent lower bound on the explicit two-set promise is assumed. The [CslibFrontier span program rank results](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/SpanProgram/RankLowerBound.html) include rank methods for bounding the size of span programs. The cost and hypotheses differ from using projected rank profiles as inputs to a threshold on a fixed program. Additional searches used binary matroid bases, rank tests, full row rank and monotone circuits. Priority is unresolved for the new reductions and restricted bounds.
