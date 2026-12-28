# Comparing rows suffices for the universal scans

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · candidate · hand proof with two Lean files

**Yes.** Give just the total preorder of the queried checked roots, with the joint tests below, in place of the [previous numerical row readings](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/result.md). For the same fixed physical machine and compiler, put
```math
 j\ge1,\qquad s=S(j)=2j+4+(j+2)^d,\qquad n=2cs^2 .
```
For an effective constant $C$, consistency through $`\min(n,C(j+1))`$ names implies the existence of one balanced simple graph of maximum degree three at size $n$. Conversely any such graph supplies point laws at every level for a suitable inventory. This gives equivalence when the inventory may be chosen. With an inventory supplied, the forward conclusion concerns existence at the size and leaves attainment of that particular inventory open.

The crucial saving is that we only pay for a time reading at a bounded number of rows simultaneously. We can keep all the nondeterministic decisions we need by their order, at one name per decision. A [mixture of two actual accepting graphs](controls.md) shows that a root's expected rank really can change after further conditioning.

## Exact test

Use [the named model](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md#exact-hypotheses) and [the fixed full scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). At level $k$, specify a joint probability law for each set of at most $k$ names from $`[n]`$. The answers give their named induced closed balls of radius $`R=10c(W+5)`$ with the original rule walk bound $W$. Keep every edge between boundary vertices. Name one is the sole isolate, and the first $`n/2`$ names are exactly the winners as tested at the queried centres. Each positive tuple must extend simultaneously as balls to a simple subcubic graph on $`[n]`$. The extension need only reproduce the observed balls.

Include a joint total preorder of the queried checked cell roots. Enforce restriction consistency of the entire answer, including the comparisons.

* Flag $Y$ is the first row. Flagged roots tie and strictly precede all unflagged roots. Horizontal neighbours tie.
* Every observed vertical step increases strictly, leaving no observed class strictly between, unless its destination has $Y$. A step into $Y$ starts at a maximum.
* Tied sources of two vertical steps have tied successors. Strict comparisons are preserved when neither step wraps. Require the inverse conditions too.

No ranks, global order, list of roots or navigation are supplied. For unannotated, unlabelled rooted types $T$ use nonnegative integers $`h_T`$. Require
```math
 \sum_T h_T=n,\qquad
 \sum_{x=1}^n\Pr[T_x=T\mid E]=h_T
```
for every positive answer $E$ on at most $`k-1`$ names. Condition on the comparisons too, include observed names in the sum, and allow the empty conditioning.

## Proof

1. [Count a row by cancelling at a cut](cuts.md). For a fixed observed root, subtract the weak prefix at a vertical source from the weak prefix at its target. The difference is entry to $Y$ minus a tie of the source to that root. Conditional transport gives one first-column representative in the tied row. The sign rules and double counting then give $s$ cells in conditional mass per tied row. The arrival rule gives one head per tape there. A violation closed under taking predecessors and impossible at the first row is excluded by summing up to a retained violation. This replaces induction on a supplied rank.
2. [Read the timer](time.md). Follow the first column through the first $`j+2`$ source rows. If End has not occurred, a clipped position on each timer charges at least $`j+3`$ incoming signals per relay after summation, which costs too many rows. Otherwise write $g$ for the observed guess. A single horizontal prefix sees the digits of the base-$`g+2`$ timer. Order induction forces the projected actions, including the entire hold. The resulting index advances by one except at the wrap. Summing forces $`S(g)=s`$, so $`g=j`$. Any pair of measured indices agrees with the given order.
3. [Share the time reading within one row](rows.md). A whole tuple in a conditional stack count ties to one measured representative. Transfer a tuple across a tick using only two such readings. This gives the [previous physical tape induction](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md), preserving the conditioning. In particular distant revisits use [ordered nonblank counts](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md), without numerical columns.
4. [Retain an ordered list of decisions](decisions.md). Suppose $`j+1`$ distinct first-column choice sites could be seen together. Read just the last one's time, and minimize that time over supported witnesses. The first $j$ then exhaust all decisions strictly before it. Any extra one there would produce a witness with an earlier measured endpoint. Using an exhaustive list, induction forces exactly the listed actions in chronological order. Thus even a genuine prefix would encounter a further decision, contradicting the machine's bound. Now a longest list, of size at most $j$, is exhaustive for the whole run. It yields an accepting history of exactly $`s-1`$ transitions.

The [one-isolate square compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) builds the required graph from this history. In the other direction take its actual time order in any balanced graph, assigning names to respect the winner and isolate convention. The compiler gives one square with a unique corner. The actual order restricted to queried roots satisfies every comparison, including the wrap and inverse steps. Restrictions of this one named graph with its true counts meet the test.

## Effective level

For $`s\ge64`$ take
```math
 t_*=\lceil\log_2(j+2)\rceil,\qquad
 m=\lceil(j+1)/t_*\rceil,\qquad L=2\lceil\log_2(6s+1)\rceil .
```
Beyond the [effective marker threshold](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#an-effective-cutoff) for the [actual space bound](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#a-bound-on-actual-markers), use $`m\ge2`$. The [total budget](rows.md#cost-check) is
```math
 10^6\big(j+3+(m+20)(L+1)\big).
```
Since $`t_*\le j+1`$, $`m+20\le21(j+1)/t_*`$ and $`L\le2(5+dt_*)`$, start with $`C=10^6(2+21(11+2d))`$. Raise it to cover $`\lceil n/(j+1)\rceil`$ over the finite initial range excluded by the tests. Whenever the level reaches $n$, a positive full outcome and its graph extension already give balance.

At the level of tests, forgetting numerical row values but keeping their comparisons sends any feasible family in [the preceding model](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/result.md#data-and-quantifiers) to a feasible family here. Every conditional count after forgetting is a mixture of identical counts. This direction preserves earlier examples at smaller levels. The present proof extracts one history without constructing numerical labels for every original tuple.

This is an observation bound for the specified physical scans. It gives no running-time bound for deciding the unary spectrum. [The earlier false positives](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/result.md) without the preorder used two different vertical orders. Their fixed extra cycle fails here even on triples. [The two frame controls](controls.md) separate that failure from false rank assumptions.

## Prior work and coverage

* [Dantchev, Ghani and Martin, section 4, equations (1)–(4) and Theorem 9](https://arxiv.org/pdf/1911.00403v1#page=9) give a low Sherali–Adams rank for the least number principle with equality. They require an exact witness sum for predecessors on a fixed domain. Here the order is on locally identified roots, ties are permitted, and the alleged bad set may be defined by auxiliary paths. We use a particular inverse move to cancel across a retained comparison and obtain the tied masses as well. The least-element contradiction itself has substantial precedent.
* [Karlin, Mathieu and Nguyen, Theorem 13 and (5)](https://arxiv.org/pdf/1007.1283v1#page=7) decompose a Lasserre solution under vanishing of moments with too many entries from a subset. Here we have no positive semidefinite hypothesis. We derive a support bound on observed choices from the bound for actual computations. Only one exhaustive conditioning is needed. No decomposition of all the laws is obtained.
* The [earlier source comparisons](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/result.md#prior-work-and-verification-boundary) cover the inventory equations, arithmetic strips and word moments reused here. I also searched the program, history and academic indexes and checked primary statements under ordering and least number principles, local distributions, bounded cardinality and sparse conditioning. I sampled available references and citing records by preprint and publication identifiers, including [LATIN](https://doi.org/10.1007/978-3-030-61792-9_27) and [publication](https://doi.org/10.1007/978-3-642-20807-2_24). The first publication identifier missed locally, and the indexed preprint reference lists were empty. Coverage includes the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 updated through December 25. The history index was stale. Priority and edition coverage remain open.

**Status and next check.** This is an owner argument. The [compiler review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) concern earlier premises. The row-number proof used here and the present transfer require independent review. First test the observable projection through a delayed End, then challenge the least-endpoint argument when a retained name can have several supported times. A third test is to add a nearer nonblank inside a conditioned marker tuple while keeping the time reference shared.

[OrderCut.lean](OrderCut.lean) checks four weighted cancellation and timer implications. [Decisions.lean](Decisions.lean) checks the ordered-list induction, exhaustion at the cut and the least-endpoint exclusion from their stated local hypotheses. The seven declarations print only `propext`, `Classical.choice` and `Quot.sound`. The interpretation in the graph laws and machine, and the remaining steps, are hand proofs. Replay from the checkout using Lean 4.19.0 build `6caaee842e94` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order
node graph/github_math.cjs "$D"/*.md
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for src in OrderCut Decisions; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$D/$src.lean" || exit
  done
)
```
