# What is left before a split or transmission?

Use the terminal circuit of [local elimination](local.md) with $`s\ge2`$ entry gates, $b$ local binary gates and $c$ local sources sent across the map split. Only the local cost is being bounded. Fix one topological order of the entire circuit, including the unconstrained other holder.

## Two counts on the same graph

Cut the wires **into** all entries. On the chosen side keep each local path from an entry to a first sent source or to the output, stopping at that first exit. Call their union $H$. Equivalently, make the sent vertices and any local output sinks before retaining these paths. Every entry reaches such an exit. Indeed program its projection and fix every other surviving variable to the value forcing its own entry constant. A path carrying that difference to the output cannot use another entry. It reaches the output locally or encounters a first sent source. In particular the output is not itself an entry, since forcing it would destroy another projection.

Write $h$ for the nonsource vertices of $H$, counted by number, and $q$ for its number of sinks. Then $`b\ge s+h`$, $`q\le c+1`$. Let $`D_*`$ count edges in excess of one outgoing edge per nonsink. An internal split has at least two successors in $H$. There are at most $`D_*`$ splits. The input slots give

```math
s+h-q+D_*\le2h .
```

Starting at any entry, follow the unique edge until the first split or sink, including that final vertex as its **stop**. Choose any $t$ entries and let $z$ be their number of distinct stops. This gives one bound

```math
z\le D_*+q,\qquad h\ge s+z-2q. \qquad (2)
```

For a second bound keep only the edges traversed on these $t$ prefixes. This subgraph $J$ is a forest directed towards the $z$ stops. Every nonterminal vertex has just one successor in $J$. Once paths meet they share the rest of the prefix. The sources of $J$ are exactly the selected entries. Write $M$ for the number of vertices with two incoming edges of $J$ (merges) and $R$ for the number with one (unary vertices). Each unary vertex is an actual binary gate, with one input port **outside this prefix computation**. Its side signal may come even from a split in the larger graph. Comparing the two edge counts gives

```math
2M+R=t+M+R-z,\qquad M=t-z,\qquad h\ge M+R. \qquad (3)
```

We will use the maximum of the two bounds. A gate counted in both is still one gate.

## Why the tree description applies to shared gates

Fix a control setting and kill all entries except a chosen few by fixing their own data bits to their direct forcing values. For the moment treat the remaining entries as independent supplied bits. If an output changes, following a changed operand at every gate traces the change to a supplied bit. No other raw occurrence of the selected data variables exists. Any such route follows a retained path at least until the first sent source or the output. In particular no dependence can leave a prefix strictly before its stop and get back to the output without producing a split or an earlier transmission. This remains true when a sent value later returns many times.

Consequently, for two chosen entries with the same stop, their paths up to the first meeting give two unary functions of the separate supplied bits. The meeting has its fixed binary table, and the output is a unary function of its value. For three chosen entries in the same tree use their two meetings in order. Side inputs off that three-leaf tree cannot carry any of the supplied bits before the relevant meeting. A side input so influenced would give a second route or an earlier meeting. A bypass to the root would give a route avoiding the common prefix. Both contradict the construction of $H$ and $J$. This applies also if a meeting is the stop itself. It allows arbitrary reconvergence and interaction after the stop.

To apply the description to real inputs we must separately check whether an earlier variable affected the **enable** of a later entry. At an entry the data literal is ANDed, up to signs, with its other input. This input has no dependency on its own data bit, whose sole direct use is here. It cannot depend on data with later entries either. For fixed controls and fixed earlier data it either passes a fixed literal of the input or blocks it. If the answer can distinguish that input for some continuation of the later data, blocking is impossible. Once enabled, the sign of its transmitted literal is fixed by that physical gate in every setting.

## Successor bound

