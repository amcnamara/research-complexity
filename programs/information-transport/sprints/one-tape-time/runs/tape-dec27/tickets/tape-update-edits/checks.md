# Verification record for distinct edits

**Status.** Candidate hand proof with formal and finite checks. Start with [the exact result](packed.md), [the joint bound on temporary and retained changes](retention.md), [the configuration argument](edits.md) and [the original row control](rows.md). The [prior independent verdict](../tape-check-suffix/review.md) at `62e6fa176bf3bf2739bbb1c297d37994e877b299` covers only the original sampled suffix movement statement at `e734494c45afdea9f450269a8e95bd4110ac87fe`. None of the edit statements inherits that verdict.

Run from the ticket directory with the project's pinned Lean version and ordinary Python with assertions enabled.

```sh
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Growth.lean
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Fibers.lean
python3 -B traces.py
python3 -B samples.py
python3 -B marker.py
```

## What Lean checks

[Growth.lean](Growth.lean) imports `Std`. In `Frozen` a label includes the input bit and control. A step either moves locally with another label or ends the jump at a position within unit distance. This includes the stop immediately before a first change. The interface permits a different local rule at every integer address.

* `single` proves uniqueness of a finite endpoint even when other starts can stall forever. `firstCross` puts any crossing destination at a neighbor or among the possible endpoints from one of two neighbors. `collapse` builds the graph with outdegree bounded by the label count and at most twice that count plus two different destinations across any spatial cut.
* `pathCuts`, `dropCap`, `departure` and `growth` give a direct alternative to the tree proof. Two paths to the leftmost and rightmost reachable cells give at most $`2r+1`$ sites including the origin. Every cut between the extremes has a landing there. Forbid those targets and restrict to the range between the extremes, reducing the bound on different destinations by one. Every remaining path from the origin can start its final portion just after its last departure from a selected site. Induction covers all endpoints with the same polynomial recurrence using outdegree in place of tree degree. A cover may contain repeats. This suffices for a bound on the size of the ball.
* `follow` concatenates two forward walks. `Forest.prune` starts with a forest attached to an implicit root, with each edge carrying a valid directed walk budget. It constructs another valid forest with the same ordered list of terminal addresses and no larger total edge budget. Its number of vertices plus its number of top-level trees is at most twice the length of that list. This verifies the compression step of [the joint count](retention.md#the-joint-configuration-count).

[Fibers.lean](Fibers.lean) also imports `Std`. `recover` proves the bitwise interval recovery used to separate sampled endings, including across the join. `heavy` bounds the number of histories with many donors by the length of a list of all accepting words. It uses distinct histories, distinct donors for each, separation of endings for donors with common past, and acceptance of all those combinations. For (3) of [the packed proof](packed.md#how-many-new-histories-have-the-same-answer-set), take $`\lfloor 2^{h/2}\rfloor+1`$ donors per heavy history and $`2^{2m-i-h}`$ sampled tails per donor. `light` bounds the remaining cheap histories by the number of groups times the number of ranks per group, given a distinguishing pair of indices. Use the earlier data and end configuration as the group and the rank within the residual class as the second index.

**Axioms.** All twelve `#print axioms` checks pass. `EditGrowth.single` uses none. `EditGrowth.follow` uses `propext` and `Quot.sound`. The others report `propext`, `Classical.choice` and `Quot.sound`. No project-specific axiom is used.

**What remains by hand.** The step encoding, marks and last departures on concrete tape runs, disjoint budgets, adding the unit edges, coding tree descriptions and the entropy inequality remain hand arguments. The circuit constructions and sharp count, class grouping, threshold estimates, probabilities, simultaneous interval selection and matching machine implementations also remain by hand. The Lean lemmas do not assert an end-to-end theorem about MCSP.

## Finite tests

[traces.py](traces.py) uses 64 seeded local rule tables on prepared tapes and one long-walk rule with static landmarks 41 cells apart. The initial contents may be nonblank. All eight-bit inputs are tested, for 16,640 runs. Both the ordered gap description and the pruned-tree description reconstruct the complete final tape, state and head exactly. Neither decoder receives the input, original event times or actual target positions.

* Of 45,374 approaches, 25,780 have zero local advances. There are 9,738 virtual final marks and 674 approaches with endpoints separated by at least 40 cells after entrance.
* There are 10,589 restored sites counted across runs, 29,780 changes on advances and 44,114 on stalls. Both sides of the anchor change in 2,486 runs.
* Pruning removes 1,402 leaves, suppresses 5,398 single-child vertices and keeps 252 nonterminal branch points. The script checks the sum of walk lengths against both travel and the first-change budget.

[samples.py](samples.py) separately checks the following.

1. For two four-bit rows, two requests and one-bit bands it tests all 65,536 payload and suffix pairs. The log decoder reconstructs the consumed input using only the prepared rows, the log and the failure location. There are 46,080 tail failures, 18,432 failures of all band tests and 1,024 shortcut acceptances. All 256 samples from the 64 good payloads pass. The 384 acceptances outside the sample all belong to the enlarged prefix-replacement family. The test checks this containment, not minimum circuit size on small inputs.
2. For block lengths one through four, exhaust the sampled suffixes for each prepared block and each interval of length at most one block. The test covers 568 choices of prepared block and interval, including 124 straddling the join. Allowing any number of low check bits to disagree creates supersets of the planted language with merging residuals. All 2,652 catalogue and interval pairs pass the class square bound and the large-class inequality. Of these, 1,184 have heavy histories.
3. Twenty integer parameter cases use $`H=16,\ldots,20`$, $`L=2^H`$, $`S=2^L`$ and $`n\in\{L+2H+2,2L,8L,2^{L/2}\}`$. The script checks alignment, room for the two layouts, band length, the lower interval endpoint, and numerical packing and counting slack with explicit illustrative overhead coefficients. It never builds the exponential input tables. These checks do not certify the asymptotic constants for an unspecified circuit implementation.

[marker.py](marker.py) runs the binary counter and one-marker walk for every word of length one through seven. In one mode it leaves the marker. In the other it erases it beneath the head and preserves only that position. All 508 runs recover the input. For length $l$ and numeric value $z$, the measured edit count up to the cut is $`l+z+1`$, including the entire counter. The largest movement totals across encoding and decoding for the seven lengths are 34, 84, 230, 712, 2,442, 8,972 and 34,318. This tests a frame, with no simulated circuit decision.

## Search scope and priority

See [the primary comparisons](edits.md#comparison) for the one-way advice precedents and the graph growth theorem. The graph-theoretic growth conclusion itself is known. The earlier [two-way input and advice model](https://doi.org/10.1007/978-3-030-81508-0_13) permits input returns. The one-way argument here depends on a frozen input bit until a single advance. [The write-once comparison](https://arxiv.org/abs/1407.7592v2) accounts for time between writes on a bounded used tape. Our count allows free advice across the entire line and charges a site once even if reused. The applications use [the earlier packed construction](../tape-update/motion.md) and the exact YES count cited in [the new packing argument](packed.md#how-many-new-histories-have-the-same-answer-set).

I searched the program, history, DOI and Lean indexes for changed cells, work motion, read-only advice, pathwidth, diameter, lists and counting. Program vectors were available, historical vectors stale. The offline graph contained S2AG CS v2 dated 10 November 2026, Crossref to arXiv from July 2026 and arXiv metadata through 25 December 2026. Queries included write-once and nonerasing machines, degree and diameter, and finite automata with advice. I checked citation and reference records for [Küçük et al.](https://arxiv.org/abs/1312.2268) and its [journal identifier](https://doi.org/10.1142/S012905411440019X), [Ďuriš et al. 2018](https://doi.org/10.1007/978-3-319-98355-4_1) and [2020](https://doi.org/10.4230/LIPIcs.MFCS.2020.30), [Uçan and Say](https://doi.org/10.1016/j.ic.2022.104878), the two-way and write-once comparisons and [Chang's preprint](https://arxiv.org/abs/2311.06726). The ITCS DOI did not resolve to a local citation record. I checked the [ITCS proof](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.26/LIPIcs.ITCS.2024.26.pdf#page=12) and the advice results against web sources. The DLT two-way comparison used the abstract only. Citation and variant coverage is incomplete. I make no priority claim.
