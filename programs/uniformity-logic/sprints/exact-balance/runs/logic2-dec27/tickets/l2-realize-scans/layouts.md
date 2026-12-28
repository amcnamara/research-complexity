# Two vertical orders with the same short words

Work with the [shorter accepting guess and periodic digits](sizes.md). This construction uses the [actual physical scan layout](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and the [single-square checks](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero). The two layouts occupy the same named-size budget. They differ in the vertical order of the rows. Neither needs to give a global solution.

## Spare columns and a closed sequence of tags

Let $Q$ count all finite control states of the physical machine, including its timer and test control. Set
```math
 B=Q!,\qquad N=QB+1,\qquad b=\left\lfloor\frac{t}{1000(N+1)}\right\rfloor .
```
Here $`t=S(g)`$, $`s=S(j)`$, $`H=s-t\ge t`$, $`B\mid H`$. Use sufficiently large $j$, in particular $`b\gt Q+2`$.

Take one genuine accepting computation on the shorter schedule. Its $t$ rows, indexed from zero through $`t-1`$, include the accepting stop. The number of columns ever visited by any physical head, even counting the whole prefix up to its furthest position, is $`o(t)`$. Indeed the [ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) spends $`2g+3`$ setup moves and $`(g+2)^d`$ timer ticks. The timers stay in the interval from zero to $`g+1`$. The unary test takes at most $`C_0(g+2)^6`$ active ticks, including preparation and all scans, then holds until the relay. Thus the furthest head position is bounded by $`2g+3+C_0(g+2)^6+1`$ and $`d=6+C_0\gt6`$. We use this stated hold convention. In particular, for large $j$ all heads remain strictly before column $b$. We may display the actual tape fields on width $s$ by extending blank columns, without appending any machine steps.

A row tag contains the old state and an indexed joint instruction or the final stop. Temporarily retain just the instructions as directed edges between control states. For this projection ignore the read requirements, which will be reinstated everywhere there are heads. Choose $N$ indices
```math
 \lfloor t/3\rfloor+10b i,\qquad 0\le i\lt N .
```
They are in the waiting part, strictly before the last row. Two of them, $`u\lt v`$, have the same physical state and the same index modulo $B$. Put $`a=u+5b`$. In particular $`v-a\ge5b`$, and $a$ is more than $`10b`$ from both ends of the computation.

Write $`T_i`$ for the genuine tag at index $i$. There is a closed directed walk $G$ of length exactly $H$ with the following prefix and suffix of length $b$.
```math
 G_0,\ldots,G_{b-1}=T_a,\ldots,T_{a+b-1},\qquad
 G_{H-b},\ldots,G_{H-1}=T_{a-b},\ldots,T_{a-1}.
```
Start with the genuine tags from $a$ through $`v-1`$, then those from $u$ through $`a-1`$. The join is valid by the common state at $u,v$. Among the first $`Q+1`$ states starting at $u$ there is a repeat, giving a subwalk of length $`1\le p\le Q`$ returning to its initial state. Insert $`(H-(v-u))/p`$ additional copies where that subwalk occurs. This is a nonnegative integer by the choices of $B$ and $H$. Neither prescribed end changes. Every tag used is an actual nonhalting transition of the machine. The enlarged walk starts and ends at the control state of row $a$.

This is solely a sequence of tags for cells having no heads. The compiled tests at such cells copy tape symbols, check incoming heads, and check the source and target states of a common instruction. They test an instruction's reads at **head positions**. There is no row-wide assertion of the existence of a head at a noninitial row. That property on actual finite squares is a consequence of propagation from the initial row. This distinction permits the extra walk locally.

## One array of letters

Use columns and rows $`0,\ldots,s-1`$. Horizontal order goes one column to the right modulo $s$ at the same row. Set $X$ at column zero, $Y$ at row zero, and sign equal to the sign of column minus row. Use the period-$`H`$ digit and carry array on the full width. Insert the $H$ extra tags at the break just before $`T_a`$.

| Rows of the array | Machine tag | Machine fields at the columns |
|---|---|---|
| $`0\le y\lt a`$ | $`T_y`$ | Genuine row $y$, extended by blanks |
| $`a\le y\lt a+H`$ | $`G_{y-a}`$ | Blank with no head anywhere |
| $`a+H\le y\lt s`$ | $`T_{y-H}`$ | Genuine row $`y-H`$, extended by blanks |

The letter alphabet is unchanged. Define two possible permutations of these row indices.

* **Whole** is cyclic successor through all $s$ indices.
* **Split** swaps the two images at $`a-1`$ and $`a+H-1`$ in Whole. Thus the two cycles have lengths $t$ and $H$. The first bypasses the inserted interval and the second closes that interval on itself.

Take the same choice down any one column. Both have their only edge into $Y$ from the last row $`s-1`$. Both send each nonlast row to an index congruent to the usual successor modulo $H$. The digit equations therefore hold for either choice. The horizontal port joins between different columns always use row equality.

## Which local checks hold

Consider neighbourhoods using a **common** choice throughout the columns they inspect. Then both permutations commute there, with all inverse incidences correct. Use these ranges, with inclusive endpoints.

| Choice | Columns on which its rules are valid |
|---|---|
| Split | $`[0,8b-1]\cup[s-8b,s-1]`$ |
| Whole | $`[4b,s-4b-1]`$ |

For Split, the first vertical cycle sees exactly the genuine history. The additional columns are blank beyond all visits. The cut into $X$ suppresses arrivals across the tape boundary. The other vertical cycle has no $Y$, no last row, no head anywhere and a closed sequence of ordinary instructions. Symbols remain blank and every incoming-head test returns false on this cycle. At $X$ too, the blank initialization and mandatory heads apply only with $Y$. The boundary prohibitions on moves are checked where heads occur. On the low columns, both interchanged vertical edges join negative signs. On the high columns both join positive signs. Thus the sign tests at the only altered edges still hold. All horizontal sign tests use the original array.

For Whole the signs are those of the ordinary square. This choice is used away from the heads. The tape fields remain blank and no head can arrive, even from a neighbouring column in the retained checks. At $Y$ these columns are away from $X$. All consecutive instructions have matching states because $G$ starts and ends at the required state. On the last row the tag is the genuine stop. The local test at an unvisited column cannot require the read checks of an absent head at a distant column. The actual initial and stopping tags and all simultaneous tape instructions are used, including the timers.

In particular, both orders pass on intervals inside either of the two intersections
```math
 [4b,8b-1],\qquad [s-8b,s-4b-1].
```
We will avoid asking a local test whose footprint crosses a change of choice. A change generally breaks commutation, so this proviso is essential.

## Equality of words on an intersection

For any subinterval of either intersection label each row by its entire letter vector on the subinterval. For every $`0\le r\le b`$ the **multiset** of words at offsets $`-r,\ldots,r`$ about a starting row is identical for both orders. In fact the words agree at each starting index.

To see this, for every $`-b\le i\lt b`$ compare rows $`a+i`$ and $`a+H+i`$. For negative offsets their tags agree by the suffix of $G$, and for nonnegative offsets by the prefix. Both rows have empty tape fields on these columns. The digits repeat, there is no $Y$ in either window, and the sign is always negative on the low intersection, positive on the high one. This covers **all** fields. A walk of at most $b$ steps in either vertical direction can see at most one exchanged join. Once the paths differ, they read corresponding positions of the two identical windows. This gives the word equality including reverse offsets. No cycle in either layout is as short as $`2b+1`$.

Matching words by themselves would not suffice for the given model. Several observed **names** can detect shared positions. The counting argument accounts for all these coincidences.
