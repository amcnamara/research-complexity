# Same-host comparison at one NOT

**Circuit obligation, candidate.** The unrestricted polynomial comparison is open. This return gives a stronger extraction, two quantified obstructions to recombining regional answers and a distributional criterion for arbitrary redesign. The host, port numbering and public odd charge are fixed throughout. No new assumption on a NOT's support, depth, sharing or cost is made.

## Results and decision

Let $`M=C_0(G)+1`$, $`N=C_1(G)+1`$ under the [sprint costs and closures](../../../../SPRINT.md). At bounded degree the order $v$ and port length $`P=\sum_w 2^{d_w}`$ are within constant factors. All the structural implications below are unconditional.

* [Overlap](overlap.md) allows any shared vertices. If two connected subgraphs retain $`M^\eta`$ each in monotone cost plus one, then $`O(\log N)`$ common edges are affordable for any fixed $`\eta\gt0`$. The explicit reverse price is $`2^h`$ times the sum of remaining component costs plus one per component, for $h$ shared edges.
* [A common distribution](relative.md) gives a different target. To prove polynomial comparison it suffices to reject inverse-polynomial mass under every law of connected slope supports with uniform odd demands, by a monotone test of polynomial size in $N$ accepting **every** row. A superpolynomial failure forces one law defeating all such tests, with strong restrictions on the producer and overlap of any two sets carrying inverse-polynomial containment mass.
* [Fixed cut](interface.md) prices arbitrary monotone recombination that forgets internal labels on point inputs. It requires $`2^k`$ signals for $k$ crossing edges. Allowing observed edges gives a weighted sum over the remaining components. With feedback it is the sum of realized transcript counts across returning signals that must be large. The argument covers actual calls with boundary filters. [Two paths](paths.md) give a bounded-degree expander family with cheap individual path restrictions and a matching exponential total price for the invariant assembly. The adverse example concerns that partition.
* [Varying cuts](cuts.md) tests all partitions against a common connected random slope set. On balanced connected shores, even a monotone circuit combining many explicit disjunctions of products of regional answers costs $`2^{\Omega(v)}`$ when each test preserves acceptance of spliced rows under common address translations. The test partitions can all differ. Without that symmetry the rank bound (1) still holds, while the gate inference from a row cover can fail.

The pre-comparison concern was loss from enumerating a large boundary even when the restricted problems are cheap. The paths realize it. The gate lower bounds apply to the indicated forms of assembly. They do not show that all choices of two regions lose hardness, or that unrestricted circuits are forced through those assemblies. The next test is the common distribution criterion, especially laws concentrated on dense, overlapping supports. For instance, rejecting the right fraction with a different test for each individual support is insufficient without a uniform lower bound on the mass handled by one test.

The earlier [GLOBAL](../l2-global/evidence.md) result at `467830140a56f863779f8974894887f7a23b3aee` uses the external lifting, degree and minor premises for $`\log N=\Omega(v/\log v)`$. With row enumeration this gives $`M\le N^{O(\log v)}`$ on all allowed expanders. Here that lower bound is used to compare the cheap path *restrictions* with the original cost, and to illustrate the allowable overlap. No exponent improvement is assumed. The [disjoint argument](../../reports/packing.md) at `dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892`, [fixed parity test](../l2-check/parity.md) at `ad79eb53524211499e0594d4ff9a1cf5d7e2642a` and [affine promise](../l2-escape/projection.md) at `21d6c5c57f5be48a062dfdb0e15b4bdc1a0d40f3` have distinct roles detailed in the proofs.

## What was checked

Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors, reports only `propext`, `Classical.choice` and `Quot.sound` for the six printed theorems.

