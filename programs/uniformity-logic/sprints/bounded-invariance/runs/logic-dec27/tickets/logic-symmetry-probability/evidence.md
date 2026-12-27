# Evidence for the degree-three probability comparison

[Statement and reductions](result.md) · [Three links](ports.md) · [Hierarchy](hierarchy.md) · [Damaged rows](defects.md) · [Controls](controls.md)

## Claim and prior work

The candidate concerns **symmetry** at the [uniform inspection endpoint](https://github.com/amcnamara/research-complexity/blob/ad702be9e1fd3e2f275d69a0d7feb92ec50c3676/programs/uniformity-logic/OBLIGATIONS.md). The change is to enforce a quarter disagreement probability on a shared simple graph under a maximum degree of three. The signed excess of a correct cell can be positive or negative. A uniform upper bound on the combined excess handles errors without assuming one component, a fixed shape or exact saturation. The first passing size is enough for the inclusive reduction. Global existence, exact labelled counts and a decision on whether an inspector exists are separate questions.

* [Dawar and Kopczyński, LMCS 2017, Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/1609.01789v4#page=4) give a linear transfer from spectra with partial injective functions to maximum degree three. The target permits unary relations and general first-order formulas. Here the only unary relation is the changing singleton, each evaluation has two variable names and a single external probability comparison must force a computation at a controlled size.
* [Adamczewski, Theoretical Computer Science 307 (2003), Section 4, Theorem 13(i)](https://doi.org/10.1016/S0304-3975%2803%2900092-6) proves bounded balance for a fixed point of a primitive substitution when the second eigenvalue has modulus below one. See also the [author copy](https://adamczewski.perso.math.cnrs.fr/article_tcs.pdf) and [text rendering](https://paperzz.com/doc/7844779/balances-for-fixed-points-of-primitive-substitutions). The incidence matrix here has eigenvalues $`3\pm2\sqrt2`$. The work needed here is a bound on arbitrary selections in a finite damaged graph, with two child rows, partial permutations and potentially cyclic projections. The proof of that bound uses the explicit substitution identities directly.
* [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) give finite satisfiability undecidability with repeated exact-half quantification in two variables. Our formula itself is ordinary first order. Varying the singleton supplies a retained parameter, and the external comparison concerns two independent starts. A global undecidability result alone gives no bounded transfer with a polynomial clock.
* [Chen and Flum, Definition 5](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4), [Definition 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) give the published endpoint used in [the conclusion](result.md#consequence-and-comparisons). These numbers refer to the author version. No identification of numbering across other versions is required.

I compared the program and historical indexes, semantic paper matches, the offline academic index, citation and reference records and primary statements. Search topics included first-point probability, bounded degree, spectra with partial injections, two-variable percentage tests and balance for substitutions. The historical vectors were stale, leaving lexical comparisons there. Available coverage included S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and July 2026 Crossref links. Some reference lists were empty and identifiers for proceedings, journals and preprints differed in coverage. The substitution paper's full statement was checked in the text rendering. The comparisons support no priority claim.

## Dependencies and verification status

The following inputs were known to this investigation. This proof needs a fresh independent review.

* [Degree cells](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) and [computation on squares](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#computation-inside-a-square) give the initial geometry and a row transition check. Here there are three permutations, variable tail lengths, a different mechanism to obtain a finite rectangle and extra inert rows. The square proof that excludes unmarked closed orbits is unnecessary for the present argument.
* [Quarter test](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/result.md) and its [review](https://github.com/amcnamara/research-complexity/blob/ec03c2f378501526a9d22c27d0a55b5e2fee0b69/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-quarter/review.md#reverse-translation-and-cost) provide the arity-seven comparison, supplemented here with a degree guard. The review covers its pinned claim. It supplies no verdict on these ports or this forward transfer.
* [SYNTH clock](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) supplies exact accepting times. The [SYNTH degree comparison](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/sizes.md#through-a-bound) uses a different minority regime. Only its threshold premises and local comparisons enter the discussion. No additive slack conclusion is used here.

## Formal scope

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, including [irrationality](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Real/Irrational.lean#L133) and [finite maximization](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Finset/Max.lean#L507), checked the following.

* [Defects.lean](Defects.lean) proves the constants, both letter and substitution identities, strict margin equivalence under $`4b\le n`$, the maximum bound from the two projection inequalities and the strict root surplus given the margin estimate.
* [Ancestry.lean](Ancestry.lean) proves slot uniqueness from the label and reverse walk properties, uniqueness of a root and depth given the incoming-edge property, existence of a root reaching no failures under the cardinality inequality, and a bound on the depth of paths from a root in a finite set.
* [Cost.lean](Cost.lean) checks the height, minimum cost, strict growth in time, the bound $`S(t)\le492K(2(t+1))^4`$ and transfer through every unary horizon, including zero. The last theorem assumes graph extraction and realization. The [pinned comparison proof](https://github.com/amcnamara/research-complexity/blob/ec03c2f378501526a9d22c27d0a55b5e2fee0b69/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-quarter/Reverse.lean) also replayed.

All printed statements use at most `propext`, `Classical.choice` and `Quot.sound`. The slot and unique-path statements use no axioms. The capacity proof uses just `propext` and the minimum, strict growth and polynomial estimates use `propext` and `Quot.sound`. The unary formulas, disjointness, geometric interpretation, projection inequalities, machine simulation, logical compilers and setup costs remain hand proofs. The rational and degree-two comparisons are hand proofs.

## Finite controls

* [Selections](masks.py) checked all 177,147 assignments of failed, selected and unselected states in a single expansion, 21,700 further selections and 12 abstract examples with cyclic projections. All signed sums use pairs of integers for the coefficients of $`1,\sqrt2`$. These controls test the incidence assumptions separately from the graph decoder.
* [Local walks](hierarchy.py) passed 31 valid histories, 3,221 label errors and 810 link swaps. The 223 swaps between spare outputs of the parent permutation retained acceptance. The damaged-history mixture crossed the threshold at [1,653 intact copies](hierarchy.md#size-and-margin). The comparisons included 50,001 times starting at zero and 59,392 inclusive queries around boundaries.
* [Pointed graphs](ports.py) tested all 51,032 starts on six shuffled graphs using a restricted alphabet for each machine fixture and its mutation. At $`h=t=1`$, changing one written symbol decreased the count from 2,065 to 1,895 on 14,100 vertices. The isolate and thirteen edge changes used another 9,745 starts. The decoder receives adjacency and the fixture's finite alphabet and machine description. It has no access to the encoder's partition.
* [Nearby tests](controls.py) matched all 72 sets of attainable vote counts across caps, lengths and predicates on 2,163 labelled graphs through six vertices. They include 85,640 rational rank comparisons and 2,020 exact share tests. Excluding the diagonal changes 180 of the 125,750 integer comparisons through size 500.
* The inputs below also replayed, including 57,914 prior rank comparisons, 32 timers, 50,076 starts on the earlier two-permutation fixtures and the sublinear locality and transfer cases. These finite controls exercise selected predicates, histories and public proof interfaces. There is no executable compiler here for arbitrary input sentences.

## Replay from the repository root

Use Python 3.14, the checked-in Lean toolchain and the Mathlib environment above. The paths below use the local package cache in the sibling math workspace.

```sh
set -eo pipefail
x=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t="$x/logic-symmetry-probability"
git diff --exit-code 65c92b2356fd6c203e4bb7815879cd642ee42c06 -- "$x/logic-symmetry-degree"
git diff --exit-code 250059d3371f9b1e327aae5c62c19cde4bdd7d14 -- "$x/logic-symmetry-quarter"
git diff --exit-code ec03c2f378501526a9d22c27d0a55b5e2fee0b69 -- "$x/logic-check-quarter"
git diff --exit-code 19d696ed377e8dfcbc99e6f085cee1feb6da1e44 -- "$x/logic-synth-degree"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$x/logic-synth-orders/trace.md" "$x/logic-synth-orders/rows.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in "$t"/Defects.lean "$t"/Ancestry.lean "$t"/Cost.lean "$x/logic-check-quarter/Reverse.lean"
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$f"
  done
)
for f in masks hierarchy controls ports
do
  python3 -B "$t/$f.py"
done
for f in logic-check-quarter/adverse logic-symmetry-quarter/inspection logic-synth-orders/rows \
  logic-symmetry-degree/histories logic-synth-degree/local logic-synth-degree/transfer logic-symmetry-degree/ports
do
  python3 -B "$x/$f.py"
done
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

**Review decision.** Test the projection inequalities on defective cells whose parent addresses cycle and on graphs with partially matching opposite arms. The key question is whether every passing input still pays for one complete accepting history at its true cost. A failure of disjointness, of the error charge or of strict size growth would reopen this claim. Separate review is needed before crediting the result.
