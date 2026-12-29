# Evidence, earlier work and limits

## Reproduction

Use Lean 4.19.0 in the repository and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling build. From the checkout root run

```sh
set -e
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-slack-sets
for name in counts links pins records
do
  python3 -B "$ticket/$name.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for name in Reserve Probes Mixing
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$name.lean")
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal scope

All nine `#print axioms` reports together use only `propext`, `Classical.choice` and `Quot.sound`.

* [Reserve](Reserve.lean) proves the color translation, the live vector and exact support after the guard, the support size bound and the decision equivalence for both signs under a true-set specification. Existence of the block schedule, the color separation, coverage, the room inequalities and the true-set specification are application premises.
* [Probes](Probes.lean) proves the finite injection forcing a drop in a small menu, the segment test with exterior signs and narrow hidden ranges, and summation of strict drops. The available extensions and persistence conditions at actual gates require the hand proofs.
* [Mixing](Mixing.lean) proves the collision estimate for two laws from their squared deviations and the sum over both walk times. It uses `v` for uniform point mass and `a` for inverse allowed-set size. The graph spectral gap, bridge comparison, event avoidance and trimming remain hand arguments.

No formal proof here covers the raw host embedding, the two simultaneous pruning strategies, the count selector circuit, the entire asymptotic estimates, the sign reductions or the old lower premises.

## Finite checks

[Count tables and block arithmetic](counts.py) check every word on eight ports in four groups, including 512 live vectors and 4,096 omissions. There are 5,759 menu profiles at widths two through five. At width 48 the canonical increments give 28 kept guesses and 17 disqualified ones, including a guess with six originally tight groups. The fixture starts at remainder 16. An initially misaligned count vector started at zero and failed the asserted coarse remainder. Moving sixteen units of the initial missing count into enabled positions fixed the fixture. Omitting all assigned slack at even one guessed position gives a false support in the negative control. The finite coloring uses a mixed-radix injection. The growing proof uses the smaller local separation table.

For 262,145 weights from zero through 262,144, the counts of blocks and bad singletons for widths 32, 48, 128 and 256 are respectively (131184, 223), (87405, 34), (32841, 83) and (16540, 166). These are checks of the deterministic scan. The example widths do not use the asymptotic gate budget at these small orders. Padding passes 44,000 cases.

[The terminal check](links.py) exhausts 704 one-vertex deletions in one expanded body and checks 2,000 nested extensions with a fixed seed. At three terminals with 4,243 sites, the two baseline counts are 11,173 and 11,185. The increases are 5 and 2,321 per permission across every setting. The computation checks singleton-neighbor propagation on a representative trivalent layout. The matching lower inclusion in the stronger pruning relies on the written defect argument.

[The pins](pins.py) check all 512 inputs of (18) for three groups with one product per pair, including all permutations used at each layer. Exactly 256 are positive, all have group counts (20, 16, 12), and all proper projections see both signs. The largest negative rectangular subsets have size 32 on all three splits. The calculation examines every subset on the one-group side and intersects the available entries on the other side.

[The signed replay](records.py) checks 500 seeded networks, every one of their 32 inputs and all word comparisons through four NOT gates. It exhausts the constant replacements on each interval to minimize the partition, verifies that consecutive parts fail together on both extreme substitutions and checks each computed answer. Choosing only a widest certificate at each point produced no strictly interleaved pairs in this sample. Adding a second certified interval selected per input exercised 3,655 strictly interleaved pairs. The largest minimum partition had 14 parts. These tests check logic. The circuit-cost proof in [the signed comparison](histories.md) is by gate counting.

## Relation to the local record

