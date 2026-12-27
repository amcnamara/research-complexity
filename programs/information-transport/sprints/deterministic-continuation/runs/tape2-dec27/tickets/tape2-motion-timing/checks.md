# How much of the timing can be prescribed?

**MOTION · [update](../../../../../../OBLIGATIONS.md).** The [two-sided test fails](controls.md) even at a single edit. The [positive candidate](direction.md) gives one common direction across a linear number of bounded blocks on **both** actual runs. In each, a real edit and a marker difference are accompanied by $`\Omega(H)`$ complete passages, all strictly before the edit or all strictly after it. Compare each edit with its own list of passages. A global instant separating the whole set of edits from all the passages is not asserted.

Use the [parent](../tape2-motion-edits/edits.md) at `d65c8685777ba022b76bdd6428acfd1d6456d38f` with its full field marginal, maximal $t$, fixed rational $`0\lt\mu\lt1/8`$, exact deterministic deciders, pausable input and unrestricted charged preparation. A single law can choose a new genuine NO within $33Z$ for each seed. Outside original mass $`2^{-\Omega(H)}`$, both runs spend $`\Omega(B\sqrt S)`$ moves after the zero half. The common timing claim assumes a linear YES read. Work moves, stays and real edits are distinct accounts. The edit transition contributes to neither surrounding count. Summing movements only on one internal edge of each disjoint block gives $`\Omega(BH)`$ later moves in this case.

## Quantifier checks

| Proposed requirement under a linear YES read | Deciding argument |
|---|---|
| Both sides in time, or always the future | Sequential retirement never crosses the right edge of an edited original site again. Every new writable site is far away. |
| Always the past | Batch transfer protects scratch behind growing guards. Every nearby real edit has $`o(H)`$ prior crossings on each incident edge. |
| Choose a side from the machine, length and entire cut | One machine selects the two transfers by a fair suffix bit. It defeats either prescription on at least $`1/2-2^{-H/2}`$ of the original mass. |
| Choose a side from the pair, uniformly for all machines | The two separate controls require opposite directions on the same nonzero plantings. Their two exceptional sets cannot cover these plantings. |
| Choose once from this machine's protected histories on this pair | Greedy periods, moving boundaries and a majority of the certified blocks give the candidate. |

**Even a small cap.** Fix any $A$ positive and choose a constant power of two $q$ with $`4/q\le A`$. In the prepared control, after an all-zero power $`T\ge q`$ prepare $`T/q`$ data slots for $T$ bits, batching the slots by a growing power of two $k$ dividing $`T/q`$ with $`k=o(H)`$ at $T=B$. The example based on the bit length in [controls.md](controls.md) still works with this cap on $k$. Use the original procedure for $`T\lt q`$. A slot can store an unset flag or a whole $q$-bit group as one letter of a fixed alphabet. Advance the first $`q-1`$ bits in place, retaining them in control. Hold the last one while writing and walking to the next slot as before. At a new all-zero power prepare the next array before advancing the last zero. At a partial end the filled slots and control suffix recover every letter. The current array size and its packed or unpacked tag identify $T$ and hence the preceding zeros. The original fallbacks apply. All work is charged.

On a nonzero suffix $`P=4B/q`$, there are $`B/q`$ differences, and each subsequent physical transfer is unchanged with whole groups as letters. The first bit of the first group is still fair on the original marginal. Hence the two timing obstructions survive every fixed positive cap, allowing the machine to depend on that cap. For the plain sequential retirement one can also group the entire input from its first bit, obtaining $`P=B/q`$ on these aligned lengths.

## Why the price fits

A busy edge can accumulate nearly all its crossings before another edge is used. For example, starting on the left neighbor and proceeding right, oscillate $10b$ times across each successive edge before crossing it to proceed. Every incident edge has $`20b+1`$ crossings. There is just one complete traversal and only one complete greedy period. Separately high totals from [the parent](../tape2-motion-edits/edits.md) leave this issue open.

