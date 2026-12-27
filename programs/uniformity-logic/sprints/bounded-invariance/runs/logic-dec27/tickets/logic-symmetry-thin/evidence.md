# Scope and checks for the power threshold

[Result](result.md) · [Word bound](words.md) · [Graph proof](layout.md)

## Nearest comparisons

* [Chen and Flum, Definition 5](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) and [Definition 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) give the model-checking endpoint. The read here is polynomial time per fixed description with a common algorithm. The bounded semantics includes the current size. See also the [ECCC record](https://eccc.weizmann.ac.il/report/2010/008/). The graph translation and unary costs are separate deductions.
* [Kuželka, v3, Theorem 3](https://arxiv.org/pdf/2007.05619v3#page=14) ([journal](https://doi.org/10.1613/jair.1.12320)) gives polynomial weighted model counting in domain size for fixed two-variable sentences with counting quantifiers. Fixed lists of marked starts also fit ordinary two-variable logic by using singleton predicates. The [signed sum](result.md#a-fixed-number-on-each-side) gives a direct positivity test and accounts for the multiplicity of choices of starts. Neither argument supplies a polynomial bound for an increasing number of singleton predicates.
* [Kopczyński and Tan, v4, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) ([journal](https://doi.org/10.1137/130943625)) give effective Presburger spectra for ordinary two-variable logic with counting. See also [Benedikt, Kostylev and Tan, v2, Theorem 9.1](https://arxiv.org/pdf/2006.01193v2#page=52) ([journal](https://doi.org/10.1137/22M1504792)) on ultimately periodic counting. In particular the fixed-list spectra are ultimately periodic, as the simple-graph axioms and named starts use two variables. Take a source true at every positive size in the graph transfer. The external power test now has spectrum exactly $`\{(M+x)^d:x\ge1\}`$. Its consecutive gaps tend to infinity, precluding even an infinite arithmetic progression. A size-preserving translation of all such spectra into those Presburger cases is impossible.
* [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) establish finite satisfiability undecidability with exact half as the global percentage quantifier. They can repeat the test inside formulas and use auxiliary predicates. Here there is a single external comparison over singleton substitutions on an uncoloured graph. Naming the start by equality to a free parameter inside a two-name formula can require a third name. The fixed power is a growing count and its fraction of the domain tends to zero. Undecidability without a bound alone would leave the uniform bounded question open.

Searches included local program and historical results, academic references, citing papers and the Lean library. Topics included spectra, marked vertices, signed counting, percentages and other generalized quantifiers, graph symmetry and natural powers. Historical results were lexical with stale vectors. The partial academic collection covered S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and Crossref links from July 2026. Preprint and publication identifiers sometimes gave different or unresolved records. The locators above specify the versions used. Priority remains open.

## Pinned inputs

* [Quarter construction](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/layout.md) and [its reserve argument](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/Products.lean) provide binary roles, distance recovery, matched cuts and an elementary way to reserve distinct representatives. This proof uses one family and counts all word positions including structural vertices. The voting positions have a fixed suffix. At higher ranks, extending all parents alone would allow one child to serve several incompatible parents.
* [Private partners](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/stars.md) and the [ordered-pair count](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#the-ordered-pair-comparison) supply the two local comparisons. The new count for a fixed list uses ordered disjoint true and false marks. [Incidence orders](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md) and [truth tests](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md) justify the relative successor and quantifier checks once every group is certified.
* [Timer and trace](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md) and [direct letters and interpreter](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md) supply two genuine orders with successors. The local unary fields represent the finite scan without the multiplicative factor for coding colours by permutations. The [prior order review](https://github.com/amcnamara/research-complexity/blob/04bc5a11bd82c246c0b99aba36e031b081b86152/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-orders/review.md) covers its own earlier statement only. The present graph compiler and inspector reduction still require independent review.

## Reproduction

From the repository root, with the repository Lean toolchain and Python 3.10 or later, run

```sh
set -e
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t=$d/logic-symmetry-thin
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/Words.lean")
for file in powers graphs inspection flips
do
  python3 -B "$t/$file.py"
done
node graph/github_math.cjs "$t"/*.md

git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$d/logic-synth-orders"
git diff --exit-code b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6 -- "$d/logic-symmetry-support"
git diff --exit-code b5914b18711a853d4f231497f9ed9d8000cf1228 -- "$d/logic-symmetry-simple"
git diff --exit-code 2504539b0fd5839747ceb0fd45f75c076a105dd6 -- "$d/logic-symmetry-balance"
git diff --exit-code 250059d3371f9b1e327aae5c62c19cde4bdd7d14 -- "$d/logic-symmetry-quarter"
python3 -B "$d/logic-synth-orders/rows.py"
python3 -B "$d/logic-symmetry-support/timing.py"
python3 -B "$d/logic-symmetry-simple/incidence.py"
python3 -B "$d/logic-symmetry-simple/transfer.py"
python3 -B "$d/logic-symmetry-balance/stars.py"
python3 -B "$d/logic-symmetry-quarter/products.py"
```

[Words.lean](Words.lean) was checked in Lean 4.19 with the standard library. The formal argument takes seed, extension, copying and single-valued reading hypotheses, and distinct addresses for voters. It derives coverage by rank induction, obtains both population bounds, proves the exact integer cutoff and excludes unused vertices. The axiom reports for `number`, `distinct`, `expansion` and `cutoff` use at most `propext` and `Quot.sound`. The combined `audit` also uses `Classical.choice`. The graph formulas supplying those hypotheses, reconstruction and multiplicity, the trace transfer and algorithmic reductions are hand arguments.

* [Population arithmetic](powers.py) tested 501,500 pairs through $`n=1000`$ against the exact square-root ceiling and 121,191 cases at and between consecutive squares. It checked 196,110 population variants for $`2\le d\le13`$ and 234 exponent perturbations.
* [Pointed graphs](graphs.py) tested all 28,297 starts across 56 shuffled labelled examples. For $`d=2,3,4`$ with two truth bits, the respective $M$ values are $`9,5,4`$, the structural counts are $`81,125,256`$ and the numbers of positive-rank roles are $`19,91,369`$. The controls cover every $`1\le a\lt d`$ there, equal and reversed orders, repeated group letters, a forged successor bit with one failed row, extra vertices, damaged cuts, shared partners, a damaged arm and incorrect parent or coordinate edges. Cloning an ineligible full tuple leaves the true count unchanged but raises the threshold. Cloning an eligible two-coordinate tuple for $`a=2`$ loses the existing vote as well.
* [Edge changes and extensions](flips.py) tested all 7,260 single-edge toggles on a passing 121-point graph. Of these, 7,076 gave zero true starts, 49 gave nine and 135 gave ten. The cutoff is eleven. Of 69,904 matrices linking four possible prefixes to one through four children at a fixed new letter, 53,108 covered all prefixes. Only the 24 bijections could also copy all retained coordinates.
* [Rank and clock checks](inspection.py) tested 65,100 choices of powers, start sets and orders through seven vertices, using all permutations through six for the square root and cyclic shifts otherwise. There were 208,896 checks at and between exact images and through inclusive bounds. For the sentence that a first point has a neighbor and $`k=1,2,3`$, direct enumeration on all 33,867 labelled graphs of sizes one through six matched the signed formula below when $`n\ge2k`$, and zero otherwise. Force the $k$ negative starts to be isolates and exclude isolation on the positive list.

```math
 (n)_{2k}\sum_{j=0}^k(-1)^j\binom kj\,2^{\binom{n-k-j}{2}} .
```

The pinned controls passed too, including 17 indexed histories, 10,490 paired field corruptions, 48 timers, 74,954 incidence matrices, 432 direct three-row encodings and 66,066 matched order tables. The graph scripts implement specialized checks with cached designations. They are finite controls and do not parse arbitrary input formulas.

**Next decision.** For the square-root question, a distinct restriction worth testing is a fixed bound on graph degree. The structural markers here have unbounded degree, as do the column cuts. With bounded degree the fixed diameter required by this parser would impose a fixed size bound. The present simulation therefore cannot settle that restriction.
