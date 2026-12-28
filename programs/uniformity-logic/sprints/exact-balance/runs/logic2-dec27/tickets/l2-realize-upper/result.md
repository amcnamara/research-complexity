# Balance from a number of named balls linear in the side length

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · candidate · hand proofs and selected Lean lemmas

**Yes for existence.** For each fixed blank machine under the [one-isolate square compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md), at size $`n=2cs^2`$ take
```math
  R=10c(W+5),\qquad C=200(R+W+5),\qquad k=\min(n,Cs).
```
Here $c$ counts off-tail positions per cell and $W$ is the compiler's maximum rule walk length. The level-$`k`$ test below, allowing the inventory to be chosen, is equivalent to the existence of one graph balancing at that size. Both constants are effective. No cut, corner, order, coordinate or cell name is supplied. Moreover, with an inventory already specified, feasibility forces that vector into the convex hull of actual balanced inventories at the same size.

| Goal for feasible data | Guarantee |
|---|---|
| Some balanced graph with the prescribed winners | Yes at the displayed level |
| A distribution of balanced graphs with the supplied histogram in expectation | Yes at the same level |
| One graph attaining that exact integer histogram | Can fail through $`\Omega(n)`$ levels |
| One global distribution giving all the supplied laws | Can fail through $`\Omega(n)`$ levels even with an attainable histogram |

The last two failures hold on **every sufficiently large accepted side** of any such machine, with constants depending on the compiler. Both survive fixing a corner name and even its whole named answer. Full level $n$ suffices for all four goals.

## Exact hypotheses

