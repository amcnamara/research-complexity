# Evidence on losses chosen separately for each negative

**Decision for the [circuit obligation](../../../../../../OBLIGATIONS.md).** Retain exponential hardness against one adaptive erasure on the [specified specialization](one.md#choosing-the-old-hard-family). On a [second starting list](four.md), three losses still leave exponential complexity, four suffice for a linear circuit, and eight give constant cost. Both use the full product, keep every positive, and allow a free loss map chosen together with the separator. These are candidates under an external lower bound. The linear upper bounds and counting controls do not require that premise.

| Loss budget per distinct word | Applies to | Result |
|---|---|---|
| 1 | Earlier construction with complementary names and successive ANDs | Exponential |
| 0 to 3 | Second family with two-share selector variables and local equality comparisons | Exponential |
| 4 to 7 | Same second family | Linear |
| 6 or 7 | Every deletion-minimal four-occurrence triple contradiction | Linear |
| At least 8 | Every such nonempty formula | Exactly seven binary gates |

The two families are existential for each sufficiently large admissible size. No claim of a universal four-erasure upper bound is made. Whether some family retains exponential hardness with four or five losses is open here. Six rules out larger budgets. No unrestricted circuit implication is asserted.

## Which earlier argument changes

At the starting revision `a35beea1cae04877042d743ed448e4cc46943202` the adverse possibility was a forced local pattern that could make one additional zero enough to give an easy separator. The [prior column argument](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/columns.md) handled a small **fixed** set anywhere or changes restricted to two particular blocks. Its address clamping for a fixed set repeats values in the tables. If the erased port depends on the new column this can change which tuple must be avoided. Simply selecting a large class of columns also leaves the full-table lower-bound hypothesis unjustified.

The supervisor proposed the opposed-tuple control and testing a class of columns with a common loss. The transfer in [equation (1)](one.md#a-transfer-that-pays-for-the-column-classes) pays for **all** classes while keeping Bob's encoding unchanged. For one loss, a choice of complementary selector names supplies an avoiding row in each class. For three, the new invariant is a uniform address pair in every triple even conditional on a fixed original row. A forced value need not have a forced address. For four, exact equality in a designated physical triple gives a concrete pattern of four losses. Picking a preimage once per whole word is necessary for the proposed rule. Even a single local block can admit multiple table preimages suggesting different masks.

## Dependencies and comparison

* The sole external hardness premise is [Sam McGuire, `PCL.Walsh.dag_exponential`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L149-L157), public Lean release at the [26 December 2026 UTC commit](https://github.com/shmcg/lifting/commit/1c9f5388130f439e65dc1f7cbf900ff4863ad0df) pinned as `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`. As in the [source comparison](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/separator.md#the-lower-bound-premise-and-exact-sizes), the alphabet is fixed before the dimension, the [rectangle condition](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) permits overlap, and [Index](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) uses independent full tables. The pinned declarations were inspected. No external rebuild or independent certification of the development is claimed.
* The [two-address source](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/source.md), [arbitrary-helper graph](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/transfer.md) and [directed occurrence chains and private assignments](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.md) are inherited. The latter uses [Berman, Karpinski and Scott, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). The [physical size comparison](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/separator.md) applies to the edited game at the directed ports. Only original directed differences can be decoded unconditionally.
* [Pitassi and Robere, Definition 2.11](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=6) give canonical tuple labels. [Garg, Göös, Kamath and Sokolov, §8](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=22) discuss the cover reduction. [Cavalar et al., CCC 2026, Definition 2.3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/LIPIcs.CCC.2026.40/LIPIcs.CCC.2026.40.pdf#page=10) matches the unedited support for uniform arity. At two addresses and growing $N$, Theorem 2.4(2)'s advantage requirement eventually exceeds $1/2$ for positive integer width parameters. The [SYNTH qualification](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#game--direction-counts-and-sampling) concerns uniform image sampling by finite fair seeds. All comparisons here are distribution-free on the promised supports.
* [Krajíček](https://arxiv.org/abs/1611.08680) and [Krajíček and Oliveira](https://arxiv.org/abs/1704.06241) study related relaxations through randomized protocols and extra local oracle inputs. Here one deterministic transformation of the negative inputs changes the allowed terminal set, and the separator receives only the resulting word. There is no measure of exceptional pairs or oracle gate in the model.

On 27 December 2026 UTC the shared index and public searches included adaptive erasure, monotone negative promises, local oracles, rectangle lifting with restricted columns, bounded occurrence and forced literals. Citation and reference probes included arXiv 1704.06241 and 2607.12331 and DOI 10.1145/3188745.3188838. The local S2AG CS v2 snapshot was dated 10 November 2026 with CS citing papers from 2020, Crossref links through July 2026 and arXiv changes through 25 December 2026. Some local vectors were stale. Neither the searches nor the proof establish priority.

## Reproduction and coverage

Use the repository toolchain (Lean 4.19.0) from the root.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-erasure
python3 -B "$d/replay.py"
for name in Transfer Threshold; do
  f="$PWD/$d/$name.lean"
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$f")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[replay.py](replay.py) imports the [published constructor](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.py) and its guard dependency. It changes the order of payloads and repair slots. Its two small controls deliberately have elementary contradictions. They check the layout, local implications, simultaneous substitutions and every final private assignment, without estimating hardness.

| Control | Variables | Repairs | Private clauses | Ports |
|---|---:|---:|---:|---:|
| Successive conjunctions | 9,240 | 2,180 | 12,320 | 98,560 |
| Two-share AND and comparisons | 81,960 | 19,308 | 109,280 | 874,240 |

The second control checked 256 logical input and free-bit combinations on 22 fair wires, all 24 reserved triples and the neighbor property at the split, copied and final stages. The table test covered 3,072 mixed comparison and flag cases. The separate six-loss control used all eight sign patterns on a single scope, so the degree there is eight. Its 64 tables gave 56 block completions and eight opposed-pair completions. It isolates the local rule, which works at any degree. The linear gate estimate uses degree four.

| File | Checked declarations | Reported axioms |
|---|---|---|
| [Transfer.lean](Transfer.lean) | `goesDown`, `gather` | `propext`, `Quot.sound` |
| | `recover`, `avoidSmall` | `propext`, `Classical.choice`, `Quot.sound` |
| [Threshold.lean](Threshold.lean) | `bit_correct`, `product_correct`, `local_pairs`, `chooseSlot`, `repaired`, `four`, `compare` | none |
| | `mux_exact` | `propext` |
| | `descend` | `Classical.choice` |
| | `opposition` | `propext`, `Classical.choice`, `Quot.sound` |

The Lean checks cover the graph assembly for supplied encodings and masks, averaging, local truth tables, neighbor inheritance, choice of one preimage and the conflicting cylinders. Tree induction, applying the invariant to the entire regularization, the comparison layout, graph costs and asymptotic estimates are hand arguments. The next independent test should attack the hypothesis that one fixed Bob column works for all Alice alternatives, and the four-erasure upper bound with arbitrary auxiliary tables and collisions of edited images.
