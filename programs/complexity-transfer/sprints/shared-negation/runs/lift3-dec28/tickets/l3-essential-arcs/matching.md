# Indispensable direct uses in a single decision

**Candidate · compare.** Let $r$ disjoint pairs of physical NOTs be **separately replaceable**. Each pair has its own constant, zero or one, that can replace the earlier output in the positive cone at the later input alone, keeping the required answers. Trials start from the same circuit. They may fail together. In the [fixed experiment and trial model](descent.md#experiment-and-direct-uses), at size $P^8$ under the three lower premises,

```math
            k\ \ge\ \ell-L+\log_2(1+r)-O(1).                    \qquad (3)
```

The bound holds even when correctness of every trial is required only inside the original residual. The proof gives the same statement for any fixed polynomial exponent, with constants depending on that exponent. Its cost allowance includes copying every affected positive cone when necessary.

The [supervisor's matching argument](../../reports/2026-12-29-070129-missing-pairs.md#a-graph-on-physical-gates) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca` uses pairs **without** a comparison witnessing a direct dependency. A successful trial can have many such comparisons. We count its failures of an auxiliary bit prediction by **effective uses of the trial**, without assuming that any two substitutions compose.

## A finite inequality

Let $S$ be the honest words on any increasing raw chain where every trial and the honest decision each have no repeated word. [Common descent](descent.md#positive-guards-make-every-trial-descend) gives such a chain with $`|S|=\Omega(P/\ell)`$ and literal hard intervals. Put $`N=2^k`$ and $`d=|S|/N`$. We prove

```math
                      (r+16)d\le 67 .                           \qquad (4)
```

First consider just pairs assigned constant **one** on the source **output**. Let their number of double ones on a word $x$ be $H_1(x)$. Here $x$ denotes a word of actual NOT inputs, with one corresponding raw point on the chain. Distinct words are lexicographically ordered as their raw points.

At the target $j$ of a pair $i\lt j$, make the following prediction on the entire word cube. Predict one if $x_i=1$ and some $`y\in S`$ has

```math
 y_i=0,\quad y_j=1,\quad y_{\lt i}=x_{\lt i},\quad
 y_h\ge x_h\quad(h\lt j,\ h\ne i).                              \qquad (5)
```

Otherwise abstain. Use no other predictions. This rule only sees the prefix **before** $j$. The rule and the set $S$ are counting devices.

* **Errors.** At a prediction with $`x\in S`$ and $x_j=0$, the raw point for $y$ precedes the point for $x$. In the trial on $x$, the earlier outputs are unchanged up to the target. Supplying one for $i$ there matches the output at $y$. Every other earlier supply is at least its value at $y$. The ordinary input at $y$ was one, so the trial input at $x$ must become one. Each error therefore gives a distinct effective incidence in [equation (2)](descent.md#at-most-one-effective-incidence-per-word-and-polarity). At most $N$ errors occur on $S$.
* **Abstentions on double ones.** Erase bit $i$. The result lies outside $S$, since otherwise it witnesses (5). Two erasures of the same position with the same result coincide, and the matching identifies the pair. If erasures at $i\lt i'$ collide, the original word erased at $i'$ supplies $y$ in (5) for the first word. It has all the other ones of the first word, including $j$, and agrees before $i$. Thus at most $`N-|S|`$ such abstentions occur. This is the safe erasure part of the earlier argument.

## Successful predictions

Let $A(x),E(x)$ count correct and incorrect predictions on a word. Start a quantity at one. Multiply by $3/2$ for a correct prediction, by $1/2$ for an error and by one for an abstention. The final quantity $C(x)$ has mean one on the **uniform cube**, since the rule at each position uses only earlier bits and the two possible factors average to one. Pointwise,

```math
      A-2E\ \le\ (3/2)^{A-2E}\ \le\ (3/2)^A\,2^{-E}=C.
```

Indeed $`z\le (3/2)^z`$ for each integer $z$, by the first three nonnegative cases and induction from two, and $`(3/2)^2\ge 2`$. Nonnegativity lets us sum over any subset. Consequently

```math
 \sum_{x\in S} A(x) \le N+2\sum_{x\in S} E(x)\le 3N,
 \qquad
 \sum_{x\in S} H_1(x)\le 4N-|S|.                              \qquad (6)
```

For constant **zero** reverse the chain and complement all honest and trial words. This preserves the order of the gate positions. The transformed words are lexicographically increasing again. An error in (5) now means that in the original order the current point has source digit zero and target digit one, and a **later** point has source digit one and target digit zero. All other earlier output supplies at the current point are at most the later ones. Forcing the source supply to zero makes the current target zero. Thus the same proof applies, using the zero case of (2) and counting double zeros $H_0$. No dual decision is purchased.

On a uniform word $`H=H_1+H_0`$ has mean $r/4$ and variance $3r/16$ by disjointness. Put $`z=N^{-1}\sum_{x\in S}H(x)`$. Equation (6) and its reverse give $`z\le 8-2d`$. Cauchy–Schwarz against the indicator of $S$ gives $`(4z-rd)^2\le 3rd`$. Expand the nonnegative square $`(4z-rd+3)^2`$ and substitute both inequalities to obtain $`0\le201-48d-3rd`$, proving (4). [Prediction.lean](Prediction.lean) checks the prefix implication, collision condition, conserved sum, restriction to a subset and last algebraic step. This is a deterministic inequality. The circuit has no random samples or prediction inputs.

## What the decision must retain

Substituting the chain length into (4) proves (3). The fixed product may be chosen **before** the circuit for the size cap, using the largest price in the descent bound. Success of an individual trial only on that product would have sufficed. The descent can depend on the trials. Hence at the reviewed count, on this one product put an undirected edge between any pair admitting a successful direction. Endpoints of a maximal matching cover this graph and number $O(1)$. Among **all remaining gates** every earlier output must have a direct path to every later input. For each such pair, each constant fails on an actual promised input of the product. The witness can depend on the pair and the constant. These gates are ordered by physical reachability, so this conclusion holds in every topological order. The exceptional gates remain in the circuit.

This argument works afresh for each redesign with arbitrary raw bypasses, interleaved NOTs and reuse. It gives a necessary set of uses internal to **each** circuit, without identifying gate names between circuits. A direct dependency here groups all positive paths between its endpoints. A particular internal wire, gate count per pair, common error input or fixed exceptional set for different circuits does not follow.

The [common comparison result](../l3-common-contacts/orders.md#robust-witnesses-simultaneous-in-gate-order) at `9fe804db30c8ce88e38a5bcd57462025aea281d9` concerns many changes of the *target producer*. Such changes alone need not change the final answer. The new point in (3) is to use actual success of the individual interventions at the final decision and to retain the full logarithmic cost. The [whole-gate criterion](../l3-strict-words/replacement.md) at `795f2484f276be557c68f6cfc31e2359ae1b9474` intervenes at every use of one output. Neither intervention models choosing a different function for every trial and rewiring the downstream circuit.
