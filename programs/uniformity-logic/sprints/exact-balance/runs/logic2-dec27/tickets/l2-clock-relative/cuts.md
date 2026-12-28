# How much mass can a list of boundary states retain?

CLOCK · Realization · [Finite certificates](cuts.py) · [Free edge in Lean](Edge.lean)

**Every column boundary has exponentially dispersed weight, even within each realized multiplier word.** This includes a single preselected interior boundary. The same conclusion holds for the trajectory of row totals over any fixed nonempty interval of columns. It holds even modulo two. A calculation that keeps polynomially many such states at one boundary loses almost all the weight, even granting exact sums on each retained state and using all schedules.

## Model and statement

Use exactly the [open digit array at 10130cc4e](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md). A schedule gives each nonterminal interface $`(p,q)=D=(2,1)`$ or $`N=(1,3)`$. Shift both carries up by one so they run from zero to three. In one column with successive digits $u,x$ in $`\{1,\ldots,6\}`$, left and right carries $a,c$ satisfy

```math
pu-qx=c-a .
\qquad (1)
```

Adjacent columns share their common carry. Use all choices at both horizontal ends. The terminal row has digits in the last interface and an independent pair and $w+1$ independent carries. These latter fields give the common factor $`2\cdot4^{w+1}`$. A schedule has weight equal to the number of its legal arrays including those fields.

Let $`w\ge1024`$, and choose an array uniformly under any **one** positive-weight schedule. Select one of these vectors, with its location allowed to depend on the schedule.

* The $w-1$ carries at any one boundary between columns, or before the first or after the last column.
* The $w$ sums of digits in a nonempty column interval, one sum per row. In particular this includes the full row totals and any single digit column.

Set

```math
m=\lfloor(w-1)/28\rfloor,\qquad
B=28\cdot27(1+2\cdot15\cdot14),\qquad
\rho=B/(B+1)\lt1.
```

For either vector the probability of membership in a list of size $L$, even a list of **parity vectors**, is at most

```math
 L\rho^m .
 \qquad (2)
```

The constant is deliberately conservative. For a free edge or full row totals one may instead take $`m=\lfloor(w-1)/15\rfloor`$ and $`\rho=1/2`$ for exact vectors. For parity alone use $`B=15\cdot14`$ there. We prove the same estimates after conditioning on the exterior specified below. In particular a different list can be used in each such exterior, at no charge for finding it.

## A local change

Call a column boundary a seam. First consider a pair of adjacent columns meeting at one seam. At a given row write their digits $u,v$, and on the next row $x,y$. Their three carries on this step are $a,c,b$ in order. A change $e$ of the left digit and $-e$ of the right digit at the current row, with corresponding changes $f,-f$ at the next row, requires replacing just the middle carry by

```math
 c'=c+pe-qf .
 \qquad (3)
```

At the left free edge omit the left column, keep the change $-e$ in the first real column and change its left carry by (3). At the right edge reflect columns and replace every shifted carry $c$ by $3-c$. This preserves (1).

Within a block of consecutive steps, a **unit excursion** uses one sign $`e=\pm1`$ on a nonempty consecutive interval of strictly interior rows and zero elsewhere. Check digit ranges and (3) throughout. Both end rows stay fixed. At the first changed interface the carry moves by $`\pm q`$, an odd number. Call a seam frozen in the block if there is no such excursion using only that seam.

Here are three finite facts for the schedules in question.

1. On 15 steps neither free edge is frozen.
2. On 15 steps two neighboring interior seams cannot both be frozen.
3. On 28 steps there is a subblock of 15 steps determined by the multiplier word with the following property for **every** frozen inner pair. On the 14 strictly interior rows of the subblock the smaller digit is strictly smaller on a constant side. At each such row changing just that smaller digit by one in either direction produces a pair of digits absent there from **all** frozen paths of the 28 steps.

These facts imply a change at any specified inner seam on 28 steps. If frozen, choose the neighboring seam on the smaller side in fact 3. It has an excursion in the subblock by fact 1 or 2, since the original seam stays frozen on restriction. Make this change. It alters only the smaller member of the original pair wherever it alters that pair, in at least one of the specified rows. Fact 3 implies that now the original seam has an excursion on the full block. Make it. The first change kept the target carries fixed. The second changes their parity vector.

For an interval of columns, a change making its row sums move by one with constant sign over a nonempty interval of interior rows can always be found.

* If it contains an outside column, use the corresponding free edge.
* For a single interior column use fact 2 on its two bordering seams.
* Otherwise take its left seam as target. Either neighboring seam, if used to prepare the change, lies wholly inside or wholly outside the interval in the sense that its change preserves the interval sums. The final excursion transfers one unit across the target on each changed row.

## Reproducing the finite facts

