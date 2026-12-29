# Two choices can disappear at every mixed gate

**Sharpness for the [three-match bound](triple.md).** On the very same labelled ordered split graph, one circuit hides two prescribed symbols at each of a linear number of centers, simultaneously. Every signal with ancestors from two or more rows agrees on the entire product of hidden choices. The physical outputs of pure row computations need not agree. This includes no inserted report and works with either prescribed selector. It disproves recovery of the full center labels from mixed outputs alone, even by an arbitrary joint decoder. It preserves the smaller common observation in the theorem.

## Fixing the two implementations

Use `eeb35dde75116c6810c5b5b0054146a5b5e6c319` for the [64-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets), [rank recursion](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) and [WINDOW construction](../l3-window/proof.md). The graph, charge, model and both closures are exactly as in [the statement](triple.md). Both widths use the same bounded groups and total predicate. Write $D$ for twice the number of crossing edges, with $D+1\le v/1200$ eventually. List in each group the boundary strings that admit a consistent internal edge assignment using enabled tuples. Require live lists and a common crossing assignment in their binary affine hulls. A coherent row suffices. Each covering table is affine in the addressed bit. Adding its equations within a group cancels internal edges, giving an equation valid throughout the hull. A common assignment would cancel all crossing contributions against the odd total charge.

Both constructions select a window of width $w$ of the sum of the local hull dimensions. Let $`Q=2^{\lceil\log_2\lceil(D+1)/w\rceil\rceil}`$. A padded balanced selector uses one physical NOT per depth on the OR of the active-flag and split-test conjunctions. At a level of $u$ nodes use $u$ products, $u-1$ ORs, one NOT and $2u$ child products. Total $4(Q-1)$ gates beyond the shared dimension thresholds, with $`k=\log_2 Q`$. At $`H=\lceil\log_2 P\rceil`$ the two choices give

| Width | Receiver computation | NOT cap | Total physical price |
|---|---|---|---|
| 4 | Reuse the selected start under successive hyperplane intersections. | $H-16$ | $`O(P^6)`$ |
| 7 | Reuse the affine projection and rank tests on unions of six bins, once per offset. | $H-17$ | $`O(P^6)`$ |