* [Cover.lean](Cover.lean) checks the weighted capacity and total width from the projected dimension inequalities and coverage. Use $`R=2^k`$, $`b_j=2^{k_j}`$, $`d_{ij}=2^{h_{ij}}`$ and $`D=\prod_j(b_j-1)`$ for the common integer scale. The affine dimension and annihilator arguments supplying those inequalities are by hand. Empty rectangles can simply be omitted.
* [Interaction.lean](Interaction.lean) gives the direct proof behind feedback reconstruction. If every regional output at its row transcript stayed ordered at a column, causality would keep the receiver ordered. Thus some regional output reverses at a realized transcript. The comparable point variant forbids any incidence in the resulting rectangle. The causal ordering and legal variants in the physical model are justified in [the proof](interface.md).
* [Splice.lean](Splice.lean) checks the shifted even demand and the necessary orthogonality. The masked binary incidence matrix has zero columns off the connected slope support. Leaf elimination and the exclusion of accepted splices below a rejected input are hypotheses. The tree probability, variational bound and physical gate deductions remain hand arguments.

The finite tests are author checks. Counts include repeated cases across different tests.

| Replay | Coverage |
|---|---|
| [check.py](check.py) | All 525,333 nonempty row sets with maximal opposite columns over ordered block sizes totaling one through four, 164 tight. All 67,660 zero-observation incidences through six path vertices. On $`K_4`$ the chosen substitutions give 129 row and 5,960 column checks, 32 saved caps and 35,360 adjusted column slices. |
| [paths.py](paths.py) | Every matching and every interval split for two paths of lengths two, three and four. Also the aligned join on the identity matching. The 234 circuit comparisons check 210,775,552 output bits. Length two uses all 65,536 input words with hull preprocessing. Larger lengths use every raw row and table assignment for one odd charge. These inputs already have affine relations. Monotonicity and charge independence extend correctness. Gate counts are construction costs. |
| [cuts.py](cuts.py) | Three graphs with 16, 21 and 16 spanning trees, including one graph with a bridge. Exact frequencies for all nonbridge subsets, all 182,144 splice cases across the three graphs, 978 pivot systems and 36 asymmetric controls. |
| [supports.py](supports.py) | Triangle with one fixed odd charge, all table assignments, 32 mask and demand pairs, 25 canonical choices, 200 translations, all pairs of edge subsets, 1,728 positive and 8,788 negative slices. |

## Attribution

This is a working deduction, without a priority or independent verification claim. The comparison with the [earlier single-negation review](../../../../../../../nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-041346-closeout.md) concerns one physical NOT with free reuse. No result for all increasing functions is inferred. The fixed-cut counting step uses the elementary inner-product rectangle method also seen in CHECK. The two-level incidence comparison relates to bit-vector order encodings, discussed in [Pálvölgyi, Section 1, page 2](https://arxiv.org/pdf/1606.08226#page=2). Only point-to-hyperplane comparisons are needed here. [Burton and Pemantle, Section 4](https://arxiv.org/pdf/math/0404048#page=17) give the classical transfer-impedance background to the tree calculation. The greedy reduction has the standard logarithmic covering cost, compare the [Lovász abstract](https://www.sciencedirect.com/science/article/pii/0012365X75900588). These references supply context. The proofs derive the particular bounds used here directly.

I checked the shared program and historical records, semantic search and the offline academic graph for disjoint restrictions, slope masks, parity rectangles, order embeddings, tree probabilities and fractional covers. Some historical vectors were stale. The local snapshot has S2AG CS dated 10 November 2026, partial Crossref links through July and arXiv metadata through 25 December. Both-direction citation checks used the preprint and published identifiers for Pálvölgyi and Burton–Pemantle and the published Lovász DOI. The two order-embedding records resolved to the same corpus ID with no local links. The tree paper had no resolved S2AG ID. The cover paper had 157 local citing records and no local reference matches. Coverage and edition reconciliation remain incomplete.

## Reproduction from the repository root

```sh
set -eo pipefail
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-same-host
for f in check paths cuts supports; do
  python3 -B -Werror "$d/$f.py"
done
node graph/github_math.cjs "$d/"*.md
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Cover Interaction Splice; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node --test graph/test_markdown_math.cjs
```