The replacement uses one boundary per extreme incomplete block. Every complete period ends by reaching $b$ on its last deficient edge. Store this edge for the period, and one deficient edge for the remainder. With $`m=\lfloor H/(j^4b)\rfloor`$, each boundary has fewer than $mb$ crossings in use. The two changing bands themselves cost $`O(imb)`$ bits in snapshots. A swap lands in a known band or its one-cell margin, even on a writing crossing. This keeps its position price logarithmic in $b$. An arbitrary position field of order $n$ per swap would spoil this estimate for bounded $b$. All other positions of interest in the marker phase use only a constant number of such fields per tile record.

The [supervisor's menu argument](../../reports/2026-12-27-191842-menus.md) at `356fd35b2d8fa3513ea3f3cd6b1ab754699c0d9e` uses a smaller record fraction $`\alpha=2^{-16}`$. The timing argument also permits that choice. Indeed the extra normalized price is at most
```math
O\left(n^2/H+\sum_i i/j^4\right)
```
with $j=Ci$. Enlarge $C$ and then $n$ as there. The read and side estimates are unchanged. With at least $`(1-\alpha)H`$ fresh positions per fixed description, fewer than $`2^{(1-3\alpha)H}`$ patterns after fixing sides costs at most $`2^{-2\alpha H}`$ original mass per description. The union leaves the same order of exceptional mass. The product on $`M_0=\lceil32Z/H\rceil H`$ positions has log size at least $`(1-3\alpha)M_0\ge M_0-Z/512`$. Every mixture preserves the protected timing histories. This supplies the same large set for subsequent selection. Eligibility and any randomness in later selectors remain separate assumptions.

### What the replay needs

For a fixed period, pair each donated visit across the two paths. Its complement between visits can have different durations and unrelated actions. Any interior endpoints at a period split are supplied explicitly. Equality of state, side and physical landing site makes the calls composable on the permanent marker. The moving-boundary argument requires a common snapshot only on **reassigned** cells. Giving both whole bands covers them all. If a cell being returned to the exterior has the wrong symbol, the next visit can already diverge. The old fixed exterior still uses [gap replay](../tape2-motion-edits/edits.md#complete-visits-to-a-block-with-relocated-edited-sites), including the ordered final symbols for handoff. At the first sparse configuration a full image in physical coordinates is needed. The observer can end in the middle of a visit and can end on a stay. There is no global synchronization of elapsed steps.

## Verification

From the checkout root use the pinned Lean 4.19.0 and Python 3.12 or later.

```sh
run=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$run/tickets/tape2-motion-timing
for f in Greedy Boundary Passages
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
python3 -B "$d/verify.py"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Greedy.lean](Greedy.lean) proves the single-boundary dichotomy and price from unit increments of cumulative edge counts. The plan records the increasing end times and exact triggering crossings. [Passages.lean](Passages.lean) proves strict selection of periods for all edges at once, conditional on disjoint periods and the per-period quotas. The majority argument then selects a direction across blocks.
* [Boundary.lean](Boundary.lean) proves switching, paired visits, arbitrary finite concatenation and return to the physical reference image for local writes on the integer line. The state can include the head position. The step relation can be more general than deterministic unit motion. The premises give paired visits with matching public endpoints, agreement on reassigned cells, and the final image on the remaining donated region. The proof chooses the local visit supplying the actions. It has no clock equality premise.
* All three files pass with warnings as errors. The printed Lean dependencies are `propext` and `Quot.sound`, with `Classical.choice` also used by `Greedy.dichotomy`. The walk geometry, record construction and joint encoding length, gap compression in the presence of other donations, full-machine implementations, source and distributional theorem remain written arguments. No independent review of this timing candidate is claimed.
* [verify.py](verify.py) checks all 41,998 walks of up to eight steps in a block of one to three cells and its two neighbors. It compares greedy completion with a separate optimization and tests 227,034 possible edit steps. It adds 18 longer sweep and oscillation examples, 278 plain transfers, 1,072 prepared arrays for both transfers, 2,144 packed partial or filled reads and 8,358 scale checks. The transfer routines simulate head routes and data recovery after preparation. The scale checks use the actual $`G\le\sqrt n`$ filter, symbolic power-of-two exponents at $`\mu=1/16`$ and smaller integer substitutes with $H=nt$ for rounding. The optional looser filter in the parent's numerical checks would not by itself justify the growing number of periods.
* [replay.py](replay.py) runs 3,072 pairs of finite marker schedules with data-dependent pauses, changing boundaries on both sides and a stationary first sparse stop. Of 22,784 switches, 18,944 moved a boundary, 2,304 changed ownership under the head and 19,200 followed a writing crossing. In 1,704 pairs the mixed run had a third duration. An isolated failed handoff illustrates why a released symbol can matter on the next read. These are finite marker tests with an exact exterior. They do not generate an MCSP law.
* I reran the [parent checks](../tape2-motion-edits/checks.md#reproduction) on pinned files, including 106,496 gap replays and 3,312 handoffs with relocation, the read and score checks, and the linked earlier band, density, local-stop and exterior tests. These check inherited ingredients separately.

## Comparison and scope

The [SOURCE product](../tape2-source-pairs/joint.md) at `00a6203de16fc16c67f955a248179fc6786e8963` supplies the field and catalogue calculations. The [weighted return](../../reports/weighted-returns.md) at `fe7179d28968a451b208a3bdc72169903355d5ed`, [density and local stops](../tape2-motion-density/persistence.md) at `88b02dc751164c35f1865fda3d3afd40f1f328b7` and [PREFIX's gaps](../tape2-prefix/result.md) at `2314ea47bf190742ada296cf53fb3d2025854276` enter through the parent. The [density review](../tape2-check-density/review.md) at `a0259ba59ffe8203729249173c44ef17bbaebc62` and [persistence review](../tape2-check-persistence/review.md) at `aef1755a1a34d1e0095071ab479c8b458d2fae53` concern earlier claims. [Block accounting](../tape2-check-edits/Blocks.lean) at `68a97e297e2c200e82e61bfe1cfb3bf68842087b` treats agreement on departures for the parent test. Counting a crossing does not locate it relative to a given write.

[Hennie, Theorem 1](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf#page=5) gives substitution at a fixed tape division with matching state sequences. [Pighizzini, pages 4–5](https://arxiv.org/pdf/0905.1271v1#page=4) treats compatibility and pasting for one-tape computations. [Carton and Dartois, section 2.2](https://arxiv.org/pdf/2103.15651#page=5) give the two-way word behaviors used for unchanged gaps.

[Thistlethwaite's product lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L109-L120) matches donors on crossings and tile snapshots at time cuts. [Khanukov, version 1.0.2, sections 3–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L83-L130) records a whole region when its color changes and uses event times in a bounded accepting computation. This directly overlaps the use of a snapshot to transfer ownership. Here the unpaid alternative is too few complete periods of repeated traffic after arrival. That controls how often two spatial boundaries must relocate, how much tape each switch must disclose and where a split visit can end. This permits untimed marker ports even on an unbounded return and preserves the positions of edits relative to passages on opposite verdicts.

I queried the shared program and public indexes on changing boundaries, crossing sequences, markers, immutable gaps and local stops. I searched scholar records for crossing sequences and sampled both citation directions for Hennie's [journal paper](https://doi.org/10.1016/S0019-9958(65)90399-2), the [1965 switching theory result](https://doi.org/10.1109/FOCS.1965.5), Carton and Dartois under arXiv and [CSL](https://doi.org/10.4230/LIPIcs.CSL.2015.160), and [CHMY](https://doi.org/10.1007/s00224-022-10113-9). The local graph did not resolve [25138444](https://doi.org/10.5281/zenodo.25138444) or [25208675](https://doi.org/10.5281/zenodo.25208675). I checked the pinned author texts directly. Coverage is partial, with S2AG CS v2 dated 2026-11-10, citing years from 2020, abstracts from 2018, Crossref to arXiv dated 2026-07 and arXiv metadata through 2026-12-25. The semantic DOI vectors were flagged stale. Priority remains open.

The original test is decided under unrestricted exact decision time. A separate question would cap **later movement** as well and ask whether the same one-sided transfers can be implemented within that cap. Both controls allow very costly later work. There is no improvement here to the unconditional time exponent and no solution of the program endpoint.