Use the [named-ball representation](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#a-graph-marginal-question-without-grid-coordinates) with the [inventory strengthening](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md#exact-claim). On even $`n\ge6`$ the observations are actual named induced closed radius-$`R`$ balls in simple undirected subcubic graphs on $`[n]`$. Keep edges between boundary vertices. Give one law per set of up to $k$ names, consistent on restrictions. Each positive tuple must have a simultaneous graph extension as observed balls. Name one is the sole isolate and the first $`n/2`$ names win, enforced at the observed centres by the compiler tests with the fixed global guard. The extension need only realize the observations. With $`T_x`$ the unlabelled rooted type and $`h_T`$ fixed nonnegative integers require
```math
 \sum_x\Pr[T_x=T\mid A]=h_T
```
for every positive answer tuple $A$ at up to $`k-1`$ names, including the empty tuple. The sum includes observed centres. No other moments are assumed.

Even without a promise of square size one may put $`s=\max(1,\lfloor\sqrt{n/(2c)}\rfloor)`$ in the budget. Feasibility forces $`n=2cs^2`$. This result is for the stated compiler and inventory test. There is no claim about all sentences or tests omitting the conditional counts.

## Proof and adverse cases

1. [Short returns](returns.md) converts the inventory into exact root mass $`s^2`$ and a unique corner at square size. At a root hold two axes up to length $s$ in both directions. Compare with one target's backward path at a time. Without a short relation, $`(s+1)^2`$ incidences must fit into $`s^2`$ root mass. This comparison tests all matches at the same target together and permits repeated names.
2. A relation with a missing mark defines a translation-invariant event. The sign equations then exclude both marks on it. On a skew return freeze its vertical multiplier word and sum over roots on that event. The terminal horizontal shift disappears by inverse-edge transport. Positivity would force a nonempty product of doublings and divisions by three to equal one. On the same unmarked event a pure horizontal period is excluded by a finite set of row sums. For a marked period one extra predecessor row in the sign count forces the other mark within range.
3. [Saturation and gluing](square.md) conditions on one positive corner answer. Every root now reaches that corner at some pair of distances smaller than $s$. Each pair carries at most unit mass, by comparison to an inverse word. Equality at every pair forces the entire side, including the two wrap rules. This rules out a smaller apparent square plus unresolved mass elsewhere.
4. The chain rule gives adaptive traversals their proper marginals, since a branch fixes its own requests. Read enlarged cyclic bands keeping boundary rows. Glue only **letters** on the recovered coordinate grid, and rebuild and label genuine graphs. Double counting the observed owner, slot and coordinate gives the claimed histogram in expectation. No joint distribution on all visited names was used.
5. [Writing markers by legal changes of carries](markers.md) forces an even count of certain rooted types in any realization of the allowed support. [Four gap patterns](separation.md) make the response of every individual type integral under fractional bit counts while forcing that one sum to be odd. A separate exchange of winning names preserves an actual histogram and obstructs coupling the laws.

The earlier [integer inventory examples](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md) were on rejected sizes at lower levels. The present separations at larger levels require no false computation. Vacuous satisfaction from a nonexistent local extension is excluded even there, since every positive tuple extends to a balanced graph.

## The two fixed tests

* The [two-mode control](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#a-single-fixed-table) accepts sides $`3N+6`$ for $`N\ge1`$. The existence implication rejects in particular sides $`3N+5`$ at the displayed level. The stronger goals fail on the large accepted sides even with the good all-zero run held fixed.
* For the [physical universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) use the [joint timer ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger). There are $`2j+3`$ setup transitions, $`(j+2)^d`$ timer transitions for the fixed exponent $d$, and a zero-cost stop. Feasibility forces
```math
 s=2j+4+(j+2)^d
```
and a genuine accepting scan history for the word after the leading one of the numeral of $j$. An invalid frame or a word without a legal inner acceptance by the deadline cannot supply it. All instructions, including skips, scans holding a record bit, scratch erasures, waits and timer relays, are part of the glued letters. The proof uses the actual outer machine and never assigns a single tick to a simulated step. For unbounded accepted sides take the valid inner header with one state, one tape, three symbols and zero rows, empty word, and growing unary suffix. It accepts initially under the [specified grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Use the resulting genuine outer histories for both separations.

The historical [compiler review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) concern premises. Neither reviews the present transfer. The earlier upper estimate for the universal clock with **supplied coordinates** requires access to the specified locations. Charging for the observations that locate these cells leaves that sharper estimate open here. The optimal order for existence with conditional integer inventories is left open. There is no inference that the earlier integer lower bound for its direct control automatically transfers to the two-mode table.

## Relation to previous methods

* [Aldous and Lyons, Definition 2.1](https://arxiv.org/pdf/math/0603062#page=10) formulate mass transport on rooted networks. We double count finite named observations, with a separate bounded joint experiment for each pair. The multiplier method is from [Kari, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) and [Siefken, Proposition 3](https://arxiv.org/pdf/1410.1572#page=5). Here even the tilted return within a bounded path experiment must be excluded.
* [Wainwright and Jordan, Theorem 1](https://people.eecs.berkeley.edu/~jordan/papers/671.pdf#page=8) give the bounded treewidth comparison. Only after reconstructing coordinates can we apply the overlapping-row argument. [Raghavendra and Tan, PDF p. 10](https://arxiv.org/pdf/1110.1064#page=10) already impose global cardinalities after local conditioning. The [fractional count proof](separation.md#a-fractional-count) uses the classical knapsack idea and records the specific comparisons. We use ordinary consistent probabilities only.
* [Sullivant, Theorem 1.2](https://arxiv.org/pdf/0906.1784#page=2) characterizes normality for binary graphical margins. Here the data are unlabelled neighbourhood counts on one graph with separate conditional laws at named centres. Our exclusion uses a congruence even for the lattice generated by supported balanced histograms. It makes no claim of nonnormality relative to that lattice.

The comparison used scoped records, the shared history and literature indexes, semantic and title searches on local consistency, treewidth, mass transport, the multiplier tiling, fractional knapsack and marginal semigroups. Sampled references and citations by preprint and publication identifiers have incomplete coverage. In particular the local title or publication lookups for the treewidth paper and the publication aliases of [Siefken](https://doi.org/10.1017/etds.2015.118), [Raghavendra and Tan](https://doi.org/10.1137/1.9781611973099.33) and [Sullivant](https://doi.org/10.1007/s10463-010-0296-3) missed. Primary texts were checked separately. The history index was stale. The local research sources included the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 updated through December 25. Priority remains open.

## Verification and remaining gaps

[Names.lean](Names.lean) proves the movement identity from the shared pair masses, the short-return inequality from endpoint and target bounds, per-name saturation, the sign and carry cancellations and exclusion of a nonempty shifted multiplier period. The counts work over ordered fields. The multiplier conclusion uses characteristic zero. It extends the [integer row calculation](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ClosedRows.lean) to sums that may be nonintegral. [Sites.lean](Sites.lean) checks lift inequalities, anchor spacing, parity for a stack from its toggle sequence, integrality and the odd statistic from the four responses, the conditional count identity, and exactness under any finite global coupling from the empty and singleton identities.

The passage from observations to these hypotheses, all geometric and adaptive comparisons, band gluing, marker placement and identification of the four responses are **hand proofs**. First review the comparison at a fixed target under the retained axes, horizontal invariance of the fixed multiplier word, and whether a centre affected by one activation can see two changes of gap or a first-column bit. Independent verification is pending.

The bound counts simultaneously requested names. Even enumerating the possible sets of that size directly would involve $`\binom{n}{k}`$ choices. No polynomial unary decision algorithm or necessary cost for an arbitrary decider follows. The next question for the size problem is whether one can enforce the needed consequences without specifying all those named laws.

Replay with Lean 4.19.0 build `6caaee842e94`, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper
node graph/github_math.cjs "$D"/*.md
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for file in Names.lean Sites.lean
  do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$D/$file" || exit
  done
)
node --test graph/test_markdown_math.cjs
```
