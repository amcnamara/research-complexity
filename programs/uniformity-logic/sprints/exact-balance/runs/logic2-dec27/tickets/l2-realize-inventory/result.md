# Exact integer inventories can survive every fixed level

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · candidate · structural proof with limited Lean checks

**Yes for both machines.** In the [named-ball model at the pinned revision](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md), one can give a single integer inventory on a rejected size that survives all the prescribed conditionings, even at levels growing as a positive power of size. The inventory is itself impossible to realize by a graph. For the universal result the **physical** machine is the fixed full-scan layout already specified there. Only its input changes, using a new fixed described table in the same grammar.

## Exact claim

At positive size $n$ the variables are the induced closed radius-$`R`$ balls at the names in $`[n]`$, with actual vertex names retained, including all edges within the boundary. The fixed radius is the one in the named-ball statement for the respective machine. At every set of at most $k$ names we give one law on complete observations. These laws agree under restriction. Every positive joint outcome extends simultaneously to a simple subcubic graph on those names and the remaining names. The extension need only realize the observed balls. Every law uses the same winning names, namely the first $`n/2`$, including name one as sole isolate. The singleton votes are enforced at every observed name.

Forgetting vertex names gives unlabelled rooted types $`T_v`$. There are nonnegative integers $`h_T`$ with

```math
\sum_T h_T=n,\qquad
\sum_{v=1}^n\Pr[T_v=T\mid A]=h_T
```

for every positive joint outcome $A$ on up to $`k-1`$ names, with all probabilities read from those same laws. The equality holds also for the empty observation and for events that group outcomes at a given set of names. It uses the terms of the observed vertices too. The inventory stays fixed as one varies both the conditioning and the level below the stated bound.

