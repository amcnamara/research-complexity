# A supplied sound proof language can rule out every cheap positive replacement

**TRANSFER · [reuse](../../../../../../OBLIGATIONS.md) · refutation of the fixed-language implication.** There is no polynomial bound on the cost of a positive $J$ meeting

```math
 J\le J_K,\qquad A\lor J=f
```

in terms of the supplied source size $s$, producer size $b$ and total one-hole rectangle count $R$. This holds for one total increasing bit, one paid NOT in the source, a producer computing its exact one cofactor, and one language depending only on proof support. Charge each physical binary AND, binary OR and unary NOT once, including the whole guard. Wires, constants, raw input bits and reuse are free. The replacement may change all gates and discard any optional answers consistent with the two conditions.

## What forces the cost

At every positive missed by the zero cofactor $A$, the replacement must be true. Positivity forces it to remain true on every superset. On the other side, it must be false on every input where no accepted proof is enabled. A small cover of the splice matrix at each gate need not give a small positive separator of those two sets. The producer reads the **same** physical gate twice. A context with a hole in either use includes a full proof from the other use. It identifies at most one excluded test that could still contain the support. A single label inside the hole can eliminate that test.

| Construction | Paid costs | Required positive cost | Main point |
|---|---|---|---|
| [Matching and a table](sandwich.md) on $m$ board bits plus markers | $`s,b=O(m)`$, $`R=O(m\log m)`$ | At least the positive matching minimum on the original board | A single choice of one negative per marker works against all redesigns. |
| [Explicit clique and marker tests](explicit.md) over a prime field of order $q$ | $`s,b=O(q^2)`$, $`R=O(q^4)`$ | More than $`q^{\lfloor q^{1/1000}\rfloor/20}`$ | Even the ordinary circuit prices of all side tests and the raw enabled answer can be included at polynomial cost. |

The matching statement uses a classical external lower bound. The explicit comparison has a separate [separator proof](separation.md), including a [conditional moment estimate](moment.md) and an alternative [weighted sum bound](weight.md) at shared gates. It also gives a small proof representation of the increasing bit $`J_K`$ itself with superpolynomial positive size. That derived bit has an ordinary polynomial circuit. The one-NOT source in the question computes $f$.

[Several blocks](blocks.md) give a stronger control. With one shared source NOT, even **increasing** replacements allowed a NOT of their own can be expensive. On a sequence of lengths $n$ the obstruction persists for an allowance of $`\log_2 n-O(\log\log n)`$ NOTs. The product-domain extraction uses the previously proved promise version of the disjoint OR comparison. A replacement allowed to decrease can simply detect the misses with one NOT in these examples.

## Decision and remaining condition

Both decisions $f$ have linear positive circuits and the very same producers admit alternative languages with cheap replacement. The [controls](controls.md) compare maximal acceptance, low supports, prime widths and rectangle counts. In particular the pinned reversed guard always admits a cheap sandwich bit. The earlier [selector and matching tests](https://github.com/amcnamara/research-complexity/blob/d97c17407d13f13445a188da151f135c21961c4d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/result.md#the-decision-at-the-proof-cut) alone left this question open.

Retire the requirement of staying below **every supplied** enabled bit as a universal conversion strategy. A distinct test is whether, starting from a small witness, one can change its language or its producer and obtain a small composable witness. For example, the [shared-wire compiler](https://github.com/amcnamara/research-complexity/blob/9bc66f9abda13c7922e3532a64207eb6dc195d97/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) needs compatible prime queries across consumers. Counting rectangles or paying for ordinary membership tests in isolation does not supply those queries. The unrestricted last-NOT comparison remains open here.

[Coverage and replay](checks.md) separate the hand arguments, prior results, finite checks and Lean lemmas. Independent verification and priority of the combined construction remain open.
