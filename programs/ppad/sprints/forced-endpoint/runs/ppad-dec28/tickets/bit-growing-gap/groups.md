# Regrouping without losing accepted data

This is a correction and a new bound for the [three-group construction](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/refinement.md). In its [departure argument](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/refinement.md#few-departures) I inferred that moving the center outside the old center rows eliminates those rows. The inference can fail. The **new center group** avoids the old rows, but other surviving groups can still contain them. The count below uses three departures together and restores the earlier stated operation budgets.

## Representation

Let $P$ be the $`2^g`$ binary strings of length $g$. The true helper pair is $`x\in P\times P`$. Keep a fine relation $R$ of possible pairs, initially the entire product. Its projections are $X,Y$. Partition each projection into at most three nonempty ordered lists called groups. Each live group cell represents the **whole** Cartesian product of its two groups. Their union is exactly $R$, which may overestimate the pairs consistent with the replies. Remove empty groups and groups with no incident live cell. In both grids, adjacency means differing in both coordinates. Active means having a live neighbor.

Whenever a deletion is required it removes a whole live cell and hence a rectangle of fine pairs. Between deletions use the following preparation, initially starting with one lexicographic list per axis.

1. Finish immediately if $`\min(|X|,|Y|)\le2`$.
2. If an axis has fewer than three groups, bisect a largest group on that axis into lists of sizes differing by at most one. Copy its incidences to both children. Prefer rows and break ties by list order. Repeat the preparation.
3. With three groups per axis, there is at most one isolated cell. If there is none, or its two groups are singletons, the grid is prepared. Otherwise perform the center operation below, then return to step 1.

An isolated cell with groups $U,V$ meets every live cell in a coordinate. Every group has an incidence. These two facts force the exact equality

```math
R=(U\times Y)\cup(X\times V).
```

For a **center operation**, replace the row lists by the two balanced halves of $U$ followed by the concatenation of all rows outside $U$ in previous group order. For a singleton keep just the one center list and the outside list. Do the same for $V$ on columns. Keep all products except the two outside lists paired together. The display proves that the represented relation is unchanged. Ordinary splits also preserve it. Thus at every boundary, even across many operations, the later relation is a subset of the earlier one.

## What is preserved

In a prepared grid a fine pair is active exactly when its group cell is active. A neighboring group cell supplies a fine neighbor because its lists are nonempty and disjoint from the respective original lists. In the reverse direction an isolated group cell is necessarily a singleton product. A disjoint fine neighbor would then have to be in different groups on both axes, a contradiction.

An accepted string is certified whenever the true **fine** pair is active. A successful check on the current group grid certifies the next substring whenever its true group cell is active. Therefore we can append this substring and keep the resulting certificate through any future deletions and preparations. If the fine pair is active later, the same pair and its disjoint neighbor were present earlier. No statement about names or numbers of groups needs to persist. [Regroup.lean](Regroup.lean) proves this implication for a fixed code and arbitrary earlier and later relations. Intermediate grids in the middle of preparation never certify new data.

## A counterexample to the earlier step

Take $`g=3`$. Starting from the full product the ordinary splits give sizes $`(2,2,4)`$ on both axes. Use indices $`0,1,2`$.

* Delete the four cells with both indices below two. The cross remains with row and column center sizes four each. The center operation again gives lists of sizes $`(2,2,4)`$, now with the old center first in two halves and the complement last. Only cell $`(2,2)`$ is absent.
* Delete cells $`(0,2)`$ and $`(1,2)`$. The last column group disappears. Bisect the first of the two remaining column groups to obtain sizes $`(1,1,2)`$. The grid is full again.
* Delete the four cells with both indices below two. The new row center is the old complement, yet all eight rows are present. The column projection has fallen to four.

Each requested deletion is of an active cell on a prepared grid. This is an example for the combinatorial accounting, which permits arbitrary such deletions. With $`x_0,x_1`$ denoting the two row projection sizes and $`u_0,u_1`$ the center sizes, the actual inequality is $`u_1+u_0\le x_0`$. Here $`x_1+u_0=12\gt x_0=8`$.

## Counting all regroupings

Consider any finite history, stopping even halfway through preparation. At consecutive center operations use $`x,y,u,v`$ for the sizes of $`X,Y,U,V`$ just before the first and primes for sizes just before the second. These symbols denote sizes only in this count. Projection sizes are nonincreasing. Between these operations lists can split or disappear, so a later center list is contained in one earlier child, a retained singleton or the earlier complement on that axis. A transition is **nested** if both new centers stay inside the old ones. Otherwise call it a departure along the axis that went outside. Both cannot go outside since the pair of outside lists is absent.

### Three departures cost a fixed fraction

For a nested transition, $`2u'\le u+1\le x`$ and $`2v'\le v+1\le y`$. For a row departure we have

```math
u'+u\le x,\qquad y'\le v,\qquad 2v'\le y,\qquad y'\le6v'.
\qquad (1)
```

Indeed a row of the new center occurs with every surviving column, and an outside row could previously occur only with columns from $V$. This proves $`y'\le v`$, and the new column center is inside one half of $V$. For the last inequality, an immediate child has at least a third of $v$ since $`v\ge y'\ge3`$. Otherwise consider the last ordinary split producing the new column center. Its parent was a largest group among at most two, so it had at least half the current projection and hence at least half of $`y'`$. A balanced child of a group of size at least two retains at least a third. Column departures satisfy the interchanged inequalities.

Group the departures in consecutive disjoint triples. Compare the projections just before the first departure of a triple with those just after its third, allowing nested transitions in between.

* If any nested transition intervenes, the next departure follows a nested transition. It confines the opposite projection to a center of size at most half the size before that nested transition.
* Without any intervening nested transitions, two consecutive departures in the same direction also cost at least half on the opposite axis. Apply the middle two inequalities of (1) in succession.
* Only alternation remains. For row, column, row departures write subscripts zero through three for the four boundaries. By (1) the first new column center has $`6v_1\ge y_1`$. The second is outside it, so $`v_2+v_1\le y_1`$. The final row departure gives $`y_3\le v_2\le5y_1/6\le5y_0/6`$. The other order interchanges axes.

Thus the product of projections falls by a factor of at least $`6/5`$ per triple. It starts at $`2^{2g}`$, remains at least one and $`(6/5)^4\gt2`$. There are at most $`8g`$ triples and at most $`24g+2`$ departures. [Regroup.lean](Regroup.lean) verifies the arithmetic for nested and successive departures.

### Nested transitions and ordinary splits

Consider a run of $k$ nested transitions followed by a row departure. At this departure the column center has size at least three because it contains the next column projection. Every preceding nested transition in that run shrank the column center by at least a factor $`3/2`$, since $`\lceil v/2\rceil\le2v/3`$ for $`v\ge2`$. Thus the column projection after the departure is at most $`(2/3)^k`$ times its size before the run. Use rows for a column departure. These intervals have disjoint transitions. Since $`(3/2)^2\gt2`$, the combined $k$ is at most $`4g`$. A terminal nested run has length at most $g$ because both centers would have reached singletons by then. Including the initial operation, the count $I$ of center operations satisfies

```math
I\le1+(24g+2)+4g+g\le31g\qquad(g\ge2).
```

On either axis within a stretch with no center operations, three ordinary splits in succession on that axis reduce its projection by at least a tenth between the first and third. At the first, each child has at least a sixth of the projection. If less than a tenth has disappeared, both must remain at the second split. Since at most two groups are present then, one child must split. Each of the two new children has at least a sixth of the projection then present, hence more than a tenth of its initial size. All three groups would persist until the third split, which requires at most two. Groups cannot partially disappear between splits.

Use disjoint triples on each axis within each of the $`I+1`$ stretches. Across all stretches an axis admits at most $`8g`$ triples since $`(10/9)^8\gt2`$. Each stretch has at most two remaining splits per axis. Thus the total count of splits and center operations is at most $`5I+48g+4\le240g`$. Between changes of grouping at most nine cells can be deleted. The total number of deletions is at most $`9(240g+1)\le2200g`$. This proves the two budgets without the invalid projection inference.
