# Minimum public seed support at the critical error

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate · [Proof](proof.md) · [Tests](checks.py) · [Lean replay](verify.sh)

**The ceiling of the reciprocal error suffices.** Let $`t\ge2`$ be integral, $`n=2^{4t}`$, $`h=2^n`$, $`s=2^{n-t}-1`$, $`\varepsilon=t^2/n^2`$ and $`M=\lceil n^2/t^2\rceil`$. At most $M$ public seeds achieve worst size $`O(ht/\log t)`$. One fewer forces some seed to compute the function exactly. The [exact converse](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md) and [unrestricted support converse](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/lower.md) give the following candidate optima.

| Seed cap | Worst total gates | Reason |
|---|---|---|
| $`1\le k\lt M`$ | $`\Theta(ht)`$ | An atom heavier than $`\varepsilon`$ must be exact on every input. Use the exact sibling scan. |
| $`k\ge M`$ | $`\Theta(ht/\log t)`$ | At most one seed can fail on any fixed input. The unrestricted lower bound still applies. |

Compute $`[x=i]V_i`$ for every pair of $n$-bit addresses and every binary table of length $h$. Each input is fixed before the independent seed is drawn, with arbitrary weights. A seed chooses a finite acyclic binary branching program with one wire per nonterminal and no extra state. Each path reads all address wires once and at least $h-s$ table wires without repeats. Order, layers and runs are unrestricted. Include terminals in the worst seed's gate count. Descriptions are free. The cap counts atoms. There is no charge for generating the seed or for wiring a program to the chosen positions.

## What changed

The [earlier upper bound](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/upper.md) chose a uniform permutation of the address positions. For a fixed permutation an error requires the difference set to lie entirely inside its sampled groups and to meet each group evenly. At the requested cap, if all programs are inexact then every two weights together exceed $`\varepsilon`$. A common erroneous input is therefore fatal even for two very light atoms.

