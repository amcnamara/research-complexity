# Evidence for the joint oracle

**Status.** Candidate for the oracle obligation. The [main proof](joint.md) establishes both separations, with their direct time bounds on a single sparse recursive membership set. To impose also the [additional target count](scales.md#two-more-events-for-the-same-selection), take the enlarged list of bad events in that same construction. The proof makes no assumption of independent verification or priority. The oracle is defined by a terminating recursion whose evaluation can be extremely costly.

## What has to survive combining the two tables?

| Potential failure | Protection and scope |
|---|---|
| A short summary queries the very column word being placed | Every valid accepting branch contributing to the summary has query storage at most its radius. The address length forces that radius below the current stage. Earlier summaries obey the same length induction. |
| A direct query looks past the current stage | The collision test at the later length includes earlier trials and timeouts. A fixed ordinary row table is available throughout all provisional column trials. |
| A payload chosen after seeing the rows encodes their values | A candidate for each column and length is sampled independently. Only one length per column is ever activated. Condition on candidates **before** imposing exclusions and charge the activation fields in the union bound. |
| Repeated calls on varying bounds recover many bits | For a fixed pair of machine and coefficient there is only one first qualifying time. Clipping and padding limit the number of reachable pairs over the entire batch. |
| Sparsity makes uniform-bit counting inapplicable | New hits force rare positive bits as well as their payloads. The weighted count permits abstentions on a set chosen by the procedure. |
| Prefix selection depends on its own future | The collision events simulate provisional completions on finite data. The exact events quantify over all streams. Both event families can be evaluated on finite assignments before any final activation lengths are known. |

For a concrete information leak, suppose two available payloads are indexed by bits. Probe just the one indexed by an ordinary row bit. Selecting the least unprobed payload would disclose the complement of that bit even if the activation length were public and fixed. This falsifies an inference of independence from freshness alone. It does not rule out every deterministic selection rule.

## Replay from the repository root

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-joint
python3 -B "$d/checks.py"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d/joint.md" "$d/scales.md" "$d/verification.md"
```

[The Lean driver](replay.py) reads the two immutable predecessors by commit and repository path. It builds temporary modules, imports them into the joint checks, and discards the build directory. The checkout's `lean/lean-toolchain` selects Lean 4.19.0. Warnings are errors.

* [Pinned column proof](https://github.com/amcnamara/research-complexity/blob/4e7190926f5841639eacff992f2045ea54719a8f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-space/Space.lean) supplies the truncated trial trees and the length-inductive summary stability theorem. Its earlier choice of the first available payload is not used.
* [Pinned exact proof](https://github.com/amcnamara/research-complexity/blob/48158782d0045ccccb29f9754dafe1107c9b8ec3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-exact/Counts.lean) supplies adaptive row trees, list operations, the unweighted all-output count and the arithmetic of the exact clock.

### Current formal statements

[Joint.lean](Joint.lean) contains two arguments.

1. `SparseRows.weighted` counts any duplicate-free list of successful blocks of $m$ ordinary rows. Use $`F=r`$ positive labels, $`B=N-r`$ negative labels, $R$ payloads per row, $`m=7N/8`$, $`e=m-a`$ allowed omissions and $q=Q$ probes. The initial field string selects one of at most $`2^s`$ trees. Divide the integer inequality by $`B^e(BR)^q((F+B)R)^m`$ to obtain equation (1). The theorem allows any list of trees satisfying the stated count and depth bounds.
2. `SingleMark.independent` proves equality of all provisional trial records through stage $m$ when candidate arrays agree below $m$, for fixed rules and trial trees. This is a deterministic dependence statement. `SingleMark.field` encodes the visible part of a column by one number. `SingleMark.replay` and `SingleMark.eventual` prove final negative-flag preservation and the empty-column lower bound under collision avoidance and soundness of timely negatives. The formal active-index count is a supplied function. The hand proof instantiates it with zero below 256 and the integer logarithm thereafter.

[Census.lean](Census.lean) proves `Census.full` for the extra full-output comparison. Its inputs are duplicate-free pairs of bit and payload vectors with at least $u$ positive bits. Weight by $`F^zB^{m-z}`$ for $z$ positive bits. The resulting mass bound after normalization is $`2^sp^u(1+1/R)^q`$ with $`p=F/(F+B)`$.

The printed axioms are `propext` and `Quot.sound`, plus `Classical.choice` for `weighted`, `field` and `full`. No proof placeholders occur. The machine-to-tree interpretation is by hand. With the ordinary row table fixed, direct ordinary replies are constants in the column trials and in the summary rules. For the exact trees, fix the candidate array, the other ordinary data and one field string. Only direct probes in this block branch. The frequency estimates, probability tails, recursion, machine implementation, space bounds and upper reductions remain hand proofs.

### Small tests

[checks.py](checks.py) uses Python integer arithmetic. The observed counts were as follows.

| Control | Coverage |
|---|---|
| Collision and field budgets | 65,281 column lengths and 1,409 row widths |
| Address arithmetic | 12,850 cases, with 612 coefficient clips before iterating machine lengths and 6,558 cases where radius padding strictly increases length |
| Biased first hits | All 216 full depth-two query trees on three rows and two payloads, 13,824 transcripts, 864 optimized inequalities over all abstention counts |
| Three-stage replay | 384 prefix comparisons and 60 collision-free histories. Without the exclusion 32 histories change a transcript, including 16 timeout changes |
| Sparse lists | 1,792 subset and chunk-width cases with 8,411 recovered pieces. Undercounting by one gives multiple lists in 247 subsets |

The [old column controls](https://github.com/amcnamara/research-complexity/blob/4e7190926f5841639eacff992f2045ea54719a8f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-space/checks.py) and [old exact controls](https://github.com/amcnamara/research-complexity/blob/48158782d0045ccccb29f9754dafe1107c9b8ec3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-exact/checks.py) also passed at the two specified revisions. Those tests concern the individual predecessors. The tables above report the current joint checks. The finite examples do not compute the large oracle, test all machines, or give an independent review.

## Attribution and limits of the search

The two assigned records provide the clocks and the two separate separations. The joint argument uses two constraints together on each summary, one activation per column and a count under a biased row law. These are deductions in the specified oracle model.

* [Baker, Gill and Solovay, Theorem 5](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=7) combine coding with reservations. [Allender, Theorem 1](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=9) controls the answer vector of a padded component. [Egidy, Definition 17 and requirement V2](https://arxiv.org/pdf/2602.02294v1#page=13) use length-dependent code words in a sparse oracle construction. No closure principle for combining arbitrary sparse oracles is assumed here.
* Compare [Drucker, Theorems 1.1 and 1.4](https://arxiv.org/pdf/1005.0644#page=4) and [Ben-David and Blais, Theorem 1](https://arxiv.org/pdf/2512.08268#page=4) on direct products for randomized query algorithms. The present estimate addresses a particular one-mark distribution with optional outputs, no errors among the outputs, and a union over streams.
* [Chen, Müller and Yokoyama, Theorem 3.9 and Lemma 3.14](https://doi.org/10.1017/jsl.2024.44) compare exact halting and a variant with a separate unary space parameter. Their combined logarithmic work bound differs from a per-tape bound at the actual halt including charged oracle storage. The [scale comparison](scales.md#recovering-a-sparse-list-from-thresholds) identifies prior use of the census and ordered positive list, separately from encoding a piece in a first time.

Searches covered the shared program index, historical semantic search, primary papers and public academic records on sparse oracles, relativized exact halting, bounded query length, direct products and census methods. On 27 December 2026 the discovery sources included S2AG CS v2 dated 2026-11-10, Crossref links dated 2026-07 and arXiv release 316 with metadata through 2026-12-25. Checks included journal and preprint identifiers for the direct product papers and both Allender editions. Historical vectors were partly stale. Some citation lists omit older works, and some editions are known only by metadata. Priority remains open.

A useful next review would vary ordinary rows while keeping the same candidate array. Test separately what fixes direct answers and what must be included as information about changed activations. An uncharged query tape or reuse of a previous question without rewriting would require fresh bounds.
