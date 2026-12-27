# CHECK · Exact half on a graph with one visible point

**Confirmed for the assigned translations.** I checked [logic-symmetry-balance](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/inspection.md#one-bounded-algorithm-across-descriptions) under [symmetry and endpoint](../../../../../../OBLIGATIONS.md) at `2504539b0fd5839747ceb0fd45f75c076a105dd6`. I verified all twelve evidence files and the result record with `git show` against the pin. The verdict concerns existence at positive sizes through a unary bound $N$. The graph is simple, undirected and labelled. Only equality, adjacency and the singleton $F$ naming the first point are available to the two reusable names in $`\theta`$.

| Frozen claim | Verdict | What survives |
|---|---|---|
| Ordered least fixed-point disagreement to exact half | Confirmed | Precisely the sizes $`s+12(t+1)(2t+1)`$ for $`t=2j+3+(j+2)^D`$ at positive disagreement sizes $j$. |
| Exact half to disagreement | Confirmed | The identical graph witnesses both outcomes under two orders at the same size. |
| Uniform bounded inspection | Confirmed | One computable algorithm in either direction, polynomial per fixed description, including writing. Both existential answers are false at zero. |

**Independence.** At the 12:01:46 UTC freeze on 27 December 2026 I proposed testing cancellation between excess and missing starts, then checking the factor, the two names, the shared witness and the inclusive clock. The [review record](../../results/logic-check-balance.json) preserves the exact test and exposure. I had substantial prior exposure from this program, including my [earlier graph review](https://github.com/amcnamara/research-complexity/blob/5617df4790639b56a12ac97a7bdf45f053cc6c05/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-simple/review.md) on distance markers, incidences and bits, my [two-order review](https://github.com/amcnamara/research-complexity/blob/04bc5a11bd82c246c0b99aba36e031b081b86152/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-orders/review.md) on timed histories, the other listed checks and program summaries. I had not deliberately read a proof of this balance claim for this assignment before freezing. The earlier reviews alone leave the half test and its size conversion open.

## Can two errors cancel?

Write $b$ for the number of true first vertices on one graph of positive size $n$. Each vertex can be first. We need $`2b=n`$ on this graph. Take the [unpadded construction](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/stars.md) at $`p=1,Q=2`$. First establish a common partition, since an inequality counting vertices across inconsistent parses would have no force.

For $r$ row bits set $`g=6+r`$ and $`L=g+5`$. Besides the center, count one slot per step on arms of lengths $`3,\ldots,g+2,d,L,L+1`$. Exactly one of $`g+3,g+4`$ as $d$ makes the slot count $`s=1+\sum_\ell\ell`$ even. Role markers are the first steps of six distinct short arms. The remaining $r$ short arms store bits by edges to rows. Every data point has exactly one role marker. Among data points, only the two row-to-column blocks and the three primary-to-partner blocks within families can have edges. The three extra arms have no data attachments. A successful parse checks all required and forbidden edges, nonempty primary roles, and covers the entire graph. Thus it exhibits this shape.

On such a graph, data are at depth two. The two longest arms can be entered from elsewhere only at the center. From outside these arms the distance to the longest tip is the distance to the center plus $`L+1`$, strictly larger than the route via the center to any other vertex. From depth $`i\ge1`$ on the longest arm, the shorter guide tip wins since $`i+L\gt L+1-i`$ and every other off-arm depth is smaller. From the shorter guide the longest tip wins. All distances fit the cap $`2L+1`$. From the longest tip the center is alone at distance $`L+1`$. From the other guide tip it is alone at distance $L$ and there are multiple points at $`L+1`$. The parser therefore chooses the same center. At the listed depths, all at least three, only the intended tip lacks an outward neighbor. Following unique inward steps recovers all slots, roles and bits. An isolate or disconnected duplicate cannot be ignored. If no parse succeeds, $`b=0`$.

These are [unary tests](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/layout.md#pointed-formulas) relative to the actual $F$. Balls use a fixed number of one-neighbor extensions, layers use differences and the last layer is a finite case split. Test uniqueness by existence and by equality of any two points satisfying the unary test. Within the test the other variable can be locally rebound. Even when both endpoints of an edge are inspected, every slot and role predicate separately has only one free name.

Pool the primary roles $`A_0,B_0,C_0`$ into $P$ and their partner roles $`A_1,B_1,C_1`$ into $R$. Restrict the edge relation between these pools to the allowed matching families. A voting primary must pass its local test $J$, have just one partner and be that partner's only primary neighbor. For each voter cross out itself and that partner. The pairs cannot overlap, irrespective of what $J$ tests. Order the structural slots with the center first, then by arm length and depth. A fixed disjunction accepts the first $`s/2`$ of them. Partner starts always fail. Write $z$ for the number of primaries that vote. Consequently

```math
 n-2b=(|P|-z)+(|R|-z).
```

Both terms are nonnegative, including on malformed data. Equality forces every primary to pass and every partner to be used. Uniqueness on both ends makes the entire partner relation a bijection respecting families. Conversely, equality holds if the relation is such a bijection and every primary passes $J$. Omitting privacy would allow two otherwise successful primaries with the same sole partner and a second partner left unused. Their count would still reach half. The proof in [Partners.lean](Partners.lean) checks the cap and this exact equality criterion for an arbitrary relation and local test.

## Reading a trace from equality

Use $`A_0`$ for rows and $`B_0,C_0`$ for the two column sets. In each [incidence block](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md), all rows and columns meet the opposite side. Each row distinguishes itself from every other row by strict containment in one direction. Each column excludes a twin. Sort the rows by inclusion. A column, once introduced, persists. The first row and each subsequent difference introduce at least one column, and two at the same cut would be twins. Every column has a cut. Thus all three primary roles have a common size $`m\ge1`$. The two orders may coincide.

At a primary start the designation is $F$. A neighbor of the start is recognized by $`\exists x\,(F(x)\land E(x,y))`$. Intersect this unary test with a role to test unique partnership or compare a candidate row's column set with the start's. On the later side, a successor candidate must be later and every column it meets must meet every later row. Inside the column test, the quantified later row reuses the candidate's name. On the earlier side, a predecessor must be earlier and contain every column met by some earlier row. Both tests fail on empty sides. The same local rebinding compares columns at column starts. These expansions use two names even after substituting the layout predicates.

A finite transition letter can be read from row bits, rejecting out-of-range codes. For the [general equations](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md#the-two-names-in-an-equation), a quantified occurrence has at most one free name. Store its bit at each row, replicating closed values. At the start check each existential equation by ranging over a candidate row. The start represents the other argument. Inner bits are read at the candidate or start, with equality tested by $F$ for distinct names. Repeated arguments make strict order and successor false. Induction over occurrences simultaneously at every row forces the actual values, since **every** row now passes. Alternatively the direct letter constraints below are unary and pair checks. All bit markers cost a fixed number of structural slots independent of $m$. Conversely a valid labelled trace supplies both cut tables and bits. Add one private partner per primary and the fixed arms, and label the vertices arbitrarily. The cost is exactly $`s+6m`$.

## Forward sizes and cost

For a given $`\chi`$ and positive $j$, guess **one** table per input relation and two permutations of the same carrier. Validate the permutations, evaluate with the two induced orders and test exclusive or. A second guess of the structure would change the question. Fixed arities make table construction and validation polynomial in $j$. A positive fixed point of arity $a$ takes at most $`j^a`$ strict rounds and a final test. Charge each round for enumerating tuples and evaluating the body, recursively including nested iterations. Formula induction gives an effective polynomial bound for this evaluator, including work tapes and initialization.

Apply the [blank timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) directly to this evaluator. Enforce a first mark before stopping. Writing the left delimiter, $j$ marks and the right delimiter in parallel on all required tapes, returning across the marks and staying one tick at the left delimiter costs $`2j+3`$. A timer needs $`j+1`$ incoming signals to reach the other delimiter and one to stay, reverse and signal. The finite simultaneous transition can propagate that signal to the next tape on the same tick. The first final signal takes $`(j+2)^D`$ more ticks. Choose $`D\ge1`$ effectively so even the smallest inputs have enough time. For example a bound $`C(j+2)^k`$ is strictly dominated by taking $`D=k+h`$ with $`h\ge1`$ and $`3^h\gt C`$. Retain early success and halt at the first final signal. Neither infinite guessing nor a zero-length guess accepts. Thus the only accepting times are

```math
 t(j)=2j+3+(j+2)^D
```

for positive disagreement sizes $j$. There is no machine index encoded in $j$.

I checked the [regular scan](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#a-regular-check-before-imposing-equality) with the [direct letters](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders) used in the [pinned argument](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#why-one-fixed-source-suffices). Order one records a front top row, groups interleaving new front cells with old rear cells, then the rear bottom row. Each group aligns both boundaries. A row carries one common instruction or stop tag. The old tag fixes every read, write, head move and state change. Copy symbols away from heads. Unit shifts use neighboring columns, so a finite scan can retain two previous pairs and flush the last check at the right flag. Check the top blank configuration, one origin, unique heads and acceptance only at bottom. Unary transition labels record the scan in order one, with initial and final states at its ends and matching states at each step.

Order two starts front, ends rear, alternates and preserves all comparisons on each side. Hence it zips the two projections by rank. Require equal cells including boundaries and tags at each front-to-rear step, omitting side and scan states. The rear copy of an old row must then be exactly the preceding front row, even with repeated cells. There is one width throughout. Two markers start at the common origin $p$ in zero-based columns and shift outwards one place each step. Each must meet its own border precisely at bottom. Early escape would have required an earlier border visit. At $t$ groups the endpoints are therefore $`p-t=0`$ and $`p+t=2t`$. This recovers a genuine history. Conversely each history fits that rectangle by the unit move bound and supplies both projections and the ordered merge. A scan with zero groups could only encode immediate acceptance, excluded by this timer.

There are no separator points. The transition is stored on the event itself, so there is no order-only coding block or minimum number of columns for bits. Each event costs one row, two columns and three partners. Combining the two implications gives

```math
 m=2(t+1)(2t+1),\qquad
 n(j)=s+6m=s+12(t(j)+1)(2t(j)+1).
```

The linear term makes $`t(j)`$ strictly increasing and the two positive factors then make $`n(j)`$ strictly increasing. The recovered history excludes every size outside the image. Thus for $`N\ge1`$ ask once through $`n(N)`$. No threshold correction is needed.

## Reverse sizes and uniformity

Given arbitrary $`\theta`$, guard the input relation for symmetry and irreflexivity on a nonempty carrier. With a fresh $z$ replace every $`F(u)`$ by $`u=z`$ avoiding capture. The resulting $`H(z)`$ is independent of the auxiliary order. Split the order into subsequences of $H$ and its complement of lengths $u,v$. First, last and next are first-order tests restricted to the corresponding part. Generate a positive binary least fixed point from the first pair and simultaneous successor of an existing pair. In zero-based ranks the stage $k$ relation from empty is exactly

```math
 \{(i,i):0\le i\lt\min(k,u,v)\}.
```

The seed adds rank zero when possible, and each step advances both ranks inside their bounds. The last pair is reached exactly for $`u=v\gt0`$. Require this and $H$ at the first vertex of the whole order. On a balanced graph choose one vertex from each side and put them first in opposite orders, leaving the graph fixed. Otherwise every order fails. This covers failed guards and empty parts. One point cannot balance. On two points either simple graph has a swapping automorphism, so no such sentence distinguishes its starts. On four points a single edge demonstrates the toggle for the sentence testing whether the first point has a neighbor.

Both description maps are effective before the bound is supplied. On positive bounds the reverse map leaves $N$ unchanged. At zero return false directly in either direction. The forward unary output including writing costs polynomial time per $`\chi`$ since $`n(N)=O_\chi((N+2)^{2D})`$. All fixed compilation, constants and description writing are charged. Composition calls the one given deterministic inspector on the compiled description. It never needs that inspector's degree. The computable clock used **inside** the forward translation comes from evaluating the input sentence on explicit ordered structures.

## Scope and comparison

[Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) distinguish a polynomial per sentence from effective bounds and use invariance on all sizes through the supplied size. Complementing disagreement gives the invariance part. Evaluation on one supplied ordered input then suffices when invariant. Conversely their two model checks on one empty-table structure of the bound size test invariance. The present check establishes the graph translation, without deciding whether such a uniform inspector exists.

[Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6 and its construction](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) treat finite satisfiability with exact-half quantification, including several uses under ordinary quantification and additional predicates. Here a single external count ranges over all choices of a singleton on the same graph. Substituting a frozen parameter keeps both reusable names in the body. [Bednarczyk, Kojelis and Szymański, v1, Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=9) use neighboring exchanges to witness failure of invariance. Two different outcomes alone allow one exceptional vertex. Enforcing equal sizes needs the extra guard.

Shared semantic and lexical searches covered exact half, percentage quantification, first points, inspection and the finite injection lemma. Title and citation checks included the [percentage preprint](https://arxiv.org/abs/2106.15250), its proceedings DOI, the endpoint manuscript and [conference record](https://doi.org/10.1007/978-3-642-14162-1_27), and the two-variable preprint. The offline sources include S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 with changes through 25 December 2026 and July 2026 Crossref links. Some vectors were stale, the percentage proceedings DOI lacked a resolved corpus entry and some citation lists were empty. I checked the linked primary texts. Edition coverage and priority remain open.

**Boundary for reassessment.** Use the equivalence under `symmetry` with the `endpoint` clock convention. The missing step is a single inspection algorithm meeting that convention or a proof that none exists. This verdict gives neither. It does not cover numerical counting identities, other fractions, padding, unbounded questions, fixed-language complexity or priority. Any change to the common parse, partnership condition or cost per trace event needs renewed review.

## Verification and replay

[adverse.py](adverse.py) verifies the digests of the pinned layout and partner code before using their predicates. These are finite controls.

* For two fixed rows, two columns per block and one side bit per row, I compared all $`2^{22}`$ free assignments with encodings generated independently by row, column and partner permutations. The zero-step trace fixture requires front before rear in both orders. Factoring the incidence and letter tests from the three partner matrices gives exactly the same $`(2!)^6=64`$ balanced assignments. This exercises the interface below the timer's range.
* The pointed decoder agreed across all starts in 141 graphs with 11,623 readings. These include every positive size through four on the given labels, copies of the graph or individual vertices, swapped column families, changes to role sizes, and a deleted partner replaced by duplicating another. In the latter case the original size was restored but the deficit was four. A prescribed one-step trace used twelve events. All 48 individual letter-bit changes spoiled its checks. This fixture fixes its transition sequence and tests the graph representation.
* With the neighbor sentence, among all 1,099 labelled simple graphs on one through five points, only the six single-edge graphs on four points gave opposite outputs. Empty and malformed inputs were also tested. Simulating simultaneous signals gave the claimed time for all 36 choices $`1\le j\le9`$, $`1\le D\le4`$.
* I replayed the parent's 695,482 order and start-set tests, 24,192 horizon checks, 5,050 small two-role cases and nine unpadded examples. The parent's `Votes.lean` checks arithmetic given block totals. The separate formal work here checks how the totals arise.

[Partners.lean](Partners.lean) uses Mathlib at [c44e0c8](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Fintype/Card.lean#L226). [Ranks.lean](Ranks.lean) uses Std. On Lean 4.19.0, `#print axioms` for `upper`, `sharp`, `atStage`, `lastPair` and `inclusive` reports `propext`, `Classical.choice` and `Quot.sound`. For `sizeStrict` it reports `propext` and `Quot.sound`. The rank lemmas start with ranks in two sequences. The syntax, common graph interpretation, incidence and trace recovery, machine implementation and uniformity arguments are hand proofs. The controls do not compile arbitrary sentences.

Run at repository root with the above Mathlib build in `~/Workspace/math`. The parent checkout should still match the stated pin.

```sh
set -eo pipefail
run=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
p="$run/tickets/logic-symmetry-balance"
q="$run/tickets/logic-check-balance"
git diff --exit-code 2504539b0fd5839747ceb0fd45f75c076a105dd6 -- "$p" "$run/results/logic-symmetry-balance.json"
python3 -B "$q/adverse.py"
python3 -B "$p/inspection.py"
python3 -B - "$p" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
from stars import test_one
from layout import generate, count
print(sum(test_one((a,b)) for a in range(1,4) for b in range(4)))
for bits in range(3):
    for m in range(1,4):
        g, reading = generate(2, bits, m, None)
        assert 2*count(g, 2, bits, 1, False, reading) == len(g)
PY
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for src in "$p/Votes.lean" "$q/Partners.lean" "$q/Ranks.lean"
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$src"
  done
)
node graph/github_math.cjs "$q/review.md" "$p/inspection.md" "$p/stars.md" "$p/result.md"
```