A [single line](https://github.com/amcnamara/research-complexity/blob/9eab9d53cd3c8b62ac3d73db466125e209b26d73/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-errors/Lines.lean) lets one pack pairs in one group. Packing pairs across many groups can leave [an actual error on four positions](proof.md#why-packing-pairs-alone-fails). We use [quadratic graphs](proof.md#coupling-the-group-slopes-to-graph-coefficients) to cap **total** overlap at two positions and partition the evaluation slots into parallel lines. The leading coefficient encodes the slope. Two shared differences in one group of each seed would force equal slopes, reducing the polynomial difference to an affine one with two roots. This forces the seeds to agree. The cost of a program stays the same because only the assignment of wire labels changes.

With $`r=\lfloor\log_2 t\rfloor\ge12`$, use any $M$ triples uniformly. The worst pointwise error is exactly $`1/M`$. Each program has an erroneous input and their error sets are disjoint. For smaller $r$ one exact program fits the stated asymptotic cost. The construction and heavy-atom argument stand independently of the two inherited lower bounds.

**Decision.** Submit the cap threshold for independent review. Check the common four-cycle, the joint use of the leading coefficient, rounding when $t$ is just above a power of two, and the path accounting for a redirected second prefix. For the two-sided optimum, review the inherited converses separately. The claim concerns this coverage rule, function and error scale. The general redesign obligation remains open, including the cost of all equivalent implementations outside this model. A distinct follow-up would ask whether minimal support still suffices throughout the earlier scan's range of errors, where the group sizes and the number of required seeds vary together.

## Reproduction

Run from the checkout root with the pinned history and Mathlib installation.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-seed-minimum
python3 -B "$d/checks.py"
sh "$d/verify.sh"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### Experiments

* The [pinned compiler](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/checks.py) builds two $8$-bit examples with two groups of three one-bit chunks. Each graph has $5660$ gates and omits at most $15$ cells. Replay verifies the path requirements, then tests all $65536$ address pairs symbolically for every table. For each graph $256$ unequal pairs at distance two and $64$ at distance four can be accepted. The sole common nonzero difference mask passing both parity and outside checks is $15$. With first address zero and table all ones, it leads to a false acceptance by both graphs. These toy sizes test the scan mechanics with the observed leaf bound.
* A second control keeps both graphs' sampled positions fixed. With a frozen slope, two shared positions in slots $4$ and $8$ lie past the first chunk of one group in both samples. Both words can pass the class and parity tests. Using the leading coefficient to set the slope splits that pair into two groups in the second sample. Both parity tests there now fail.
* For each row below, [the enumeration](checks.py) tests all $1024$ triples over fields of sizes $4$ and $16$ on $256$ positions, including all $523776$ distinct seed pairs. No intersection exceeds two. Every nonempty difference set contained in the sample with a companion for each difference in the same group occurs for only one seed. This includes every nonempty set satisfying the parity condition.

| Groups | Width | Seed pairs sharing two positions | Shared pairs together in just one seed | Sets with companions | Even in all groups |
|---|---|---|---|---|---|
| $3$ | $3$ | $32256$ | $15360$ | $126976$ | $64512$ |
| $2$ | $4$ | $9216$ | $6144$ | $146432$ | $64512$ |

Integer checks through $`t=262144`$ include $`t=4096`$, where every triple is needed, and $`t=4097`$, where $M$ rounds up. The experiments test finite instances. The proof handles the assigned sequence.

### Formal coverage

[The script](verify.sh) uses Lean 4.19.0, zero trust and warnings as errors. It builds fresh objects from the pinned [difference sets](https://github.com/amcnamara/research-complexity/blob/6b042ddbdd56b3a63e49e117e84c86b8c81e6cab/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unlimited-seeds/Packing.lean), [line uniqueness](https://github.com/amcnamara/research-complexity/blob/9eab9d53cd3c8b62ac3d73db466125e209b26d73/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-errors/Lines.lean), [hierarchy and coverage](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/Leaf.lean), [inventory](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/Widths.lean), [routing rule](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/Refine.lean) and dependencies.

| File | Checked implication |
|---|---|
| [Contacts](Contacts.lean) | `Grid.unique` proves disjointness under the weaker companion condition. `Grid.separate` and `Grid.count` verify disjoint groups and their number. |
| [Routing](Routing.lean) | Every error of the parent answer rule has a nonempty set of differences with companions. `Grid.at_most_one` works for any selected subfamily and any valid class rule and redirection. |
| [Sizes](Sizes.lean) | `assigned` verifies the rounded support, field and group bounds for $`r\ge12`$. `Sizes.charge` checks sample room and the inherited gate inventory assuming the leaf count bound. |
| [Family](Family.lean) | `family` instantiates both finite fields and the grid with $n$ positions, the groups and $M$ distinct triples. The pointwise error inequality for the abstract rule has denominators cleared. |
| [Weights](Weights.lean) | `heavy`, `twice`, `criterion` and `gap_of_ceiling` give the support obstruction and the necessary and sufficient weight and disjointness conditions when every seed has an error. |

The reported `#print axioms` lists contain only `propext`, `Classical.choice` and `Quot.sound`. The proof still supplies the gate compiler, conditional chunk encodings, identification of the concrete leaf scans and their inventory, the example errors and the small exact range by hand. The two cited lower bounds retain their own verification gaps. No independent review or priority verdict is implied.

## Prior work and scope

**Construction.** The [Kautz–Singleton construction](https://doi.org/10.1109/TIT.1964.1053689) already gives binary supports from polynomial evaluations. See [İnan, Kairouz, Wootters and Özgür, Definition 1 and the following construction, page 4](https://arxiv.org/pdf/1808.01457v2#page=4) ([journal](https://doi.org/10.1109/TIT.2019.2902397)) and [Tran and Scarlett, equation (4) and the incidence rule, page 2](https://arxiv.org/pdf/2611.25468v2#page=2). In that representation a column contains the position for the value of its polynomial at each evaluation point. The root count is standard. Those group testing analyses concern identification under a random defective set. Here a fixed difference set faces random columns, with an additional partition of selected positions within each column. The step used here is to let the quadratic coefficient choose that partition so even a repeated two-point intersection cannot pass both sets of checks.

[Bailey and Burgess, Definition 2.1.1](https://arxiv.org/pdf/1107.4120#page=3) ([journal](https://doi.org/10.1016/j.disc.2011.11.039)) impose multiplicity bounds on admissible subsets with a fixed partition of the point set. The seed-dependent groups here need a restriction on simultaneous even intersections. The four-cycle shows the gap in reasoning only from pair multiplicities.

**Randomness and equality.** [Jacobs et al., FSTTCS 2025, Theorem 35](https://drops.dagstuhl.de/storage/00lipics/lipics-vol360-fsttcs2025/LIPIcs.FSTTCS.2025.37/LIPIcs.FSTTCS.2025.37.pdf#page=11) ([full report](https://eccc.weizmann.ac.il/report/2025/068/)) give, up to constants, the following public-coin communication lower bound for equality on $n$ bits with $m$ random bits.

```math
\max\left\{\min\left(n,\frac{n}{\varepsilon 2^m}\right),\log_2(1/\varepsilon)\right\}.
```

For $`m=\lceil\log_2 M\rceil`$, we have $`1\le\varepsilon 2^m\lt2(1+\varepsilon)`$, so the expression has order $n$. This is a comparison at a similar randomness budget. Fair bits need not realize the uniform law on $M$ atoms. Furthermore, communication separates the two addresses between parties. The scan interleaves their queries, with nearly complete table coverage charged in gates. Setting all table bits to one gives equality as a function without imposing the communication restriction.

**Branching programs.** [Sauerhoff, TR97-030, Main Theorem](https://eccc.weizmann.ac.il/report/1997/030/download/#page=14) already exhibits an exponential size separation across constant errors on a different function. Keep the lower-bound error thresholds distinct, $21/256$ in the [report abstract](https://eccc.weizmann.ac.il/eccc-reports/1997/TR97-030/index.html) and $27/128$ in the [STACS 1998 extended abstract](https://doi.org/10.1007/BFb0028553). [Sauerhoff, Definition 2](https://citeseerx.ist.psu.edu/document?doi=565c20755f6d270feb2f0801b65bfb022fcb2732&repid=rep1&type=pdf#page=3) ([journal](https://doi.org/10.1007/s00037-001-8193-z)) puts probabilistic choices in the graph. This ticket charges the largest deterministic graph in the support. [Wegener, Definition 6.1.1](https://epubs.siam.org/doi/10.1137/1.9780898719789.ch6) permits missed variables. [Bollig, TR07-110, Definition 2 and Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)) gives $2h+1$ nodes for direct storage with one address and unrestricted omissions. [Bollig and Wegener, TR99-048, Theorem 2](https://eccc.weizmann.ac.il/report/1999/048/download/#page=5) ([journal](https://doi.org/10.1006/jcss.2000.1733)) give order $`h^2/\log h`$ for complete quasi-reduced ordered multiplexer diagrams. A fixed order would exclude the adaptive schedules in this ticket.

### Search and limitations

Starting revision `24a71ffcfb2d1b5fd87c263bdb0fb715a722be78`. Consulted the scoped records, semantic and [academic indexes](../../../../../../../../graph/knowledge/README.md#academic-graph), pinned Lean sources and primary texts. Search terms included seed support, public coins, equality, error reduction, read-once branching programs, disjoint failures, affine lines, transversal and generalized packing designs and Kautz–Singleton. The closest local comparisons were the pinned parity scan, single-line sample and exact scan. Local and DOI vectors were stale. The broad abstract query on the construction exceeded the local database's temporary space limit. Title, identifier and citation searches and direct source checks supplied the comparisons above.

The local snapshot includes S2AG CS v2 dated 10 November 2026, citing years from 2020, arXiv 316 through 25 December, and Crossref to arXiv links from July. Checked references and citing papers in both directions. S2AG returned $18$ references and $2$ citing papers for the equality conference version. The report lacked a separate match. The design preprint and journal identifiers led to the same Bailey–Burgess record with $0$ references and $5$ citing papers. The İnan et al. preprint and journal records had $0$ references and respectively $37$ and $3$ citing papers. The older Kautz–Singleton record had no such edges. The Tran–Scarlett preprint postdates the S2AG snapshot. The STACS and both branching diagram journal records returned no references and respectively $1$, $0$ and $2$ citing papers. Some older originals were available only via indexed passages or abstracts. For edition gaps see the [parent's primary comparisons](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/README.md#closest-sources). No exhaustive priority claim follows.
