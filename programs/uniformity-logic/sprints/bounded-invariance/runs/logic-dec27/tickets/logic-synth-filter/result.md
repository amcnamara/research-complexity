# One graph query suffices at logarithmic loss

**Candidate under symmetry and the endpoint.** Given a least fixed-point sentence $`\chi`$ with an auxiliary order, one can effectively produce an ordinary two-variable first-order sentence $`\theta_\chi`$ over equality, adjacency and one unary predicate naming the first vertex. Its description is fixed **before** the unary horizon $J$ arrives. One can compute a single unary horizon $`F_\chi(J)`$ in time polynomial in $`J+1`$ for fixed $`\chi`$ such that the following two answers coincide.

1. Does some relational structure of size at most $J$ have two orders on which $`\chi`$ disagrees?
2. Is there a simple undirected graph of maximum degree at most three of some positive size $`n\le F_\chi(J)`$ on which both truth values of $`\theta_\chi`$ meet the following threshold?

Count distinct choices of the singleton on that same graph. The minimum for **each** answer is

```math
 \max\!\left(1,\left\lceil\frac n2\right\rceil-
   \left\lfloor\frac{n}{\lceil\log_2(n+1)\rceil}\right\rfloor\right).
```

Return the graph bit directly for disagreement. Complement it for invariance. There is no search after either reply. The reduction uses no running-time bound for the graph inspector.

## What changed

The [parent](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/result.md) can ask the same question at bounds one and two even when the source answers differ. The [first premature positive](collision.md) comes from a correct computation on an intact graph. The parent recovers the right answer by searching on positive replies, with a possibly unknown finite bound for each positive description.

Here each complete history contributes one extra vote. It also removes a number of vertices equal to the target bit length on the intended graph. A longer history costs strictly more sites, including when it fits the very same square. Packing many copies therefore converts a change in time to a change in the unary bound **within** one forest height.

* [Local construction](packing.md). In each history, map one distinguished cell per square level to successive positions of its own binary tree. The comparison is local. It gives a minimum tree size for a late history. Every failed site can spoil at most two roots, one through each field.
* [Inclusive comparison](balance.md). The vote count and the parent's bound for damaged transitions leave only a few possible bit lengths below the intended one. An additional inequality for powers of two excludes them all. At the remaining length, the packing count absorbs the entire integer remainder and the cost of every permissible defect.

These are statements about an inclusive bound. There is no claim about every exact size in the graph spectrum.

## Matching the source clock

On a blank nondeterministic machine guess a positive unary size $i$, the tables of a single structure on $`[i]`$ and two lists of its elements. Include one table for each relation in the sentence's vocabulary. Check that each list is a permutation. Evaluate the sentence twice against the **same** tables using these two orders. Record success exactly for unequal truth values. There is a computable polynomial bound in $`i+1`$ for fixed $`\chi`$ after the size guess. Use fixed lengths for the tables and lists, include validation and scans, enumerate tuples, and iterate each positive fixed point of arity $a$ from empty through at most $`i^a`$ strict additions and a stability test. Compose these bounds through nested subformulas, charging tape operations.

Use the [simultaneous timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions). Write a left delimiter on the size tape and $D$ timer tapes, move right, write the $i$ marks while advancing, write the right delimiter moving left, sweep back across the marks and stay one step at the left delimiter. This takes $`2i+3`$ transitions. Each subsequent transition signals the first timer. A timer advances on a signal until reading the opposite delimiter, where it stays, reverses and signals its successor on that transition. There are $`i+2`$ signals per reversal. The finite product of these rules runs in parallel with the check on separate tapes. Choose $`D\ge1`$ effectively large enough to finish the check before the first final signal, including small inputs. Enter the accepting halt only then and only on success. The accepting times are exactly

```math
 T(i)=2i+3+(i+2)^D
```

for sizes $i$ admitting disagreement. Incomplete guesses cannot accept. All tapes are one-sided, with simultaneous instructions and unit moves or stays. Thus the machine is of the type used in [the construction](packing.md). Strict increase gives the inclusive bound $`V=T(J)`$, also for $J=0$ since size zero has only one order.

## One bound including the cost of writing it

Take $`R=2^{60}`$ and the site constants $`c,C=2^c,t_0,B`$ from [the fixed description](packing.md#fixed-numbers-and-the-price-of-a-complete-history). Compute

```math
\begin{aligned}
 j &= \lceil\log_2(V+1)\rceil, &
 S &= B+\sum_{i=0}^j4^i+(V+1)2^j,\\[0pt]
 t &= \min\{u\ge t_0:R\mid u,\ 2^u\ge j+1\}, &
 H &= R2^t,\qquad M=2^{H-c},\\[0pt]
 F_\chi(J)&=2^H-H\lfloor M/S\rfloor .
\end{aligned}
```

The [two directions of the comparison](balance.md) apply at this $V$. For a fixed height the floor decreases strictly at every increase in $V$ because $`M\ge2S^2`$ and the site price increases. At a height change the bit length increases. Thus even adjacent horizons yield distinct bounds.

For $`t=t_0`$ the maximum output length is fixed by the description. Otherwise $`2^{t-R}\le j`$ by minimality. Hence

```math
 F_\chi(J)\lt 2^H\le (2(V+1))^{R2^R}.
```

Count the unary input and compute the timer value, $j$ and the site costs in binary. Increase $t$ from $`t_0`$ by $R$ until the capacity test passes. Construct $M$ and the power in the bound as binary integers, divide to obtain the floor, subtract, then count down to write the unary output. Even charging polynomial time per output mark in the binary lengths gives polynomial total time per fixed description. The fixed mask search, choice of $c$, all finite walks, the machine description and the entire two-variable formula are also charged. They have finite effective construction costs independent of $J$. The constants and degrees are very large.

## Reverse comparison and limits

For any graph sentence, the [parent's reverse translation](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/result.md#from-any-graph-question-back-to-full-inspection) preserves the unary bound. In full least fixed-point logic guard the graph conditions and evaluate the two-variable test with the singleton replaced by equality to a parameter. Let $b$ of $n$ vertices pass. Require both signs, compare the two lists by rank along the auxiliary order and count alternate positions of the excess starting with its first. This gives $`\lceil n/2\rceil-\min(b,n-b)`$. Multiply that length by the number of ranks $`2^i-1\lt n`$ via a tuple list and require the product at most $n$. The rank comparisons, truncated addition and rank iteration are least fixed points. Only after this order-independent guard test the sign at the first vertex. A disagreement exists exactly for a qualifying graph.

Thus one deterministic inspector polynomial per fixed description exists on one side exactly when it exists on the other. The forward map itself has effective polynomial costs. No computation of the given inspector's degree is required. The full invariance inspector together with ordered evaluation checks the bounded semantics. Conversely apply that semantics to the sentence and its negation on one empty-relation structure of the requested positive size and take the disjunction. The existence equivalence with a p-optimal system for TAUT follows from [Chen and Flum, Definitions 5–6 and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4). It supplies no decision on that existence question.

[Evidence and replay](evidence.md) separate the transfer, source comparison, finite tests, formal coverage and open review.
