# Evidence for the moving cut tests

## Comparison and priority

[The earlier carry and correction](../l3-moving-groups/decision.md) at `5572afc5622c307dbfaf41ac55563b3a6502f38a` allowed arbitrarily moving partners with a longer table, a growing record or a power saving in the number of terms. Its switch sequence charged one specified correction or a list with common movement. The new grid permits an offline matching before evaluating any labels. Both rails are local even within mixed groups. It uses actual cuts fixed before all layouts, with a fixed positive balance fraction depending on the class. The unmarked syntax, physical installation and masking identities are inherited. The second-digit identity is elementary, compare [Chapman and Williams, Theorem 11 and Lemma 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.38/LIPIcs.ITCS.2022.38.pdf#page=7).

[Hall's original paper](https://doi.org/10.1112/jlms/s1-10.37.26) gives the representative theorem. Compare [Online matching games in bipartite expanders, v9, introduction and table on page 3](https://arxiv.org/pdf/2204.01936v9#page=3) for its offline formulation and the distinction from online matching. All products are known from unmarked data when the augmentations start. Assignments can be changed during augmentation. The issue here is simultaneous expansion of the eligibility sets despite dependence across the two digit rows, together with common omitted sites for all uses of each partial.

The scope in the number of unrestricted pairs matters. Fix any polynomial grid of this type with at least $`\eta n`$ sites of each nonstar demand in every slot. For a single abstract term choose $`d\ell`$ disjoint random ordered pairs without replacement, rounding up. At a given slot each next pair has conditional chance at least $`\eta^2/4`$ of conflicting even after all earlier draws. Choose $d$ large relative to the polynomial degree and $`\eta`$. A union bound leaves some term with no eligible slot. This tests the order of the quantifiers in (2), where the balance is chosen **after** the arity constant. It makes no claim that this adverse matching embeds physically, or that a different coding fails.

[The interleaved proof](../l3-active-fraction/bypasses.md) and [rank compensation](../l3-active-fraction/ranks.md) at `94143a0ad0f82e54083bf673324c23503ee436b6` already allow side wires with arbitrary signed ancestors. [The hard task](../l3-product/product.md#the-map-and-constants) is the original positive lower input. Pinning selected fresh positions, charging adaptive side choices after all draws, and blocking that extraction with overlapping catalogues are the changes. The catalogue combines the earlier [lag match](../l3-active-fraction/bypasses.md#what-the-matching-decisions-have-to-do), [interval simulation](../l3-residual-cost/interval.md) and [coarse search](../l3-opposite-cuts/branches.md#one-physical-search-and-a-full-fallback) at `c4c7c884caa1dfde94abc12269b81dd32fcefef0` for the last file. Use the latter as a construction, without assuming an independent verdict for it.

[Fischer, 1996 revision, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) distinguishes inversion count and network size. [Amireddy, Jayasurya and Sarma, v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) treats conversion to monotone decision trees. The present observation test uses actual path cuts and physical gate sharing, with only the final decision required. No external novelty claim follows.

I searched semantic program and cumulative history for Hall assignments, matching, moving correction slots, shared negations, clamping, fresh probes and interleaved cuts. The local index warned of staleness. I sampled both directions of the offline academic graph for `10.1112/jlms/s1-10.37.26`, `2204.01936`, `2107.04706`, `10.4230/LIPIcs.ITCS.2022.38`, `10.1016/0022-0000(92)90047-M`, `10.1145/320941.320945`, `10.1007/3-540-07407-4_9`, `2301.00136` and `10.1007/978-3-030-58150-3_23`. S2AG CS v2 is dated November 10, 2026 with citing years from 2020, Crossref matches from July 2026 and arXiv metadata through December 25. The Hall and ITCS publication identifiers gave no resolved citation neighborhoods. I checked the linked modern statements, the Hall publication record and the pinned Lean formulation. Some editions and references remain unresolved. Priority is open. Logic3 is unavailable and closed.

## Reproduction and limits

* [Slots.lean](Slots.lean) checks the Hall implication, demand compatibility on both rails, omission, splitting and the padded sum. [Pins.lean](Pins.lean) checks the monotone clamp test, extraction of a failing word given the transfer premise, integer rise, overlapping interval sum and mask identity. All thirteen printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`. The probability estimates, physical installations, general interleaved argument, scaling and gate prices are hand proofs.
* [slots.py](slots.py) exhausts 65,536 small Hall tables. The two-letter control with opposite forced sites has an infeasible pair. Of 40,320 enumerated small layouts, 35,344 had a matching and 1,232 of those needed an earlier choice changed by this procedure. It checks all 282,752 corresponding label vectors and both rails of the selected groups. On the six-letter array it checks 24,643,710 two-pair matchings with minimum twelve choices. All 400 sampled twelve-term installations matched. Finite sizes do not certify the asymptotic array.
* [pins.py](pins.py) tested 28,981 pinned failures, 7,008 overlapping interval sums, 47,360 matched moving-bin comparisons and 40,320 actual signed word comparisons. Dropping the one requirements or the zero clamp led to counterexamples. In 552,960 full mask cases the 23,040 legal central executions had one actual signed word and all four winner patterns. The fallback there is a toy circuit to test the wiring identity.
* [dispatch.py](dispatch.py) checked 10,912 count splits including 3,632 overlaps, 8,192 fine selections, 1,568 schedules sharing actual NOTs and 21,168 lag counts.
* Replayed the earlier carry, masks, crossed sequences, records and ordered scores, the earlier one-port walks, physical score tests, interval packings, unequal prices, joint ranks and bypass corners. The earlier residual verification script also checked the fifteen pinned digests and replayed its Boolean and Lean controls. These are reproductions. No new independent review was undertaken.

Use the checkout root, Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
root=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28
tr=$root/tickets
dest=$tr/l3-moving-corrections
pin=55aded38b47c01886ffc79385c2a4a33fe563d2b
mg=5572afc5622c307dbfaf41ac55563b3a6502f38a
af=94143a0ad0f82e54083bf673324c23503ee436b6
for f in slots pins dispatch; do python3 -B "$dest/$f.py"; done
for f in carry switches masks records orders; do
  git show "$mg:$tr/l3-moving-groups/$f.py" | python3 -B -
done
for f in unequal ranks bypass; do
  git show "$af:$tr/l3-active-fraction/$f.py" | python3 -B -
done
for f in l3-score-cuts/checks l3-weak-cuts/tests l3-weak-cuts/walk; do
  git show "$pin:$tr/$f.py" | python3 -B -
done
git show "$pin:$root/reports/score_intervals.py" | python3 -B -
python3 -B "$tr/l3-review-residual/verify.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
t="$PWD/$dest"
for f in Slots Pins; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" "$t/$f.lean")
done
node graph/github_math.cjs "$dest/"*.md
node --test graph/test_markdown_math.cjs | tail -14
```
