# Randomized adaptive access still needs linear width

[REDESIGN](../../../../../../OBLIGATIONS.md) · sb-dec27 / sb-random-width · Candidate, 27 December 2026 · [Proof](proof.md) · [Final Lean theorems](Linear.lean) · [Finite replay](replay.py)

**A fixed number of states cannot suffice.** For arbitrary $n$-bit addresses $`x,i`$ and a table $V$ of $`2^n`$ arbitrary bits, output $`[x=i]V_i`$ with probability at least $`2/3`$ on every input chosen before the public coins. For every seed each path reads all wires exactly once, one per layer, in any data-dependent order. Charge maximum width over seeds and layers, including all control. The layer and transition descriptions are free.

For $`n\ge1`$ the minimum width satisfies

```math
1+\frac n6-\frac 13\log_2(468n^2)\le W_*\le 6n+4.
```

The [exact scan](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md) supplies the upper bound with a fixed order **within** the table. The lower bound allows every field to change order adaptively. It already holds at average success $`2/3`$ on a uniform diagonal address and independent uniform table. The required retained cost is $`\log_2 n+O(1)`$ bits, or $`\log_2\log_2 N+O(1)`$ for total length $`N=2^n+2n`$.

| Choice of next wire | Accuracy | Optimal retained bits |
|---|---|---|
| [Permutation chosen by coins before the input](https://github.com/amcnamara/research-complexity/blob/238dc87b7fc611279a2c05a40566246a0113923e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/permutation.md#model-and-answer) | Pointwise $`2/3`$ | $`n-2\log_2 n+O(1)`$ |
| [Adaptive](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/width.md) | Exact, deterministic | $`\log_2 n+O(1)`$ |
| Adaptive, public coins | Pointwise $`2/3`$ | $`\log_2 n+O(1)`$ |

The first two rows are earlier candidate results. The earlier exact lower bound gives a stronger leading constant in states. Its proof needs correctness on both completions at a merge, which could fail for every seed of an accurate mixture.

## Counting the tests that survive a fixed table

Fix the seed and table. Each table read now has a single successor. Only address reads can still branch. Count their reachable nodes over **all** addresses together. In a spanning tree a split costs a state for the entire lifetime of the earlier ending subtree, since the other subtree must retain a node in every intervening layer. With at most $`2n`$ address reads per path this gives the binomial bound (2) in the [proof](proof.md#a-width-bound-after-fixing-the-table).

Return to the graph with every original edge. Follow each deterministic stretch to the next test or output. Recording that destination for both replies at every reachable test gives a single description for **all** diagonal queries. Its length must grow linearly in the number of table cells by random access coding. No seed needs to answer any selected pair of queries correctly at once.

**First independent checks.** Verify that even paths answering the two copies differently fit the test budget. At a merge, deleting an edge is valid for counting vertices only. Both replies must survive in the report. Check that time-dependent decisions are preserved by naming destinations and that the distribution on inputs is common to every seed.

## Verification and scope

Run from the repository root with Python 3.14, Node 25 and Lean 4.19.0. [verify.sh](verify.sh) uses the built Mathlib checkout under `../math/.lake/packages` at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. It retrieves earlier proofs by full commit from the local Git history and builds in a fresh temporary directory.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width"
python3 -B "$dir/replay.py"
sh "$dir/verify.sh"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

| File | Checked statement |
|---|---|
| [Reach.lean](Reach.lean) | `Adaptive.Plan.count` proves (2) directly on a layered graph. At a split, assign shared descendants to the longer surviving branch. Excluding previously assigned vertices and all their descendants preserves the paths needed for the width argument. |
| [Report.lean](Report.lean) | `Adaptive.Plan.compress` constructs a common report, and `Adaptive.alphabet` checks (3). Decoding replays every diagonal answer, including errors. |
| [FixedTable.lean](FixedTable.lean) | `FullRead.Machine.report` uses the [parent machine](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/ReadOnce.lean). Full length and freshness suffice. It does not assume the parent's per-seed exactness. |
| [Random.lean](Random.lean) | `Adaptive.pointwise_average` and `Adaptive.average_bound` verify the passage to a common distribution and (5). The formal derivation uses the squared biases in [TableChoice.energy](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) and $`6u-1\le9u^2`$ for each signed bias $u$. |
| [Linear.lean](Linear.lean) | `Adaptive.average_width` and `Adaptive.pointwise_width` prove (1) for arbitrary nonnegative normalized weights on a finite seed set. |

These lower-bound theorems print only `propext`, `Classical.choice` and `Quot.sound`. At a fixed length, label each layer's states from the same set of size $W$, padding when needed. An arbitrary public tape induces a finite mixture by grouping identical deterministic transition descriptions on these finite sets. This grouping, the asymptotic interpretation and the correspondence with the [separately replayed upper bound](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/Scan.lean) are hand deductions.

**Finite tests.** [replay.py](replay.py) exhausts 78,125 descriptions with two state labels and four steps, ignoring the order of the two test successors and allowing repeated destinations. In 14,125 cases the spanning tree has more leaves than the width. At width two and depth four, 125 descriptions attain five leaves. A second test builds three full programs per length, merges identical suffixes, and assigns one failing seed to each input according to its diagonal address or highest differing position. It checks all 16,656 inputs through $`n=3`$ and finds exactly two successes per input. At $`n=3`$ there are 24 wire orders, and the three seeds miss 768, 768 and 512 of the 2,048 diagonal inputs respectively. Every reported prediction matches the corresponding program. Integer checks cover the growth calculation through $`n=256`$.

## Prior comparisons

* Chen, Lyu, Tal and Wu, [ICALP 2023, Definition 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=4), give the adaptive read-once model at a fixed seed. Here the quantity to minimize is maximum width for pointwise approximation of a specific total function.
* The binomial recurrence is classical. [Ehrenfeucht and Haussler, 1989](https://doi.org/10.1016/0890-5401%2889%2990001-1) introduced decision-tree rank. [Dahiya and Mahajan, v1, Proposition 2.7](https://arxiv.org/pdf/2209.12877v1#page=7) attribute the rank and size inequality to their Lemma 1. See also [the structural binomial bound in cslib](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/DecisionTree/Leaves.html#Cslib.DecisionTree.leafCount_le_sum_choose_rank). Suppressing unary vertices, the earlier ending subtree argument bounds the rank of the spanning tree by $`W-1`$. Unfolding the graph into a full decision tree could duplicate shared vertices and lose this bound.
* Beame, Grosshans, McKenzie and Segoufin, [v1, Proposition 7.1 and proof](https://arxiv.org/pdf/1608.01932v1#page=25) ([journal](https://doi.org/10.1145/3013516)), bypass fixed variables in a branching program to count subfunctions, charging the vertices labelled in the designated block. Here the original graph can have exponentially many address vertices across layers. The bound charges only those reachable for the particular table, controlling that number by simultaneous width and test depth.
* [Nayak, v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the binary entropy lower bound for random access codes. The elementary exponential moment in (4) prices a prediction vector chosen after seeing the table. The [earlier interval argument](https://github.com/amcnamara/research-complexity/blob/238dc87b7fc611279a2c05a40566246a0113923e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/Intervals.lean) uses the same bias estimate with a list of transition maps. Its intervals are fixed before reading the input. The report here remains valid with data-dependent boundaries.

**Search limits.** Starting revision `c88a1927724e18c9f5e6e891b0d3c092dd19717f`. Searched local program and historical evidence, papers, formal libraries, the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external sources for adaptive and free read-once programs, direct storage access, subfunction counts, decision-tree rank, Strahler number and random access codes. Local and DOI vectors were stale. S2AG CS v2 dated 10 November 2026 has a citing-year floor of 2020, with arXiv 316 changes through 25 December and Crossref links from July. The respective S2AG reference and citation counts were 27 and 6 for the ICALP DOI, 0 and 51 for the 1989 DOI, 27 and 10 for the rank preprint and its conference DOI, 0 and 4 for the subfunction paper and 0 and 70 for the coding paper. The last two matched by both preprint and journal or conference identifiers. Separate arXiv editions for the first two were unresolved, as was the [rank journal DOI](https://doi.org/10.1016/j.tcs.2023.114177) in the citation index. The comparisons use the linked editions. Priority and independent review remain open.

**Decision.** Stop the constant-width search under the stated rules. The proof also applies with any number of deterministic intervening layers if fixing the table leaves the stated budget of address tests on every path. A free jump across layers would remove the occupancy guarantee. A distinct question is the cost with additional address reads, where the binomial bound has a larger depth parameter. No class consequence follows.
