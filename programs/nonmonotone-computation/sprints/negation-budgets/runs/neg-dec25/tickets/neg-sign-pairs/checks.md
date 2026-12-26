# Evidence and boundaries

## Reproduce

From the repository root run

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs
python3 -B "$d/check.py"
for name in Pairs Lift
do
  file="$PWD/$d/$name.lean"
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Finite controls](check.py) use Python's standard library. All assertions passed.

* The graph decoder was evaluated on 125,000 words, ranging over all subsets of the six edges including loops on three vertices, all port assignments and all raw data. It checks the guard everywhere and input recovery on the diagonal.
* The block test takes each $`0\le a\lt t\le b`$ and all increasing truth tables on the block plus one independent bit. Mask the seed to zero below $a$ in the block. For each word the implementation computes answers to all tables in parallel as one integer. At $`b=1,2,3`$ it includes respectively 6, 20 and 168 tables, on 16, 384 and 144,384 lifted words summed over the splits. It verifies cell separation when conflict-free, high triggers, the encoded guard, recovery, every single-bit increase of both branches and the output, and equality with the forced-word formula on all lifted words.
* For every divisor $d$ of each $`b\le8`$ it checks one-block path lengths, lower multiplicities and the two possible incoming answers at every actual and selected weight. These are controls on the finite tree rules.
* A negative control deliberately puts two distinct singletons in one cell at $`t=3`$ without a conflict pair between them. Let $`P=0`$ and include both singletons in the raw data. Their tagged union has weight two so the clipped weight-one child accepts. Completing the pair for the full three-set then forces rejection. Adding an entry for the singleton pair instead would make the encoded guard fire at weight two. This tests the reason for coloring.

The pinned Lean toolchain is `leanprover/lean4:v4.19.0`. Both files import only `Std` and pass with the displayed flags. Axiom reports are as follows.

| File | Declarations | Report |
|---|---|---|
| [Pairs](Pairs.lean) | `eliminate` | `propext`, `Classical.choice`, `Quot.sound` |
| Pairs | `width` | `propext` |
| Pairs | `charge` | none |
| Pairs | `construct` | `propext`, `Quot.sound` |
| [Lift](Lift.lean) | `unique`, `lowerTrue`, `total`, `recover` | `propext`, `Classical.choice`, `Quot.sound` |
| Lift | `triggered`, `ordered` | none |

The second file checks the colored lift under the explicit hypotheses of `Split`. Each support in the application is a subset of a finite block. Its semantic quantifiers become finite ANDs and ORs at the costs in [the construction](saving.md#one-split). The axiom check excludes placeholders. Neither file verifies gate counts, coloring, estimates on the tree, the seed, the more general fixed-encoder criterion or the transcript count. The [site bounds](calls.md) are hand arguments. There is no independent CHECK verdict here.

## Sources and scope

* [Ikenmeyer et al., Theorem 1.3](https://arxiv.org/pdf/1711.01904#page=3) uses hazard freedom. The test with an unknown port in [the comparison](proof.md#upper-bound-for-arbitrary-rewriting) explains why the extra correctness matters.
* [Fathi, Lemma 29 and Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) uses clipping and a path of expensive children of a weight bisection. We checked these pages in the shared full-text snapshot. Live PDF retrieval timed out. The split in [the power bound](saving.md) is asymmetric. The upper child stays in the block, while each lower turn settles a weight and can afford multiplicity. The overall source uses one NOT at one selected node. All the other nodes serve to prove the existence of that node.
* The [SHARE price proof](../neg-share-eliminate/price.md) at `c42c36dba7b491b442d17b753dddfdd876e92b11` handles a majority switch and supplies the comparison class. The [mask identity](../neg-share-eliminate/masks.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c` already gives the polynomial upper bound by specialization. [BAND](../neg-band/barrier.md) at `4ea374e7852e83c010466d04f5c8ce75a1f64b42` motivates the two-target first-drop argument. The [reader equivalence](../neg-share-coins/monotone.md) at `894672ab87f60cce13e9f095bff15c6f40f9cb3b` needs elimination for arbitrary one-NOT guards. This restricted result does not supply it.
* We checked the external [degree-three host statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L94) and used the [HOST slot and build records](../neg-host/build.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. The transferred lower bound is conditional on that external input. No uniform selection of the host, expensive split or minimum positive children is claimed.

Search covered the program and local records, library and paper indexes, and public searches for monotone circuits with one negation, disjoint guards and hazard freedom. The academic graph reported arXiv updates through 2026-12-25, S2AG CS v2 of 2026-11-10 with citing year at least 2020 and Crossref to arXiv of 2026-07. We checked the citation and reference lookup for `arxiv:1711.01904` and its two indexed DOIs `10.1145/3188745.3188912` and `10.1145/3320123`. The Fathi Zenodo record lacked a resolved citation neighborhood. Recent working papers, other editions and older citing papers have partial coverage. Priority is open.

**Next decision.** Review the fixed-power claim separately, including the coefficient on the upper child, the number of lower turns, pointwise rounding on the original bits and the last pairing step. The general one-NOT polynomial question stays open. For this guard the quantitative question is whether the unrestricted loss can approach the quadratic upper bound. The transcript bound alone cannot establish that.
