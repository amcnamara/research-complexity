# Evidence and scope · 27 December 2026 UTC

**Prepared, no run.** The [opening argument](BASELINE.md) and [bit-level comparison](TRANSFER.md) are local hand deductions. The [literature audit](LITERATURE.md) identifies antecedents and priority checks. There is no independent verdict on these deductions, no formal proof and no change to either class status.

## What the candidate says

For a reader asking question $z$, suppose the allowed pairs of supplier and observer inputs form a product. Cover the supplier–question relation by $r$ rectangles. If the separate cuts cost $a$ and $b$ bits, the proposed deterministic chain costs $O(a+b+\sqrt{rb})$ bits at its larger boundary. The family with $a=0$, $b\ge1$, $r=bh^2$ attains the square-root scale. The same domain and same individual costs also allow a cheap control. This establishes a candidate worst-case law, leaving the cost of each individual instance open.

The [relabelling comparison](BARRIER.md) strengthens the matched example to complete matrices under independent renaming and prices help from each side. The [transfer notes](TRANSFER.md) give separate controls for joint decoding, feedback and public randomness. These deductions await review.

**An even sharper failure control.** Start with the two-string Chained Index promise from the [baseline](BASELINE.md#why-the-support-factorization-matters). Give the last reader a copy $u'$ of the first address, promising $u'=u$. For each fixed $z=(u',i)$ the legal $(x,(u,v))$ form just **two disjoint products**, indexed by the common bit $d$. Their sides are $x_{u'}=d$ and $u=u',v_i=d$. Across the first cut the whole promise is still covered by $2n$ rectangles indexed by $(u,d)$. The pooled costs remain zero and one. Merging two strings forces all $n$ bits in the second message by fixing a differing $u$ and varying $i$. Giving the reader that fixed $u$ changes nothing in this argument. Thus even two products per question permit linear cost in the cover budget. This is a deterministic adaptation of the known problem. The extra address must be accounted for before importing a randomized theorem.

**Finite checks.** `python3 -B programs/structural-barriers/control.py` verifies coverage and lengths for every nonempty family of distinct masks on three tiles at four budgets (1,020 cases) and 216 seeded tests up to 4,097 tiles. It also enumerates first-message partitions and colors the joint observer graph. For each fixed first message, two observer inputs conflict exactly if they force different bits for a common reader question, allowing different compatible suppliers in that class. The program checks consistent outputs within each observer row. Disjoint first classes can always share answers when their rows are compatible. This is why the coloring is performed once across the entire partition.

| Rows, alphabet, bits per entry | First partitions per task | Larger message in bits, hard / easy |
|---|---:|---:|
| 2, 2, 1 | 15 | 2 / 1 |
| 3, 2, 1 | 4,140 | 2 / 1 |
| 2, 2, 2 | 15 | 2 / 2 |
| 2, 3, 1 | 21,147 | 2 / 1 |

For two coordinates and three possible indices the additional hint test exhausts all 794 reader maps for alphabets of sizes one, two and three. The minimum supplier message counts are respectively nine, four and one at a report budget of one full table entry.

The equality case is intentional. The asymptotic claim does not guarantee a strict gap at every parameter. These are tests of the finite constructions only.

## Evidence brought in from other programs

Source snapshot [0f8e761ee](https://github.com/amcnamara/research-complexity/tree/0f8e761ee84675de94cf8b64d84a50d9cb20b12d). Treat the following as retrospective tests. No files in the other programs are changed.

| Source | What can be reused | What a transfer still owes |
|---|---|---|
| [Algebraic review](../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/results/bt-review-six.json) | Review confirms a prescribed-shift monotone certificate bound at unrestricted depth | The underlying predicate always accepts. A decision need not produce a formal certificate. |
| [Lifting review](../complexity-transfer/sprints/shared-computation/runs/lift-dec27/results/lift-check-regular.json) | Exponential rectangle size on the specified family under external spectral and polynomial-calculus inputs | Keep all legal outputs and pay for physical reuse. A protocol restricted to one answer may be costlier. |
| [Magnification redesign](../hardness-magnification/sprints/locality-barrier/runs/mag-dec27/results/mag-synth-prune.json) | A candidate redesign obstructs recovery from a fixed collection of wires even after local simplification | A property of a supplied circuit must be proved for minimizers or recovered at a controlled price. |
| [Tape review](../information-transport/sprints/one-tape-time/runs/tape-dec27/results/tape-check-suffix.json) and [matched cuts](../information-transport/sprints/one-tape-time/runs/tape-dec27/results/tape-reuse.json) | Independently checked motion after late requests. A separate candidate separates travel at equal cut shapes | A memory bound does not price head displacement. Check one run and avoid counting a repeated trip twice. |
| [Uniformity review](../uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/results/logic-check-heads.json) | A checked head-distance restriction retains the specified equivalence to p-optimal proofs | The chain permits arbitrary tables at every length. A uniform inspector needs one effective construction across lengths. |
| [Earlier measurement comparison](../../metrics/information-dec20/i20-rank-repeats.md) | Discarding prefix identities hides constraints on continuation | Match the observer's access, disclosure time, number of draws and error before comparing costs. |

**Next decision.** Audit the square-root upper and matching lower independently. Pursue the [frontier](FRONTIER.md) only where a method can change what survives arbitrary implementation choices. The [proof register](OBLIGATIONS.md) separates these obligations from ticket counts.
