# A lower bound linear in the side length for the universal scans

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · candidate · counterexample with two Lean checks

**No.** Fix the [actual select-or-skip layout](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), with its exponent $d$, and the [named induced-ball model](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md#exact-hypotheses) with the conditional integer inventory. Write
```math
 S(j)=2j+4+(j+2)^d,\qquad s=S(j),\qquad n=2cs^2 .
```
There is an effective $`\eta\gt0`$, depending only on this fixed compiler and machine, such that **every sufficiently large scheduled side** admits the required laws through $`\lfloor\eta s\rfloor`$ simultaneous names. In particular this holds on every sufficiently large rejected scheduled side. No constant $C$ makes $`\min(n,C(j+1))`$ sufficient for existence. The laws can even fix a particular corner and its full named ball.

For an explicit rejection take a two-state inner table with one tape, three symbols and no transitions. It is stuck in its nonaccepting initial state. Use empty data and arbitrarily long unary suffixes, with the leading one of the guess numeral and all framing as in [CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). These valid frames give arbitrarily large rejected guesses $j$. Every actual balanced graph would yield an accepting physical history of $`s-1`$ transitions by the [one-isolate square theorem](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). By the [exact joint timer ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) and strict increase of $S$, its guess would have to be $j$. This is impossible.

Together with the previous [linear upper candidate](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/square.md), this gives order $`\Theta(s)=\Theta(\sqrt n)`$ for the first infeasible level on each sufficiently large rejected schedule, subject to review of both arguments. The negative answer here does not depend on the previous upper proof.

## What the observations enforce

For every set of at most $k$ names in $`[n]`$ give a joint law of their **named** induced closed balls at the original $`R=10c(W+5)`$. No extra labels, paths or coordinates are in an answer. Keep all edges between boundary vertices. Require agreement on restriction and simultaneous extendibility of each positive observed tuple to a simple subcubic graph on the same names. Name one is the sole isolate. Exactly the first $`n/2`$ names pass the fixed singleton ballot tests at their observed centres.

Use nonnegative integers $`h_T`$ for the unlabelled rooted ball types, summing to $n$, satisfying
```math
 \sum_{v=1}^{n}\Pr[T_v=T\mid A]=h_T
```
for every type and every positive tuple $A$ on up to $`k-1`$ names, including the empty tuple and counting the observed names in the sum. The graph extensions must realize the observed balls. They need not realize that inventory or the unobserved ballots. This is precisely the [conditional inventory test](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md#exact-claim).

The obstruction is already to **existence of some balanced graph** at the size. On rejected sides even an unlabelled realization of this histogram would balance, since it contains exactly one isolate, the nonadjacency guard follows from the nonisolated count and degree bound, and the ballot is then a function of the rooted type. Its weighted sum is $`n/2`$ by the empty conditioning. This is separate from the [earlier unattainable inventories at accepted sizes](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/separation.md).

## How the wrong guess survives

1. [Schedules and carries](sizes.md). At the given large $j$ choose a smaller accepted guess $g$, using the same universal interpreter. Its side $`t=S(g)`$ satisfies $`s/16^d\le t\le s/2`$. Make the difference $`H=s-t`$ divisible by the factorial of the physical state count and choose it so the rotation by $`\log_6 2`$ is close to returning after $H$ steps. Adjusting the slopes by less than one unit of accumulated error across the width gives **exactly legal** period-$`H`$ digit and carry fields. The multiplication table is unchanged.
2. [Two orders](layouts.md). Insert $H$ rows in the long wait. In the first and last columns use the true $t$-cycle and a separate $H$-cycle with no heads. In the middle use one $s$-cycle through the inserted rows. The machine has no heads in those middle columns during the entire history. A closed walk in the control states supplies the inserted instruction tags, with long identical windows at the two joins. In two wide overlaps all short words of complete letters agree between the two orders.
3. [Named laws](laws.md). Within each overlap randomize row packets independently in each column. A tuple of $k$ centres uses at most $`k(2R+1)`$ columns in its queried intervals. Each connected group can choose one valid order throughout. The law is independent of this choice, even for overlaps of named balls, by counting all required and forbidden row coincidences. The change of order can be placed outside the tested intervals, where it can break commutation. The extensions are genuine graphs.
4. [Conditional counts](laws.md#the-conditional-integer-inventory). For the conditioning event and one target column at a time, use a single choice of orders for **all** individual additional queries in that column. The column's type counts are deterministic and identical for permissible choices. Sum the conditional equalities over columns. A single global choice satisfying every query is never asserted.

For $Q$ physical states put $`N=Q\cdot Q!+1`$. The proof uses
```math
 b=\left\lfloor\frac{t}{1000(N+1)}\right\rfloor,\qquad
 k=\left\lfloor\frac{b}{2R+1}\right\rfloor,\qquad
 \eta=\frac{1}{16^d\,1000(N+1)(2R+1)} .
```
By composition of integer floors we have $`k\ge\lfloor\eta s\rfloor`$. This eventually exceeds any fixed multiple of $`j+1`$.

In fact following the named first column for $`g+2`$ source rows reveals the shorter guess through its End transition. This costs $`O(j)`$ requests. The first column can have all its names fixed, yet one cannot transport that order of its rows across the overlap within this budget. A deterministic adaptive experiment of length at most $k$ reads the law on each realized transcript by the chain rule. The candidate laws already meet those comparisons. In contrast the [upper estimate with supplied cell coordinates](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#upper-bound-by-conditioning-on-the-end-of-the-guess) starts with the single common time order of the whole square.

## What the first attempted upper proof rules out

[Horizontal propagation](strip.md) shows that a short vertical record of row-constant fields at any root must occur at a first column, provided the record and a logarithmic strip fit with the specified slack. In particular no locally detectable invariant class avoiding corners can have positive mass. This eliminates the simple proposal to add an isolated, detectable region with no cuts. It does not identify a unique full row order from the short records. Across the two overlaps our construction deliberately agrees on such records. The two orders differ in the long returns.

## Evidence and priority

The [compiler check](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [CLOCK layout check](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) concern premises. The [older lower bound](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md) used hard internal histories for particular rejected schedules at a smaller power of size. Here even a deterministic rejecting frame works. No changes to the interpreter, the timer exponent, the ballot or the inventory conditioning are needed.

* [Spinoza and West, arXiv v1, Theorem 1.7](https://arxiv.org/pdf/1609.00284#page=3), compare [the journal article](https://doi.org/10.1002/jgt.22409), give equal induced decks for unions of sufficiently long ordinary cycles of equal total order. The relevant records here have directed offsets, whole row colours, named overlaps and separate permutations of the names per column.
* [Curticapean, Dell and Marx, arXiv v1, equation (2)](https://arxiv.org/pdf/1705.01595#page=6) describe the inversion that passes from homomorphisms to injective counts. The step of excluding unwanted coincidences is standard. We prove the bounded displacement calculation on which the counts rely.
* [Kari, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) and [Siefken, arXiv v2, Proposition 3](https://arxiv.org/pdf/1410.1572#page=5) are the multiplier comparisons. [Weyl's theorem](https://doi.org/10.1007/BF01475864) and the [standard differencing argument](https://terrytao.wordpress.com/2010/03/28/254b-notes-1-equidistribution-of-polynomial-sequences-in-torii/) supply the context for choosing the schedule. The uniform shifted-interval estimate and adjustment of the finite carry range are derived in the size proof.

The comparison used the scoped and historical indexes, semantic and title searches on tilings, phases, cycle decks, counting connected patterns and equidistribution, primary statements and sampled forward and backward links. Publication aliases and preprint identifiers were searched separately. The local preprint link lookup for Spinoza and West missed the citation record found under the journal DOI. The publication lookups for Weyl and Siefken had no identifier match there. The history index was stale. The local sources included the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 updated through December 25. Priority remains open. The proposed contribution is transferring the change of vertical order through the fixed scans, prescribed physical size and exact conditional counts.

## Checks and remaining obligations

[Words.lean](Words.lean) proves `exactRecord` for arbitrary finite sets of position variables with prescribed colours, unit shifts, required equalities and excluded equalities. Give each offset of each request a variable, hence at most $`k(2R+1)\le b`$ variables. Enforce successive offsets by unit shifts. Then the assignment of all positions is equivalent to choosing the starting rows. The Lean version uses pointwise word agreement at each base, as holds here, and injectivity on offsets from $`-b`$ through $b$. It derives displacements by paths within the finite constraint graph, proves a bijection for positive constraints and excludes forbidden equalities by induction.

[Rows.lean](Rows.lean) verifies the four floor corrections from the small signed error, legal digits, exact difference equation, divisibility of the extra walk length and the final column sum from the separate conditional laws. The clock choice and analytic estimates, the actual inscription of tags and signs, the pointwise word comparison at the joins, the sampling of packets and the geometric interpretation of the formulas are hand arguments. The auxiliary strip lemma is by hand. There is no implementation of acceptance search.

First review the cells on the headless cycle at $X$, the two exchanged vertical edges in each intersection, and the conditional probability of a name already exposed inside another answer. A variant in which the test continues to use distant tape positions after answer storage would require a new space check. This result concerns simultaneous local observations. It gives no lower bound for an unrestricted unary decider and does not settle the complexity-class question.

Replay with Lean 4.19.0 build `6caaee842e94` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans
node graph/github_math.cjs "$D"/*.md
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for file in Words.lean Rows.lean
  do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$D/$file" || exit
  done
)
node --test graph/test_markdown_math.cjs
```
