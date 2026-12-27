# How much can forward jumps save?

[REDESIGN](../../../../../../OBLIGATIONS.md) · [Exact gates](upper.md) · [Lower bound](proof.md) · [Replay](verify.sh)

**Candidate result.** Doubling the layer budget reduces the minimum width to $`\Theta(n)`$ for both exact deterministic lookup and public coins. Let $`h=2^n`$, $L=h+2n$ and $`K=\lceil n/\log_2 n\rceil`$. Compute $`[x=i]V_i`$ for every pair of $n$-bit strings and every binary table. Every input and seed must visit exactly $L$ query gates, each wire once, with at most $K$ maximal runs of table queries. Width includes every control and terminal state in the most populated physical layer over all seeds. Independent public coins must succeed with probability at least $2/3$ for each fixed input. The layer, wiring and forward edges are free.

| Edge rule | Minimum width | Reason |
|---|---|---|
| Each edge advances one layer | $`\Theta(n^2/\log_2 n)`$ | [Earlier proof](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md) and [independent review](https://github.com/amcnamara/research-complexity/blob/c78750e20b98cafbc615e085b11dcb850a6199c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-intervals/review.md) use simultaneous occupancy. |
| Each edge advances to any later layer up to $2L$ | $`\Theta(n)`$ | [A single table run](upper.md) gives $`W\le2n+8`$. [Counting all gates](proof.md) gives $`W\ge n/8580`$ for $`n\ge32`$ even without the run cap. |

**Why the orders differ.** Once the program knows $i$, query the target first. As it completes each aligned block containing the target, it can forget which child it came from. This makes the wide ranks short enough to split across the extra labels. Keeping the entire address for a fixed permutation of every subsequent offset would waste this saving. At $n=2$ the same 41 gates fit at width four across 12 layers, including both outputs, with eight queries and three skipped labels on every path.

The converse measures information delivered by an early or late query to the target. A table run already underway at a sparse set of ranks can carry information through its exit. One proposed exit gives a fixed set of newly read coordinates. Conditional on the other table bits, predictions for this set are fixed. Charging for the actual choice of exit leaves many targets near a run start. For those targets, compare the sets of cells read at two ranks on either side of the target. Counting a different pair at each of many distance scales forces $`\Omega(h\log_2 h)`$ total gates. The proof lets both the table order and the address order depend on earlier replies.

**Decision.** The [redesign obligation](../../../../../../OBLIGATIONS.md) changes for this access model. A cap on runs alone cannot preserve the consecutive-layer order once these jumps are allowed. No inference to unrestricted decisions follows. Independent review should check the common read set at a physical merge, the use of the first grid gate in each actual run, and the reuse of endpoints across distance scales. A distinct remaining question is how much smaller than linear in $L$ the extra layer budget can be while still achieving linear width in $n$. This investigation makes no optimality claim about that budget.

## Verification

Run from the repository root.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack
python3 -B "$d/scan.py"
python3 -B "$d/grid.py"
sh "$d/verify.sh"
```

* [Scan](scan.py) propagated read sets through all reachable gates up to $n=12$. Execution on the compiled layer and position pairs covered all 16,640 inputs at $n=2,3$ and 288 samples for $`4\le n\le12`$. The [construction](upper.md#finite-tests) gives the packing details.
* [Grid](grid.py) tested all diagonal inputs on 44 generated complete graphs for $n=2,3$. These stress tests allow wrong answers. Of 26,624 address and table cases, 8,162 remained unassigned and 18,462 used a grid gate. For 96,434 changes to bits inside a proposed exit's mask, the actual exit changed 62,110 times. The forecasts for the held exit stayed fixed in all tests.
* [Lean replay](verify.sh) used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. It checks the [pinned wire definitions](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/ReadOnce.lean) and 14 local modules in a temporary directory. Use an absolute `MATH_PACKAGES` path to override `../math/.lake/packages`. All 33 printed axiom lists used only `propext`, `Classical.choice` and `Quot.sound`.

| Modules | Formal scope |
|---|---|
| [Jump](Jump.lean), [Projection](Projection.lean), [Public](Public.lean) | `Complete.merge` derives common rank and read set from full consumption, unique wire positions and terminal recognition. `Complete.program` retains the same vertices. `Jump.size` proves $`nh\le1716N`$ for average diagonal success. `Jump.pointwise` proves $`n\le8580W`$ for $`n\ge32`$, arbitrary finite normalized seed weights and at most $`(2L+1)W`$ vertices. |
| [Contract](Contract.lean), [Offsets](Offsets.lean), [Endpoints](Endpoints.lean), [Volume](Volume.lean) | Contract a maximum-weight pair, bound spoiled offsets and count uses of each endpoint. `Traces.volume` proves the bound for early targets in integer units scaled by $h$. |
| [Mask](Mask.lean), [Graded](Graded.lean), [Phase](Phase.lean), [Replay](Replay.lean), [Bound](Bound.lean) | `hidden` exchanges masked bits with a fresh table. `exit_score` adapts the [exponential moment argument](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean). The graded proof verifies the sparse phase, unique assignment, prefix and suffix independence, replay and final estimates. It permits any address transition depending on the common index. |
| [Siblings](Siblings.lean), [Pack](Pack.lean) | The order starts with the selected cell, is a permutation, and merges the two children at every scale. `inventory` sums the gate budget. `step`, `distinct` and `fits` verify the physical labeling of rows with that budget. |

**Hand steps.** Identify a vertex with its physical layer and slot and, if necessary, pad unused slots to put all seeds on one vertex set. All finite-width gate descriptions at a fixed input length form a finite set, so arbitrary public tapes can be grouped by description. The lower bound uses only the resulting vertex limit. The upper proof assembles the address comparisons, table transitions and rank sizes into one program by hand. The Lean lemmas verify its table order and packing separately. The one-address consequence in the [proof](proof.md#consequences) is a hand reduction.

## Prior work and attribution

Compare the **total number of gates** for ordinary one-address lookup on $h$ data bits. This separates the effect of completing all paths from the effect of fixing the order.

| Deterministic model | Size | Source |
|---|---|---|
| Free read-once order, variables may be skipped | $2h+1$ | Bollig [TR07-110, Definition 2 and Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2), [journal](https://doi.org/10.1016/j.ipl.2007.11.009). |
| Complete paths in a common order, optimized over orders | $`\Theta(h^2/\log_2 h)`$ | Bollig and Wegener [TR99-048, Theorem 2](https://eccc.weizmann.ac.il/report/1999/048/download/#page=5), [journal](https://doi.org/10.1006/jcss.2000.1733). See also Bollig [TR14-167, Section 3](https://eccc.weizmann.ac.il/report/2014/167/download/#page=5). |
| Complete paths in adaptive order | $`\Theta(h\log_2 h)`$ | [Present deduction](proof.md#consequences). The lower bound permits bounded error on the uniform distribution. |

Amarilli, Capelli, Monet and Senellart [Definition 8.1 and Lemma 8.4](https://pierre.senellart.com/publications/amarilli2019connecting.pdf#page=47) describe completeness for nondeterministic free binary decision diagrams and a general conversion with a factor linear in the variable count. Their [correction](https://doi.org/10.1007/s00224-020-09971-y) concerns the title. The conversion alone does not determine the optimal cost of complete deterministic lookup. Chen, Lyu, Tal and Wu [ICALP 2023, Definition 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=4) read every bit adaptively with one step per layer. [Brent's Lemma 2](https://maths-people.anu.edu.au/~brent/pub/pub022.html) supplies the familiar batching argument once size is known. Nayak [v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) prices a random access encoding. Here predictions can use bits outside a different mask for each proposed exit. The score bound is proved directly.

**Priority remains open.** Starting revision `88c6518d94777c5b98d7ea2c0b0773d2d281bcd1`. Searched the program index, history, formal libraries, semantic search, [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and primary sources for levelled and complete read-once programs, free and quasi-reduced decision diagrams, multiplexer, direct storage access, completion, smoothing and parallel scheduling. Local and DOI vectors were stale. The S2AG CS v2 snapshot of 10 November 2026 has citing coverage from 2020. The arXiv 316 supplement extended through 25 December, with Crossref links from July. S2AG reference and citation counts were 0 and 0 for direct storage, 0 and 2 for the quasi-reduced bound, 27 and 6 for the adaptive model and 0 and 133 for batching. The [completion preprint](https://arxiv.org/abs/1811.02944) and [journal](https://doi.org/10.1007/s00224-019-09930-2) returned 0 and 35, and the encoding paper returned 0 and 70 by both preprint and [conference identifier](https://doi.org/10.1109/SFFCS.1999.814608). No separate arXiv record was identified for the older multiplexer results. The report versions fix the theorem locators. Historical omissions and unmatched editions limit the search.
