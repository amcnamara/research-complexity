# ORDER handback on simultaneous degree and cost

**Candidate answer.** For every positive $n$ the entire Boolean cube of independent $n$ by $n$ matrices admits a single partition into
```math
M_n=(n-1)\binom{2n}{n}+2
```
legal products at maximum degree $3n-2$. All coefficients are $+1$. The products fix an all-one row, an all-zero column or one of the two alternating two-by-two patterns, with extra literals of either polarity. Sum their indicators pointwise. The list is fixed before the input, with no extensions, slack, promise, sampling or error. Since the products are nonempty and disjoint, merging preserves every term.

| Resource | This list over the integers or reals | Optimum in order of growth under degree cap $3n-2$ |
|---|---|---|
| Total absolute coefficient sum | $`M_n`$ | $`2^{\Theta(n)}`$ |
| Support | $`M_n`$ | $`2^{\Theta(n)}`$ |
| Maximum degree | $3n-2$ | Exactly $3n-2$ |

The same degree lower bound holds for arbitrary real coefficients with no cost cap. The exponential lower bounds here use the [reviewed matching test](../ge-check-fifteen/review.md) at `4715b6c06a007799cd3e000b13932157c4961b6e`. Its [source (12)](../ge-order-rectangles/matching.md) is identical at its pin `427c3b6714f62c72dacd44e6f152653f9920966c` and the assignment baseline `5a2aeca486130796e2b1f137203e01d8fac027d5`. They apply even with no degree or precision cap. For example at $`n\ge160`$ put $`m=\lfloor n/160\rfloor`$ for a mass lower bound $`2^m`$ and support lower bound $`32^m`$. That review's degree assertion was $2n-1$. It did not cover the sharper degree or the present construction. No exact minimum mass, minimum support or optimal exponential base is claimed.

## Proof and review order

