# One shared NOT can block every exchange at a matching gate

SIGN · neg-dec25 · 26 December 2026 · [reuse](../../../../../../OBLIGATIONS.md) · follows [neg-sign (3)](https://github.com/amcnamara/research-complexity/blob/afe0a2195debf4deb4561b6d858189b0908a9134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign/proof.md#a-size-inequality-for-boolean-dags)

**No.** Requiring rejection of every board without a perfect matching still leaves one-sided negative tests indispensable for the proposed exchange. There is a total, single-output matching circuit with exactly one complemented wire, two live consumers and one marked original gate through which all tested permutations pass. On each tested permutation even the **signed** proof pieces touch disjoint rows. Every pair of distinct tested permutations gives two failed exchanges. The positive unions can be heavier than the minimum, and the same complemented gate rejects them regardless of how its false input is certified.

On disjoint cycles the circuit is linear and the marked gate needs exponentially many classes for pairwise exchange. On expanding hosts the same obstruction covers the entire parent switch distribution, with circuit cost at most twice the monotone matching cost plus linear overhead. That monotone cost may be exponential. These statements concern the specified mark. They do not rule out selecting other marks or redesigning the circuit.

For the quantitative inequality with repeated private rows and a separate conflict charge see [the companion bound](bound.md).

## Inputs and switches

Use a simple bipartite core with shores of $k$ labels each, $`n=2k`$ core labels, bounded degree, no isolated vertices and $h$ edges. For each core edge $`e=ij`$ with left label $i$ and right label $j$, adjoin two private labels. The following table specifies the allowed arcs on this edge. Each arc is one bit in a bipartite board from a tail row to a head column. Each core loop is shared across its incident edges.

| Tail | Loop | Other arc |
|---|---|---|
| $i$ | $`L_i`$ | $`l_e`$ to $`U_e`$ |
| $`U_e`$ | $`u_e`$ | $`a_e`$ to $j$ |
| $j$ | $`R_j`$ | $`r_e`$ to $`V_e`$ |
| $`V_e`$ | $`v_e`$ | $`b_e`$ to $i$ |

There are $`m=n+2h`$ rows and columns and $`N=n+6h`$ independent input bits. Denote true perfect matching on this board by $P$. Each core matching $X$, including the empty one, gives a word $`W_X`$ by replacing all four loops by all four arcs on each chosen edge. These words are tests only. All $`2^N`$ assignments are legal. Other permutations can use longer cycles.

## The circuit

For left label $i$ let $`E_i`$ be its incident edges. The inside chooses one of the following terms at each $i$.

```math
D_i=L_i\land\bigwedge_{e\in E_i}u_e,\qquad
H_i=\bigvee_{e\in E_i}\left(a_e r_e b_e\land \bigwedge_{f\in E_i\setminus\{e\}}u_f\right).
```

Juxtaposition denotes AND. Use one shared NOT, with

```math
G=\bigvee_e(a_e v_e)\ \lor
\bigvee_i\left[\left(\bigwedge_{e\in E_i} u_e\right)\land\left(\bigvee_{e\in E_i} l_e\right)\right],
\qquad z=\neg G.
```

Fix a left label $p$. At that label use $`(D_p\land z)\lor(H_p\land z)`$, with the same $z$ on both branches. Elsewhere use $`D_i\lor H_i`$. Mark the gate $A$ conjoining these results. The outside test $B$ is a second copy of a monotone circuit for $P$, applied to the following projection of the board.

* Feed one to $`L_i,a_e,r_e,b_e`$.
* Feed $`v_e`$ to **both** private loops $`u_e,v_e`$.
* Keep $`l_e,R_j`$.

Let $T$ be the OR of all within-row pair products and all $`a_e v_e,u_e b_e`$. The final circuit is

```math
(A\land B)\lor(P\land T).
```

Use binary AND and OR, free constants and wires, arbitrary depth and fan-out. If a monotone implementation of $P$ costs $S$ gates, this uses $`2S+O(N)`$ gates at fixed degree, including one NOT. The extra terms per left label cost at most quadratic in its degree, and the row tests have bounded degree too. No matching oracle is free. An explicit finite implementation always exists by OR over all supported permutations. On disjoint core edges $P$ is just the AND over edges of the choice between the four loops and the four arcs.

## Why the projected copy is sound on overloaded inputs

Suppose $`A\land B`$ accepts. Select a true term per left label, and let $F$ consist of the edges chosen via $`H_i`$. At an active edge $`e\in F`$, $`a_e=1`$ and $`G=0`$ force $`v_e=0`$. In the projected board **both** private loops are absent. The rows and columns of the two private labels force all four arcs of this edge into any projected permutation. In particular $`l_e`$ really is present. These forced cycles are disjoint, so the choices cannot conflict at a right label.

At each idle left label all incident $`u_e`$ are present in the original board. Since $`G=0`$, all its $`l_e`$ are absent. It must loop in the projected permutation and its real loop was required by $`D_i`$. Every left row and column is now taken. Each remaining private label must loop since its two-arc path would otherwise use a left row or column. The remaining right labels must loop too. The corresponding $`v_e,R_j`$ are genuine input bits. All unselected $`u_e`$ and all selected $`a_e,r_e,b_e`$ were supplied by the inside choices. Thus the projected permutation works verbatim in the original board, with no weight premise.

Conversely, any board containing a permutation and having more than $m$ ones has a row collision. At weight $m$, a permutation uses both arcs of each private path or its loop, by the private row and column constraints. If the two paths of every edge agree on activation, the permutation is a switch word. Otherwise $T$ detects the mismatch. Hence $`P\land T`$ covers every positive case except the switch words, and is false on those words. On $`W_X`$ the choices in $A$ are precisely $X$, the guard is off and the projected board still contains this permutation. This proves exactness on the full cube.

## Proof pieces and all crossed pairs

A signed proof retains both children of a true AND or false OR and one sufficient child of a true OR or false AND. At NOT it reverses the required bit. At $`W_X`$ every positive output proof goes through $A$ and $B$ because the other disjunct is false. Their positive supports are

```math
\begin{aligned}
I_X&=\{L_i:i\text{ unmatched}\}\cup\{u_e:e\notin X\}
 \cup\{a_e,r_e,b_e:e\in X\},\\[0pt]
O_X&=\{R_j:j\text{ unmatched}\}\cup\{v_e:e\notin X\}
 \cup\{l_e:e\in X\}.
\end{aligned}
```

The choices in $A$ are forced. The projected copy can use only the indicated true bits. Every selected bit must occur positively somewhere, since removing an unmentioned positive bit preserves the proof and destroys the permutation. Thus multiplicities in the second copy cause no ambiguity in the supports.

At a selected edge certify $`a_e v_e=0`$ by the missing $`v_e`$, and elsewhere by the missing $`a_e`$. For the left terms of $G$, at matched labels use the missing $`u_e`$ of the chosen edge, and at unmatched labels all missing $`l_e`$. In fact these choices of negative rows are forced. Each belongs to a row of $`I_X`$. No negative occurs outside. The two pieces therefore have disjoint row sets, and the inside contains exactly $k$ core rows, one unmatched left or its matched right replacement per left label. This is a balanced occurrence in the sense of the parent.

Paste $`I_X`$ into the context certified by $`O_Y`$. The positive union has weight

```math
|I_X\cup O_Y|=m+|X|-|Y|.
```

These are disjoint **bit** sets even when the rows overlap. If $`e\in X\setminus Y`$, the missing $`u_e`$ would require $`l_e`$, which is absent. If $`e\in Y\setminus X`$, row $`V_e`$ is empty. Either way there is no perfect matching. Moreover $`G=1`$ in the first case via $`a_e v_e`$. If $X$ is a proper subset of $Y$, some previously unmatched left label supplies the second type of term in $G$. Thus changing the negative justification cannot save the exchange. The rejection is semantic.

For one core edge the inside with that edge active and the outside with it idle give $`\{a_e,r_e,b_e,R_j,v_e\}`$. This board has five ones on four rows, misses row $i$, and has $`G=1`$. Reversing the roles gives $`\{L_i,u_e,l_e\}`$, also rejected. More generally take the empty matching and a singleton incident to $p$. Each use of $z$ is live under both constant replacements. Setting that use to zero loses the corresponding equal pair. Setting it to one accepts the corresponding unequal pair.

**Price of the failure.** A class in which all such ordered exchanges work contains at most one switch word. Even disjoint core edges require $`2^k`$ classes for that one marked gate and no shared rows, with linear gate cost. For disjoint edges each inside proof needs at least $k$ distinct negative addresses to hit all conflicts with opposite positive pieces. Flipping one edge in the outside introduces just one conflicting tested bit, $`l_e`$ at an idle edge or $`v_e`$ at an active one. Together those $k$ addresses suffice. Only one NOT gate is charged.

## Checks

[Transfer.lean](Transfer.lean) models a permutation by two selected half-path sets. At each core label the incident selected outgoing and incoming counts agree and are at most one. Idle labels require loops. A private label takes either its two arcs or its loop. This is equivalent to row and column coverage exactly once, by the local incidence argument above. `forced` and `guarded_sound` verify the projected transfer with arbitrary board weight. `hybrid_equal` verifies the necessary equality of switch sets. `hybrid_off_iff` verifies exact detection by the same guard. From the repository's `lean/` directory run `lean --trust=0 -DwarningAsError=true` with the absolute path to the file. Pinned Lean 4.19.0 with Std passed. All four printed axioms lists contain only `propext`, `Classical.choice` and `Quot.sound`. The Boolean syntax, completeness, model equivalence and counting arguments are hand proofs.

Run `python3 -B control.py` here. [The check](control.py) builds a named binary DAG using whole-permutation terms for its two monotone copies and checks answers independently by pairs of half-path sets. It tests both consumer overrides, signed proof supports, all switch exchanges and the row-and-column control on heavier boards.

| Core | Bits | Gates | Permutations | Switch words | Ordered pairs | Overweight pairs | Boards checked for exactness |
|---|---|---|---|---|---|---|---|
| One edge | 8 | 38 | 2 | 2 | 4 | 1 | All 256 |
| Two disjoint edges | 16 | 107 | 4 | 4 | 16 | 5 | All 65,536 |
| Complete two by two | 28 | 311 | 9 | 7 | 49 | 14 | 294 targeted |

The last set tests permutations, single-bit changes from them and pairwise unions. These are finite checks, with no exhaustive large-host claim.
