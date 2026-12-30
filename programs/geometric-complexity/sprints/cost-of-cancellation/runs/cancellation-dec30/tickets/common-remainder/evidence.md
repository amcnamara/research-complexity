# Dependencies and verification

## What is inherited

* [The question after (27)](../minimizing-completions/means.md#subtracting-contributions-that-already-have-their-own-factors) at `9c39c51734b482e5356a60784e8af08e22c50a91` permits new nonnegative columns while retaining the actual rows. Equations (3)–(6) optimize this operation and give certificates even after dropping the requirement that the removed payment have nonnegative coefficients. The [free segment](../minimizing-completions/redesign.md) and [ordered ties](../minimizing-completions/ties.md) in the same revision supply the completion application.
* The closest local adverse case is [the split lift](../overlapping-columns/split.md) and [the polygon example](../overlapping-columns/drift.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. There the lifted preimages force different copies, but identical row functions can be merged in a new column representation. The new construction keeps the dependence on the old row as the **difference** between two nonnegative functions. The signed tests rule out paying for that difference by any simultaneous nonnegative columns on the same rows. The [assigned box (25)–(26)](../row-cone/box.md) at `2da38e12f8b1fa59c4adc2679d29a33748f60474` uses endpoint products in a different test of exceptional rank. Here the obstruction applies inside each sufficiently rich class on the observed prices alone, without additional axis rows.
* [The separated integer rule](../dense-mixtures/thresholds.md#a-short-certificate-for-all-selectors-together) at `663628d156324a360a8616f0441af114a80999f9` and [the exact gate construction](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` give the circuit primitives. We use terminal gates of exactly unit mass to mix the old rows with complementary payments. The new [count (7)](readings.md) controls arbitrary choices of a linear number of output digits while keeping the number of physical maxima linear in inputs plus outputs.
* For the one-fiber application use [the geometric construction (20)–(25)](../overlapping-columns/fiber.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. The fixed-distribution statement in [the proof of (14)](obstruction.md) lists its exact inputs. The earlier [numerical estimate (26)](../overlapping-columns/rank.md) and [adaptive estimate (31)](../overlapping-columns/adaptive.md) motivate the target. Neither is used in (14). The separate [visible-rank result](../../results/check-visible-rank.json) at `de32a478d13744e93af9f2cfdbe0508eff287a34` reports confirmation only of the rank-restricted implication (28). No review of those results was performed here.

## External comparisons

* Braun, Fiorini, Pokutta and Steurer, [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7), [publication](https://doi.org/10.1287/moor.2014.0694), compare nested-pair extension complexity with nonnegative rank up to one. Our LP holds the actual row system fixed and the lifted comparison holds even with the same two projected polytopes and counts. Hertrich and Loho, [v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12), [publication](https://doi.org/10.1137/25M180130X), compare virtual extension size with a network for an entire support. In (10) the linear forms enter a specific additional support, whose losing payments are then combined with the given column coefficients.
* The independent-tuple counting step is in the tradition of the Zyablov–Pinsker argument. See Doron, Mosheiff, Resch and Ribeiro, [v1, page 3, discussion of ZP81 and Gur03](https://arxiv.org/pdf/2505.05935v1#page=3), [conference version](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2025.57), [journal identifier](https://doi.org/10.1109/TIT.2025.3625861). Their discussion uses independent vectors in random linear codes. Here an odd minor gives uniform **integer residues** on each independent tuple. The constrained positions can use different digits of the same sum. We need only a counting estimate for projected binary readings. The construction has no decoding step.
* Bartlett, Harvey, Liaw and Mehrabian, [JMLR, Lemma 13](https://www.jmlr.org/papers/volume20/17-612/17-612.pdf#page=8), [preprint](https://arxiv.org/abs/1703.02930v3), give bit extraction for piecewise-linear networks. We count sequential high-to-low trials on bounded nonnegative integers, charging the maxima and keeping all the low digits of each sum. Linear forms in many inputs are free in this ticket. No parameter-count or uniform construction claim is made.
* The shattering count is the classical Sandwich Theorem, for example Moran and Rashtchian, [v3, Theorem 2.6](https://arxiv.org/pdf/1511.08245v3#page=6), [conference identifier](https://doi.org/10.4230/LIPIcs.MFCS.2016.70). The step from shattering to distance from the few exceptional functions is the elementary sign argument in the proof. The dual separation in (3) is ordinary finite linear programming.

## Search coverage

On 2026-12-30 compared the [program literature](../../../../../../LITERATURE.md), [sprint prior art](../../../../PRIOR-ART.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`, the published local history, program and public semantic retrieval, the offline academic graph and primary texts online. Terms included fixed row cone, nonnegative factorization and common column subtraction, rank-one underapproximation, erasure list recovery, random linear codes, shattering and bit extraction. Semantic results spanned several unrelated settings. The online checks used the cited versions or publication text. Attribution to the older coding argument is through the cited discussion. Literature priority remains open.

The local graph reported S2AG CS v2 2026-11-10, citing years from 2020, abstracts from 2018, Crossref to arXiv through July 2026 and 316 arXiv updates through 2026-12-29. Incoming and outgoing counts below are from `scholar cite --all`. A dash records no resolved count. Different providers and identifiers overlap.

| Preprint | DOI checked | S2AG in / out | Crossref in / out |
|---|---|---|---|
| 1204.0957 | 10.1287/moor.2014.0694 | 17 / 0 | 1 / 0 |
| 2411.03006 | 10.1137/25M180130X | 12 / 45 preprint, DOI unresolved | 4 / 0 preprint, — / 0 DOI |
| 2505.05935 | 10.1109/TIT.2025.3625861 | 5 / 39 | 0 / 5 |
| — | 10.4230/LIPIcs.APPROX-RANDOM.2025.57 | — / — | — / 0 |
| 1703.02930 | — | 509 / 0 | 7 / — |
| 1511.08245 | 10.4230/LIPIcs.MFCS.2016.70 | 5 / 0 | 0 / 0 |

Supplemental OpenAlex records included 66 incoming for the nested-pair paper and 23 for the virtual network paper. Requests for 2505.05935, 1703.02930, 1511.08245 and the Doron and coauthors journal citation data were pending at the coverage check. The discovery snapshot cannot settle edition equivalence or priority.

## Reproducible author checks

From the repository root with Lean 4.19.0 and the pinned Mathlib cache,

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder
python3 -B "$d/checks.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in ../"$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Exact arithmetic](checks.py) checks equality of the two bounds in [the segment example](segment.md) at 51 parameter pairs. On a separate fixed eight-bit example with 12 digits it counts all 495 choices of four positions. The maximum preimage size is 27, below 32. This finite test illustrates the projection property at one size.
* The side-two experiment uses the full alphabet of 64 words, 16 matrices, 16 tuples of subset symbols, and eight mass presentations, including opposite choices at ties and genuine losses. It has 157 gates and 372 row functions before the optional box. It passed 131072 joint entries, including 126976 losing evaluations, 16384 shifted payments using (23)–(24), and 23808 inequalities of the form (5). The 512 presentations give 448 distinct sums. Two different choices of a losing terminal have identical projections. For every word the replay checks that both presentations use a single column at that sum. The arithmetic uses integer scales for money, gate inputs and columns. This last example uses cyclic digits on a uniform law to test the lifted identities, separately from the eight-bit count. It does not simulate the asymptotic entropy argument or every label.
* [Dual](Dual.lean) proves the signed cone test and (4) for general finite row and sample sets, the scalar block and class estimates, and signed recombination. [Payments](Payments.lean) checks the two-input split, the projection in both directions for one terminal, the scalar complementary-slackness argument, the mean bound for an unbiased terminal, and two identities for capping the payment. All 12 lemmas passed. The axiom reports gave only `propext`, `Classical.choice` and `Quot.sound`.

The optimization duality, probabilistic existence, shattering and separation, full LP stationarity and aggregate asymptotic conclusions are mathematical arguments in the notes. The checks do not constitute independent confirmation.
