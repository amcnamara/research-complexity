# It suffices to keep eight selected inputs

Keep [the guarded experiment and its notation](spares.md). In particular $t=2k$ counts the individual selected inputs and $`T`$ is the terminal slice of the core. Both corner bits and all unselected inputs are already gone by [the spare argument](spares.md#why-even-one-spare-cannot-survive).

**Grouping theorem.** For every legal completion there is a partition of the $t$ selected inputs into at most eight nonempty parts such that the whole word depends on these inputs only through the conjunction on each part. The partition can depend on the completion. The proof needs neither a bound on fan-out inside the core nor a probability estimate.

## Two elementary observations

Use a minimum trimmed circuit. Retain the counts of [the pure and entry gates](spares.md#what-an-arbitrary-circuit-can-spend). After removing the spares,

```math
 r+\nu+p\le2 ,
```

where $r$ counts extra uses of pure wires, $`\nu`$ counts pure NOT gates and there are $`c+p`$ ordinary gates. A **control** is the pure input to an entry. Count its uses at different entries separately. The nonpure input to an entry has a unique backward chain through entries, until a core input or ordinary gate is reached.

It suffices to group for $z=1$, since $z=0$ ignores the selected inputs. At $z=1$ with the core address fixed at the marker, **every single change from all selected bits high to one low changes the answer**. Call this the critical assignment. All fresh inputs are high there.

1. Suppose $`\nu=0`$. Stop the unique forward path from a selected input at its first pure wire used more than once (a fork), or at the control pin of an entry if no such wire intervenes. Include the producing operation at the stop. A selected input used more than once stops immediately at itself. Up to the stop all binary operations on the path are ANDs. Indeed, in the pure part at the critical assignment all signals are one. At an OR before or at the stop, the other input would stay one after flipping this selected bit, since that bit had no earlier fork. This would hide an essential change. Consequently selected inputs with the same stop enter the entire subsequent computation only through their conjunction. One may factor them through the ANDs to that stop even if other inputs there depend on earlier forks. There are at most $r$ fork stops.
2. Suppose $r=0$. The controls have disjoint fresh input sets. If a control includes $z$ and some but not all selected inputs, it would have to distinguish **three** cases at the marker. The residual function of the outside selected inputs would be constant one at $z=0$, constant zero at $z=1$ with an inside bit low, and their nonconstant conjunction at $z=1$ with the inside bits high. One Boolean control cannot do so. If the control includes $z$ and all selected inputs, it is the only control, giving one group by the marker. Otherwise $z$ is alone in its control. By fixing $z=1$ and all other selected inputs high at the marker, each remaining control is the conjunction of its own variables or its complement. When $`\nu=0`$ it must be the conjunction.

A chain argument used below does not require that the output gate be the unique consumer of anything. If a selected bit reaches just one entry on its first passage out of the pure part, and every subsequent route through entries to the first ordinary gate or output is blocked at the critical assignment by a later control that stays absorbing upon that flip, the bit cannot be critical. Recomputations inside ordinary gates cannot create a difference after all such routes have been blocked.

## No ordinary excess

For $p=0$ every entry is neutral throughout $z=0$, so the number $l$ of entries satisfies $`l\le 1+r`$ by [the path count from the guard](spares.md#why-even-one-spare-cannot-survive). When $`\nu=0`$, observation 1 gives at most $`r+l\le5`$ groups.

When $`\nu\ge1`$ we have $`r\le1`$. A single control gives one group. With two controls the one fork must split the path from $z$, each branch leading to one of the two controls without reconvergence. The rest of the circuit sees any selected bits entering before or at this fork only through the fork value. The same three-way test as in observation 2 excludes a proper nonempty subset there. If all enter there, one group suffices. Otherwise the fork carries only $z$ or its complement. At $z=1$ the two controls depend on disjoint selected sets. On each nonempty set the marker forces a conjunction or its complement, giving at most two groups.

## One ordinary gate in excess

Assume $p=1$. For $`\nu=0`$ distinguish the controls reachable by pure paths from $z$ or from any pure fork. There are at most three of them. Indeed $`r\le1`$, so either there is no fork, or it has two uses and the $z$ path either reaches it or contributes at most one additional control. Observation 1 gives at most four groups up to the fork and these distinguished controls.

The remaining controls, if present, are conjunctions on disjoint nonempty sets of selected bits occurring nowhere else in the pure part. They can all be made absorbing simultaneously at $z=0$. Every exit downstream of any of them through entries would then force a constant. At $p=1$ [only one ordinary pin can be forced](spares.md#constant-pins-and-exits). Thus these entries all lie on the one backward chain from that pin, without any other outlet along the way. Any later OR on the chain after the first such entry blocks its critical flip, since all pure signals start high and the later control is independent of its selected inputs. Therefore the first of these remaining entries might be OR and all later entries are ANDs. Combine the subsequent nondistinguished controls into a single conjunction, even across intervening ANDs. This adds at most two groups, for at most six.

If $`\nu=1`$, then $r=0$. Use observation 2. Unless one group suffices, all controls other than the one carrying $z$ have independent selected sets and can simultaneously be set absorbing. They again reach a single pin and lie on a single chain. At $z=1$ every control after the first selected entry must be neutral at the critical assignment, since otherwise it would hide the first critical flip. This includes the control of $z$ if it occurs later. The selected controls after the first switch individually to absorbing values when their conjunction fails. Each such value must be the complement of the **same** critical value at the pin, since the pin must change at every one-bit flip. Thus those controls act together by testing the conjunction of their variables. The first selected entry adds at most one more group. This proof allows negated controls.

## Two ordinary gates in excess

Now $`r=\nu=0`$. By observation 2, apart from the one-group case the selected controls are independent conjunctions. Every entry downstream of one of these controls via entries can be forced to a constant simultaneously at $z=0$, by making all selected controls absorbing at once. Let $d'$ count **ordinary receiving pins** at the ends of these paths. There is no output designation along them since the output at $z=0$ is nonconstant.

We have $`1\le d'\le3`$. In the simultaneous setting at most two ordinary gates can lose pins by constant propagation. If there were four receiving pins, two gates would each have both pins forced. The later of them in topological order would be constant, forcing another ordinary gate to disappear or the entire output to be constant. Propagation along additional entries preserves constancy. Either outcome is impossible. This argument counts all pins, even if several are fed by one entry.

For each selected control let its set consist of the receiving pins reached following entries only. These are nonempty subsets of a $d'$-element set. Two intersecting sets are nested, since a common pin has a unique backward chain of entries. There are at most $`2d'-1`$ distinct sets. Indeed one may add all singletons and the whole set to such a laminar family and order by inclusion. Every internal node in this tree has at least two children.

* Among selected controls entering at an OR there are at most $d'$. Each must be the **last** such OR on a path to some receiving pin. A later OR there is absorbing at the critical assignment and its control is unchanged by flipping this earlier selected bit. If every path has such a blocker the flip is invisible. Different last ORs require different pins. Keep a separate group for each of these controls.
* All selected controls entering at ANDs with the same set can be combined into one group. Their entries are on one chain in order. Between the first and last, no branch can reach a pin outside the set and every path from the first to any receiving pin must pass through the last. An intervening OR would absorb when all fresh bits are high and hide the critical flip at the first AND. Hence the intervening operations are all ANDs. Their other factors can be left in place when collecting the selected conjunctions. No earlier intermediate value in this segment is separately observed, since such a pin would belong to the first set and not the last.

There are therefore at most $`d'+2d'-1\le 8`$ groups. This completes the proof in all cases.

## Counting tables by a fixed number of selected bits

For a fixed core with minimum $c$, define $`\mathcal W_j(G)`$ for $`j\ge1`$ as follows. Use $j$ selected inputs, no spares, and the input $z$. The budget is $`c+j+3`$. Require $G$ everywhere at $z=0$ and $G$ times the conjunction of the $j$ inputs at $z=1$ off $T$. On $T$ at $z=1$ allow arbitrary values. Count only **different terminal tables** there and put $`M_j=|\mathcal W_j(G)|`$. This ignores no free $r_1,r_2,p$ variation on $T$.

At the original first cut write $Y$ for the set of all full YES endings. Deleting and restoring the ignored spares, with the payload already fixed, gives $`|Y|=M_t`$. For all $`t\ge8`$,

```math
 M_8\le |Y|\le 8^t M_8,\qquad 8^t\le S^{3/8} . \qquad (3)
```

For the upper bound, refine the partition into exactly eight nonempty parts by splitting as needed. Set all selected bits except one representative of each part high. Each fixed bit was essential at its turn by the marker with $z=1$. One reader per bit disappears and the first half stays nonconstant. The restricted circuit has cost at most $`c+11`$. Its table on eight bits recovers the original by substituting the group conjunctions. There are at most $`8^t`$ assignments of the labelled selected bits to eight parts.

For the lower bound fix **any** partition into eight nonempty parts. Form their conjunctions for exactly $`t-8`$ gates and feed them to an eight-input witness. This meets $`c+t+3=S`$ and gives a legal first ending. All eight-bit patterns are realized, so different reduced tables stay different. The restriction and substitution prove an exact union over the labelled partitions, allowing duplicates. No enumeration of circuit descriptions is used.

The proof is uniform in the core and does not require that the reduced experiment itself be an MCSP source at a different length. It keeps the **same** $G$, $c$ and terminal addresses. The count of full completions at the second cut is identical by the payload argument.
