# Evidence and replay

[Decision audit](audit.md) · [Detector proof](transfer.md) · [Description and oracle](choices.md) · [Supervisor controls](sharp.md)

All results here are SYNTH candidates with proofs available for review. The supervisor supplied the original construction and two sharpness tests. I read the proposed proofs. This is a transfer and premise audit with explicit checks, without a blind review claim.

## Reproduce in this checkout

Run at the repository root with the pinned Lean installation and the adjacent built mathlib checkout. All Python tests use just the standard library.

```sh
set -e
R=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27
T=$R/tickets/mag-synth-sparse
REV=7aa97e4a4d0f6ac1a92eb561f8015489e88172f1
git show "$REV:$R/reports/2026-12-27-083944-decision.py" | python3 -B -
python3 -B "$T/controls.py"
python3 -B "$T/sharp.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  for file in Check Sharp
  do
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$T/$file.lean"
  done
)
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```

## Finite tests

* The [pinned supervisor proof](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md) and [control](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.py) had SHA-256 digests `4f571e259d63aa478f3cd65ce203e01143162af1b857f1880f8aba438cea6e2e` and `710789324511ea814cb4bf666a307c0fa8a639915b4b40bffd9e4492b6715056` respectively. Replay gave 57 routes and all 4,096 inputs with eight accepted, 1,782 overflows and 2,306 incompatible cases. It also tested 2,187 transcript assignments. Its finite logarithmic upper estimate is positive at 64 and negative at the tested powers of two from 128 to 1,024. There is no uniform small-length assertion.
* [controls.py](controls.py) takes all 16 subsets of two-bit words and all 256 label maps to four names. Each of the 2,840 combinations injective on positives was exact. In 120 other combinations a negative passed. In the eight-bit example, three matchings miss precisely masks 0, 15, 240 and 255. Two sampled coordinates and a three-bit linear map separate the eight positives. All 248 negatives share a positive identifier and all fail a chunk. The power mask test uses all 256 choices in two copies of the field of size 16, checks 255 nonempty supports and the parity expansion on 6,050 ordered disjoint pairs. The tree test checks exact pins, gate counts and depths for 3,937 arity and leaf-count combinations.
* [sharp.py](sharp.py) enumerates 4,164 multigraphs with two to four vertices and multiplicities through three. After peeling it checks excess extraction at 8,073 surviving roots, plus a separate dummy-vertex test with parallel copies. It tests all 4,096 affine maps from five bits to two, all 131,072 combinations with suffix raw sets and the outside-span criterion on three chunks. It finds 627 exceptional chunks before affine translation. Across 6,768 choices of injective labels on zero and four units with valid subsets read per chunk, 5,928 omit at least one identifier bit in at least one check. The test counts assigned positions, necessary ancestors and direct uses. These finite controls do not establish asymptotic estimates.

## Formal scope

Lean 4.19.0 at `6caaee842e94` checked both files with warnings treated as errors. Each theorem has a `#print axioms` line.

| File | Verified implication | Axioms |
|---|---|---|
| [Check.lean](Check.lean), `accept_iff` | Injectivity on positives and a nonempty covering collection imply exact block consistency, even on a label collision with a negative. | None |
| [Check.lean](Check.lean), `choose_seed` and `decide` | Uniform finite pair-failure bounds with strict total slack allow one shared seed at each stage, then exact acceptance. | `propext`, `Classical.choice`, `Quot.sound` |
| [Sharp.lean](Sharp.lean), `reader_count` | If nonreaders are determined by earlier answers on a cube, the direct readers must supply at least the dimension in bits for an injective transcript. | Same three |
| [Sharp.lean](Sharp.lean), `raw_suffix` | Encode an input by its interface and raw key plus its XOR difference from a key representative. A zero-key difference must be positive. Counting yields the width bound. | Same three |
| [Sharp.lean](Sharp.lean), `paths` | A cover with lower and upper path capacities satisfies the squared inequality, allowing overlaps and varying depths. | Same three |

Using rank in the suffix theorem first selects a basis of the linear parts by hand. The affine offsets are known at zero. The graph extraction, positive lookups, polynomial and probability calculations, local coefficient cost, physical realization of capacities and resource estimates are hand arguments. No external paper or unconditional ordinary decision lower bound has been formalized here.

## Source coverage and priority

I compared the assigned [sprint](../../../../SPRINT.md), [evidence record](../../../../../../LITERATURE.md), related results linked in the [audit](audit.md), and local lexical and semantic searches on oracle circuits, sparse sets, injective maps, small-support expansion and reader graphs. I used both the program and public sources and searched the offline scholarly graph by title and identifier. The snapshot was S2AG CS v2 dated 2026-11-10, with citing years from 2020, Crossref to arXiv links from 2026-07 and arXiv metadata through 2026-12-25.

* Citation and reference lookups covered [Chen et al. v1](https://arxiv.org/abs/1911.08297), [journal](https://doi.org/10.1145/3538391) and [ITCS](https://doi.org/10.4230/LIPIcs.ITCS.2020.70), [Chen, Jin and Williams](https://doi.org/10.1109/FOCS.2019.00077), [McKay, Murray and Williams](https://doi.org/10.1145/3313276.3316396), [Miltersen](https://doi.org/10.7146/brics.v4i17.18813), [Atserias and Müller](https://arxiv.org/abs/2503.24061v2), and [Chen, Li and Yang](https://doi.org/10.4230/LIPIcs.CCC.2022.23). I followed the paper statements and proof locations given in the audit. [Fu](https://arxiv.org/abs/2003.00669) treats a randomized streaming model.
* For the detector, I used the [TR21-125 original](https://eccc.weizmann.ac.il/report/2021/125/download/#page=22) and compared the [revised graph discussion](https://eccc.weizmann.ac.il/report/2021/125/revision/1/download/#page=62) through indexed primary excerpts. Direct access to the report was intermittent. Citation lookups included the report title, [STOC](https://doi.org/10.1145/3519935.3520010) and [journal](https://doi.org/10.1137/22M1537515). The proof here fixes a successful degree-three graph, counts nonempty differences, and separately proves a balanced variant. It does not require an error guarantee for arbitrary unsuccessful draws. I used the [third sample space](https://johanhastad.se/almostindep.pdf#page=3) in the short-description argument and checked the [publication record](https://doi.org/10.1002/rsa.3240030308).
* I checked the batch-code interpretation against [Paterson, Stinson and Wei](https://doi.org/10.3934/amc.2009.3.13) and the graph estimate against [Bujtás and Tuza, §3](https://arxiv.org/pdf/1309.6506#page=11), with lookups under the [published identifier](https://doi.org/10.1016/j.dam.2015.01.006) too. [Zhang v1](https://doi.org/10.5281/zenodo.25438060) is used for the prior sparse lookup as recorded in [the earlier pinned comparison](https://github.com/amcnamara/research-complexity/blob/9561db577c33ede7dcb5e2eb922c16ba67c7a0c2/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md). The proof gives all lookup costs again.

Some reference lists returned empty even for known papers. The ITCS record, the detector journal identifier and the Zhang deposit did not resolve in the local scholarly index. Some public vectors were stale. Web searches supplemented these matches. I have not collated all editions or excluded other proofs of the combined result. The actual source implications, the present deductions and publication priority are distinct questions.
