# Two table runs and the cost of choosing their start times

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate · [Proof and constants](proof.md) · [Lower bounds](Width.lean) · [Adaptive construction](Parameters.lean)

Compute $`[x=i]V_i`$ on any two $n$-bit strings $`x,i`$ and any $`2^n`$-bit table $V$. Read one fresh wire per layer, exhausting every wire exactly once. All control counts toward maximum width over layers and seeds. The layer and program description are free. The bounds below hold both for deterministic exact computation and for success at least $`2/3`$ on every input fixed before public coins.

| Permitted starts of maximal table runs | Optimal width | Retained bits up to an additive constant |
|---|---|---|
| At most two along each path | $`\Theta(\sqrt{2^n/n})`$ | $`(n-\log_2 n)/2`$ |
| A common set of two layers | $`\Theta(2^n/n)`$ | $`n-\log_2 n`$ |

**Yes, width below the square root is possible.** The first optimum is $`o(2^{n/2})`$. The exact scan reads the cells in increasing order. It uses the leading address digit to decide how long to wait before reading the middle digit. The number of table cells already read can then be recovered from the layer. This lets the machine forget the leading digit. The last $`\Theta(\log n)`$ pairs of address bits select a single cell from a saved block of $`\Theta(n)`$ bits after the table is exhausted. There is no step that jumps forward or inspects a read set.

