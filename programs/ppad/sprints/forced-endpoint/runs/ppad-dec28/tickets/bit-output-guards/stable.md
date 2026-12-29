# Keeping only the output correct at every freezing prefix

Write $`U_N`$ for the least cost of one ordinary separator whose designated output keeps its ordinary value off the [control rows](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#operation) $`T'`$ at every prefix in every topological order. A step freezes one physical gate to its replacement on the already frozen parents and evaluates all remaining gates ordinarily. No other wire is observed. All ordinary requirements hold on the full promise, including $`T'`$. Use the same [physical costs](count.md) and free mixed answers in both optima. For either the basic or [delayed operation](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/delay.md),

```math
U_N\ \ge\ 3f-4p-1+2f\ =\ (5/2-o(1))N . \qquad (5)
```

Together with [the ordinary count](count.md) and the [previous joint root patch](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/comparison.md#keeping-only-the-root-stable), this gives

```math
C_N\ge(9/4-o(1))N,\qquad C_N\le U_N\le C_N+O(N). \qquad (6)
```

The lower bounds in (5) and (6) cannot be subtracted to infer an additive gap. The patch in the upper bound charges a protected selector and label branch, including the interface with the original separator. It uses no free table of exceptions.

## What a single difference forces

Evaluate columns on the whole promise. On $E$ the local action of each physical binary is particularly simple. Trace each input back through NOTs to its terminal or binary source.

* A **guard** has at least one signed constant terminal on the promise. The guard is locally ordinary on $E$. All binary results retain their guard status through any NOTs.
* Call every other binary plain. On $E$ a plain binary with any plain binary parent complements its ordinary result on the actual operand bits. Every other plain binary is locally ordinary there.

Indeed the parent law's signed tags exclude a binary from the terminal test. A guarded state cannot issue an instruction, and two raw operands cannot start one. The only possible exceptional rule left on $E$ is the specified override when a plain parent is present. Therefore these gate types are fixed for the circuit and their local actions are the same on **every** row of $E$. Nonlocal probes cannot introduce a new difference between two such rows outside the ordinary dependency graph. This last fact is needed for the next argument.

Suppose a binary lies on every path to the root from a bit admitting an opposite-label pair in $E$. At the step freezing this gate, every use of the bit at the output passes through that gate. The rest of the computation to the root is the same unary Boolean function of the gate on both rows. Indeed all descendants still use ordinary evaluation, and all branches bypassing the gate have no other route from the differing bit. If this gate flips, preserving the answer on even the first row makes the unary function take the same value on zero and one. This contradicts opposite outputs. The argument needs only one common order. It allows cancellations, fan-out and reconvergence and places no accuracy requirement on a side branch.

## Charging touched ports

Keep the rooted cone of a stable circuit. Trace through NOTs only for accounting. On $E$ they are exact, and a preceding NOT chain only changes the signs seen at a binary port. Keep every actual binary gate. Apply the marks and port budget of [equation (3)](count.md#the-physical-graph-and-the-restriction) on the ordinary parity subcube. We can use that equation for a nonminimal binary count. Each feedback bit has the needed [pair in the common errors](feedback.md#a-second-supply-of-pairs).

Let $R$ count repeated feedback inputs as before and $D$ those used once directly at a guard. The latter guard passes its other literal in ordinary evaluation up to edge signs, since discarding that input contradicts sensitivity. It is marked. The remaining $`f-R-D`$ inputs are used once at plain gates. At each such first gate the opposite port must trace to a terminal or a guard, by the sole-path argument. It cannot trace to another feedback input. If it did, fixing that input to control the gate would contradict [the test with all feedback digits prescribed](feedback.md#testing-every-assignment-of-the-second-slots). These first gates are distinct.

Let $J$ count the latter plain singles at their controlling values on the chosen parity subcube. Their first gates are marked. Each either has at least two outgoing binary ports or has its only outgoing port at a guard. It cannot be the last binary since the restricted answer is nonconstant. A sole outgoing port at another plain gate would put a mandatory flip on every path from this input to the root, again impossible.

Call a marked guard required when it receives a direct single from the $D$ group or is the sole consumer of a first gate in the $J$ group. A guard has only one port available after its constant port, so all these requirements concern distinct guards. For each required guard there is an outgoing port that **is not** the opposite port at any first gate counted by $J$. Indeed, use the ordinary differing path for its associated input at the fixed feedback assignment. It passes through the required guard and cannot enter another gate controlled by its own fixed feedback digit. This is the [same escape argument](count.md#which-paths-are-needed). Signs and branching after the required guard do not affect it.

Use the following distinct ports of $`\mathcal P`$.

| Charge | Selection |
|---|---|
| Feedback uses | All ports sourced by $F$, at least $`f+R`$. |
| Base for each marked plain gate | One outgoing port. |
| Base for each marked guard | An escaping outgoing port as just proved if required. Otherwise use a constant input port. |
| Direct singles | One constant input port of each of the $D$ direct guards. |
| First extra for each of the $J$ | Its opposite input port. Even an unmarked source counts since the receiving gate is marked. |
| Second extra for each of the $J$ | Another outgoing port of the first gate if it forks. Otherwise use a constant input port of its required guard. |

In particular, the opposite ports in the fifth line are sourced only by nonfeedback terminals or guards, never by plain gates. No required guard's reserved exit is among them. All constant ports selected on guards are disjoint from feedback ports and have different receiving gates. A shared guard can supply many opposite ports without paying for its constant input twice. Counting gives

```math
h+|M|\ge f+R+|M|+D+2J .
```

Choose just two permutations, sending each flag to the position with identical low digits in the paired block or to the position with all low digits complemented there. Both permutations are involutions, so on **both** lists every feedback digit changes. The two values of $J$ sum to $`f-R-D`$. Hence at least one restriction removes $`h\ge2f`$ binary gates. The surviving parity cost proves (5). These two permutations also suffice for [the ordinary average](count.md#distinct-ports-even-with-arbitrary-reuse).

[Stable.lean](Stable.lean) verifies the unary suffix fact, the count from the disjoint port sets, and the last two-permutation estimate. The graph and gate arguments establishing the hypotheses are hand proofs. A test of just the final frozen root could lose the unary suffix argument because an earlier step might have changed an output that was later repaired.