The proof starts from [the actual count continuation](../l3-joint-lists/counts.md#first-missing-implication) and uses [the reviewed pair](../l3-review-projections/review.md), [the two pruning counts](../l3-minimal-faces/bypass.md) and [the component test](../l3-minimal-faces/components.md). The old support comparison at `d98866fba74efcebf5d33c9f3db7a835e59126a2` supplies the allowed-start idea. Its conclusion for a whole face is not used on a short interval.

* [The common parity comparison](../../reports/2026-12-29-011629-shared-parity.md) at `618e30dba95f7821e2d2a1b4a6e68f1fcbaa7f43` already gives the improved order for unrestricted placement with substantial primal protection. [The one-band transfer](../l3-short-bands/band.md) gives the one-copy rank substitution. Here each changing raw bit can be put in one prescribed eligible group, both pruning counts have bounded change independent of subdivision length, and the same order survives the group requirement. The protection needed here is for the particular earlier selectors.
* [The changing prefix comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-common-cut/evidence.md), [the rank selector on fresh minima](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` and [the projection history test](../l3-correlated-projections/result.md) have other quantifiers. A short-prefix improvement for all minimizing sequences is already obstructed. No monotone restriction is inferred here for arbitrary supplied histories, even under an unbounded saving. The descending-record bounds here apply to arbitrary producers **subject to** the indicated menu or range condition on their use.
* [The comparison fold](../l3-merge/merge.md#inner-comparison) and [the transcript grid](../l3-spread/grid.md#monotone-queries-from-one-pass) supply the predecessor gate accounting for (21). A gate can feed a NOT, a final answer or both. Here the intervals need one substitution that works for every input in the interval after restriction. A small number of changes on [specified chains](../l3-dependent-switches/transcript.md) would not certify that premise.
* [The short-path comparison](../l3-reference-unions/result.md), [supported signs](../l3-supported-signs/result.md) and [positive pruning on coupled sweeps](../l3-incompatible-ranks/scope.md) concern other observation models. No supported exterior subword hypothesis enters (11). Our exact exterior signs are purchased from the real count choices. [PRIOR on rejecting rectangles](../l3-unsound-joins/failures.md) permits changing balanced cuts of individual ports. Here the varying groups in an actual true-color fiber stay intact even for unbalanced cuts.

## Primary and discovery sources

See also [the earlier source audit](../l3-prior/sources.md). I inspected the following statements for this comparison.

* [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) bound the monotone circuit cost on an interval by a power with the interval length in its exponent and obtain any fixed saving. This leaves the growing-width and fixed-degree quantifiers open. [Dunne, Definition 3.1 and Theorem 3.1](https://www.jucs.org/jucs_2_7/ceilings_of_monotone_boolean/Dunne_P_E.pdf#page=3) give a ceiling criterion. The reassigned cap and the two different computed live colors are extra conditions in the present construction.
* [Fischer, Theorems 4.1 and 4.3–4.5](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) treat chain alternation, monotone covers and computing input negations together. The branch restrictions here use an explicit family of comparable words and charge the positive part of the circuit too.
* [Kleinberg and Rubinfeld, page 9 of the scan](https://people.csail.mit.edu/ronitt/papers/path.pdf#page=9) use local lemma path selection. The two-time estimate here refines the [elementary family argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#elementary-routing-bound-used-in-1) for prescribed allowed sets. [Dalmau and Opršal, Definition 3.10](https://arxiv.org/pdf/2301.05084#page=8) give a consistency reduction with partial assignments. The two kinds of local bodies and both exact count changes are justified directly.
* The [Beimel and Nir multislice report](https://eccc.weizmann.ac.il/report/2026/213/) was available to this comparison at abstract level only. The description concerns formulas over multislice gates and monotone real models. The primary PDF was unavailable from the checked addresses. The recent CLIQUE edge-packing record `10.5281/zenodo.25165297` also remained a discovery lead only. I do not rely on a claim about the exact scope of either result.

The semantic search included slack groups, actual counts, caps, signs, rank and window terms. The local graph reported stale data, so I checked the original program files and pinned predecessors directly. Academic searches used `python3.13 -B graph/ontology.py scholar find` on negation bounds, inversion complexity, monotone slices, consistency, short paths in expanders and inner product rectangles. I checked references and citing records with `scholar cite --direction both --all` under `arxiv:2612.00464` and its arXiv DOI, `arxiv:2301.05084`, `cid:292804809`, and DOIs `10.1016/0304-3975(85)90209-9`, `10.1109/SFCS.1996.548467`, `10.1007/978-3-540-73420-8_26`, `10.1145/3812798`, `10.1007/978-3-030-58150-3_46`, `10.4230/lipics.stacs.2019.41` and `10.5281/zenodo.25165297`. The S2AG CS v2 snapshot is dated 10 November 2026 with CS citing years from 2020 and abstracts from 2018, the arXiv window through 25 December 2026 and Crossref associations from July 2026. Unresolved identifiers and missing versions remain. No priority conclusion follows. These source comparisons are separate from the candidate proof and its partial verification.
