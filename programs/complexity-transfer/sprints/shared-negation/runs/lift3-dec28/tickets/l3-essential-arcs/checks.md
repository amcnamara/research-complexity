# Evidence, comparisons and limits

The [decision](decision.md) is a candidate. The main claim is the price of separate constant trials at disjoint NOT dependencies with a common physical implementation. The stronger in-place conclusion concerns two simultaneous trials in the displayed construction. It does not postulate that trials compose. No independent check of these deductions is claimed.

## Local comparison

* The starting checkout was `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. The [fixed experiment](../../../../SPRINT.md#one-fixed-comparison) uses `c060812c806717c8acbca153a2de1d39121b3dfc`. The [certified tail argument](../l3-certified-windows/plateaus.md) at `4569bdde7ae25970862d40225bc4b9f29a3c50fb` uses directional ordering on a joint score grid. The [checked interleaving bound](../l3-review-cut/review.md) at `3397c9fb6eec20c8c0f4a7fdfa69c361e50bf897` charges marked paths. Neither restriction on the raw bypasses is imposed here. The hard product is the one in [the hour-seven report](../../reports/2026-12-29-063129-hour-seven.md) at `c68d8b7635d8257066d6dc50971722673a08d8cd`. The three lower inputs remain explicit in [the descent](descent.md). Changing the positive price by a fixed polynomial factor is used only to get all the guards onto one chain.
* The [prior whole-gate test](../l3-strict-words/replacement.md) at `795f2484f276be557c68f6cfc31e2359ae1b9474` kept every other gate fixed. The [recoding check](../l3-review-recoding/review.md) at `7c471e9bb215ef3b527472987a2d50a081694d65` also addressed all uses of an output. Here we change one exposed input cone, preserving even the other forward uses of its ordinary positive input. The [earlier selector criterion](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md#exact-criterion) at `ced9308d926552ac8bc2299f93a186d533e376c9` is the starting point for positive realization. Our realization orders all single-error continuations too, and distinguishes intended and displayed bits.
* [The supervisor's safe erasure](../../reports/2026-12-29-070129-missing-pairs.md#a-graph-on-physical-gates) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca` directly supplies the collision logic for our abstentions. We add effective trial counts and a prediction before the target bit. [Stable comparisons](../l3-common-contacts/orders.md#robust-witnesses-simultaneous-in-gate-order) at `9fe804db30c8ce88e38a5bcd57462025aea281d9` give disjoint producer witnesses. An observed producer change need not imply a wrong answer, as [the selector](recovery.md) demonstrates.
* The earliest opposed decision is taken from the seven WINDOW files at `adc74c64a55af2b82e0eced3c945867b1d66b938` as checked at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5`. The second uses the six image files at `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f` checked at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a`. All supplier assumptions are as in those reviews. The stronger degree and joint-absence comparisons have their own candidate pins in [the decision](decision.md#scaling-and-scope). Their validity is not required for the separate price at eight.

## Literature and priority

[Rivest, Meyer, Kleitman, Winklmann and Spencer, Theorem 2, 1980](https://people.csail.mit.edu/rivest/pubs/RMKWS80.pdf#page=5) give the classical extra logarithm for one erroneous comparison in binary search. [Ahlswede, Deppe and Lebedev, generalization before Theorem 2](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/181.pdf#page=9) reserve a long zero run as a deletion symbol in feedback coding. See also [the later account, Section III](https://arxiv.org/pdf/2007.10265#page=3). I located these comparisons after formulating the marker argument. There is no claim of priority for the scale in ordinary search, reserved runs, or correcting a transmission error using feedback. An adaptive sender there may use the entire feedback history in either polarity. Here the production of every new digit must be positive in the raw bits and prior complemented supplies. Even two **different** error histories must satisfy the prefix implication (9), and the decoder must be positive too. Conversely the lower bound starts with arbitrary decisions, with no rank-recovery requirement, and only one safe constant per pair.

[Fischer, 1996 revision, Theorem 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=20) gives a general bound for realizing functions with limited negations. [Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) pass to a monotone decision tree. [Kardeş, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives fixed savings via layers with a degree depending on the saving. These statements do not include the two trial prices on this fixed family. [Kim, Agrawal and Saluja, Figure 4 and discussion](https://www.eng.auburn.edu/~vagrawal/TALKS/vd02f.pdf#page=4) already distinguish multiple faults from testing single circuit lines. Their illustrated cancellation goes in the opposite direction to (11). The use of a multiplicative mean-one process to count predictable successes is elementary.

I searched the program history and cumulative semantic index and used the academic graph for inversion complexity, redundant faults, errors in binary search and feedback coding. I sampled references and citations for the journal and preliminary search papers `10.1016/0022-0000(80)90014-8` and `10.1145/800133.804351`, the feedback records `10.1109/ISIT.2006.262057`, `2007.10265` and `10.1109/ACCT51235.2020.9383411`, and `10.1145/320941.320945`, `10.1007/3-540-07407-4_9`, `10.1109/ASPDAC.2002.995000`, `0811.0699`, `2301.00136`, `10.1007/978-3-030-58150-3_23` and `2612.00464`. S2AG CS v2 is from November 10, 2026 with citing years from 2020. Crossref matches are from July 2026 and arXiv titles through December 25. An OpenAlex sample dated December 26 supplements the last preprint. Some local vectors and graph entries were stale. Older reference lists were often empty. The Dagstuhl lookup `10.4230/DagSemProc.06201.4` did not resolve locally and equivalence of all conference and full versions was not established. The primary statements above are comparisons only. Priority remains open.

## Verification scope

* [Arc.lean](Arc.lean) checks same-sign collision and injection. [Prediction.lean](Prediction.lean) checks the mean-one process, the subset bound, trigger dependence, safety and final moment algebra. [Recovery.lean](Recovery.lean) proves the separation property and both implications in (9), including later interfering errors and the last payload position. [Joint.lean](Joint.lean) checks ordered equal-weight mismatch sets, first marked block, prefix visibility and the density inequality. The 20 declarations passed at trust zero with warnings fatal. Axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`.
* [prediction.py](prediction.py) tries all word families and nonempty matchings through four bits from two, plus sampled eight-bit cases. It checks predictions against direct positive cones on sorted ranks, including errors, erasures and exact integer sums for 591,632 family and matching pairs. It also tests 367,920 point trials on seeded monotone circuits, including 36,348 effective trials. Repetitions within a target are permitted in this latter control because it uses unselected chains.
* [selector.py](selector.py) finds 330 violations of the simple spare capacity, with 94,204 changed and 282,612 unchanged ranks. The tree replay counts 2,582 trials with both paths, 1,871 losing all paths and 13,341 with the honest leaf. For recovery it tests 6,974 displayed descriptions in bit-parallel rows and 40,676 ranks across honest and single-use runs. Forcing zero changes 4,949 of these readings, forcing one changes 4,839. All 41,890,790 cumulative threshold entries checked across the different replays were correct. Every rank stands for **all** raw words of the corresponding weights, as the new selector reads only the weight. These tests verify the permission interface, without presuming any off-band answer.
* [joint.py](joint.py) uses shortened blocks for small cases satisfying (7), without borrowing the general density estimate for those lengths. Among 66,560 rank slots for double trials, 3,596 had two effective changes and 2,904 gave some wrong reverse threshold. These counts alone imply no error on the promise. That implication is proved by the hard product in [the joint analysis](joint.md). The script also samples payloads up to $r=511$ at the theorem width. It checks 7,402 first blocks and 52,654 later prefix forecasts across the two parts.
* I replayed the [earlier erasures](../../reports/missing_pairs.py), the three scripts in [the prior strict-word work](../l3-strict-words/checks.md) and both pinned verifier scripts. The latter verified seven and six digests respectively with the previous gate controls and Lean reports. These replays do not extend any CHECK verdict to this work.

The common hard placement, circuit semantics, assembly of the counts, cost and asymptotic consequences are hand proofs. No experiment tests every circuit. The lower-bound and positive-supplier premises have not been formally rederived here.

## Replay from the checkout root

Use Python 3, the checkout's Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
base="$PWD/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28"
d="$base/tickets/l3-essential-arcs"
for file in prediction selector joint
do
    python3 -B "$d/$file.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for file in Arc Prediction Recovery Joint
do
    (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$d" "$d/$file.lean")
done
python3 -B "$base/reports/missing_pairs.py"
for file in tails faults scales
do
    python3 -B "$base/tickets/l3-strict-words/$file.py"
done
python3 -B "$base/tickets/l3-review-middle/verify.py"
python3 -B "$base/tickets/l3-review-images/verify.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