**Why the two constraints differ.** Write $`R=2^a`$ for the first radix in the [scan](proof.md#exact-scan-with-two-starts-chosen-along-the-path). Even with the table fixed and $`x=i`$, its paths together start runs at $`R+1`$ distinct layers. The first wait is empty for first digit zero. Every other first digit starts it at layer $`2a`$. The second scan starts at $`2m+jSB`$ for each of the $R$ choices of $j$. This explains why the [bound on the union of starting layers](https://github.com/amcnamara/research-complexity/blob/44894931c765e6bc43a4faa7ee1ae766990a7296/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/scan_boundaries.md) cannot be applied with a union of size two. For two prescribed starts even the exact construction uses both starts on every path, in a single permutation. The converse permits seed-dependent choices of the two layers, optional starts and arbitrary cell orders.

**Change from the earlier count.** The [ordinal estimate](https://github.com/amcnamara/research-complexity/blob/268afee125d8b30dc3c20886c472c831c001a216/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/marked_layers.md) would charge $`O(n^2W^2)`$ bits at width $W$. A [window of known gates](proof.md#report-for-a-short-window-and-a-table-continuation) needs only one reply bit per gate. A common cut then needs one exit per state. The second windows are indexed by the first cut states, giving $`O(nW^2)`$ bits. This is an encoding of all diagonal answers at a fixed seed. Its decoder knows the address. The actual program must acquire both addresses one wire at a time. The separate gate construction shows that the resulting lower bound is attainable.

The [earlier grouped scan](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md) waits on complete digits. Here the machine keeps two digits in succession and delays the offset bits until it has saved a block, adapting the [permutation construction](https://github.com/amcnamara/research-complexity/blob/e6cfb7bbe360864396d9f06cd40bb4cdab6b8eb4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/permutation.md) to paired exact comparisons. The [fixed-start converse](https://github.com/amcnamara/research-complexity/blob/a80fcf40e57379d8e75a4ec3b98e4df93cfc5f3e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/start_layers.md) already gives the scale of the second row. The [later supervisor report](https://github.com/amcnamara/research-complexity/blob/b5181a4c3640bdc0265590c440cef74754e6fe21/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/interval_cover.md) uses the short windows and saved blocks. This ticket uses no result from that extension.

## Reproduction

From the checkout root, with Git history and built Mathlib packages available, run

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-intervals"
python3 -B "$dir/small.py"
python3 -B "$dir/replay.py"
sh "$dir/verify.sh"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

### All small exact schedules

[small.py](small.py) finds the following deterministic minima. Both constraints give the same answer at these lengths.

| $n$ | Orders examined | Minimum width | Orders attaining it with exactly two runs | Distinct frontiers tested to rule out one fewer state |
|---|---|---|---|---|
| 1 | 24 | 3 | 12 | 7 |
| 2 | 40,320 | 5 | 10,944 | 14,937 |

For a fixed order, count distinct residual truth tables after each prefix. Merging equal residuals suffices because the future order is fixed. Distinct residuals require distinct states. The enumeration includes permutations with every run count. Even one run can attain the displayed minima.

For the adaptive lower test, **remove the interval restriction**. Two histories at the same layer and state have the same unread wires. Complete both with zeros on their unread coordinates. Freshness makes the resulting suffixes identical and exhaustion then fixes the unread set. Their residual functions on these coordinates must also agree on every completion. Conversely, duplicate pairs of unread set and residual function can all use one representative's outgoing gate and descendants. The unrestricted test has no earlier run count to preserve. This replacement keeps the next frontier within the original width. Inductively it suffices to store one copy of each pair.

The recursion tries every choice of an unread wire per pair, includes both replies, deduplicates the next frontier and prunes as soon as its size exceeds the proposed width. It memoizes equal frontiers. Infeasibility even with this relaxation, together with the matching permutations, covers every adaptive schedule at the two tested lengths. These finite minima do not address randomized error.

### Execution and report checks

[scan.py](scan.py) gives both gate generators. [replay.py](replay.py) checks the following on Python 3.14.0.

| Check | Coverage |
|---|---|
| Exact answer, order and block contents | 33,280 executions covering every input at $`n=2,3`$ in both models, plus 468 executions through $`n=16`$ with extremal targets, agreement and mismatches. |
| Reachable states and both replies | 4,091,920 reply edges, adaptive $`2\le n\le13`$ and fixed $`2\le n\le9`$. Track wire prefixes and the largest run count per state and preceding wire type. At $`n=9`$ the adaptive peak is 72 with 17 possible start layers. The fixed peak is 1,024 with two starts. These are implementation counts. |
| Decoder on both scans | All 4,224 diagonal predictions over both scans at $`n=2,3`$. |
| Address and table run patterns | All 2,104,124 legal role sequences for $`1\le n\le12`$. After the second window and exit, 1,906,480 leave a nonempty address suffix. Each sequence specifies wire types only. |
| Variable boundaries | 11,424 comparisons of full terminal states at $`n=4,5,6`$ with the first run length depending on an address bit and a table bit. The address gap also varies. Of these, 5,712 require a nonempty suffix. This test program carries a parity bit and has no accuracy premise. |

### Formal coverage

[verify.sh](verify.sh) compiles eleven pinned modules and eleven here in a fresh directory. It uses Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0` and warnings as errors. Set `MATH_PACKAGES` to the absolute packages directory if it differs from `../math/.lake/packages`. Printed axiom lists used only `propext`, `Classical.choice` and `Quot.sound`.

| Files | Checked statement |
|---|---|
| [Budget](Budget.lean), [Jump](Jump.lean), [Frame](Frame.lean), [Fixed](Fixed.lean) | `past_two` rules out table reads after two nonterminal exits. `jump_ok` proves table continuation. `two_equal` and `fixed_equal` prove that equal reports force equal final states for every common address. |
| [Score](Score.lean), [Width](Width.lean) | `adaptive_alphabet` and `fixed_alphabet` price the two reports. `adaptive_average` and `fixed_average` suffice under average success for a uniform common address and independent uniform table. `adaptive_width` and `fixed_width` give $`2^n\le216nW^2`$ and $`2^n\le108nW`$ from pointwise success, for $`n\ge2`$ and arbitrary normalized nonnegative weights on a finite seed set. |
| [Gates](Gates.lean), [Code](Code.lean) | `legal_step` checks closure under both replies. `width` injects the entire legal alphabet into $`24S`$ labels once both digit radices and the saved block alphabet fit $S$. |
| [Timing](Timing.lean), [Selection](Selection.lean), [Parameters](Parameters.lean) | `begin_load` locates the gate at the start of the selected block. `complete` certifies every wire, the interval count and exact output. `TwoScan.upper` includes the concrete layout with $`nW^2\le96^2 2^n`$ for $`n\ge2`$. |

The formal score calculation uses the [squared bias inequality](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) with $`6u-1\le9u^2`$, giving the same bound as the exponential moment proof. The seed distribution is common to all inputs. Grouping an arbitrary public tape by deterministic descriptions is a hand step. For fixed width and length, padding and relabelling the states and completing unused gates leaves finitely many descriptions.

The adaptive upper uses [integer wire indices](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/Scan.lean) and prefix counters in the path proof. The gate sees only the layer and a label. Identify a table address in the [lower model](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/ReadOnce.lean) by its most-significant-bit-first integer. The first wait in Lean reduces the current table index modulo the full table length, which leaves it unchanged on every reachable wait. The identification of the models, correspondence with Python and asymptotic interpretation are by hand. The upper bound for prescribed starts has a hand proof and executable checks.

## Closest sources and decision

* Chen, Lyu, Tal and Wu [ICALP 2023, Definition 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=4) specify the layered adaptive read-once model, including the requirement to query each bit exactly once. The additional constraint here is on table runs.
* Bollig [TR07-110, Definition 2 and Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)) gives an exact node count of $`2h+1`$ for direct storage access with one address and $h$ cells. Its paths may omit wires and the resource is total size. That result alone gives no peak width under the present scheduling rule.
* Beame and Vee [STOC 2002, Definition and Proposition 3.1](https://homes.cs.washington.edu/~beame/papers/multibp.pdf#page=2) send a state across alternations in an oblivious query order. Here the boundary layer itself may depend on table values. The two prescribed starts also allow data-dependent ends. Recording a continuation must account for its destination layer.
* Nayak [v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the entropy bound for random access encodings. The weaker estimate needed here follows internally from the [randomized width argument](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/Random.lean). The contribution to the lower bound is the report size for a path-dependent schedule.

**Search limits.** Starting revision `e66c4e740d4a5b79d37a4bfbc75f833abc4ccdc0`. Compared project and historical records, semantic matches, formal libraries, the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and public primary sources under adaptive and free read-once branching programs, multiplexers, direct storage access, alternations, width and random access codes. Local and DOI vectors were stale. The S2AG CS v2 snapshot of 10 November 2026 has citing coverage from 2020. The arXiv 316 supplement ran through 25 December and Crossref links were from July. Reference and citation counts were 27 and 6 for the ICALP DOI, 0 and 0 for the storage DOI, 0 and 1 for the STOC DOI and 0 and 70 under both preprint and conference identifiers for the coding paper. Separate preprint matches for the first three and historical citations remain incomplete. The cited editions support the comparisons. Priority remains open.

**Decision.** Return the two bounds for independent review. The first tests should target the address-only suffix after two exits, the identity of the second report when different paths merge and the transition that processes the saved first cell at a fixed start. No implication for unrestricted computation or a complexity class follows. A separate finite question is the least address length at which adaptive starts strictly beat every pair of prescribed starts for exact computation. The exhaustive tests rule out lengths one and two. No sharp constant or first separating length is claimed here.
