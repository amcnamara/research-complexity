# CHECK of named balls at the universal scan schedules

**Confirmed for the specified physical implementation.** The [pinned argument](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/result.md) passes all three tests. The resource here counts centres queried simultaneously.

| Implication | Verdict |
| --- | --- |
| Scheduled size implies feasibility through a positive constant times the side | Yes, at every sufficiently large scheduled side, independently of the word's answer. This includes one integral type vector preserved after every required conditioning. |
| Feasibility with a designated corner | Yes, a corner name and its entire named answer can be fixed in the construction at each such size. |
| Consequence for a fixed multiple of the guess | No fixed $C$ makes $`\min(n,C(j+1))`$ simultaneous centres sufficient for balance. Valid stuck frames alone give arbitrarily large counterexamples. |

The graph in an extension of one tuple must realize all its balls at once, with the sole isolate at name one and the correct votes at the observed names. Requiring the other votes or the supplied full histogram in that extension would change the result. The proof does not bound the time of an arbitrary size algorithm.

## Scope and independence

I froze the adverse test and disclosure at 03:19:13 UTC on 28 December 2026, pinned at 03:19:47 UTC and checked the SHA-256 digests of the eight paths at `d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42` using `git show`. The reused CHECK session had just reviewed the named-ball upper claim. I had seen the compiler, the CLOCK and physical scan conventions, related assignments and a search fragment mentioning packet assignments and centre constraints. I cannot rule out incidental exposure. I did not recall checking this construction.

I tried to use the corner to follow the guess, compare axial returns and impose all columns' counts at once. The critical issue was whether joint probabilities change when a new observation connects two formerly separate regions. My independent [reversible placement proof](seam.md) compares even the **named** tuple on the same vertices, without using the parent's counting by excluded coincidences.

Use $`S(j)=2j+4+(j+2)^d`$, $`s=S(j)`$, $`n=2cs^2`$ and $`R=10c(W+5)`$. Here $c$ counts off-tail vertices and $W$ bounds the rule walks including single steps. The implementation is the [select-or-skip layout](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) with the [joint ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) and the [one-isolate square](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). The growth comparisons for schedules use $`d\ge2`$. The head-position estimate below uses the stronger fact that this particular layout sets $`d=6+C_0`$ with $`C_0\ge1`$ and holds after storing an answer. A bare spectrum equality for another implementation would not establish the local construction.

## Uniform choice of a shorter side

The implemented [grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) allows a fixed table $e$ consisting of the unary counts one, one, three and zero with no rows. The initial state is accepting. With $`P(z)=1^{|z|}0z`$, the numerals $`1P(e)P(x)`$ for all $`l`$-bit words $x$ give $`2^l`$ consecutive accepting guesses with empty timing suffix. They have common length $`2|e|+2l+3`$. Choose this length two or three less than the bit length of $j$. Then $l$ tends to infinity and every resulting guess $g$ lies strictly between $`j/16`$ and $`j/2`$.

Let $Q$ be the physical control state count, $`B=Q!`$ and $`N=QB+1`$. Restrict the interval to the residue of $j$ modulo $B$. Its remaining length in steps of $B$ still tends to infinity. Every such $g$ gives $`t=S(g)`$ and $`H=s-t`$ with $`B\mid H`$. The lower size bound follows separately on both summands from $`g+2\gt(j+2)/16`$. The ratio $`S(j/2)/S(j)`$ tends to $`2^{-d}\lt1/2`$. Thus eventually

```math
 s/16^d\le t\le s/2,\qquad t\le H,\qquad s\le2H .
```

