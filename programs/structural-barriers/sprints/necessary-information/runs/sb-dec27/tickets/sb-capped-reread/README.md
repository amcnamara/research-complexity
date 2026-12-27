# What quadratic address rereads buy under a table run cap

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate · [Proof](proof.md) · [Explicit lower bound](Uniform.lean) · [Padded exact scan](Padding.lean)

**No unbounded saving is possible.** For $`n\ge2`$, compute $`[x=i]V_i`$ on all pairs of $n$-bit addresses and arbitrary $`2^n`$-bit tables. Use one wire per layer, cover both addresses in exactly $`n^2`$ probes, and read every table cell once in at most $`K=\lceil n/\log_2 n\rceil`$ maximal nonempty table runs per input and seed. All control counts in maximum width over layers and seeds. Descriptions and layer numbers are free. The order can adapt to every reply.

For exact deterministic computation and for public coins with success at least $`2/3`$ on each input fixed before the coins, optimal width is $`\Theta(nK)=\Theta(n^2/\log_2 n)`$. The lower bound is already valid under average success on a uniform common address and independent uniform table. The exact upper bound uses increasing table order. For $`n\ge1024`$, both optima lie between $`n(K+1)/7`$ and $`16nK`$. The [asymptotic lower coefficient](proof.md#price-the-report) is at least $`1/e`$ relative to $`nK`$.

| Address probes | Per-path table run limit | Width for both success rules |
|---|---|---|
| [Each wire once](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md) | $K$ | $`\Theta(nK)`$ |
| [Quadratic with repetitions](https://github.com/amcnamara/research-complexity/blob/c3d5a28b33a7af5513a99d3e753a6229c2467d1d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reread/README.md) | None | $`(1+o(1))n/\log_2 n`$ |
| Quadratic with repetitions | $K$ | $`\Theta(nK)`$ |

### What changes at a merge

The [read-once layer cover](https://github.com/amcnamara/research-complexity/blob/b5181a4c3640bdc0265590c440cef74754e6fe21/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/interval_cover.md) assumes its budgets hold on all paths of the graph being counted. Repetition allows two incompatible histories to meet and form a path using too many probes and too many runs. The [uncapped shortest-prefix argument](https://github.com/amcnamara/research-complexity/blob/c3d5a28b33a7af5513a99d3e753a6229c2467d1d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reread/lower.md) minimizes the number of probes. Such a prefix may have used more table runs than a different history at the same vertex. The [examples](proof.md#why-a-single-budget-fails-at-a-merge) implement both failures with exact programs.

Give a prefix one unit per address probe and $`D=n^2`$ more whenever it leaves an address block. Every real probe has a prefix of weight below $`H=D(K+1)`$. Retain minimum-weight prefixes below this threshold. The probe limit for the counting argument rises to $H$, but the number of address blocks remains bounded by $`K+1`$. The resulting polynomial loss in report size has vanishing effect after taking the $`(K+1)`$-st root. For decoding, restore the original transitions and use the same common address for every repeated coordinate. Fixing the table makes the intervening table steps deterministic even when the number of unread cells depends on the history.

**Decision.** Seek independent review of the charge at the last retained mark, the common layer cut and restoration of deleted transitions. The two program restrictions together enforce an order of width that rereads alone can evade. The argument does not imply any unrestricted class lower bound. A separate question is whether replacing the worst-case run cap by an expectation over public coins at each fixed input changes the exponent. The present proof uses a deterministic cap before taking the average over seeds. No sharp leading constant or independent priority claim is made.

## Verification

Run from the repository root with history, built Mathlib packages and the graph dependencies available.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-capped-reread"
python3 -B "$dir/merges.py"
python3 -B "$dir/replay.py"
sh "$dir/verify.sh"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

### Executable tests

[merges.py](merges.py) checks all 16,384 inputs to the three-bit example. For the five-bit example it checks every address pair on zero, all ones and every singleton table, totaling 34,816 cases. Real paths respect the quotas. At five bits the mixed path makes 27 probes and four runs against 25 and three.

The same script exhausts 32,768 descriptions of five consecutive two-layer diamonds. Each diamond has four fixed role choices or tests one of two coordinates and uses either reply order to select the second role. Every diamond merges at its end. Each description gives four consistent executions. Compare the maximum probe and run counts of those executions with all graph paths. Use a probe budget of at least one. Verify the weighted graph contains all necessary marks and respects both relaxed bounds. There were 13,140 descriptions with excess probes and 9,508 with excess runs. No single path in this restricted family exceeded both, which is why the five-bit example matters. Among 4,303 descriptions with fixed positive probe count, 3,280 admitted a violation of at least one limit. These are tests of the graph argument only.

[replay.py](replay.py) loads the two pinned scan implementations from Git. It separately implements the merged programs gate by gate and keeps verification counters outside the state. The following checks passed with Python 3.14.0.

| Test | Coverage |
|---|---|
| Padded scan | All 16,640 inputs at $`n=2,3`$, 195 additional executions through $`n=16`$, and 16,331,336 reply edges across every reachable gate through that length. At $`n=16`$ the observed peak was 124. |
| Weighted reports | The same small inputs for the padded and merged examples. On 5,248 diagonal predictions the report recovered every answer. Of these, 1,568 reached another address test over an incoming edge deleted for counting. |
| Matched controls | Every diagonal address for $`3\le n\le10`$ and the last one at $`n=16`$, all on the all-one table. At ten bits the uncapped scan exceeds the four-run cap on 764 of 1,024 addresses. At 16 bits its last request uses 24 runs against four for the padded scan. |
| Arithmetic | Exact integer cap through $`n=4096`$ and $`126n^5(K+1)\le2^{K+1}`$ from 1,024 through 4,096. |

### Lean coverage

[verify.sh](verify.sh) checks sixteen pinned dependencies and nine new modules in a clean temporary directory, with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0` and warnings as errors. The default packages directory is `../math/.lake/packages`. Override with an absolute `MATH_PACKAGES` path. Printed axiom lists used only `propext`, `Classical.choice` and `Quot.sound`.

| Modules | Verified scope |
|---|---|
| [Weighted](Weighted.lean), [Count](Count.lean) | `remaining` and `keep_cheap` give both budgets and retain every cheap vertex. `chosen_count` bounds the total number of tests. `cheap_separated` applies the [pinned layer bound](https://github.com/amcnamara/research-complexity/blob/b5181a4c3640bdc0265590c440cef74754e6fe21/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/IntervalCover.lean) to any witnesses separated by $H$ layers. Both counts remove the absorbing dummy chain as a closed set. |
| [Actual](Actual.lean), [Restore](Restore.lean) | `path_price` gives the exact weight to a vertex on an actual run. `actual_test` shows membership. `encode_runs` uses the original gate transitions to recover every diagonal prediction, including errors. It suffices to bound probes and table starts strictly after layer zero on these inputs. |
| [Bias](Bias.lean), [Lower](Lower.lean) | `average_bound` uses [squared biases](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) and $`6u-1\le9u^2`$ for the same estimate as the hand proof. `finite` gives the first inequality of (5). `average_width` and `pointwise_width` verify (6) for finite seeds with arbitrary nonnegative normalized weights. |
| [Cap](Cap.lean), [Uniform](Uniform.lean) | `cap` is the least $k$ with $`2^n\le n^k`$. `constant` and `pointwise` prove $`n(K+1)\le7W`$ for $`n\ge1024`$. |
| [Padding](Padding.lean) | `upper` includes all $`n^2-2n`$ ignored probes, then the [original balanced scan](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/Balanced.lean) at the shifted layer. It checks a complete gate trace, both address prefixes, the table prefix, interval count, exact answer and injective coding into $`16nK`$ states. |

Hand steps include identifying the integer cap with the stated ceiling, the asymptotic evaluation of (6), and relating the separate implementations. In the [lower model](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/ReadOnce.lean) a table wire is indexed by a bit string. Identify it with the most-significant-bit-first integer of the [upper model](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/Scan.lean). For an arbitrary public tape pad and relabel layers to a common finite state set and complete unused gates arbitrarily. At fixed length and width there are finitely many resulting deterministic descriptions, so grouping by description gives finite weights.

## Sources and priority

* Beame, Jayram and Saks [JCSS 2001, Section 10 and Corollary 36](https://homes.cs.washington.edu/~beame/papers/branch.pdf#page=25) ([conference](https://doi.org/10.1109/SFCS.1998.743453)) distinguish restrictions on consistent executions from restrictions on all graph paths. Their separation is in size for per-variable read restrictions. Here the count concerns total probes, runs and simultaneous width. The pruned graph need not compute the function.
* Beame and Vee [STOC 2002, Proposition 3.1](https://homes.cs.washington.edu/~beame/papers/multibp.pdf#page=2) transmit width labels at alternations of an oblivious order. The present boundaries can depend on earlier address and table replies. Bollig [TR07-110, Definition 2 and Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)) prices total nodes for one-address direct storage access and permits skipping irrelevant variables.
* Xiao and Huang [v1, Theorem 3](https://arxiv.org/pdf/2612.38952v1#page=4) bound the fraction of positive inputs admitting an accepting walk with no repeated data coordinate, for a different function and a sound nondeterministic program. That premise does not price this lookup task with pointwise error and a run cap.
* Nayak [v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the entropy bound for random access encoding. The weaker estimate in this argument is derived internally, as in the [public-coin parent](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md#random-access-with-error).

**Priority remains open.** Starting revision `7b483ccebfaf97cef3eee7db30131994ca1fd1be`. Searched program records, research history, public papers, formal libraries, the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and primary sources for semantic and syntactic read bounds, rereads, multiplexer width, direct storage access, alternations and random access codes. Local and DOI vectors were stale. S2AG CS v2 dated 10 November 2026 has citing coverage from 2020, the arXiv 316 supplement ran through 25 December, and Crossref links were from July. Reference and citation counts for the conference tradeoff, multiparty and storage DOIs were 0 and 9, 0 and 1, and 0 and 0. The coding paper gave 0 and 70 by both preprint and conference identifiers. The [tradeoff journal DOI](https://doi.org/10.1006/jcss.2001.1778) was unresolved in this graph. Separate arXiv versions of the older branching program papers were not identified. The recent preprint had an arXiv record without S2AG links. Historical and recent omissions limit any priority inference.
