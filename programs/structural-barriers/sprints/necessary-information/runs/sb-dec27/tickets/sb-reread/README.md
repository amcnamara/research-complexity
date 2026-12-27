# Width with a quadratic budget for address reads

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate · [Construction](upper.md) · [Converse](lower.md)

For $`n\ge2`$ let $x$ and $i$ be arbitrary $n$-bit addresses and $V$ an arbitrary table of $`2^n`$ bits indexed from zero. Compute $`[x=i]V_i`$. Each path reads every table wire once and makes exactly $`n^2`$ address reads, covering both addresses. Each layer reads one wire. There are no jumps. Charge every control state in the maximum layer width over all seeds. The layer number and the description of the gates are free.

Write $`W_{\mathrm{ex}}`$ for minimum exact deterministic width and $`W_{\mathrm{pub}}`$ for minimum width with success at least $`2/3`$ on each input fixed before public randomness. Then

```math
W_{\mathrm{pub}}(n)\sim W_{\mathrm{ex}}(n)\sim \frac{n}{\log_2 n}.
```

The leading constant is one. The corresponding state cost in bits is $`\log_2 n-\log_2\log_2 n+O(1)`$, including rounding. The [read-once result](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/README.md) for the same function gave $`\Theta(n)`$ states. Allowing rereads of the addresses saves a logarithmic factor in width even with a fixed increasing table order. The converse allows arbitrary adaptive orders.

## What changes with repeated reads

**A single pass over the table suffices.** Test successive possible values of a digit by rereading its bits. Each failed trial consumes one child block of the table. A successful trial pads the remaining address reads. Thus the program always reaches the target at layer $`n^2+i`$. Two temporary labels suffice for all grouped digits because the layer identifies which digit owns them. For example, at $`n=16`$ there are two three-bit digits and ten single bits. After the equality check and initial padding, the grouped digits each cost 21 address reads. Their temporary labels are used in disjoint windows $`[204,225)`$ and $`[225,246)`$ modulo $`1024`$, irrespective of earlier block skips. The [finite construction](upper.md#bound-and-layout) gives width at most 21 here.

**Count tests using shortest prefixes.** Fix the table and the seed. In the union of consistent runs a graph path can mix incompatible answers to the same wire. At $`n=3`$ this can produce ten probes despite the budget of nine. Every actual test still has a prefix costing at most eight. More generally, retaining cheapest prefixes bounds the number of such tests by the binomial count in the [converse](lower.md#a-spanning-tree-for-counting). Restore the original edges for decoding. The report then predicts a uniform table bit given its address. A weighted binomial estimate gives the [finite lower bound](lower.md#result) with the matching leading term.

This resolves the asymptotic question for this budget, subject to independent review. Exact finite minima remain open. The result links timing and width for one specified family. It supplies no conversion from general computation to this layered model, no general cost for early disclosure and no complexity class consequence. The next decision is whether to seek an independent check of the two shared labels and the restoration of edges for decoding. A distinct follow-up would ask where the width first becomes sublinear as the address budget increases from $`2n`$.

## Verification

Run from the checkout root with the pinned Git history, built Mathlib packages and graph dependencies.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reread"
python3 -B "$dir/replay.py"
sh "$dir/verify.sh"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

[verify.sh](verify.sh) rebuilds four pinned inputs and the six local Lean modules in a fresh directory. It defaults to `../math/.lake/packages`, overridable with `MATH_PACKAGES`. The build used Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0` and warnings as errors. The reported axioms were `propext`, `Classical.choice` and `Quot.sound`.

| Files | Checked scope |
|---|---|
| [Shortest](Shortest.lean) and [Semantic](Semantic.lean) | `short_count` and `short_mem` keep all cheapest prefixes in the full fixed-table graph, allowing an absorbing dummy outside the counted states. `compress_short` restores original transitions for actual addresses. `FullRead.Machine.record` transfers the diagonal budget and output at the assigned horizon. |
| [Mixture](Mixture.lean) and [Scale](Scale.lean) | `Reread.average_width` and `Reread.pointwise_width` derive the finite lower bound for arbitrary finite weighted seeds. The first needs only average success on independent uniform tables and diagonal addresses. |
| [Layout](Layout.lean) and [Digit](Digit.lean) | `DigitScan.layout`, `room` and `recover` check the address budget, child block capacity and recovery of the owner. `digit`, `group_digit` and `binary_digit` check a digit of given value one query at a time, including precise skip indices, padding, default selection and exit time. |

**Hand deductions.** Pad and relabel every layer with the same width. At fixed length and width there are only finitely many deterministic gate descriptions, so grouping public tapes by description gives a finite mixture. The asymptotic comparison, identification of digits with address slices, global assembly with the initial and final scans, state count and separate $`n=2`$ construction are hand proofs. The Lean development does not assert a full compiled upper bound.

**Finite checks.** [scan.py](scan.py) chooses each gate from the layer and state. [replay.py](replay.py) with Python 3.14 exhausted all 16,640 inputs for $`n=2,3`$ and executed 104 further full inputs through $`n=16`$. Exploring both replies at every reachable gate through that length covered 2,982,990 edges including inconsistent histories. At $`n=16`$ the observed peak was 16. For 16,584 diagonal cases through $`n=256`$, the tester accelerated skipped blocks by checking both endpoints and charging full duration. Only the test uses this shortcut. Budget identities were checked through $`n=4096`$ and the weighted binomial inequality at integer test weights through $`n=64`$. Of 8,100 small graphs formed by two successive branch and merge steps, 64 admitted a path longer in address reads than any real run.

## Source comparison and priority


* Beame, Jayram and Saks [JCSS, Section 10](https://homes.cs.washington.edu/~beame/papers/branch.pdf#page=25) distinguish consistent input paths from arbitrary graph paths and separate models with per-variable read limits by size. See also the [conference edition](https://doi.org/10.1109/SFCS.1998.743453). The bound here concerns the sum of all address reads on consistent runs and the maximum number of states at one time.
* Bollig [TR07-110, Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)) counts nodes for direct storage access with a single address and a read-once restriction. Those programs may omit irrelevant wires. Node count alone does not price the simultaneous control states when every table cell must be consumed.
* The binomial recurrence is classical. See Dahiya and Mahajan [v1, Proposition 2.7](https://arxiv.org/pdf/2209.12877v1#page=7) on the rank and size inequality of Ehrenfeucht and Haussler. Beame, Grosshans, McKenzie and Segoufin [v1, Proposition 7.1](https://arxiv.org/pdf/1608.01932v1#page=25) bypass fixed variables in subfunction counting. Nayak [v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the random access code bound. The [parent proof](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md) already combines a width count, restricted reports and a bias bound. Here shortest prefixes make the count work with repetitions. The construction also changes how the [binary scan](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md) handles timing.

**Search limits.** Starting revision `c876f1ba1332cc3b78261e5edaf7f7653d530d7b`. The search covered program records, research history, public papers, formal libraries and the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) under semantic and syntactic read bounds, address functions, direct storage access, branching program width and time, rank, subfunctions and random access codes. Local and DOI vectors were stale. The S2AG CS v2 snapshot dated 10 November 2026 has citing years from 2020, arXiv 316 updates through 25 December and Crossref links from July. Reference and citation counts were 0 and 9 for the conference tradeoff DOI, 0 and 0 for the storage access DOI, 27 and 10 for the rank preprint, 0 and 4 for the subfunction preprint and 0 and 70 for the coding preprint. The tradeoff journal DOI was unresolved in that index and the title match had no links. No separate arXiv versions of the first two papers were identified. These incomplete searches leave priority open.