**Moving intervals.** A separate limit for each choice of lower coefficients would need justification. Here is an independent compactness argument. Write $`\theta=\log_6 2`$. This is irrational since no positive powers of two and six coincide. For the progression $`g_0+Bz`$ the phase $`(s-S(g_0+Bz))\theta`$ has fixed leading coefficient $`-B^d\theta`$. Regard the remaining $d$ coefficients modulo one as a point of the compact torus. For each fixed point, [Weyl's polynomial theorem, Corollary 6](https://terrytao.wordpress.com/2010/03/28/254b-notes-1-equidistribution-of-polynomial-sequences-in-torii/) gives some nonnegative integer $z$ with phase strictly within $`1/1000`$ of an integer. This same $z$ works on an open neighbourhood. A finite subcover gives a common finite upper bound on the required index. The growing progression therefore works for **every** sufficiently large $j$.

I also checked the self-contained [differencing proof](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/sizes.md). For each fixed nonzero Fourier frequency, every off-diagonal pair of distinct shifts gives a fixed irrational leading coefficient one degree lower. The diagonal proportion is the reciprocal of the number of shifts. Taking the length limit first gives uniform decay. The normalized squared geometric sum has constant Fourier coefficient one and can be made less than one half outside the target arc. Thus the direct proof obtains the same hit. No rate is needed in the formula for the level.

## Exact digits and control tags

Let $r$ be the nearest integer to $`H\theta`$, set $`z_y=\{yr/H\}`$, $`\alpha_y=6^{z_y}`$ and $`\delta=(r/H-\theta)\log 6`$. Use the doubling pair $`(2,1)`$ when $`z_y+r/H\lt1`$ and the division pair $`(1,3)`$ otherwise. Then $`q_y\alpha_{y+1}=p_y\alpha_y e^\delta`$, including the case of an exact wrap. For $`0\le i\le s`$ the signed discrepancy $`e=i(p_y\alpha_y-q_y\alpha_{y+1})`$ keeps a weak sign across a row and

```math
 |e|\le 2H\cdot12\cdot 2|\delta|\lt96/1000\lt1 .
```

At each column boundary form $`C=p_y\lfloor i\alpha_y\rfloor-q_y\lfloor i\alpha_{y+1}\rfloor`$. The bound $`e-p_y\lt C\lt e+q_y`$ permits a common translation on the entire row. For nonpositive error add one at a doubling, for positive error subtract one at a division, and otherwise keep the values. The resulting carries are in $`[-1,2]`$. Neighbouring columns share the translated carry, and differences cancel the translation. The floor increments lie in $`[1,6]`$. Neither wrap makes a false equality because the horizontal cut enters column zero and vertical targets outside the row cut are congruent to the ordinary successor modulo $H$. Thus all required [finite multiplier equations](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit) are exact.

Put $`b=\lfloor t/(1000(N+1))\rfloor`$. The accepted guess $g$ supplies $t$ rows including its stop. On any of its tapes the furthest visited position is bounded by $`2g+3+C_0(g+2)^6+1`$. The timers stay between zero and $`g+1`$. The test becomes stationary after storage and the final relay ends the physical computation, including the last tick in the time count. Thus the bound is $`o(t)`$ and eventually below $b$. It also puts the entire middle third within the wait. This uses the actual setup, active test, hold and relay costs.

At the $N$ sampled indices starting at $`\lfloor t/3\rfloor`$ with spacing $`10b`$, the span is less than $`t/100`$. Two indices $`u\lt v`$ share both state and residue modulo $B$. For $`a=u+5b`$ the tags from $a$ to just before $v$, followed by the tags from $u$ to just before $a$, form a closed control walk. A repeated state among the first $`Q+1`$ states at $u$ permits a loop of length $`p\le Q`$. Since $p$ divides $B$ and $B$ divides both $H$ and $`v-u`$, repeating it can give the exact length $H$. This is away from the first and last $b$ tags since $`b\gt Q+2`$ and $`v-a\ge5b`$. All tags are genuine indexed joint instructions. The walk is used only on cells with no heads.

## Local tests at the changed rows

Use the [array](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/layouts.md) with $H$ extra rows inserted before $a$. In all columns keep the usual horizontal successor, the two zero-index cut flags, and the sign of column minus row. Whole follows the ordinary vertical order of the $s$ rows. Split exchanges the targets at rows $`a-1,a+H-1`$.

**Split near column zero and at the far end.** On the component of length $t$ both sides of the bypass are the actual adjacent configurations at times $`a-1,a`$. It includes the real blank start and last stop. All newly available columns beyond the visited region are blank. In the other vertical cycle the tag list closes, there are no heads, all scanned-cell implications have false antecedents, all incoming bits are zero and every symbol is copied. The point at column zero on this cycle bears $X$ but never $Y$. Mandatory initialization is conditional on $Y$. In the specified check a forbidden move out of the tape is tested at its head. No test requires an actual head somewhere in an unmarked row. This resolves the potential first-column failure. Both exchanged edges see negative signs on columns below $`8b`$ and positive signs from $`s-8b`$ on.

**Whole in the interior.** From column $`4b`$ through $`s-4b-1`$ there is no head or possible incoming head from an adjacent column. The inserted walk begins and ends at the correct physical state. Control therefore matches throughout the two joins. At row zero initialization away from $X$ requires no heads. Only the genuine final row has a stop. All vertical sign comparisons are ordinary square comparisons.

**The overlaps.** In each of the intervals $`[4b,8b-1]`$ and $`[s-8b,s-4b-1]`$, rows $`a+i`$ and $`a+H+i`$ agree for $`-b\le i\lt b`$. For negative offsets use the suffix of the closed walk, for the other offsets its prefix. The tapes are blank without heads, the entire joint tags coincide, there is no row cut here, signs agree and the digit and carry fields have period $H$. Thus a short walk crossing an exchanged join reads identical letters, even backwards. Both vertical cycle lengths exceed $`2b+1`$.

At a change of order between columns the permutations need not commute. On a constant-order region the horizontal equal-row joins and the common vertical permutation do commute, including inverse diamonds. The construction places all observed tests inside just such regions.

## Consistency, extension and all conditional counts

The [parent's packet proof](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/laws.md) is sound. For $l$ starting rows, equality between two specified offsets gives a signed shift of at most $`2R`$. Within a connected group of $u$ starts each tree displacement is at most $`2R(u-1)`$ and each additional colour offset costs at most $R$. Any extra edge tests a closed displacement of magnitude at most $`2Ru\le b`$. Nonzero displacement cannot close in either order. Thus the numbers of assignments with required equalities agree, and exclusion of every unwanted equality gives exactly the same complete overlap patterns. This includes coincidences forced by repeated requests.

For a fixed pattern with $v$ distinct positions in a column of uniform packets, fixing consistent packets there leaves $`(s-v)!`$ of $`s!`$ permutations. The probability already includes the centre constraints. Inconsistent assignments have weight zero. Independent column choices multiply. Summing over starting rows counts each placement once. Conditioning a second time on the centre locations would change the calculation.

The [independent proof](seam.md) instead exchanges corresponding packets in a prefix common to the two windows. The chosen prefix length avoids the two new joins for every requested centre and is unchanged by the swap itself. Thus the two placement spaces are paired reversibly. This verifies the joint law even for a ball revealing a rare name whose centre is queried later. It preserves all edges between boundary vertices. On restriction, inherited choices still work and a component that could switch has the same law under both choices.

For extension, use $s$ packets per column, a single shortened corner, and name one as the isolate. Assign all other names of the first half to tails and the other half to off-tail slots. This gives $`2cs^2-1`$ nonisolated vertices. For each positive tuple one entire assignment of column orders and packet bijections realizes its displayed balls. The [port checks](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#exact-neighborhood-checks) require reciprocal joins, present even outside the tested regions. The [one-isolate modification](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test) makes every observed tail position eligible. Its starting rule is satisfied because its whole scope is inside a common-order region. Off-tail slots cannot win by disjointness. The isolate and nonadjacency guards hold in every extension.

One target column costs at most $`2R+1`$ additional columns irrespective of which **one** of its names is queried. After up to $`k-1`$ requests, a single order choice for this enlarged union serves all those one-name extensions. Its column histogram is deterministic under packet renaming. [Summing first within each column](seam.md#restrictions-and-the-conditional-histogram) gives the same nonnegative integer vector under every positive conditioning, with the observed names included. Add the isolate once for total $n$. Column choices for this calculation can differ. Fixing all choices simultaneously for all columns would impose an extra condition.

All packets outside the two overlap regions can be fixed. The corner and every column within $R$ cyclic steps of its column are in the fixed Split region eventually. Thus the actual corner hub and its entire named answer are fixed, without any additional predicates. Following this column can disclose the smaller guess. It cannot impose a single vertical order on all columns within the tested budget.

## Effective level and rejection

Composition of integer floors gives

```math
 k=\left\lfloor\frac b{2R+1}\right\rfloor
  =\left\lfloor\frac{t}{1000(N+1)(2R+1)}\right\rfloor
  \ge\lfloor\eta s\rfloor,\qquad
 \eta=\frac1{16^d\,1000(N+1)(2R+1)} .
```

The parameters are fixed by the implementation. The laws at this level restrict to any smaller one with the required conditional counts. Since $`s/(j+1)\to\infty`$ and $`k\le n`$, eventually this covers any fixed multiple of $`j+1`$, with integer rounding immaterial.

For an independent rejected sequence take $`y=1^l`$ for positive $l$. It cannot even finish the first unary length field. For a valid frame take the two-state, single-tape, three-symbol, zero-row table, empty data and arbitrarily long unary suffix. The initial state is nonaccepting, and no row can attain the last state even with an arbitrarily late deadline. The shorter schedule uses an initial acceptance. The two frames test the inclusive deadline without relying on any ambiguous transition at the last tick. Both rejected families have unbounded guesses $j$. By the assumed exact image they have no balanced graph at the given size. This proves the claimed failure for every fixed $C$.

Only the lower bound is at issue here. The [earlier upper result](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/review.md) uses a much larger multiple of the side. The construction here needs neither that bound nor the auxiliary [logarithmic strip argument](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md), on which I give no separate verdict.

## Evidence and scope limits

I replayed [Words.lean](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/Words.lean) and [Rows.lean](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/Rows.lean). The two word theorems assume pointwise agreement and injectivity on short offsets. The layout supplies these hypotheses. The five row theorems cover the floor bounds, translated differences, divisibility and conditional summation given separate finite spaces. They do not verify that the physical layouts supply those spaces.

The independent [Seam.lean](Seam.lean) and [Balls.lean](Balls.lean) checks cover the reversible change, the induced-ball implication under the stated edge conditions and equality of finite sums. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked all fourteen printed declarations with trust zero and warnings as errors. `induced` uses no axioms, `padding` and `preserveOffset` use `propext` and `Quot.sound`, and the others also use `Classical.choice`.

[arithmetic.py](arithmetic.py) certifies the real-floor examples using integer powers and rational brackets for every prefix. The periods are arithmetic controls at width $`2H`$, independent of the schedule selection. Both signs of the discrepancy are represented.

| Period | Numerator | Digit equations | Raw carry range | Raw carries outside the allowed range | Corrected range |
| --- | --- | --- | --- | --- | --- |
| 791 | 306 | 1,251,362 | $`[-1,3]`$ | 646 | $`[-1,2]`$ |
| 928 | 359 | 1,722,368 | $`[-2,2]`$ | 1,972 | $`[-1,2]`$ |

The controls also checked nine synthetic tag traces and 144 end columns plus a failing middle-column test. [seam.py](seam.py) checked 2,048,383 triples and 178,992 named induced-ball comparisons on a reduced subcubic example. The [test limits](seam.md#checks-and-limits) matter. The schedule argument, actual machine and compiler readings, probability interpretation and eventual constants are hand deductions. No search for accepting histories was implemented.

## Prior comparisons and remaining decision

[Spinoza and West, v1, Theorem 1.7](https://arxiv.org/pdf/1609.00284v1#page=3) compare ordinary induced decks of maximum-degree-two graphs under component-size conditions. [Curticapean, Dell and Marx, v1, equation (2)](https://arxiv.org/pdf/1705.01595v1#page=6) relate injective and unrestricted counts by inversion. Neither comparison supplies the labelled packet law of the same simultaneously queried vertices. The reversible argument above also avoids computing such counts. [Siefken, v2, Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=5) treats row means for multiplier tilings. The finite-width cyclic inscription here needs exact bounded carries at both changed joins. The [earlier inventory construction](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md) used particular rejected schedules at smaller levels.

I searched the program and semantic indexes for named balls, packets and reconstruction of cycles, and sampled both directions of the academic links for the arXiv records and [Spinoza and West's publication](https://doi.org/10.1002/jgt.22409) and [Curticapean, Dell and Marx's publication](https://doi.org/10.1145/3055399.3055502). The offline snapshots included S2AG CS v2 dated 10 November 2026 with citing years since 2020, arXiv 316 through 25 December and Crossref links of July 2026. The local and DOI vectors were stale. The first preprint missed citation links found by DOI, and outgoing reference coverage was incomplete. I checked the primary statements separately. Priority remains open.

**Decision.** Retain the linear-in-side lower bound in the named model for this implementation. Identifying the guess or fixing the corner does not recover the common time order. An additional observation model would have to defeat the reversible change across both overlaps. The simultaneous-centre result leaves the complexity of deciding the size alone open.

## Replay

```sh
set -eo pipefail
rev=d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans
python3 -B "$here/seam.py"
python3 -B "$here/arithmetic.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for part in Words Rows; do
    git show "$rev:$src/$part.lean" | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
  done
  for part in Seam Balls; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$part.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