Here is the full finite test, implemented with rational endpoints and finite sets in [cuts.py](cuts.py). It uses a necessary overestimate of the schedules and checks all local paths in each, including the unextendible ones.

Let $t$ be the row total scaled by $`1024/w`$. By summing (1), $`1024\le t\le6144`$ and $`|pt-qt'|\le3`$ at the next total $`t'`$. Start with the full interval. From $`[l,h]`$ propagate to

```math
[1024,6144]\cap[(pl-3)/q,(ph+3)/q].
```

Branch over both letters and discard an empty interval. There are 16 surviving words of length 15 and 29 of length 28. This computation applies starting anywhere in the square.

Track the two current digits and the subset of the two signs for which an excursion could already have started and still be active at the current row. At the first row all original digits are possible and the subset is empty. For the left free edge use zero as a dummy first digit. For each next digit pair and each $c$ in range require

```math
 0\le c-pu+qx\le3,\qquad 0\le c+pv-qy\le3.
```

Omit the first test for the dummy column. If any active $e$ gives $`0\le c+pe\le3`$, discard this transition because a complete excursion exists. Otherwise the next sign set contains exactly those $f$ satisfying the changed digit bounds and one of

```math
 0\le c-qf\le3,\qquad
 f\text{ already active and }0\le c+(p-q)f\le3 .
```

These are start and continuation. Induction proves the interpretation. The sign set at the end can be anything, since a change still active there would alter the end row. Trim by backward reachability from all surviving last states. Thus retained vertices and edges describe precisely the frozen paths.

* For fact 1 there are no last states. Each short word contains `DDNDNDDNDN`, `NDNDDNDNDD` or `NDNDDNDDNDN`. [Edge.lean](Edge.lean) checks the no-return automaton for each of these three substrings independently by verifying inclusions of successive sets of states in the kernel.
* For fact 2 some step has disjoint sets of $`(v,y,c,b)`$ and $`(u,x,a,c)`$ over the retained edges. These would have to agree on a shared column, including its two boundary carries, if both pairs were frozen.
* For fact 3 try all possible offsets of the 15 steps. On each interior row project the retained states to digit pairs. Test strict inequality and absence of both unit changes of the smaller member in the projection. On the 13 steps joining these rows test that every retained edge preserves the side of the smaller member. Each long word has a passing offset.

The replay prints a witness step or offset for every word. The computation of factors and the two inner checks use ordinary Python. Lean covers the specified outer automata. Identification with the digit rules and the counting argument are by hand.

## From changes to weights

For the fixed target allow the two columns incident to its seam and one additional column on each side, clipped to the square. For a single interior digit column take it and its two neighbors. At a free edge just one column suffices. For interval sums keep all other contributions to the sums fixed. Fix all exterior digits, the carries at unchanged enclosing seams, all terminal fields other than digits, and the digits on the end rows of each successive block of 28 steps. Leave free any outside carry used by a change. Fix leftover data too. Under any such conditioning with a completion, the block fillings are independent uniform choices. Step constraints use only the two rows at that step and the horizontal carries of that step. The shared end rows are fixed.

Within one block map every filling with one given target parity vector to a filling violating it by choosing the first available change under a fixed ordering. Record the target excursion, with at most $`28\cdot27`$ choices of sign and interval. A preparatory change, if necessary, has at most two sides and $`15\cdot14`$ choices within the fixed subblock. The description together with the image determines the original by reversing the signed additions in reverse order. The case of a single interior column uses at most $`2\cdot15\cdot14`$ descriptions, also within $B$. Therefore at most $B$ times as many fillings satisfy the specified value as violate it. Multiplying the probability bounds for the blocks and taking a union proves (2).

At a free edge use 15 steps. Each exact digit sequence fixes its free carries. Conversely with both carries specified on each step, the starting digit fixes all subsequent digits by (1). With block end digits fixed, each exact target sequence therefore specifies at most one filling, and fact 1 guarantees at least two. The same applies to exact total trajectories since all other columns are fixed. This proves the sharper bound.

Averaging over exteriors, then over schedules with **their actual weights**, preserves the bounds. Equivalently, for any selected set of schedules of total weight $M$, the retained contribution with at most $L$ listed states per schedule at one selected cut is at most $`ML\rho^m`$. One may even union over polynomially many cut choices by charging their number in $L$. The terminal factor cancels. This is a relative obstruction to retaining individual states. It allows aggregations of many states into a single computed weight, and puts no upper bound on the weight of a schedule by itself.

## Replay

Run `python3 -B cuts.py` here. From the repository root use

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-relative
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Edge.lean")
```

Lean 4.19.0 reports `propext` and `Quot.sound`. For the distinction from an earlier rank test compare [the joint table calculation](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/rows.md). A positive minor alone could have negligible total weight. Here each individual state has exponentially small weight even after summing its unrestricted continuations.
