# Evidence and scope

## Dependencies and comparison

The [WINDOW transfer](../l3-joined-weights/transfer.md) at `adc74c64a55af2b82e0eced3c945867b1d66b938` uses the original weight quotient. The [linked verdict](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` checked the seven pinned files, including [the supplier](../l3-joined-weights/supplier.md) and [residue sharing](../l3-joined-weights/packing.md). This verdict covers the two positive and two original full bounds. The larger union over all identity settings and zero-column records, the price of a simultaneous comparison library, the word prescribed here and the replacement characterization are deductions for this ticket. We use the larger repetition number of the parent when changing the union. We did not conduct a separate review. Earlier local evidence is read at `14f62cfc83a5e62350066b1063a3a9faed5f6ba7` unless specified otherwise.

The [earlier rising raw record](../l3-certified-windows/raw.md) at `b1ecab80017e7723e527e53c65800afd5c4cfe4a` and [the overlapping catalogue test](../l3-chosen-catalogue/packing.md) at `59a40daddbacc95c88c98774e210015d4667035a` left an uncovered term on the same word. We use one positive middle test for all input mixtures. [The path check](../l3-review-cut/review.md) at `3397c9fb6eec20c8c0f4a7fdfa69c361e50bf897` cannot give an unrestricted lower implication without its ordering and side-budget hypotheses. The [hour-seven report](../../reports/2026-12-29-063129-hour-seven.md) at `c68d8b7635d8257066d6dc50971722673a08d8cd` already compares upper and lower packing for the raw weight quotient and even permits larger comparison prices. Our order is specified by the entire additional record and may be strict. Our joint library bound concerns the literal cap and the stated fixed degrees.

The [reviewed recoding](../l3-review-recoding/review.md) at `7c471e9bb215ef3b527472987a2d50a081694d65` obtains simultaneous fault witnesses and pattern spread for a newly calibrated code. It already distinguishes replacements with gates fixed from full redesign. Here an adversary can prescribe the entire code in advance, creating obstructions even with dense images. We specify which individual directions are realizable, and give a direct dense family where joint substitutions all fail.

The fact that individually detectable faults may cancel collectively is classical. See Kim, Agrawal and Saluja, [Multiple Faults: Modeling, Simulation and Test, Fig. 4](https://www.eng.auburn.edu/~vagrawal/TALKS/vd02f.pdf#page=4), [publication record](https://doi.org/10.1109/ASPDAC.2002.995000). Their illustration uses ordinary circuit lines and two simultaneous fixed values. The additional issues in [the suffix calculation](suffix.md) are unary NOT outputs at all uses, an exact unscaled label across the whole input cube, a growing number of removable gates optimal up to constants under the original lower premises, and accounting for the record itself. No novelty is claimed for the general distinction.

[Fischer's 1996 revision, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=19) separates alternation from the size of a realizing network. [Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) gives a monotone decision tree for a circuit with few negations. [Kardeş, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) uses bounded Hamming bands and a polynomial degree depending on the fixed saving. These comparisons alone do not provide the joined positive circuit at growing widths. The particular port-span representation is a substantive premise in using that circuit here.

I searched the program history, semantic index and offline academic graph for inversion complexity, constant replacement, monotone thresholds and negation-limited networks, and checked the cited primary statements and external circuit-testing literature. I sampled both citation directions on `10.1145/320941.320945`, `2301.00136`, `10.1007/978-3-030-58150-3_23`, `2612.00464`, `10.1007/3-540-07407-4_9` and `10.1109/ASPDAC.2002.995000`. S2AG CS v2 is dated November 10, 2026 with citing years from 2020. Crossref matches are from July 2026 and arXiv metadata through December 25. The December 26 OpenAlex sample on the last preprint supplements a missing S2AG corpus match. The local index and some vectors were stale. Some reference lists were empty and historical or conference editions remain unresolved. Priority is open.

## What was tested

* [Tails.lean](Tails.lean) checks moving an arbitrary external start to the middle, fitting the bucket, both tail guards, hitting a wide interval and comparison at an arbitrary recovered label. [Boundary.lean](Boundary.lean) checks the suffix projection into the selected interval, the two adjacent endpoints, the gap for strict inclusions of bit sets and monotone forcing at ordered cut points. At trust zero all eleven declarations print axiom sets contained in `propext`, `Classical.choice` and `Quot.sound`.
* [tails.py](tails.py) evaluates whole small cubes in parallel, using literal AND, OR and NOT calls for the score, selector, decoding and both tails. An intentionally off-band toy middle gate tests the interface, without modeling the prefix supplier. The 52,080 inputs and 29,110 interval cases used 1,518,252 AND, 1,517,202 OR and 1,391 NOT calls across separate toy circuits.
* [faults.py](faults.py) exhausts all increasing labels at the indicated bit length on one, two and three input bits and all nonempty disjoint upward and downward promises there. It compares with an order test allowing *every possible* later output vector after each replacement. The test checks only dominance by genuine positive cut points or domination by genuine negative cut points, independently of our producer formulas. This looser test and the single constructed decoder agreed for all 487,940 single replacements. Of those, 174,146 were impossible. There were 68,150 selected alternative witnesses. The separate simultaneous direct test tried 113,286 settings.
* [scales.py](scales.py) checks 119,514 dense witness inequalities, including rounding cases at powers of two. For the suffix it uses a coherent row first in the bit order with one of its stars at zero and that vertex's remaining ports last. The missing-vertex chain then uses consecutive bits starting at one. It checks all 10,440 single replacements across 459 scales and 838,134 labels and sign choices under the joint replacement. All finite calculations use small diagnostic parameters for identities proved at growing scales.
* I replayed the three earlier WINDOW scripts and four Lean files at `14f62cfc83a5e62350066b1063a3a9faed5f6ba7` and the [linked CHECK verifier](../l3-review-middle/verify.py). The latter rechecked all seven pinned digests, the guarded transitions and grid controls, and the linked Lean statements. These runs reproduce earlier tests. No finite run proves the general probability bounds, port conversion, existence of a hard product, simultaneous reversal criterion or asymptotic pricing.

## Reproduce

Use the checkout root, Python 3, Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
base="$PWD/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets"
d="$base/l3-strict-words"
for f in tails faults scales
do
    python3 -B "$d/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Tails Boundary
do
    (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$d" "$d/$f.lean")
done
python3 -B "$base/l3-review-middle/verify.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