1. [Partition and price, (1)–(4)](proof.md) at `96902b28d5d8d06231f20b8dfd878c721840291c`. Each comparison deletes the loser from two fixed queues. When one queue empties, scan the root's missing comparisons backwards through the record. The first failed comparison certifies a four-cycle by (2). Check especially the last run of wins, unqueried vertices on the surviving side, and the first divergence of any two leaves. The literal encoding costs $`O(nM_n\log(n+1))`$ bits with polynomial generation overhead per term. The optional formal complement conversion charges another $`M_n-1`$ unit multiples. For $`a,b\ge2`$ the same method on the rectangle gives degree $`a+b+\max(a,b)-2`$ with the count in (4).
2. [Lower contrast, (10)–(11)](contrast.md) at `12d06029a8b742afed3039fd75b90b930d2a3ca0`. On nested matrices the row score equals the indicator of having an all-one row. Turn on whole rows by switches and then turn off an arbitrary subset of one row. The difference summed over choices of that row is $-n$, while the original one is $-1$. A nonzero discrepancy requires a term touching every row and specifying every cell of two rows, giving $3n-2$. At the cap the mass of such terms is at least $n-1$ on each side. Compare the averaging argument in [the degree section](proof.md#why-this-degree-is-necessary), extending [the earlier (19)](../ge-order-rectangles/degree.md) at the assignment baseline.
3. [Stronger source priority, (5)–(9)](priority.md) at `7d06bd346e71f38dcc100a6db1dab2d7efda5818`. Count each merged product specifying a full source once even if it certifies a rectangle too. Require their total to equal one whenever there are one through $k$ sources. For $`0\le k\le n-2`$ the signed degree is exactly $3n-2+k(n-1)$ with exponentially many terms of unit magnitude. For $`n\ge3`$ even priority at multiplicity one forces any nonnegative list to degree $`n^2`$ and mass and support at least $`n^n`$, attained up to a constant factor simultaneously. Inspect the alternate literal expansion in (8). Merely changing output labels cannot change the score. This separation requires the additional rule.

I authored the earlier separate constructions and knew the tournament transfers. My first concern was factorial growth from resolving ties and expanding arbitrary forest multipliers. A new list based on deletion avoids the expensive step of computing the OR of all row sources as the row score on every input. The [first-zero construction](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333` has the smaller upper estimate $`O(n^4 2^n)`$ at degree up to $`n^2`$. The earlier minimum-degree construction bounded binary size by $`2^{O(n\log n)}`$ and mass by $`2^{O(n^5)}`$. The new existence result makes no claim that either old list has a particular cost after merging. Nor does it supply a general procedure to reduce the degree of a given list.

## Verification coverage

* [Joint.lean](Joint.lean) at `32dd394f423b71042f88261521dccb261b253601` proves `Joint.joint` for every $`n\gt0`$. It gives one fixed list summing to one on every Boolean matrix. Each product is satisfiable and legal and has length at most $3n-2$. There are at most $`2^{3n-2}`$ unit occurrences. The proof closes any missing shortcut of a recorded three-step walk and discards inconsistent products. The hand construction uses the backwards scan, which gives the sharper exact count.
* [Lower.lean](Lower.lean) proves `Lower.forced` and `Lower.lower` for $`n\ge2`$ and arbitrary signed real weights, from total equality and the masks' legality. For $n=1$ every legal cube fixes the one cell. [Priority.lean](Priority.lean) proves `Priority.positiveBounds` for arbitrary positive weights on a finite support, using only total equality and the unique-row condition. All 14 axiom reports use `propext`, `Classical.choice` and `Quot.sound`.
* The files use separate encodings. In the upper proof a comparison is a cross-edge between Boolean-tagged vertices with labels in `Fin n`. A row win prescribes one and a column win zero. Consistency lets one collect the distinct comparisons as a mask, preserving products and weakly decreasing length. The lower proof uses such masks with truth values specified on the chosen cells. The positive control uses separate sets of ones and zeros. This identification, the exact counts, the sharper top-layer mass bound, the rectangular extension, the signed tradeoff and the nonnegative upper are hand arguments. The reviewed exponential lower is a separate input.
* [joint.py](joint.py) constructs the static lists and checks legality, sizes, degrees and volume. Exhaustive truth tables for 34 sizes include the following squares. The last column counts inputs on which the base partition takes a rectangle when a source exists. The additional size checks include 90,092 legal distinct terms at side eight. A volume check alone does not establish disjointness.

| Side | Terms | Maximum degree | Ordered inputs | Rectangle with source |
|---|---|---|---|---|
| 1 | 2 | 1 | 2 | 0 |
| 2 | 8 | 4 | 14 | 0 |
| 3 | 42 | 7 | 230 | 10 |
| 4 | 212 | 10 | 6,902 | 1,918 |

[priority.py](priority.py) independently recomputes the score from the merged masks after expanding (8) and (9) on the same base lists. Through side four it checks every assignment for every threshold and for the positive construction. On side four the signed lists for $k=0,1,2$ have respectively 212, 404 and 464 terms at degrees 10, 13 and 16. Full positive priority uses 612 terms at degree 16. At $k=1$ the score differs from full priority on exactly 34 matrices, all with two sources.

Replay from the repository root with Python 3.14.0, Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-joint
python3 -B "$d/joint.py"
python3 -B "$d/priority.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  for f in Joint Lower Priority; do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## External comparisons and open questions

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 30, §4 question 2 and Appendix C Theorem 32, give the weakening and coefficient conventions and a $`2^n-n`$ unit construction for the tournament principle. Every pair of distinct vertices has a comparison in their tournament. Independent bipartite cells lack those comparisons and can have several sources. The present list directly uses matrix violations.
* [Filmus, Hirsch, Riazanov, Smal and Vinyals, v2, August 2024, Theorem 4.7](https://arxiv.org/pdf/2302.06241v2#page=23) give the standard conversion to a Hitting refutation by taking the leaves of a decision tree. [Proposition 4.32](https://arxiv.org/pdf/2302.06241v2#page=29) compares Nullstellensatz degree to Hitting width. On the CNF forbidding these matrix violations, (1) is such a Hitting refutation. Conversely, taking the falsifying cubes of a Hitting refutation gives an exact unit partition. Thus in this model the minimum Hitting width and minimum deterministic search depth both equal $3n-2$ as well. The specific deletion and completion costs and the converse on arbitrary signed masks are the points to review.
* [Lau, Ravi and Singh, 2011, Proposition 12.2.1](https://www2.isye.gatech.edu/~msingh94/book/book.pdf#page=186) give the bipartite tournament cycle shortcut. Our reconstruction needs all four edges already recorded at the first failure, as in (2). [Knuth, §§7–8 and 17](https://cs.stanford.edu/~knuth/papers/poly-Bernoulli.pdf#page=12) describes the lonesum or permuted Ferrers inputs and the two possible source sides. We use them for lower bounds and require the constructed identity on all inputs.

I checked the program and historical indexes for the same matrix model, decision trees and bipartite tournaments, and searched public sources for source or cycle search, alternating rectangles, saddle points, Hitting and subcube partitions. The program search used vectors and the historical search used text because its vectors were stale. I checked citations and references in the academic index. S2AG returned two citations and 66 references for the Hitting preprint and one and 27 for the tournament preprint. Neither conference DOI resolved there. Crossref returned one citing item for the Hitting preprint. The ICALP DOI had two citing items in the OpenAlex lookup. The index includes a limited S2AG CS snapshot dated November 10, 2026, July 2026 Crossref links to arXiv and arXiv metadata through December 25, 2026. Coverage of other editions and recent work is incomplete. Attribution of the specific tradeoffs remains open.

**Next decision.** Independently test the backwards scan and the degree contrast, then the stronger priority rule with merged masks. A separate transfer question is whether at optimal degree on $a$ by $b$ rectangles one can keep $`2^{O(a)}`$ times a polynomial in $b$ for $`2\le a\le b`$. The binomial count here can exceed this on very unbalanced rectangles, and the first-zero bound can use degree $ab$. The square result does not settle that tradeoff or the general unary simulation question.
