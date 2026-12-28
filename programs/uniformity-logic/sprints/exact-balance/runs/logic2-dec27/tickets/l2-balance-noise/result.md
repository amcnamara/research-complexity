# Polynomial precision for deletion of a named centre

BALANCE · [realization](../../../../../../OBLIGATIONS.md) · candidate proof · [receiving decision](receiving.md) · [controls](controls.md) · [evidence and replay](evidence.md)

**Yes in both cases.** The following implication uses the fixed [universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and [ordered tests](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) of [the exact-restriction precision question](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/result.md). Take

```math
 j\ge1,\qquad s=S(j)=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad
 k=\min(n,C(j+1)),\qquad \tau=2^{-n^{40}} .
```

For all sufficiently large effective integer multipliers $C$ the conclusion holds at **every** such scheduled order. The exponent 40 is a convenient overestimate.

For every set $S$ of at most $k$ names supply a normalized nonnegative law $`q_S`$. Each positive answer must give the actual named closed induced balls, including edges between boundary vertices, of radius $`R=10c(W+5)`$ for the fixed rule walk bound $W$. Require one simultaneous extension as balls to a simple subcubic graph on the given names for this tuple. Extensions can differ across tuples. Test ballots at the queried names, with name one the winning isolate and each other queried name nonisolated. Keep the [full joint preorder on queried checked roots](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) and all forward and inverse local checks exactly. No inventory is supplied.

Allow TV at most $`\epsilon\le\tau`$ between the designated law and the projection of any table obtained by adjoining one more centre. This is half the sum of absolute differences for **each** specified deletion including all retained comparisons. Either additional premise suffices.

1. Each queried name votes exactly according to membership in $`\{1,\ldots,n/2\}`$.
2. Instead, require only $`Q_0\le\tau`$, where $`Q_0=L_q[(n-2B)^2]`$ for the formal sum $B$ of votes. Use the designated singleton and pair tables term by term, the singleton also on the diagonal.

Then there is an accepting computation and one actual balanced graph of order $n$. Conversely an accepting computation supplies such a graph, whose point laws after relabelling satisfy both tests at zero error.

## Why restriction noise is affordable

The proof keeps the mass of each observation in its inequalities. In particular it does not try to recover a conditional law on a parent of mass zero.

1. [Add a missing answer](lift.md). An alternating sum of projections makes a consistent signed family, unchanged on the fully observed sector. Test the entire negative support of each other sector by pairing summands differing by one deletion. Add deterministic partial records to every table to cover these negatives. The resulting probability laws restrict exactly and have erasure probability at most $`4^n\epsilon/2`$ per table. Active centres keep their genuine joint answers.
2. [Prescribed ballots](fixed.md). Count owner and slot incidences on the active data. The conditional defect count, before division by the retained probability, equals that probability up to a small absolute error. Pairs of defects, failed votes and uncovered nonisolates are therefore rare. The total corner mass is close to one.
3. [Pass through the computation](history.md). Retain each possible corner and weight by the side plus the first-column count, termwise and without normalization. A missing reading costs its absolute mass even after more observations. Inverse comparisons, strip coverage and clock cutoffs determine row and time masses with these errors. Replacing a whole list of markers decreases its farthest key. Adding or replacing a decision decreases a second rank. The two recurrences and a local determinant in the short moment system give a bound on every initial path on rejection. The name bound is linear in $`j+1`$ and the logarithm of the accumulated loss is $`O(n^{35})`$.
4. [Scalar alternative](scalar.md). Compare the designated square to the lifted defect square by the incidence under one unary multiplier. On a long strip the three bounded functions of the earlier review pay for every added comparison, even on the diagonal. This bounds the mass of distinct defect pairs by three times the positive part of the designated score plus the deletion errors. It supplies the same input to step 3. This argument allows a negative designated score and needs no near-mean premise.

In particular rejection at large sizes with $`k\lt n`$ implies, with effective constants,

```math
 1\le 2^{O(n^{35})}\big(\epsilon+\max(Q_0,0)\big).
```

For prescribed votes $`Q_0=0`$. For sufficiently large $n$ the displayed inequality is impossible under either test. Increase $C$ to reach full level on the effective finite initial range. At full level take a graph from the full table. For the scalar test compare that table's expected square to the designated score by at most $`n-1`$ deletions per term, for a total error at most $`8n^3\epsilon`$. Rejection would cost at least four on every graph in the full table.

## Limits and decision

**RETAIN** the [SYNTH transfer](receiving.md) conditional on its premises. Its worst normalized deletion TV, with the stated additional input levels and all comparisons, is sufficient. The re-averaging bound is not needed. Neither direction of the stability proof relies on this transfer.

On [the sparse rejected family](controls.md) a direct pair weight change already gives designated square zero with superpolynomially small deletion error, subject to the earlier sparse construction. With the placement premises this obstruction also occurs for prescribed winners. Thus an inverse-polynomial TV tolerance would be too large under the respective hypotheses. The gap between the sufficient and necessary bit scales remains open.

These are existence statements. The given probabilities need not come from a single joint graph law, and the proof does not recover their inventory, bound the number of orbits in the support or implement a size decider. The [waiting controls](controls.md#arithmetic-at-the-same-compiler) admit direct arithmetic recognition. At the complete instance [direct simulation](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) still gives $`2^{O(j)}\mathrm{poly}(n)`$. The proof yields no lower bound on arbitrary decision algorithms or complexity class separation.

**Status.** The component algebra and finite tests are recorded in [the replay](evidence.md). The full implication awaits independent review. The first checks should trace the signed repair on null parents, the forward and inverse tests at a broken strip and the observation caps when a measured cut is replaced. The remaining decision question is whether one can use this precision without paying for the large family of tables.