Select a last entry in the topological order and use its bit $l$. Count the entries outside its row, so $`t\ge s-2r`$. Their stops are distinct by the following form of the [checked last-entry proof](https://github.com/amcnamara/research-complexity/blob/377681ab4c4a913d2ba13162e5507f86a5ad8576/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-gate-count/review.md#testing-a-shared-path-before-its-first-split).

Suppose two of them, $a$ before $b$, have a common stop. Fix all other data to their killing values and request $`a\oplus b`$. The later entry must pass $b$ for both values of $a$, and the earlier one must pass $a$. Both unary input maps and the unary map after the meeting are nonconstant and hence bijective. The meeting is XOR type. Now permit the last bit to vary and request $`b\land(a\oplus l)`$. For each $a$ set $`l=\neg a`$ to expose $b$. The last entry cannot affect either earlier enable. Hence the entry for $b$ transmits for both values of $a$. The entry for $a$ also transmits since the answer depends on it. Fix $l$ to its killing value. This leaves the product of $b$ with a literal of $a$, so again the unary maps are bijections. That truth table has one accepting input and cannot result from XOR with such maps. This proves the claim even if $a,b$ are in the same field.

Using (2), $`b\ge 3s-2r-2q`$ where $b$ again denotes gate count. Since $`q\le c+1`$, (1) implies for every original placement

```math
b_S+3c_S\ \ge\ 3n-2r-2 . \qquad (4)
```

The elimination payment alone suffices if $`s\le1`$.

## Predecessor bound

Use the [first-failure settings](lists.md). Leave the last two entries in topological order out of $J$, so $`t=s-2`$. Write $l,k$ for those two later data bits with whichever signs are specified by each test. All data bits other than the selected leaves and witnesses are always fixed to their killing values. The following arguments apply to the forest **before** those data fixings. They count existing gates without reclassifying vertices of $J$ after a substitution.

### Each leaf in a nonsingleton tree needs a sign change

Take a leaf and any leaf from the opposite input of its first merge. Call the earlier variable $a$ and the later $b$. We can require the product of either literal of $a$ with either literal of $b$. More precisely, for literals $A,B$ use

```math
B\land(l\lor A)
```

with the sign of $l$ chosen to be zero at its killing value. With $`l=1`$ this exposes $b$ for both values of $a$. The earlier entry must transmit since $a$ is essential. Thus, when the witness is killed, both entries pass their fixed literals, and the two paths and output suffix at the meeting must be bijective unary maps because both variables are essential in $`B\land A`$.

Change just the sign requested on the chosen leaf, again using the corresponding test controls. The physical meeting must now distinguish the other input in the opposite row. If the chosen path presented the same literal in both tests this would be impossible. Permuting the other input and complementing the output cannot turn a constant row into a nonconstant one. Every AND-type section that transmits its input has one fixed sign. Thus somewhere on the chosen path strictly between its entry and this first merge there is an **XOR-type** unary vertex. Each such path belongs to one leaf only.

### Consecutive merges need a gate between them

Suppress the unary vertices of $J$ to view each nonsingleton tree as a binary tree, retaining any terminal unary chain separately. Take two consecutive merges in it. Choose one leaf below each child of the lower merge, and a third below the other child of the upper merge. Write $a,b,c_0$ for their variables in chronological order, irrespective of tree position. Use the two functions

```math
c_0\land(l\lor(b\land(k\lor a))),\qquad
c_0\land(l\lor(b\lor(k\land a))).
```

Take the sign giving $l$ value zero at its killing value. For $k$ choose the sign giving zero there in the first test and one there in the second. At $`l=1`$ both tests expose $`c_0`$ for every $a,b$. With $`c_0=1`$, $`l=0`$, set $k$ to one in the first test or zero in the second to expose $b$ for either $a$. Both witnesses have later entries, so these checks force transmission of fixed literals at the two later selected entries. Dependence on $a$ forces transmission at the first as well.

Kill both witnesses. Now the two answers on the three freely varying bits are

```math
c_0\land b\land a,\qquad c_0\land(b\lor a).
```

All inputs are essential in both tests. If the two merges were directly connected, their fixed composite would be the same ternary table in both cases, with only unary bijections on its three inputs and output. The number of ones could only stay fixed or be subtracted from eight. The two counts are one and three. Thus a unary vertex is needed on **each** edge between merges of the suppressed tree. These vertices are separate from the required leaf vertices. No order of the three leaves within the tree was assumed.

### Suppressing an input costs another gate

In each nonsingleton tree take a bottom merge with two leaf children in the suppressed tree. Name the earlier and later inputs $a,b$. Apply the test $`b\land(l\lor a)`$ again, **now choosing the sign of the late witness to be one at its killing value**. Before killing it, the setting $`l=0,b=1`$ shows that the earlier entry must transmit. The setting $`l=1`$ shows that the later entry must transmit for both values of $a$.

At the killing value the required output is just $b$. The second path and the output suffix at the meeting must be bijections. If the earlier path also transmitted, both input bits at the meeting would range independently. Its table would then ignore its first port, impossible for a genuinely binary gate. Consequently the earlier path blocks its input somewhere **after** the enabled entry and **before** this merge. A path of XOR sections always transmits. There is an **AND-type** unary vertex there, distinct from the XOR already required. Choosing one bottom merge per tree suffices.

### Count every extra vertex once

A component with $v$ leaves, $`v\ge2`$, has $`v-1`$ merges. There are $v$ exclusive leaf paths, $`v-2`$ edges between merges and at least one additional blocking gate just proved. These give $`2v-1`$ unary vertices. A one-leaf tree also needs at least one unary vertex, because its entry is unsent, is not the output and has just one successor in $H$. In total $`R\ge 2t-z`$. Combining (2) and (3) gives

```math
h\ge 3t-2z,\qquad h\ge s+z-2q,\qquad
3h\ge 5s-6-4q.
```

The last inequality adds the first bound to twice the second. It counts the same $h$ with coefficient three. The credit for steps of (1) is at least the needed $`8/3`$ per deleted pin. Therefore, also including the trivial $`s\le1`$ case,

```math
3b_P+9c_P\ \ge\ 8n-10 . \qquad (5)
```

[Merges.lean](Merges.lean) checks the exposure calculations and the three local obstructions. The tree extraction, physical path hypotheses and the use of unblocked entries are hand proofs.

## Simultaneous cost

Apply (4) and (5) to the **same starting circuit** on the full unique promise, with the same fixed placement. They use different subsets of promised settings but bound **disjoint local payments** in the original circuit. The minimizing circuits inside the two proofs need not agree. For $`G=b_S+b_P`$ and $`C=c_S+c_P`$ we obtain

```math
3G+9C\ge17n-6r-16 . \qquad (6)
```

[Budget.lean](Budget.lean) checks the component and forest sums and the implications from the slot counts to (4)–(6). Here $`2n=N-o(N)`$, so $`C=o(N)`$ forces $`G\ge(17/6-o(1))N`$. For example this exceeds $`(5/2+1/4)N`$ for all sufficiently large widths along any such sequence. Restricting a separator for the larger common-colour promise to the same unique instances proves the identical inequality. No communication-to-gate addition is used.
