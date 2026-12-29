# A circuit attaining the port bound

We give both upper bounds in [the comparison](dense.md). Use the [parent row and column layout](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/grid.md#two-groupings-of-the-same-physical-bits). All inputs below come from the same print. We count every aggregation, selector and interface. All estimates are uniform in the set of targeted arrays.

## First, ordinary cost

Use the OR of all $`2s`$ raw bits in each row, and the original alternating tree, starting with OR, on the $s$ **representatives alone** of each column. These cost less than $`2k+k`$ gates. The old column tests have every partner zero, and on new tests a selected column must ignore its partners. Row tests still read all bits. The selector and label calculations detailed below take $`O(m)`$ more gates. This proves $`C(Y_{\mathcal A})\le 3k+O(m)`$.

## What a targeted column must do

For stability write $`2h=\log_2 s`$. At an untargeted cell keep the parent pair OR, used by both its row and its column. Use the original balanced tree in each such column. On $E$ each pair OR is plain and stays ordinary, then every level of the tree flips its gate when frozen. Odd levels therefore give the complement of the OR of the underlying bits, positive even levels give the OR. This is a calculation on actual approximate operands.

A targeted column must use only representatives for the ordinary tests. Simply deleting the pair gates loses the induction. Its first raw ORs now stay ordinary. Even at height two a singleton one then gives the same frozen NAND value as all zeros.

Keep the first OR level on the raw representatives. In the original tree pair the levels $`(2,3),(4,5),\ldots,(2h-2,2h-1)`$. For each such pair replace

```math
(A\land B)\lor(C\land D)\quad\longmapsto\quad
(A\lor C)\land(B\lor D).
```

The cost is three binary gates on either side, using each child once. This changes the unrestricted function, for example on $`(1,0,0,1)`$. But every required ordinary test of this column has just **one** selected representative and the original sibling settings. Off the selected path, complete constant subtrees still give their constant. On the path the four arguments in order are one of

```math
(z,1,0,0),\quad(1,z,0,0),\quad(0,0,z,1),\quad(0,0,1,z).
```

Both formulas return $z$. Induction from below proves the required ordinary output through these levels. At the remaining top AND, first insert one plain $`u\lor u`$ on each of its two incoming signals. These are ordinary identities. This prescription includes $`h=1`$, where there are no paired levels.

On $E$, once frozen, the first ORs still give the OR of their raw inputs. Each crossed pair of levels now takes the NORs of the indicated pairs followed by NAND, giving the OR of all four inputs. The two final copies complement their signals and the frozen top NAND again gives OR. Every computed input to a gate in this induction comes from a plain binary. [Levels.lean](Levels.lean) checks the ordinary path settings, the induction through arbitrarily many crossed levels and the top step. We use the resulting frozen column to account for all representatives of that column.

## Recovering the partners and forcing the handover

For each targeted row pair its $s$ **partners with one another** within that row. Give each pair a single plain OR. These $`s/2`$ gates are shared between the following two uses.

1. A partner tree above them uses the original alternating levels starting with OR. The height is $`2h-1`$, so after freezing it gives the complement of the OR. One plain $`u\lor u`$ restores the OR on $E$. This tree has no ordinary duty except to precede the switch.
2. Each pair gate also feeds the row calculation below, alongside the individual raw representatives.

Join **all** column roots and all corrected partner roots by plain ORs into a single signal $j$. Use one NOT and the plain gate $`c=j\land\neg j`$. For each row start a chain of ORs at this same $c$, taking as further inputs its shared cell ORs if untargeted, or its raw representatives and shared partner ORs if targeted.

Use [the guarded wrapper](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/switch.md#which-gates-can-change) on the row, column, partner and switch outputs. Concretely insert a shared OR with zero at each computed interface to the wrapper and after each wrapper binary before use. No wrapper gate hits off $`T'`$. It applies its ordinary function to the current interface values at every prefix, since a frozen gate already has frozen parents. The unguarded part uses only noncolour name digits, computed binaries and a NOT. It cannot start the raw token instructions of the basic law. Outside $`E\cup T'`$ the full circuit therefore remains ordinary. This uses the law on the whole promise.

On $E$ the following two cases cover every prefix, including the two sides of the step freezing $c$.

* Until $c$ freezes, it is zero. The NOT is exact even during changes to $j$. No row chain gate can be frozen because of its physical dependence on $c$. The first pair gates and raw representatives still give the correct inputs, so the row outputs give all the ordinary ORs.
* When $c$ freezes it becomes one, as $j$ is plain. Every column and partner tree must already be frozen. Their ORs cover exactly the raw positions covered by the rows. Read these results instead. All row chains may henceforth change without affecting the answer.

The argument places no ordering assumption on gates incomparable in the DAG. The extra gates creating the dependence are included in the count.

## Reading a single label

Read the dense marker pairs first, then the old mode marker, then use the common-row branch. In ordinary computation and outside $`E\cup T'`$ the switch is zero.

* For a dense test, select the marked column in the indicated layout by its printed one-hot bits. AND the individual row outputs with the printed dense mask bits and OR those results. This gives exactly the OR over $Z$, since the dense records consist of complete groups and the mask selects the required banks. Return (2). The mask can select either list independently of the tested column. The selected column is targeted and ignores even a partner set to one in that same cell.
* For an old grid test use the OR of all row outputs, the AND of the selected row outputs or the AND of the selected column outputs as specified by the mode. A selected column in the last case uses the neutral path calculation or the unchanged tree on cell ORs with partners zero. Use the printed selection bits to neutralize unselected groups.
* For $E$ use the indicated side of the switch to form the bank ORs. Include the remaining $`4w(m-1)-2k=O(m)`$ noncolour name bits directly. Distinguish the predecessor template by the high arity bit of a noncolour predecessor, using OR. In that template return one just if either recovered predecessor name is zero. Otherwise compare the digitwise OR of the two recovered successor names with the first colour successor name. These are exactly the [two template labels](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#common-errors-on-sensitive-pairs), as each list has at most one nonnullary noncolour record.

There are three fixed dense layouts, each with $`2k/s`$ row and column selection bits. All mode and group operations, imports of computed signals and their guards take $`O(k/s+1)`$ gates. Completing and using the bank ORs, including the arity scan and all remaining protection, takes $`O(m+w)`$. These costs include the readout for the ordinary bound above, where only row outputs are needed for the common branch.

## Physical count for stability

| Operations | Upper count |
|---|---|
| Untargeted pair ORs, columns and seeded row chains | $`3(k-a)`$ |
| Targeted representative columns, including top copies | $`a+a/s`$ |
| Partner ORs shared by the two uses | $`a/2`$ |
| Partner trees including final copy | $`a/2`$ |
| Targeted row chains, including their first gates | $`3a/2`$ |
| Join, NOT, switch and protected readout | $`O(m)`$ |

Thus $`U(Y_{\mathcal A})\le 3k+a/2+O(m)`$. With [the lower bounds](ports.md) this gives (1). The leading loss on the enlarged family is exactly the price of releasing targeted representatives from their early mergers, even though the later ordinary and frozen calculations still share physical gates.
