# Local elimination with arbitrary returns

Use the [common print and control settings](lists.md). All data variables on one list belong to its holder $U$. All other inputs, including the controls, keep their original owners. Allow every Boolean table of fan-in two. Constants and wire signs are free. A source is a raw pin or a physical gate, and its **one** value may be reused without limit, including at opposite signs.

Fix an arbitrary placement of the circuit. Let $`b_U`$ count all local genuinely binary gates and $`c_U`$ all local sources feeding any opposite-side gate. The output may be anywhere. Take either $`U=S`$ or $`U=P`$. We prove a bound on $`b_U+3c_U`$, allowing *unlimited* gates on the other side and *unlimited* transmissions back. This is a relaxation of the actual placement problem, with the same physical meaning of a transmitted source as in the [two-message cut](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/gates.md). We need neither a direction of the first crossing nor a bound on the number of turns.

## A potential over all redesigns

Use only this side's tests, keeping the $n$ data pins of $U$ free and fixing the other side's data pins to zero. That choice is legal because each test holds on the whole joint cube. For any surviving subset retain all its tests omitting the deleted pins. Each test fixes the other, nondatum pins, and holds at every value of the remaining data pins. Minimize

```math
\Phi=b_U+3c_U
```

for these obligations alone, allowing a new arbitrary placed DAG at every step. Among minimizers minimize total gates. The input side of each pin stays fixed. In particular no communication protocol is built into a minimizing circuit. A deleted pin can be replaced by any acyclic function of the remaining inputs, including controls, while retaining every test that omits it. The same reasoning holds inductively after several deletions, by existence of extensions to the full test cubes.

Trim unused gates, propagate constants, identify repeated operands and suppress unary gates into signed wires. These operations do not increase the potential. For instance, when a local gate is replaced by one signed source, any opposite consumers now consume that one source in place of the old producer. There is at most one new crossing producer, and only if the old one was sent. When a remote gate is reduced to a signed input from $U$, that input was already sent. The output can be taken at the surviving source. The argument also covers a free signed copy used at both holders. Thus counting genuinely binary gates and distinct sent sources is consistent through reductions. Neither syntactic parallel uses nor duplicate sign choices create a new paid gate. In a reduced circuit each binary has two distinct sources, and its table is AND type or XOR type up to signs.

Every step removing one variable below decreases the minimum potential by **at least three**. This adapts the [checked elimination argument](https://github.com/amcnamara/research-complexity/blob/377681ab4c4a913d2ba13162e5507f86a5ad8576/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-gate-count/review.md#charging-one-circuit-over-a-sequence-of-restrictions) to local sources that may be sent and later reused. While at least two data variables remain, projection tests preclude a constant output after any one permitted deletion, even one using control inputs.

## Direct reductions

* If a variable is itself sent, fix it to zero. This saves its entire transmission charge. In the remaining cases all its direct uses are local.
* Three distinct consuming gates disappear on fixing the variable. With two consumers including an AND-type gate $A$, force $A$ constant. Both consumers disappear. If $A$ was sent, its transmission also disappears, with no replacement producer for that constant. Otherwise $A$ must have a local successor other than the second consumer. It cannot be the output. If the second consumer were its sole successor, their composition could be a single local table on the variable and the other operand of $A$, decreasing the potential. Thus a third gate disappears.
* With one AND-type consumer $A$, forcing it constant pays at least three if $A$ is sent, or if $A$ has two or more local successors. Again $A$ cannot be the output.

## One or two direct uses, all XOR type

Take the first event reachable from the variable in a topological order of the **whole** DAG. An event is a sent local gate, a gate with at least two local successors, an AND-type gate or the output. Any dependency path to the other side first encounters a sent source, so this first event is local. Before it all reachable gates are local, unsent, unbranched XORs.

No two paths from the variable can meet at an XOR through this event. At the first such join, the two direct starts would both be used without having branched, and the two terms in the variable would cancel. There would be no route of dependence left, contrary to its projection. This includes a direct input at the join. Hence along the chosen XOR chain each other operand is independent of the variable by reachability, including possible operands returned from the opposite side.

If the event is AND type, end the chain just before it. Otherwise include the XOR event. The chain has length $`q\ge1`$. Its result is the variable XOR a signed parity of $q$ side signals. Construct that parity on $U$ with at most $`q-1`$ new gates, reusing all those signals. Substitute the appropriate sign of this parity for the variable to make the chain result either desired constant. The variable has no opposite-side uses. All new wires lead only to local computations, even when there was a second direct start. None of the side signals can be downstream of that second use, so the substitution creates no cycle. No new $U$ transmission is needed. A return value used in the parity can simply be used again.

The chain deletion nets one gate. For an AND event, force that event constant as well. If sent, its charge disappears. If unsent, it has a further local consumer which also disappears. For an XOR event either the sent charge disappears or two local consumers disappear. An output event would have made the answer constant despite a surviving projection. In each possible case the net saving in $`\Phi`$ is at least three. For an event serving many consumers on the other side this charges just its one lost transmission.

## What remains

Stop at one surviving variable or when none of these steps is available. Write $s$ for the survivor count. The initial potential is at least

```math
3(n-s)+b+3c ,\qquad (1)
```

where $b,c$ are the local gate and sent producer counts in the **last** minimum. This is a telescoping difference of minima. No outgoing gate in the initial graph has to survive any redesign. From now on suppose $`s\ge2`$. Every data variable has just one direct use, an AND-type entry $`G_i`$ on its own side with one local successor and no transmission. No two entries coincide, since fixing either variable at its forcing value would then lose the other's projection. Use the [local path count](paths.md) on this last circuit.
