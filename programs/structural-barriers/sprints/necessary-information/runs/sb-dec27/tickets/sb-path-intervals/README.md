# Linear width fails under a per-path table interval cap

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate · [Bounds and proofs](proof.md) · [Replay](replay.py)

For all $`n\ge2`$ compute $`[x=i]V_i`$ on arbitrary $n$-bit addresses $`x,i`$ and arbitrary $`2^n`$-bit tables. Read a single fresh wire per layer, using every wire exactly once. At most $`K=\lceil n/\log_2 n\rceil`$ maximal runs of table reads are allowed on each path. The seed and current state can choose the next wire at every layer. Count all control in the maximum width over layers and seeds. The layer and gate descriptions are free.

**Result.** With success at least $`2/3`$ on each input fixed before independent public randomness, and also for exact deterministic programs, the optimal width is

```math
\Theta(nK)=\Theta\left(\frac{n^2}{\log_2 n}\right).
```

The [finite converse](proof.md#public-coins-and-growth) gives an asymptotic lower coefficient of $`1/e`$ relative to $`nK`$. The [exact scan](proof.md#exact-deterministic-scan) uses at most $`16nK`$ labels. Exact finite optima and the leading constant remain open.

## What forces the additional width

With no interval restriction the [read-once parent](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/README.md) obtained $`\Theta(n)`$ states. Here a program can still choose its own table order and its own times for reading addresses. The [union-of-starts bound](https://github.com/amcnamara/research-complexity/blob/44894931c765e6bc43a4faa7ee1ae766990a7296/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/scan_boundaries.md) charges all possible starts together. In the present construction each path at $`n=16`$ has at most four intervals, but even for a fixed table, diagonal addresses alone have 4,354 possible starts in total. For a fixed index, comparisons and table replies change only the saved values, so restricting to equal addresses and a fixed table preserves all start times. No rereading is available for the [repeated digit comparisons](https://github.com/amcnamara/research-complexity/blob/c3d5a28b33a7af5513a99d3e753a6229c2467d1d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reread/upper.md).

The upper bound stores a complete digit while discarding earlier child blocks. At layer 32 for $`n=16`$, the four groups have 30, 30, 30 and 32 distinct reachable waiting labels respectively. More generally at layer $`2n`$, any nonfinal group with child size $`B\ge 2n`$ has every nonzero digit still waiting for some input. Set all earlier digits to zero and choose either agreement flag by varying $x$. Thus long waits can genuinely coexist across groups.

For the lower bound, freeze the seed and table. Starting at the first address test, charge $`2n`$ layers directly. A suffix containing a further test must have lost at least one address block. The [counting lemma](proof.md#a-counting-lemma-for-variable-address-blocks) then charges all alternatives at this common cut. A longer surviving branch occupies a state during the entire lifetime of every shorter one after shared descendants have been assigned. This gives a sum over smaller widths in place of a product with the same width at each stage. Restoring real transitions lets a report predict every diagonal request. The report size bound is uniform over the seed and table.

**Adverse test.** A fixed grid across the entire computation would be unsafe. With two tests, the sequence table, address, address, table meets both grid windows of length two in a test despite having only one address block. Starting the window at a test after discarding the unary prefix is essential. After a cut, each surviving piece may have a different unary prefix.

**Decision.** Seek independent review of the suffix block count, the simultaneous width loss in the presence of merges and the last skip sharing the final interval. The argument prices all allowed schedules under this cap. It gives no conversion from unrestricted computation and no class consequence. A separate decision would be to test whether an interval budget imposed only in expectation retains the same cost. The common cut proof uses a worst-case path budget.

## Reproduction

Run in the repository root with the pinned Git history and built Mathlib packages.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals"
python3 -B "$dir/replay.py"
sh "$dir/verify.sh"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

**Finite checks.** [scan.py](scan.py) names a gate using only the layer, state and public layout. [replay.py](replay.py) uses integer powers to find the least $k$ with $`n^k\ge 2^n`$. This is the cap $K$. Tests with Python 3.14 and Node 25 used the following ranges.

| Test | Coverage |
|---|---|
| Single-step execution | All 16,640 inputs at $`n=2,3`$ plus 120 full cases through $`n=16`$, including both extremal targets and mismatches. |
| All reachable gates | 16,328,886 reply edges through $`n=16`$. At each layer check the two address prefixes and table prefix. Keep the largest interval count for each state and preceding wire type. At $`n=16`$ peak width was 124 against the bound of 490 from the actual group sizes. |
| Accelerated diagonal execution | 16,686 cases through $`n=1024`$. Only this test checks endpoints and charges the full duration of a long skip without stepping through its interior. |
| Variable runs | All 78,125 four-layer, width-two graph descriptions in the stated enumeration, ignoring test reply order. Of these, 1,080 varied the second address block's start, 936 varied both start and length and 10,950 violated the fixed grid count. Every graph satisfied the lemma. |
| Arithmetic | The recurrence through width and block count 79, and exact cap and radix checks through $`n=4096`$. |

**Lean.** [verify.sh](verify.sh) builds eight prior modules from pinned commits and ten new modules in a fresh temporary directory. The check used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, with `--trust=0` and warnings as errors. It defaults to `../math/.lake/packages`, overridable with `MATH_PACKAGES`. Printed axiom lists used only `propext`, `Classical.choice` and `Quot.sound`.

| Modules | Checked statement |
|---|---|
| [Blocks](Blocks.lean), [Fan](Fan.lean), [Window](Window.lean) | `Adaptive.Plan.block_drop` counts completed address blocks. `fan` assigns descendants to the longest surviving branch first and removes them as a closed set. `window_count` proves (4) directly for a layered graph. |
| [Intervals](Intervals.lean), [Bound](Bound.lean), [Scale](Scale.lean) | `FullRead.Machine.blocks_bound` transfers the cap on actual inputs. `PathIntervals.encode` replays all diagonal answers using the complete restricted graph. `average_width` and `pointwise_width` establish (8) for arbitrary finite nonnegative normalized seed weights. |
| [Grouped](Grouped.lean), [Pairs](Pairs.lean), [Route](Route.lean), [Balanced](Balanced.lean) | `Grouped.scan` constructs a balanced layout for $`1\le k\le n`$ and $`2^n\le n^k`$. It proves the exact answer, a complete path with at most $k$ table intervals and injective coding of reachable labels below $`16nk`$. The proof tracks closed intervals and whether one is still open. The gate sees neither count. |

**Hand steps.** The upper trace uses the [binary scan's wire names and binary place values](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/Scan.lean). The lower bound uses the [full machine](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/ReadOnce.lean) indexed by bit strings. Identify table cells by their most-significant-bit-first integers and encode legal upper labels by the verified code. Complete unreachable gates arbitrarily. These identifications, the correspondence of Python and Lean, the ceiling interpretation and the asymptotic comparison are hand steps. For the converse, pad and relabel layers to a common finite state set. At fixed length and width only finitely many deterministic descriptions exist, so an arbitrary public tape can be grouped by description. No per-seed correctness is assumed.

## Prior work and limits


* Chen, Lyu, Tal and Wu [ICALP 2023, Definition 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=4) give the adaptive read-once model. Their unrestricted order choice carries no per-path table interval charge. Bollig [TR07-110, Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)) gives exact node count $`2h+1`$ for direct storage access with one address and $h$ data bits. This permits omitted wires and measures total size.
* Beame and Vee [STOC 2002, Definition and Proposition 3.1](https://homes.cs.washington.edu/~beame/papers/multibp.pdf#page=2) price alternations by sending a width label at boundaries of an oblivious query sequence. With two classes these are runs of queries from one class. Here the boundaries vary per path. Their [Theorem 3.7](https://homes.cs.washington.edu/~beame/papers/multibp.pdf#page=4) for general programs gives embedded cylinder intersections under length and size assumptions. It does not give the simultaneous occupancy estimate (5).
* For the classical decision-tree rank and size inequality see Dahiya and Mahajan [v1, Proposition 2.7](https://arxiv.org/pdf/2209.12877v1#page=7), citing Ehrenfeucht and Haussler. The parent already exploits a binomial count for **individual** branching steps. Here induction is on blocks and a common cut can contain many roots. This is the source of the sum over widths.
* The report uses the fixed-variable bypass from subfunction counting, as in Beame, Grosshans, McKenzie and Segoufin [v1, proof of Proposition 7.1](https://arxiv.org/pdf/1608.01932v1#page=25). For random access coding see Nayak [v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2). The weaker estimate used here follows from the [parent score argument](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/Random.lean) and the [checked energy inequality](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean). The comparisons above are for attribution. No external lower bound is required.

**Priority remains open.** Starting revision `13135e43dca19b1510014c57502c06807b80b400`. Checked the local program and research history, public papers, formal libraries, [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external sources under multiplexer, direct storage access, adaptive or free read-once programs, interval and alternation bounds, width, register number and decision-tree rank. Local and DOI vectors were stale. The S2AG CS v2 snapshot of 10 November 2026 has a citing-year floor of 2020. The arXiv 316 supplement ran through 25 December and Crossref links were from July. Reference and citation counts for the ICALP, storage and STOC DOIs were respectively 27 and 6, 0 and 0, and 0 and 1. The rank, subfunction and coding papers gave 27 and 10, 0 and 4, and 0 and 70 by both arXiv and venue identifiers. Sparse historical coverage limits any conclusion from a missing link.
