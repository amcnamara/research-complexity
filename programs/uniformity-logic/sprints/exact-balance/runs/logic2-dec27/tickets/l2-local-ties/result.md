# What equal-row observations recover on the universal clock

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · partial theorem and obstruction to recovering the choices · owner proof

**The all-schedule linear-level implication with ties alone remains open.** There is a linear-level proof for every sufficiently long input of the standard complete reductions. There is also a sufficient level with one logarithmic factor on **all** schedules. I found a strict loss of information about the actual branch even at a common inventory, on accepted inputs. I have no rejected schedule passing the proposed linear level for arbitrarily large constants.

## Exact scope

Take the [reviewed clock test](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#scope-and-exposure) with the [fixed physical scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), sole isolate one, prescribed first-half winners at queried centres, jointly extendible named induced balls including boundary edges and the full conditional integer inventory. Use [only row equivalence](ties.md) in place of all order data. In particular every observed horizontal step ties, the $Y$ roots form exactly one class whenever present, and vertical and inverse steps preserve and reflect ties with consecutive classes distinct. Ties and names restrict together. The inventory sums the probabilities of unannotated unlabelled types at **all** names under every positive observation through one fewer centre, including the empty observation and previously queried names.

Write $`j\ge1`$, $`s=2j+4+(j+2)^d`$, $`n=2cs^2`$ and $`k=\min(n,C(j+1))`$ with an effective constant $C$ for each sufficient bound. Existence means a **single** balanced graph at size $n$. Whenever the forward implication holds, the converse with some inventory follows by restricting a genuine square with its own row equivalence and its own counts. I do not claim realizability of the supplied counts, recovery of a global law, or a decision lower bound.

## Findings

1. **The old hidden cycle is excluded.** [Simultaneous vertical transport](ties.md#a-second-moving-root) of a first-column error and a tied root, then horizontal sign cancellation at the latter, proves induction without a time order. This defeats the [hidden join example](https://github.com/amcnamara/research-complexity/blob/bc9d0d4f3c6bcc03b3f37e89d51429bb19a45817/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans/seam.md) by its fixed first-column cycle. [Moving the horizontal origin](ties.md#removing-the-first-column-witness) gives exactly one first column in conditional mass per tied class and both axis counts $s$. [Head-tuple counts](timer.md) exclude a late guess and give unit mass at each individually measured time. A tested vertical step cannot skip a measured anchor. All of this fits the original $k$.
2. **The remaining issue is retaining choices.** Deterministic continuations and boundedly many physical choices suffice at this level. More generally let $1y$ be the numeral of $j$, $`b=|y|`$ and, for valid frames only, let $q$ be the number of simulated tapes and $`H=2^a`$ the limit encoded by the suffix of $a$ ones. [Two adjacent prefixes](prefix.md) prove sufficiency for the stated scans through
```math
 \min\{n,C(j+1+Hq(b+2))\}.
```
Use zero for the last summand if parsing fails. This gives $`O((j+1)\log(j+2))`$ everywhere, and the original linear level when $`q(b+2)\le4^{|e|+|x|+1}`$ for table $e$ and input $x$. Only $`O((b+2)\log(b+2))`$ frames per length band can miss that sufficient test. The proof charges the physical padded intervals actually scanned. In particular the stated bound is not inferred from a polynomial running time.
3. **One smaller comparison test works.** If given a direction only between marked post-guess first-column roots choosing **opposite** actions, validated on joint timer readings, [the alternating list argument](opposite.md) proves the full implication at the original $k$. Neither same-choice ordering nor comparison to unmarked rows is needed. These bits are additional observations. The proof gives no necessity claim for existence.
4. **Failure of branch recovery is genuine.** A [complete unordered list](choices.md) can leave the next action unresolved. Under the specified synchronized duplicate passes, [two mixtures with disjoint chronological supports](mixtures.md) agree on **all** named tie tables through any fixed linear level and have the very same histogram. Opposite-choice directions distinguish their truthful lifts. Hence full recovery of those lifts cannot supply the missing implication. Choosing *some* compatible branch is a different question.
5. **Representation has its own cost.** With the isolate and winner classes fixed, [the number of possible positive orbits](size.md) is at most $`2^{O(k)}`$. Before imposing consistency the local domain can have $`2^{\Theta(k\log(k+1))}`$ orbits. At an actual inventory on any sufficiently large accepted square there are $`2^{k-1}`$ independent changes in the invariant family that [one additional midpoint query](size.md#one-more-query-detects-every-nonzero-change) rules out. These are statements about representing all such laws.

## Arithmetic checks

Use the [waiting and stuck frames](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md) with $`u(i)=1^i0`$, $`f(w)=u(|w|)w`$,

```math
 e_+=u(1)u(1)u(3)u(0),\qquad
 e_-=u(2)u(1)u(3)u(0),\qquad
 y=f(e_\pm)f(\varepsilon)1^a .
```

For the first frame the sole state accepts immediately. A genuine branch stores that answer and waits for the final relay. For the second the initial state is nonaccepting with no outgoing record. The [deterministic simulation](timer.md#what-can-now-be-simulated) forces rejection, contradicting the mandatory accepting stop. In particular the stuck schedule fails the proposed test with ties at linear level, irrespective of the duration of a hold. Both cases have no post-guess decision. The duplicate table in [the mixing test](choices.md) also has a direct accepting transition on every such input.

Each fixed prefix gives $`j+1=J_0 2^a`$ for constant $`J_0`$, one plus the prefix numeral. Membership of these subfamilies takes polynomial bit cost in $`\log(n+2)`$ by divisibility, integer square root, monotone inversion and a power-of-two check. The waiting sizes already require exponentially many scalar coordinates for the full invariant family. At the stuck sizes it is empty. The representation obstruction cannot be read as a lower bound on arbitrary decision for these sizes or on the complete instance.

## First missing implication

For a short fixed description and long unary suffix a real computation may have both linearly many choices and a long padded buffer. The [measured-time proof](timer.md) allows fresh readings at individual times. The prefix argument can forget all earlier decisions only because it keeps a whole live configuration. The duplicate example discards the distinguishing information by construction, so it cannot refute existence. I have neither a way of retaining sufficient live tape information at linear cost in the remaining case nor an inconsistent family satisfying the full conditioned inventory there.

A distinct next test is the fixed [always-rejecting stream table](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#a-single-fixed-table) as an inner input, at the cut after writing and before reading back. Ask whether projected tie laws at the linear level enforce a **common ordered word of live symbols** across that cut. This focuses on payload that must be reused. The discarded duplicate indices are insufficient for this test. The [previous inventory construction](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md) on another fixed table reaches a smaller power and by itself does not resolve this question.

[Checks, source comparisons and formal boundary](evidence.md) separate the hand arguments, four Lean declarations, finite controls and outstanding review. Priority is open.
