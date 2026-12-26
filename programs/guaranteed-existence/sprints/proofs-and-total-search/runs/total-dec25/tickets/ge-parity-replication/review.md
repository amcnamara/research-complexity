# Replication of the real tournament degree conversion

**Replicated for the assigned model.** I found no discrepancy in the original real comparison or its rational-output assertion. This is a separate PARITY replication under the `primal` obligation, returned as `candidate` without CHECK credit. The fixed target is the [source record](https://github.com/amcnamara/research-complexity/blob/9318f471a171c8acfdc23f81676d5007264b76a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-degree/record.md) at `9318f471a171c8acfdc23f81676d5007264b76a6`.

For $`N\ge3`$ take one bit per tournament pair and a single finite signed real identity equal to one on all tournaments. Allow either a full outgoing winner star or either directed triangle orientation, with arbitrary further literals of both signs. Count every distinct fixed pair and charge the sum of absolute coefficients after merging. If $`C_N`$ is the unrestricted minimum and $`D_N`$ imposes degree at most $N$, the result is

```math
1\le D_N/C_N\le 2^{O(\log N\,\log\log N)}.
```

The conversion bound also holds relative to the actual mass of each input. Rational input admits rational output. The guard, linear operations and averages preserve exact equality with no extensions. This conclusion has no integrality, support or time guarantee.

## Independence and evidence

* [Exposure, signed alternating test and fixed pin](freeze.md) records the prior topic title and background. I had no known prior exposure to the quantitative result or its argument. The source was identified after the first checkpoint. The pin and target blob were verified in a second checkpoint. No further prior exposure became apparent.
* [Before seeing the argument](independent.md) I derived the balanced block identity, tested it on all tournaments through seven labels, and ruled out a literal reading of columnwise replacement. I also found that a proposed direct contraction of the absolute mass fails on a dense star with a disjoint triangle. This stage alone did not prove the ratio. Its two files were frozen before opening the source and delivered at `8fe9e263fda2f2a9cae6558a6aa29abc341a872e`.
* [Dual reconstruction](dual.md) gives the full proof after reading the pin. It uses the source's chain and matching ideas. It descends along one path selected by a dual test, centers that test against uniform orders, and uses a recursive decomposition into two slices on each queried bit. This avoids relying on lossless restriction of an arbitrary degree-capped identity to smaller sizes. It also gives a separate rationality argument by independent signed columns.
* [Permutation count](sampling.md) and [additional checks](checks.md) provide two new Lean files and an independent truth-table calculation. The transitive mean of one over-cap triangle column after truncation was $`1/96`$. In a five-label signed identity 718 nonzero weighted constants canceled exactly after guarding. These are tests of the scalar step.

## Comparison with the pinned list transformation

### Exactness at the two representations

In [transfer (12)](https://github.com/amcnamara/research-complexity/blob/9318f471a171c8acfdc23f81676d5007264b76a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-degree/transfer.md) give each merged column a single witness. On a tournament with a winner, the winnerless indicator $F$ is zero. On every other tournament all assigned star refinements vanish and the triangle sum is one. Multiplying the latter sum by $F$ thus represents $F$ exactly at cost at most $`N+1`$ per occurrence. This includes arbitrary winner multipliers and columns forcing both violations. Each surviving enlarged occurrence still contains its triangle and original matched pairs.

Restrict the whole equation once. A surviving cycle is internal to the leaders. In [chains (1)–(5)](https://github.com/amcnamara/research-complexity/blob/9318f471a171c8acfdc23f81676d5007264b76a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-degree/chains.md), a character uses its own greedy matched endpoints, determined by the character and the common scan order. On products this is exactly the sum and difference recursion in the dual proof. In particular an unanswered comparison is still a literal in the branch product. An answered negative comparison has become a constant. Replacing both types by constants would lose the equality. A one-row character never needs two matches, and summing the two center orders restores that row. Hence the same map fixes the entire deficit.

For a supplied cover of size $`h\le K`$ no branch with nonzero weight is rejected. All branch products are covered by that same cover, so its aggregate evaluation vanishes by extension to a total order. Changing from the matched cover via the union of the two covers is legitimate because each insertion starts with a cover of its input product. In a gap the remaining chain has $`k-2`$ comparisons for $k$ old centers. Add the three triangle edges and at most $`s-k-1`$ other leaf edges on $s$ labels. This gives exactly the required upper bound of $s$, even when the inserted vertex had literals of both orientations. The [dual estimate (B)](dual.md#bounds-for-every-refined-triangle) accounts for every sign and absolute coefficient.

For $`h\gt K`$ the scan may discard characters. Each accepted product gives outward forests. In [forest (8)–(9)](https://github.com/amcnamara/research-complexity/blob/9318f471a171c8acfdc23f81676d5007264b76a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-degree/forest.md), swapping a leaf set's root preserves the entire exterior multiplier and changes the incoming edge's endpoint along with the root. The vertex receiving the leaves was already a parent. Thus the number of vertices with children strictly decreases. If the original forest has $e$ edges, the two possible remainder sizes are $`e-d`$ and $`e-d+1`$ for a removed block of size $d$. Their corrections cost at most $`e+1`$ edges. The signed constants over the full restricted list sum to zero because on a transitive tournament every correction and the transformed deficit vanish. No claim that an individual constant vanishes is needed.

### Absolute prices, lifting and rationality

With the parameters of [transfer (10)–(15)](https://github.com/amcnamara/research-complexity/blob/9318f471a171c8acfdc23f81676d5007264b76a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-degree/transfer.md), the small-cover price is at most $`B^h2^u`$ using at most $`3h`$ insertions. In the large-cover representation at most $`h+u`$ outside factors cost two. The forest bound gives $`(2K)!\,2^{h+u}2mH_m`$. Here $`H_m=2(3m)^{\lceil\log_2 m\rceil}`$ pays for the direct deficit construction. Since $`\log_2(2mH_m)\le L^2+3L+2\le3K`$ and $`16(2K)^2\le B`$, this also fits $`B^h2^u`$. The [sampling lemma](sampling.md) gives the factor $`(1089/2048)^q`$ for each enlarged occurrence. Its matching size is at least the original one. Averaging lists and merging can only decrease the absolute upper bound.

The source also checks a point the dual route bypasses. Removing one triangle edge from each insertion correction leaves an undirected forest. In the direct recursion each added star meets the child in at most one vertex. In pruning the exterior forest meets the correction only at a possible parent. In each case this preserves the same single-cycle property. After restriction a surviving triangle remains, and deleting one of its edges leaves at most $`s-1`$ edges on any $s$ retained labels. A plain degree cap does not have this property. The pinned five-to-four control indeed retained five edges.

The balanced lifting depth is at most $t$ of [the dual calculation](dual.md), and each split has at most $`3N`$ signed child occurrences. Adding the bare stars therefore gives exactly the upper estimate in (11) with its factor $`(3N)^t`$. The initial guard costs $`N+1`$ and each input has mass at least $N$. Thus the overhead fits the claimed scale. The omitted finite range uses the direct block proof. Rationality follows already because every averaging, slice and division is finite and rational. The dual reconstruction obtains a rational capped minimizer separately.

## Pin and replay

The Git tree of the pinned source directory was `fefabe6410f54916712ea8e20535b9b8a098cdab`. The notes, Python and Lean files for chains, forests and transfer agree byte for byte with the cited intermediate revisions `4d5c3abc1420e8e14105880657d43e874d532501`, `9c4a3845e808b2133a5edc70338319e69f17b3aa` and `5defbdf2cd1b47efb8752cea78abb62856c27c8e` respectively. [replay.py](replay.py) checks ancestry and the tree, extracts the files by `git show` into a temporary directory and verifies their blob IDs before running them. It then runs the separate replication files. From the repository root with the [pinned dependencies](checks.md#formal-checks), run

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-replication
python3 -B "$d/replay.py"
node --test graph/test_markdown_math.cjs
```

The four pinned Python replays passed under Python 3.14.0. Checks included the 1,104 four-label cover expansions, all 1,296 five-label outforests and the six-label transfer. For leader counts and cutoffs $`(4,1),(4,2),(5,2),(5,3)`$ the final triangle masses were $`56,11371/200,22463/400,94937/1600`$ respectively. The mixed replay also passed. These are finite controls. The additional mixed-promise statement, logarithmic row tradeoff and resource bounds beyond mass and degree were outside the assigned verdict.

The three pinned Lean files passed with the seven reported axiom lists using subsets of `propext`, `Classical.choice` and `Quot.sound`. The five new reports use the same set. These local proofs now include the joint permutation bound and the permutation symmetry needed by pruning. The full theorem remains a hand proof.

## Attribution and next decision

[Potechin and Zhang, ICALP 2024](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf) give the comparison model in Definitions 5–9 and 30. Their Theorem 32 gives an explicit positive list of mass $`2^N-N`$. Section 4, question 2 asks about improving ordering mass bounds. [The preprint, section 4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports the value 52 on six labels. A particular positive list and a finite optimum do not imply the conversion for arbitrary signed lists.

I checked the program and local indices, the public paper index and primary text, and both directions of the academic graph for the preprint and ICALP DOI. The local snapshots include S2AG CS of 10 November 2026, Crossref links of July 2026 and arXiv changes through 25 December 2026. The preprint resolved to 27 reference records and one citing record in S2AG, [a unary Sherali–Adams clique result](https://doi.org/10.1109/FOCS57990.2023.00008). The conference DOI did not resolve there. The [local citation ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv) also has two citing records for the conference seed. Coverage is partial. No independent priority claim is made.

The earlier signed split, normalization, scan and placement are visible at the pin in `ge-primal/proof.md` (2), `ge-primal-sharing/interpolation.md` (13), `ge-order-peak/averaging.md` under choosing rows and `ge-order-growth/support.md` under placement. The ordering upper and lower reviews are separate. Neither is needed as a numerical premise in this replication.

**Decision for the supervisor.** For the real leading exponent, a stronger lower bound confined to degree $N$ would transfer to arbitrary degree with an additive $`O(\log N\log\log N)`$ loss in the logarithm of mass. The value of that exponent is unresolved by this argument. A polynomial mass ratio would need further control of the repeated lifting cost. No CHECK obligation changes here.
