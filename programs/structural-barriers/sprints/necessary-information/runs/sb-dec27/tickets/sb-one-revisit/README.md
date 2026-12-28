# One extra address query cannot save an asymptotic factor

[REDESIGN](../../../../../../OBLIGATIONS.md) · [Proof and controls](proof.md) · [Formal statement](Program.lean) · [Small programs](checks.py)

**Candidate for independent review.** For $`n\ge2`$ and $`h=2^n`$, return $`[x=i]V_i`$ for every pair of $n$-bit addresses and binary table of length $h$. Count all gates of a deterministic finite acyclic binary branching program, terminals included. Each nonterminal tests one wire. The program has no outside state. Descriptions are free. On each actual execution read every table cell exactly once and each address wire at least once, in at most $2n+1$ address tests. Order, number of runs and depth are unrestricted apart from these budgets. The identity of the repeated wire may vary with the input.

The minimum size lies between $`nh/1352`$ and $`(2n+8)h-4`$. This rules out even a subsequence with vanishing ratio to $nh$.

## What survives a repeated test

The [previous proof](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md) and its [independent review](https://github.com/amcnamara/research-complexity/blob/7bfe14060fee16af91f0e79b0d34048164ad223a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-omissions/review.md) treat read-once paths, allowing omissions. Use zero omissions for the control. When the extra test is confined to a fixed wire, two copies with that wire fixed suffice. Yet even this case permits a gate after one or two table queries depending on the input. Prefix and suffix splicing can traverse only individually realizable edges and still miss cells. With an adaptive repeat, a single gate can have at least $n$ different earlier address sets.

The useful quantity is the **set of earlier table cells**. At each gate the continuation, with fair independent edge choices, assigns probability at least $1/2$ to each realizable complementary set. Thus there are at most two such pasts. The example attains two. Averaging over tables supplies a single table that works for all diagonal addresses. The proof counts records on that table by their number of earlier table reads. It uses the [weighted comparison of traces](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Volume.lean) after shifting the address markers by one table test. Artificial endpoints have no execution cost. The [capped reread analysis](https://github.com/amcnamara/research-complexity/blob/4ded50800e6ab5ec32c60a20345404789e2d0f0f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-capped-reread/proof.md) prices maximum layer width, allows $`n^2`$ address tests and restricts the number of nonempty table runs to $`\lceil n/\log_2 n\rceil`$. Its example also shows that a layer and a state may leave the table rank undetermined.

**One-address consequence.** The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/README.md) covered read-once programs. Take ordinary lookup $`V_i`$ with full coverage and at most $n+1$ address queries. Prepend $n$ gates reading and ignoring a second address. This meets all coverage conditions and is correct on the diagonal, which is enough for `Model.lower`. Hence $`N+n\ge nh/1352`$ for the original size $N$. The same sibling scan without comparisons supplies the upper order. This gives $`\Theta(nh)`$ with one extra address query. The reduction is a hand deduction.

## Reproduction and limits

From the checkout root, with the pinned Git history, Python 3 and the built Lean dependencies, run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit
python3 -B "$d/checks.py"
sh "$d/verify.sh"
node graph/github_math.cjs "$d/README.md" "$d/proof.md"
node --test graph/test_markdown_math.cjs
```

[verify.sh](verify.sh) uses Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATH_PACKAGES` if the package directory differs from `../math/.lake/packages`. The script gets five files from the pinned layer analysis and builds in a fresh temporary directory. The replay passed with trust level zero and warnings treated as errors. The reported dependencies of `Revisit.Program.lower` are `propext`, `Classical.choice` and `Quot.sound`.

* [Program](Program.lean) uses a decreasing natural height for acyclicity and counts the entire finite gate type. The two address vectors are functions on `Fin n` and the table is indexed by such vectors. `Budget` concerns all assignments and `Exact` uses the full function. The lower theorem takes just those two hypotheses on the program.
* [Wires](Wires.lean), [Pasts](Pasts.lean) and [Bridge](Bridge.lean) certify the continuation mass, prefix stability and replay. [Model](Model.lean) uses the same record name for a chosen residual tree and past even if several gates realize that tree. Every reachable residual has a gate name. [Order](Order.lean), [Stretch](Stretch.lean) and [Rows](Rows.lean) extract the permutations, cuts, exits and markers.
* [Menus](Menus.lean) and [Records](Records.lean) count tables by varying the requested cells. The formal forecast zeroes the entire proposed exit past. No such cell occurs on a real suffix. [Paths](Paths.lean), [Markers](Markers.lean) and [Size](Size.lean) combine both pivot counts. The formal label type includes unused slots at all padded ranks and the same bound of $4N$ covers them.
* The upper construction and the two controls are hand proofs. The pinned [sibling scan](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Siblings.lean) verifies its permutation, answer given an equality flag and numerical gate inventory. It does not compile the complete upper graph.

The exhaustive tests check the outputs and wire budgets, complementary probabilities, shifted markers, visit sets, suffix forecasts and bounds for fixed proposed exits. Each exit bound counts tables serving at least $k$ targets for one record pair, for each attained positive threshold $k$.

| Program | Gates | Inputs | Realized records | Exit bounds | Most served |
|---|---:|---:|---:|---:|---:|
| Fixed repeat | 87 | 256 | 90 | 22 | 1 |
| Adaptive selector | 504 | 16,384 | 504 | 72 | 1 |
| Table-dependent exit | 7,753 | 16,384 | 7,753 | 1,008 | 6 |

The forbidden splices have table sequences $`(3,2,3)`$ and $`(0,1,2,0,1)`$. The selector gives three address sets with one table past. The last example uses starting stretches with cell sets $`\{0,1,2\}`$ and $`\{0,3,4,5,6,7\}`$. These tests exercise the proof conditions at small sizes.

## Published comparisons

* Sieling [TR98-045, Theorems 1 and 2 and Lemma 3](https://eccc.weizmann.ac.il/report/1998/045/download/#page=5) ([journal](https://doi.org/10.1007/PL00001608)) separates restrictions on consistent executions from restrictions on every directed path. His lower proof counts possible sets of tested variables at a node on selected accepting paths for another function. It uses a syntactic repetition bound. Here inconsistent paths have no such budget. The constant bound counts only table sets and uses the distribution of suffix labels.
* Sieling [TR95-002, definition of repeated tests](https://eccc.weizmann.ac.il/report/1995/002/download/#page=5) ([journal](https://doi.org/10.1006/jcss.1996.0050)) limits how many variables can repeat on each directed path, allowing unbounded multiplicity for them. [Savický and Žák](https://doi.org/10.1016/S0304-3975(96)00183-1) describe a tradeoff for another function by the number of repeatedly tested bits per computation in their abstract. Beame, Jayram and Saks [Corollary 36](https://homes.cs.washington.edu/~beame/papers/branch.pdf#page=28) separate semantic read-twice and syntactic bounded reads for another family. Per-variable limits can allow many extra probes.
* For ordinary lookup, Bollig [Definition 2 and Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)) gives $2h+1$ gates with no obligation to finish the table. Bollig and Wegener [Theorem 2](https://eccc.weizmann.ac.il/report/1999/048/download/#page=5) ([journal](https://doi.org/10.1006/jcss.2000.1733)) give $`\Theta(h^2/\log h)`$ for complete ordered diagrams. The intermediate cost above allows data-dependent orders and imposes completion on every input.

**Priority is open.** Searches covered the program and history indexes, semantic search, the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and primary sources for direct storage access, completion, free and quasi-reduced diagrams, repeated tests, syntactic and semantic programs and sets of tested variables. Local semantic coverage was stale in part. The academic snapshot had S2AG CS v2 from 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv snapshot 316 through 2026-12-25 and Crossref to arXiv from 2026-07. Reference and citing counts in that partial graph were respectively zero and zero for Sieling's separation, zero and one each for his hierarchy and Savický–Žák, zero and nine for the [Beame et al. conference record](https://doi.org/10.1109/SFCS.1998.743453), zero and zero for direct storage access, and zero and two for the ordered comparison. The [journal record](https://doi.org/10.1006/jcss.2001.1778) for Beame et al. was unresolved locally. No corresponding arXiv versions were identified for these older results. ECCC locators refer to the report versions. Some report pages were temporarily unavailable live, so I used the indexed text.

**Decision.** Return the fixed-budget question for independent review. Check the actual-input quantifiers, the treatment of coincident residuals, the exit selected after observing the table and the marker immediately before the pivot. A distinct question is whether full cost persists with a growing allowance of extra address tests. The mass argument alone permits $`2^k`$ pasts with $k$ extra replies. No general redesign or complexity-class conclusion follows.
