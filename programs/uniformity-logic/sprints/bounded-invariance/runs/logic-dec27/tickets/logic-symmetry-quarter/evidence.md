# Evidence and scope of the quarter construction

## Comparison

The conclusion concerns the [bounded problem and its quantifiers](result.md). Its two transfers are deductions requiring separate review.

* [Chen and Flum, Definition 5](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) and [Definition 6, equation (4), Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) supply the published endpoint. The author copy distinguishes a common algorithm polynomial for each fixed sentence from an effective assignment of degrees. [Proposition 12](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=8) gives an implication about existence of an effectively bounded logic. The current translations do not need a degree supplied by an inspector. See also the [ECCC report](https://eccc.weizmann.ac.il/report/2010/008/) and [conference record](https://doi.org/10.1007/978-3-642-14162-1_27).
* [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6, p. 36:8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) ([preprint](https://arxiv.org/abs/2106.15250)) give undecidability of finite satisfiability with only exact half as the permitted global percentage quantifier in two-variable logic. The constructions on pp. 36:7–8 use several such tests, some inside quantifiers, and auxiliary symbols. Here a graph has one external comparison over singleton substitutions. Treating the singleton as equality to an extra frozen parameter would leave two further names inside its scope. The comparison is a lower bound on a **pair** probability with an irrational boundary on the fraction of successful points. The bounded unary resource question needs its own clock.
* [Kopczyński and Tan, v4, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) ([journal](https://doi.org/10.1137/130943625)) give effective Presburger spectra for two-variable logic with counting. A fixed-size count of witnesses in that syntax is different from the external evaluation here. For example take the source true at every positive size in [the graph transfer](layout.md). The positive spectrum of the quarter test is then the infinite set of $`N(y)`$ with unbounded consecutive gaps. This set is not semilinear, since an infinite semilinear subset of the natural numbers contains an infinite arithmetic progression. This explains why even a spectrum-preserving application of the ordinary two-variable result would fail.
* The [previous comparison](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/evidence.md#prior-results-and-scope) discusses model-counting results and the distinction from order invariance. The strongest direct obstacle here is the [positive remainder](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#two-ways-to-recover-this-count) even when all computation rows are unpaired. That reduction takes an integer quotient after counting. A positive answer to an existence test could be entirely due to that remainder.

The searches covered the program, historical, paper and library collections using cardinality, global percentages, products, spectra, the order inspector, first-point balance and square inequalities. The historical index was stale with lexical matches only. The partial academic index had S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and Crossref links from July 2026. Checked the title, reference and citing indexes under preprint and publication identifiers, including the two local records for Chen and Flum. Some entries were unresolved or had empty lists, including missing coverage for the percentage paper's proceedings identifier. Primary locators refer to the versions linked above. This is not a complete revision or priority search. Priority remains open.

## Inputs used from the repository

* [Simple incidence orders](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md) and [two-name equations](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md), `b5914b18711a853d4f231497f9ed9d8000cf1228`. Here each column is paired to its own row, with its cut checked at that star. One extra order fixes the ranks of the auxiliary family.
* [Private partners and distance recovery](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/stars.md) and [earlier bounded consequence](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/inspection.md), `2504539b0fd5839747ceb0fd45f75c076a105dd6`. Here the parser uses binary role codes, two adjustable lengths and both square and cross products. Exact quarter support needs a quadratic size map with a single spare vertex in the inequality. The structural budget $`28M^2-1`$ accounts for $`16M^2`$ from the constant part of the cross term as well as $`12M^2`$ from the two squares.
* [Deterministic trace and timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md), `1c40eff9c4cafd828760b547b0fee358d5b69715`, with the [direct transition letters](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders), `b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6`. The [prior order review](https://github.com/amcnamara/research-complexity/blob/04bc5a11bd82c246c0b99aba36e031b081b86152/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-orders/review.md) concerns the earlier assignment, including the exact history map in its own representation. The current sentence uses unary event letters inside the order source. The graph encoding and bounded equivalence here are outside that review.

## Reproduce from the repository root

```sh
set -e
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t=$d/logic-symmetry-quarter
for file in arithmetic products graphs inspection
do
  python3 -B "$t/$file.py"
done
for file in Quarter Products
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/$file.lean")
done
node graph/github_math.cjs "$t"/*.md

git diff --exit-code 2504539b0fd5839747ceb0fd45f75c076a105dd6 -- "$d/logic-symmetry-balance"
git diff --exit-code b5914b18711a853d4f231497f9ed9d8000cf1228 -- "$d/logic-symmetry-simple"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$d/logic-synth-orders"
git diff --exit-code b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6 -- "$d/logic-symmetry-support"
python3 -B "$d/logic-synth-orders/rows.py"
python3 -B "$d/logic-symmetry-support/timing.py"
python3 -B "$d/logic-symmetry-simple/incidence.py"
python3 -B "$d/logic-symmetry-balance/stars.py"
```

* [Integer thresholds](arithmetic.py) matched 458,990 quarter cases and 685,400 across 70 further comparison settings. Tests include zero or missing cross terms, one extra vertex, large excess, 120 Pell neighbors and 50 square-radicand boundary exceptions. In the generalization, the initial minus-one offset would have admitted unit excess on the weak square boundary. The corrected offset is zero exactly there.
* [Incidence tests](products.py) checked 336,551 square tables, 578,492 cross tables with endpoint and privacy flags, and 66,066 matched order matrices. For a two-by-two square two products can cover all four pairs if each sees one distinct left endpoint and both right endpoints. This demonstrates the need for the right-side ownership test in that proof.
* [Pointed graphs](graphs.py) checked 19,534 starts on 30 labelled graphs with $`M=2`$. A one-bit source requires its flag at each row. The controls cover shuffled labels, equal and reversed orders, neighboring wrong values of $x$, a single failed row bit, vertex clones, a shared partner, a damaged tip, invalid role attachments, broken cuts and a duplicated square vertex. The last preserves $b$ but fails the probability test. These are specialized checks of the formulas, with caching of repeated designations.
* [Clock and rank tests](inspection.py) checked 57,914 order and start-set combinations including all orders through six points, then all cyclic shifts through nine. Another 92,160 comparisons covered exact and inclusive horizons at and between image sizes. The pinned controls also passed, including 17 indexed examples, 10,490 consistent paired field mutations, 48 timer settings, 74,954 old incidence matrices and the earlier star checks.

## Formal boundary

Lean 4.19.0 with `Std` checked [Quarter](Quarter.lean) and [Products](Products.lean). The printed declarations `noTie` and `uniqueNear` report `propext` and `Quot.sound`. The declarations `audit`, `existsNear`, `counted`, `square` and `cross` additionally report `Classical.choice`. The direct theorem `counted` uses the actual quarter slot counts. It derives zero excess, full cross coverage and the integer interval exactly from the probability test under those counts. The product theorems derive the square lower bound and uniqueness at equality, and the cross upper bound, from the stated finite-list incidence hypotheses.

The interpretation of those hypotheses by two-name formulas, the common parse, the source truth equations, canonical labels, the general rational extension and the full inspector translations remain hand proofs. The controls do not generate a sentence for an arbitrary input machine. **Independent review is open.** The first review should attack whether a malformed graph with just one failed local test can avoid both kinds of defect, and check the exact exclusion of all intermediate sizes.

A distinct further question is whether an exact transfer from arbitrary two-order sources at quarter can have linear size in the source cardinality. The present argument pays for a full square on each family. No lower bound on other encodings follows.
