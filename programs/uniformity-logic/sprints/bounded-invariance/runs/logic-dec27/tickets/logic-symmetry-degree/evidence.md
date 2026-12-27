# Evidence and scope for the degree comparison

[Result](result.md) · [Degree three](ports.md) · [Finite squares](squares.md) · [Degree two](paths.md) · [Disjoint copies](doubling.md)

## Comparison with primary results

* [Dawar and Kopczyński, LMCS 13(4:6), 2017, Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/1609.01789v4#page=4) encode spectra from partial injective functions in graphs of maximum degree three with a linear size map. Their definition permits unary colours and the interpretation uses ordinary first-order logic with no two-name limit. Their [Theorem 3.1](https://arxiv.org/pdf/1609.01789v4#page=5) also addresses unwanted cycles in an encoding of order. Here degree three must suffice for **all** the labels, reading from one point using two names, and exact half on that same graph. A first-order assertion of a unique starting position is unavailable as a free global condition.
* [Kari, Discrete Mathematics 160, 1996, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) ([record](https://doi.org/10.1016/0012-365X%2895%2900120-L)) gives the floor-difference method for rational multiplication. The choice of multipliers $`2,1/3`$ and the telescoping row comparison are described by [Siefken, v2, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4) for the Kari–Culik tilings. The six positive digits and four bounded integer carries used here give a direct finite construction. It needs both a contradiction for closed cycles and witnesses of every finite square side after dropping the seam constraints.
* [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) give finite satisfiability undecidability in two-variable syntax with repeated exact-half tests and auxiliary predicates. Here a **single external test** ranges over all singleton substitutions. A singleton acts as a retained parameter in addition to the two reusable variables. The graph vocabulary, degree bound and per-description unary clock are further restrictions. [Kopczyński and Tan, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) on ordinary two-variable counting spectra does not cover this operation. Even when eventual periodicity follows from disjoint union, obtaining a period or first accepted size uniformly would be a separate step.
* [Berkholz, Krebs and Verbitsky, v4, Section 2.2](https://arxiv.org/pdf/1212.2747v4#page=3) describe the pebble comparison and its alternation versions. The duplication argument gives explicit replies for moves on either graph with one marked point. For degree two the automaton step is the elementary track construction from [logic on finite words](https://www.mimuw.edu.pl/~bojan/upload/main-12.pdf#page=33). The proof supplies the projection and shortest balanced word argument directly.
* [Chen and Flum, Definition 5](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) and [Definition 6, equation (4), Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) give the full uniform endpoint. These locators refer to the author copy. The [conference record](https://doi.org/10.1007/978-3-642-14162-1_27) and ECCC copies may number statements differently. The new structural translations are deductions, with independent review pending.

The comparison used the program and history indexes, semantic paper search, title searches, references and citing records under preprint and publication identifiers, and the pinned Lean library. Terms included bounded-degree spectra, two-variable logic, marked graphs, periodic tilings, degree three, percentage quantifiers and finite cardinalities. Historical vectors were stale, so those matches were lexical. The partial academic index reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and Crossref links from July 2026. Several reference lists were empty, and the preprint and publication identifiers had unequal coverage. The ECCC download was unavailable during this comparison. No priority claim follows.

## Published inputs and exposure

The [earlier balance argument](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/inspection.md) and its [scoped review](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md) supplied the exact-half interface, the bounded cost convention and the reverse rank comparison. The [timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) runs on parallel tapes. Here all computations use one-sided tapes and a square of side one plus the exact time. The earlier review does not cover the new graph decoder or local square argument.

I had also read the [SYNTH prefix](https://github.com/amcnamara/research-complexity/blob/b8d2de8a7880f92fca1fda41fb673d8995b85342/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/prefix.md) and [grid](https://github.com/amcnamara/research-complexity/blob/b8d2de8a7880f92fca1fda41fb673d8995b85342/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/grid.md) candidate for logarithmically many starts before this assignment. Its addressed grid uses unbounded degree and a rounded positive query that may need a separate search. Its use of outgoing instruction choices is relevant to keeping a row consistent. Here the entire transition index is shared along a row, with exact halts and no such search. The two proofs make different assertions about sizes. The [power construction](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/result.md) preserves a single exact image but relies on high-degree role markers. No verdict on those other candidates is required here.

## Replay

Run from the repository root using Python 3.10 or later and the repository Lean 4.19 toolchain. For `Cells.lean` use the built Mathlib at [c44e0c8](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Fintype/EquivFin.lean#L266).

```sh
set -eo pipefail
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t=$d/logic-symmetry-degree
for file in paths doubling squares histories ports integration
do
  python3 -B "$t/$file.py"
done
(
  cd lean
  for src in ClosedRows Inclusive
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/$src.lean"
  done
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/Cells.lean"
)
node graph/github_math.cjs "$t"/*.md
git diff --exit-code 2504539b0fd5839747ceb0fd45f75c076a105dd6 -- "$d/logic-symmetry-balance"
git diff --exit-code 651ce79259ccf27811277e491d95b28a2e394075 -- "$d/logic-check-balance"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$d/logic-synth-orders"
python3 -B "$d/logic-check-balance/adverse.py"
python3 -B "$d/logic-symmetry-balance/inspection.py"
python3 -B "$d/logic-synth-orders/rows.py"
```

### Formal scope

[Cells.lean](Cells.lean) takes disjoint cell positions and injectively listed true points lying on the tails. It proves the global upper bound and surjectivity of both the cell enumeration and the tail addresses at equality. [ClosedRows.lean](ClosedRows.lean) proves telescoping for a list of paired digits with local carries and rules out any nonempty return of a positive row sum. [Inclusive.lean](Inclusive.lean) takes the nonempty sum spectrum as hypothesis and checks strict increase and the inclusive equivalence including zero. The `#print axioms` reports for these statements use at most `propext`, `Classical.choice` and `Quot.sound`. The closed-row proofs use just the first and last. Recovering the cells, the permutation and cut interpretation, the computation, both logic compilers, the duplication lemma and the word algorithm are hand proofs.

### Finite controls

* [Ports](ports.py) tested 50,076 starts on 82 shuffled examples through three cells, with permutation loops, repeated destinations, mixed letters and noncommuting pairs. There were 29 balanced examples under the control rule requiring commutation and constant letters along links. Three four-cell grids also passed at $`k=11,15,23`$. On a single cell at $`k=12`$, all 215 edge deletions and 20,321 insertions respecting degree three failed. The mutation loop prunes by the necessary full tail chain and its endpoint, with unpruned checks on all deletions and a sample of insertions. Extra isolated points or cycles, cut joins and reversed or shared tips also failed.
* [Squares](squares.py) exhausted 983 pairs of commuting permutations through five cells and 88,264 choices of invariant cuts. Among 20,500,464 sign assignments, 14,721 met the diagonal conditions. Of the cut systems, 4,009 still had sign solutions with an uncut residue. Excluding these by the row-sum condition left 1,127 systems, all matching the independent corner reconstruction. Finite checks also covered 69,854 row totals at widths through 100, 25,585 digits at square sides through 42 and 384 single-digit changes. Shifted joins connect several squares in one orbit.
* [Histories](histories.py) checked 13 indexed two-tape histories starting at time zero, 4,094 single-field errors, inconsistent instruction choices and a forbidden move. All 32 timer examples and 79,872 inclusive comparisons with sums of up to three generators passed.
* [Combined graph check](integration.py) ran on 70,800 starts of 25 uncoloured graphs with square sides one through three. The decoder gets adjacency and the finite alphabet, with no cell partition or vertex labels from the encoder. The sample alphabets of sizes 5, 13 and 21 are restricted to the fixtures and mutations. Valid single, disjoint and joined squares passed. Deleted marks, a wrong digit carry, an initial symbol error and changes to the vertical permutation failed. Swapping the first two vertical images breaks column marking at both sides tested. At side two it still commutes with the horizontal permutation, and at side three it also violates commutation. These checks instantiate the unary set operations for special inputs. They do not compile a supplied fixed-point sentence to textual two-variable syntax.
* [Paths](paths.py) checked the shortest-word recurrence on 4,181 partial deterministic automata of at most three states against direct walks through length 16. For four predicates the sample automata matched all 2,163 labelled graphs of degree at most two through six vertices. [Disjoint copies](doubling.py) checked all 556 starts on the samples at the size bound for ranks one through seven. Six shorter cycles and 41 examples with a unique isolate were distinguishable from their doubles.
* The pinned controls also passed. They include 11,623 pointed readings in the prior review, 695,482 order and start-set choices for rank matching and 17 indexed trace examples.

**Next decision.** Test the degree-three transfer with a single allowed isolate and the demand for a sparse exact spectrum as well as bounded equivalence. The disjoint-double obstruction no longer applies directly. The first issue is whether a second computation or an invalid component can pay the isolated point's unit of imbalance.