Use the original [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md), with $`n=2cs^2`$ and a single square of side $s$. Let $B$ be the constant bit dependence bound per full ball in [the construction](episodes.md#graph-blocks-and-actual-unlabelled-counts), computed separately for each outer machine. Both rows give **rejected** sizes. The last column gives the order of a level through which the strengthened test passes.

| Fixed outer machine | Times used | Level achieved |
|---|---|---|
| Direct control $`P^+`$, which accepts exactly odd positive transition counts | All sufficiently large even $H$, side $`H+1`$ | $`\Theta(n^{1/(2(3B+2))})`$ |
| [The unary universal scan layout](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), timer exponent $d$ | One fixed described table $P$, empty input, all sufficiently long unary deadline fields, inner moves $`H=2^a`$, side $`2j_a+4+(j_a+2)^d`$ | $`\Theta(n^{1/(2d(3B+2))})`$ |

These are sufficient levels for the examples. The optimal exponents are open. For a fixed requested $k$, [boundedly many active copies](controls.md#a-bounded-number-of-active-copies-for-each-fixed-level) suffice, at most $`O((1+k)^{2B})`$ independently of the side. They occur at different times within one computation. The construction never takes a union of separate squares.

**Why this answers the realization question.** The inventory counts the isolated type once. Every graph realizing it would have that isolate and at least five nonisolates, so the sentence's guard asking for two nonadjacent nonisolates would hold. With these global facts the ballot at each centre is a function $`b(T)`$ of its unlabelled ball, by the [bounded port tests](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#a-graph-marginal-question-without-grid-coordinates). Already at the empty observation the named votes give

```math
\sum_T b(T)h_T=\sum_{v=1}^n\Pr[b(T_v)=1]=n/2.
```

Thus any such graph would balance, contradicting the exact [all-size converse](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) at the rejected time. Demanding that a graph extension itself realize the entire inventory would change the local question.

## Proof and failure tests

1. [Controls](controls.md) identify a first-write type union with expectation one half in the previous direct argument. In a specified instance of the old universal argument, revealing one bit changes a held-buffer count by the number of holding rows. Neither [the fixed Presburger result](https://github.com/amcnamara/research-complexity/blob/a2156cbd64a4e30f4641fcef277c51c51894c85f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-relax/result.md) nor the marginal result alone gives this joint invariant.
2. [The counting lemma](balance.md) records a vector for each possible active interval. It counts every unlabelled type separately for each small set of controlling edge bits and each allowed pattern. A sunflower in a fibre of equal vector sums provides disjoint groups of intervals with exactly equal totals. Different groups use translations of the same underlying parity laws. For each dependence set the sum over translations is an integer constant on its support. This pointwise equality survives arbitrary conditioning, using a different available joint law for each dependence set.
3. [The machine and placement proof](episodes.md) fits those groups into one history. A real test is necessary to reach acceptance, but cannot actually succeed. Dummy tests duplicate its duration and head paths. Rewind, erasure and common waiting states isolate the active intervals. Counting actual balls includes absolute digit fields, signs, cuts, successful tails, the unique corner, and the entire physical instruction on every column of a row.

**Scope and next check.** The vulnerable implication is independence of the active block's type functions from decisions at other intervals. Check the old-state erasure at entry, the times of complete buffer scans, and a tail ball reaching a change of interval. A different simulator that keeps a history log needs its own proof. The [earlier compiler review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [CLOCK review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) concern premises. This argument and the previous physical marginal construction await independent review. These rejected inputs have elementary descriptions. The conclusion excludes the stated tests and gives no lower bound for a general size-only decision procedure.

## Closest sources

* [Raghavendra and Tan, PDF p. 10, global cardinality display](https://arxiv.org/pdf/1110.1064#page=10) already impose fixed sums of one-variable probabilities after conditions on up to one fewer variable. Their relaxation also has vector constraints. Here a count sums a class of values of a named observation, after conditioning on the complete values. Only consistent finite probability laws are claimed.
* [Kothari, O'Donnell and Schramm, Theorem 1.1](https://arxiv.org/pdf/1809.01207#page=4) give hard Hamming-weight constraints in random CSP lower bounds. Their [proof on PDF p. 10](https://arxiv.org/pdf/1809.01207#page=10) includes compensating pairs forced to sum to one. The required counts here are for every joint neighbourhood type in fixed deterministic histories. Pairing individual bits would leave location-dependent contributions to those counts. There is no positive-semidefinite moment claim here.
* [Thapper and Živný, Theorem 7.1 and Lemma 7.4](https://arxiv.org/pdf/1606.02577#page=33) supply a comparison for consistent parity laws on a torus. [Bourgain and Yehudayoff, Theorem 0](https://arxiv.org/pdf/1108.2555#page=2) supply the ordered expansion used in [the previous stream proof](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md). [Erdős and Rado, pp. 85–87](https://www.renyi.hu/~p_erdos/1960-04.pdf#page=2) are the source for the common-core method. The finite uniform estimate is proved directly in the counting lemma.

The proposed contribution is to balance all the absolute type responses by optional slots and shared shifts inside the clock. The comparison used the program and historical indexes, semantic paper search for Sherali–Adams and cardinality constraints, primary statements, and sampled reference and citation searches on the four arXiv identifiers and their publication aliases. Terms also included equal sums of disjoint subsets and the sunflower lemma. The local publication lookups for [SODA](https://doi.org/10.1137/1.9781611973099.33), [ITCS](https://doi.org/10.4230/LIPIcs.ITCS.2019.49) and [the original set systems paper](https://doi.org/10.1112/jlms/s1-35.1.85) missed. Preprint matches and the primary PDFs were used separately. Local coverage includes the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 updated through December 25. The history index was stale. Edition and forward citation coverage are incomplete. Priority is open.

## Formal coverage

[Inventory.lean](Inventory.lean) proves equality after subtracting a common core, invariance under the transitive finite action and the exact integer count for **any** normalized rational laws separately on the pattern supports. The conditional laws here are rational since the source uses finite uniform counts. It also checks the duration and remaining waits. The [earlier formal transport](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/Transport.lean) checks parity moves and observation counts. The sunflower selection, spanning projection, interpretation of the conditioned observations and physical history arguments are by hand.

Replay from the repository root with Lean 4.19.0 build `6caaee842e94` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory
node graph/github_math.cjs "$D"/*.md
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$D/Inventory.lean"
)
```