Indeed $`P=16v\ge19200(D+1)`$, and $19200w$ is respectively at least $`2^{16}`$ and $`2^{17}`$. Width four uses $`O(P^2)`$ gates at width zero and $`O(P^3)`$ plus $O(P)$ shared children per positive width. Width seven uses the candidate [equation (3)](../l3-window/proof.md#price-including-selection), whose split sum for $N$ groups is $`O(\sum_{b=6}^{N-1} b^5(N/b)^4)=O(N^6)`$, plus $`O(N^6)`$ terminals, thresholds and seven offsets. In both cases these are prices for the entire decision, with the $O(P)$ group enumeration included. Width seven relies on the stated WINDOW argument at the pin. This is an application, with no independent review claim.

## Which step can forget a symbol?

With ordinary direct ANDs for each enumerated assignment, the mixed terms can record far more than the boundary lists. Yet pinning both ends of an **internal** edge consistently does not affect any list on otherwise saturated inputs. The other internal labels can be chosen arbitrarily. Thus already in the supplied implementations, no receiver using only the group lists, ranks, flags or later gate values can recover these internal bits on the tests below. One must also test the intermediate gates of the enumeration.

Let $C$ be the vertices incident to crossing edges, $`|C|\le D`$. Pin all stars at $C$ consistently, for example to zero. At most $D$ stars are pinned and the resulting saturated word has rank zero. All further consistent pins also have rank zero and the transcript stays fixed. For either selector $`D+1\le w2^k`$. For large orders $k\ge1$ by connectedness and bounded group sizes. Thus $`D\le14(2^k-1)`$. This is a common terminal context of the type in [the proof](triple.md) for any $r\ge14$. The numerical cleanliness guarantee can be weak for large $r$, but this particular pinning loses at most $5D$ vertices. If using only strict drops, instead pin endpoints of up to $w$ still unpinned crossing edges whenever the rank is at least $w$. Every such step drops the selector index, and ends with rank below $w$. The argument works for that context too.

Outside distance two from $C$ there are at least $v-17D$ vertices. Choose a maximal set of centers there at pairwise distance at least three. Greedy selection gives at least $(v-17D)/17$ centers. Their closed stars are vertex-disjoint, lie within groups and have no pins at any star vertex. Edges may join different stars. Take any $m$ of these centers, using $r\ge\max(14,m)$ if needed. Fix a pair of distinct four-bit symbols at every site of the pool **before** evaluating the circuit. Each match sets one of those two symbols at each of the $m$ centers. Nonselected sites remain saturated. These $`2^m`$ matches have identical lists and selector words.

## A local circuit whose mixed outputs also agree

Contract every chosen five-vertex star of the pool inside the group enumeration. For each fixed assignment $y$ of the noncentral edges incident to its four neighbors, count each edge once, including an edge joining two of them. There are at most twelve such edges. Write $A$ for the center row and $`B_j`$ for the two-bit set of allowed addresses on arm $j$ at the neighbor after fixing its other three bits by $y$. These are raw neighbor ports. The required table bit is

```math
[A\cap\prod_{j=1}^4 B_j\ne\varnothing].
```

Require the four same-row clauses $`[B_j\ne\varnothing]`$. For each collection of four nonempty subsets $`T_j\subseteq\{0,1\}`$ use one clause

```math
\left(\bigvee_{x\in\prod_j T_j} A_x\right)\lor
\left(\bigvee_{j,\ b\notin T_j}[b\in B_j]\right).
```

A consistent $x$ satisfies every clause, either through the center or a permitted value outside its side. Conversely if all the sets are nonempty choose $`T_j=B_j`$. This gives exact contraction even on gap inputs. In the remaining enumeration use only these table bits and the untouched rows. Shared edges use a single common assignment. No other occurrence of a contracted raw input is needed outside its star. The resulting list bits agree on the **whole cube** with direct enumeration.

There are $`4+3^4=85`$ clauses. They contain eight literals for nonemptiness, $`4^4`$ center literals in total and $`4\cdot 2\cdot3^3`$ outside literals, hence 480 occurrences. A binary OR tree for each and an AND tree over the clauses cost $480-1=479$ physical gates per assignment. This totals at most $`479\cdot 2^{12}`$ per star, before any sharing. All are positive. The remaining enumeration is bounded per group. Thus both complete prices stay below $`P^8`$ eventually, with no change to the NOT budget.

The order of the ORs matters for the observation. On a matched star, **for every** $y$, the center is a singleton and each $`B_j`$ is exactly the corresponding singleton. For every clause choose one true literal on each of the two prescribed matches. Put these literals first, using only one copy if they coincide. Then add all remaining literals by a left-associated OR. At the first binary OR the result is already one on both matches. Every subsequent OR and every combining AND is one on both. All possible variations in the local inputs therefore disappear before any mixed gate can record them. Every mixed gate elsewhere also agrees, since all downstream inputs from these stars are their table bits. This holds jointly for every subset of the pool in the stated contexts. By [the upper bound on fibers](triple.md), the multiplicity $`2^m`$ is exact even on the larger domain of all $`16^m`$ matches.

## Deleting redundant messages

The two receivers need only the list bits. Remove report outputs, unused computations and all raw bypasses. Any remaining circuit using those same lists alone sees the same data on the hidden product. Pruning outside the star tables or sharing already identical signals cannot create a distinguishing value. There is also a direct test that the local clauses are doing work in the answer, even when the receiver can be redesigned using only the remaining table interface.

- **Removing a literal from an OR.** For a center literal $`A_x`$ choose a coherent row with that symbol and the fixed hanging assignment. No outside literal fires. For a particular outside literal choose the coherent symbol equal to it on that arm and inside $T$ on every other arm. Only that literal fires. The two-entry nonemptiness clauses have the same singleton test. Deletion loses the only true star entry, since all other assignments disagree at some neighbor. The resulting table is empty, as it would be with an empty center row, which is negative by constant tables. All other data can remain identical.
- **Removing a whole product clause.** Fix the neighbors to their prescribed off-center labels and let their star-edge sets be $`B_j=T_j`$. Use at the center the parity equation opposite to the sum of the fixed singleton coordinates of $T$, summing just those coordinates. With none fixed this means the empty row. It excludes the whole box. The word is negative by slopes on exactly those fixed arms, corrected by spanning-tree offsets. Every other product clause holds. If its box fails to contain $T$ it has an outside witness. A strict enlargement permits flipping a formerly fixed bit and hits the opposite parity. With the clause deleted, this table has precisely its one entry at $y$, as for a coherent singleton word with those same hanging labels. Any other $y$ makes some neighbor list empty.
- **Removing a nonemptiness clause.** Make the associated neighbor row empty, the center full and the other neighbor lists full on their arm with the prescribed off-center bits. All product clauses hold. Removing this clause for the entry at $y$ admits exactly that entry when the other entries are unchanged. The original word is negative by a sole defect at the empty row.

For each test extend the hanging labels to the remaining graph in advance and take all untouched rows from that assignment. A received table indistinguishable from a coherent assignment forces acceptance. Thus the individual clause and literal deletions above fail even as promise operations. The controls concern removal from this implementation. Algebraic redesign can change which mixed bits are exposed. No global gate minimum is asserted.

## Transfer boundary

The raw-port cut before processing each center is a one-way equality cut, $f=16m$ and $h=0$. It has the exact labels in [the stability result](stability.md). A cut after local processing may have many returning neighbor values or can exclude pure wires that carried the labels. Charging the same pure labels at every later mixed cut fails, even with the correct family and all costs paid. This rules out full recovery from mixed signals alone. The explicit selectors have fixed savings and $`2^k=\Theta(P)`$ by bounded group size and connectedness. What survives with $`2^k=o(P)`$ is the universal two-symbol observation and the near-equality result, wherever their hypotheses hold. For a stronger NOT bound one must force additional independent costs on one DAG or force a relation between the surviving mixed observations and its NOT inputs.

[Triple.lean](Triple.lean) verifies the local choice-of-sets implication in a more general predicate formulation. [triple.py](triple.py) tests all $`2^{24}`$ local inputs, every hidden pair, every literal and clause, and the two capacity estimates. The grouping, full DAG realization and embedding of the controls in the two closures are hand arguments.
