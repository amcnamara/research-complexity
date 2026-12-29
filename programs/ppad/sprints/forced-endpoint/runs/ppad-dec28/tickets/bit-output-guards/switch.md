# One shared circuit for every output test

We prove the upper half of [the grid comparison](grid.md) and price the same rule on the common errors alone. A separate stable patch for the common errors needs linear size. For the grid family the work of such a patch can be part of an ordinary size bound sharp up to $`O(m)`$.

## Which gates can change

Use the [two local behaviours](stable.md#what-a-single-difference-forces) on $E$. A binary gate on two variable raw bits is plain and takes its ordinary value there. A plain binary following a plain binary flips the operation on its actual input bits when frozen. A binary with a literal constant input is a guard. Off $`T'`$ it gives the ordinary result.

A protected interface is one OR with zero on a signal before giving it to the final computation. Use these interfaces on every incoming computed signal. In the final computation put a shared OR with zero after each binary before any uses, including uses through NOTs. By the [parent construction](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/guards.md#an-attaining-shared-design), the resulting wrapper adds at most one gate per incoming signal and at most doubles its internal binary count. It has no local hits off $`T'`$, even on the changing inputs. At every prefix it applies its ordinary function to the **current** incoming values. Indeed unfrozen gates do this by definition, and any frozen wrapper gate has only already frozen parents. This also permits use of arbitrary raw selector bits in the wrapper.

All raw array inputs are noncolour **name digits**, never raw tokens or colour successor digits of the operation. The unprotected circuit below first consumes them in raw pairs, and otherwise uses only binary states and their signs. Thus it never executes the writing or matching instructions. Outside $`T'\cup E`$ there are no local hits in the complete circuit. All reasoning about the timed changes can be confined to $E$. This conclusion holds for columns generated on the original domain, with every auxiliary address present.

## A switch forced by data dependence

Use the $k$ ORs on pairs and the column trees of [the grid](grid.md#two-groupings-of-the-same-physical-bits). Leave them unguarded. In ordinary evaluation each column computes the required alternating function. After freezing, on $E$ it computes the OR of all its leaves. Indeed the leaves have their ordinary OR values. At odd heights the frozen OR gate gives the complement of the OR of the leaves. At positive even heights the frozen AND gate on two such complements gives the OR of all the leaves. Every column has even height.

Join all column roots by a binary OR tree, using the single root directly if there is only one. With its result $j$ form a NOT and the binary

```math
c=j\land\neg j .
```

Before $c$ freezes, its value is zero even if $j$ changes. The inverter is either still exact or has frozen after its own parent and remains correct. When $c$ freezes on $E$ it becomes one, as its parent is plain. All column trees must now be completely frozen, by physical dependence. This remains true with parallel uses and any interleaving of the groups.

For every row form its OR by a chain **starting at** $c$, taking in one paired leaf per gate. Use the same $c$ in all chains. In ordinary evaluation these are exactly the row outputs. No binary in any such chain can freeze until $c$ does. Pass $c$ and the two collections of group outputs to the protected wrapper. There are $`2k/s+1`$ such incoming signals. All uses on both sides of the switch are paid, including the join and protection.

On the common rows, recover the OR for each active bank from all its row outputs when $`c=0`$, and from all its column outputs when $`c=1`$. Immediately before the change the row chains are still evaluated ordinarily with zero seed. Immediately after, the columns are correct ORs by the height argument. The wrapper therefore sees the same bank result at every prefix. Row chains can change arbitrarily after the switch without invalidating any answer. On a grid test outside $E$ everything stays ordinary and we use the mode and group selectors as printed, including the ordinary column computation when requested. The marker check is part of the wrapper.

## Computing the common labels and charging every gate

Finish the bank ORs for the $4w$ side, slot and digit choices by including all omitted noncolour positions. This uses $`4w(m-1)-2k=O(m)`$ other raw bits. On $E$ there is exactly one nonzero noncolour predecessor record, and its arity distinguishes the families. Detect a binary predecessor by OR of the high arity bits at these positions.

* In the predecessor family the two recovered predecessor names are the two actual arguments. Return one exactly when either name is zero.
* In the successor family the two recovered successor names are zero and the tested nonzero name. Take their digitwise OR and compare it with the first colour successor name, the index $i$ of [the common templates](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#common-errors-on-sensitive-pairs). Return equality.

These tests take $`O(m+w)`$ gates. They use just the ordinary print. The other branch evaluates the union, across-row and within-row tests, selecting the ANDs by using one neutralizing OR per group with the negated selector, then combining by AND. This costs $`O(k/s)`$ gates plus constant-size mode and output selections. Thus all final work, including the protected interfaces and each wrapper guard, costs $`O(m)`$ since $`k/s=o(m)`$.

| Physical operations | Number |
|---|---|
| Shared pair gates | $k$ |
| Alternating column trees | $`k-k/s`$ |
| Join, NOT, switch | $`k/s-1+2`$ |
| Row chains including the first use of the switch | $k$ |
| Protected interfaces and final circuitry | $`O(m)`$ |

The same circuit has size $`3k+O(m)`$ and works in every order. Its ordinary truth table on the tests is also correct. Combining with the [first-fork bound](grid.md#why-the-ordinary-circuit-pays-for-a-second-use) gives (7). No timing signal is supplied by the model. The paid contradiction is a gate of the circuit.

## What changes when only the error rows are required

On $E$ alone the two minima obey

```math
C(E)=N+O(m),\qquad U(E)=3N/2+O(m). \qquad (8)
```

For ordinary computation take the $4w$ name ORs directly at cost $`4w(m-2)`$ plus the last label calculation. The opposite pairs need $`L=4(m-2)w`$ distinct raw positions, so ordinary cost is at least $`L-1`$. The stable upper bound is the very same grid circuit restricted to $E$.

For the stable lower bound suppress NOTs for counting and trim to the output cone. Let $a$ be its binary count. Of the $L$ essential positions let $R$ have two or more uses and $D$ be used once directly at a guard. The other single positions feed plain gates. By the [sole-path test](stable.md#what-a-single-difference-forces), each such first gate before the last binary must fork or have its sole use at a guard. Otherwise that next binary flips on every common row and is on every path from the corresponding position to the output. At most two singles feed the last binary directly. So at least $`(L-R-D-2)/2`$ distinct first plain gates require a fork or a guard.

The $`2a`$ ports must pay first for one outgoing use per nonfinal binary and one per essential position. Each repeated position contributes an extra. A fork of a first plain gate contributes an additional port. Each of the $D$ guards and each required sole-consumer guard contributes a constant input port, distinct from all other charges. One guard can accommodate at most one required nonconstant predecessor, however many times it is later used. Hence

```math
2a\ge a-1+L+R+D+(L-R-D-2)/2,\qquad a\ge3L/2-2 .
```

This proves (8). The common set has a genuine linear stability premium in isolation. The minima on the enlarged family expose the first failed transfer. Adding ordinary tasks can force essentially all the gates used to hide the common errors, even when those errors involve nearly every printed input position and the answer varies with the selected positions. This does not give an extension from the grid to all promised prints.
