# Evidence for the two-sign comparison

**Status.** Candidate for the [circuit obligation](../../../../../../OBLIGATIONS.md). The [proof](separator.md) uses a specific externally stated rectangle lower bound. The [pair](pair.md) and its cost comparisons work for every starting contradiction of the stated arities. The [column analysis](columns.md) isolates where the separation occurs. These are structural statements for exact monotone separation. There is no hardness claim for general circuits or for changing signs on arbitrary prescribed scopes.

## Provenance and change in the test

At the initial revision `71f06eced53ba4013ed21a89a5108ccf403f3242` the adverse predictions were amplification of the edited sign during copying or repair, and an expensive easy side once private witnesses made every clause necessary. The supervisor proposed the disjoint binary block and, after the first prediction, putting Main and Test at the two chain heads. There are exactly three further positions per value. Keeping their labels and the two implication polarities fixed uses all four slots of the representative.

A replay of the unmodified constructor on two binary squares gave exactly two edits at positions 21 and 46, counting clauses from zero. It also gave opposite substitutions for helper 2332. Reserving the third slot of each repair for the representative keeps both the edits and a **common substitution**, which is used in the eight-bit column comparison. The linear graph handles arbitrary helper values by sharing each backward chain walk. The length adjustment makes the result hold at every sufficiently large admissible size.

* The directed chains, private assignments and simultaneous filling come from [the earlier minimality proof](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.md). Its enforcer is the six-clause subconstruction in [Berman, Karpinski and Scott, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). [Zhang, Peitl and Szeider, SAT 2024](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SAT.2024.31) study smallest contradictions with bounded literal or variable occurrences. Here size is unbounded and ordered scopes and all occurrence budgets must agree between two minimal signings.
* [The two-address source](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/source.md) and [graph transfer](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/transfer.md) previously changed the row family on a fixed formula. Both row domains here are the entire cube. The lower bound uses [Sam McGuire's pinned formal release](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L149-L157), `PCL.Walsh.dag_exponential`. I inspected the theorem, incidence, cardinalities, rectangle condition, Index composition and parity output at the pinned revision. I did not rebuild that external development. No new lifting theorem, routing premise or bound for the binary lift of the original Walsh formula is needed.
* [Pitassi and Robere, Definitions 2.9 and 2.11](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=6) give the rectangular search construction and canonical address labels. [Garg, Göös, Kamath and Sokolov, §8](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=22) discuss the cover reduction and consequence of constant-size lifting. [The previous singleton comparison](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/separator.md) bounds the cheapest monotone extension. It leaves open the cost of a specified total extension from an easy graph alone. Here a hard second signing forces the cost of the *same* upward closure.

## Support and sampling

[Cavalar, de Rezende, Gray and Santhanam, CCC 2026, Definition 2.3 and Theorem 2.4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/LIPIcs.CCC.2026.40/LIPIcs.CCC.2026.40.pdf#page=10) give the matching support model. At arity three and two addresses each label consists of a clause and all three addresses. The negative bit is the truth value of that addressed clause. Every triple uses three distinct variables and minimality excludes duplicate signed clauses. The length is exactly $`p\cdot 2^3`$. Theorem 2.4(2) uses advantage $`\gamma\ge c\ell\log(mN)/m`$ for its width parameter $`\ell`$ and alphabet $m$. Even perfect separation has advantage only $1/2$. At $m=2$ and positive integer $`\ell`$ the hypothesis eventually fails. Only the support comparison is used.

[SYNTH's analysis of sampling](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#game--direction-counts-and-sampling) gives an additional qualification. All four signed clauses on one pair plus a positive clause on a disjoint pair have $`4^m[1+(2^m-1)^2]`$ distinct negative words. The first pair's tables are recovered. The last zero set is empty or any nonempty product. At $`m\ge2`$ the bracket is twice an odd number greater than one. Uniform mass on distinct negatives in a balanced mixture therefore cannot come from a fixed finite number of fair bits. This objection concerns the stated sampler and uniformity together. It leaves support implications and other sampling models open. Neither a distribution nor a hard-on-average assertion enters the two-sign bound.

## Reproduction

Run from the repository root with the pinned `lean/lean-toolchain` (Lean 4.19.0). [align.py](align.py) imports the pinned [minimal.py](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.py) and its local dependencies. No third-party Python package is needed.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs
python3 -B "$d/align.py"
python3 -B "$d/masks.py"
for name in Signs Ports; do
  f="$PWD/$d/$name.lean"
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$f")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

For the adverse control, run in the same shell with $`N=4380`$.

```sh
python3 -B - "$d" <<'PY'
from itertools import product
import sys
sys.path.insert(0, sys.argv[1])
from align import Family, aligned
s = list(product((1,-1),(2,-2))) + list(product((3,-3),(4,-4)))
e,h = Family(s), Family([(1,-2)] + s[1:])
assert aligned(e.final,h.final) == [21,46]
assert [(i,a,b) for i,(a,b) in enumerate(zip(e.image,h.image)) if a!=b] == [(2332,2,-2)]
PY
```

The aligned replay checked all final private assignments on three controls up to 10,836 clauses per signing, all 175 length residues and all 1,024 tables on the edited scopes per control. [masks.py](masks.py) found 961 hitting sets out of 65,536 masks, four of minimum size eight. It also checked 32,768 address substitutions and 1,044,480 single-block masked labels. These finite calculations test the constructions and counts.

| File | Declarations | Axioms reported |
|---|---|---|
| [Signs.lean](Signs.lean) | `common_fill` | none |
| | `distance`, `descends` | `propext` |
| | `one_change` | `propext`, `Classical.choice`, `Quot.sound` |
| [Ports.lean](Ports.lean) | `upwards`, `accepts`, `least`, `isolated`, `hits` | none |
| | `keep`, `constantPart` | `propext`, `Quot.sound` |
| | `legal`, `witnesses`, `rejects`, `pullback`, `alternative`, `rowCover` | `propext`, `Classical.choice`, `Quot.sound` |

The Lean lemmas establish local invariants given the stated layouts, table conditions or private words. The general construction, counting, case coverage, ranked graph assembly, source simulation and asymptotic comparisons are hand proofs. A useful independent test is to challenge the signed filling and the graph cost on rows that disagree with it, especially after an arbitrarily long chain walk. The scope of the column-dependent eight-loss bound is the two edited blocks. The fixed-mask statement applies anywhere.

## Priority and limits

On 27 December 2026 UTC, index probes covered minimal unsatisfiability and sign changes, fixed scopes, monotone separators, extensions and positive upward closure. Semantic searches and citation lookups included the bounded-occurrence and rectangle papers above. The local scholarly index reported S2AG CS v2 dated 10 November 2026 (within CS, citing years from 2020), Crossref links from July 2026 and arXiv updates through 25 December 2026. Some historical search data were stale. The SAT 2024 DOI did not resolve there, so its arXiv record and the conference page were checked separately. The public search and direct source checks do not settle priority. This is a proposed comparison on one family under the cited premise, pending independent review.
