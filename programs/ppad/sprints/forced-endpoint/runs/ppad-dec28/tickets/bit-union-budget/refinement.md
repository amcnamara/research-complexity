# Two shorter banks with a growing saving in suffixes

The [two-bank proof](banks.md) saves one completed suffix per execution from the direct threshold. One can save **any sublinear number** of suffixes at the same leading call rate, and eliminate those positions from both banks.

Take the same model. Let $`2\le g\le d`$ be an integer and $`D=d+1`$. There is a single shared implementation with

```math
R=2(D-g)\ell,\qquad r_{\rm used}\le(D-g)\ell,
\qquad q\le d+O(\sqrt{dg}).
```

Use digits $`g+1,\ldots,D`$ in each bank, reading at most one. For $`g=o(d)`$ the call count is $`d+o(d)`$. The [union lower bound](banks.md#lower-bound-for-arbitrary-subsets) gives $`q\ge d+2g-4`$ for this footprint under the original path cap. The dependence of the excess calls on $g$ is not matched.

## A small grid for long prefixes

Call the actual $g$-digit prefixes in $B,C$ a fine row and a fine column. Keep a set of possible pairs as a union of live rectangles, starting with the whole product. A row group is an ordered list of fine rows. The column groups are defined the same way. On each axis the groups are disjoint and cover the projection of the current relation. Maintain **at most three groups per axis**. A live cell in the current grid represents the full product of its groups, even when some pairs are no longer feasible. Extra possibilities are safe. Empty groups and groups incident with no live cell are removed.

If either projection has at most two fine values, finish with that bank. Otherwise prepare a grid for the next block by the following operations.

1. If either axis has fewer than three groups, split a largest group there into two lists as equal as possible. Each child inherits all the incidences of its parent. The largest group has size at least two. Repeat, with fixed tie breaking.
2. With three groups on each axis there is at most one isolated cell for adjacency by differing in both coordinates, by [the grid lemma](banks.md#sixteen-possible-prefix-pairs). If isolated and both groups of this cell are singletons, leave it alone. If isolated and at least one of its groups is larger, perform the center operation below and return to step 1.
3. With no isolated cell or only a singleton pair isolated, use the next block of the [transfer procedure](banks.md#transferring-the-implication). A role tests membership in its indicated group. On failure delete the indicated whole rectangle and return to step 1. On success advance the recorded prefix of $A$.

**Center operation.** Write $X,Y$ for the current fine projections, $U,V$ for the groups of the isolated cell. The full represented relation is exactly

```math
(U\times Y)\ \cup\ (X\times V).
```

Every cell must meet the center in a coordinate, and every group is incident with some cell. Conversely, this forces each row group to meet the center column and each column group to meet the center row. Concatenate all row groups outside $U$ into one list and all column groups outside $V$ into one. Bisect each of $U,V$ that has at least two elements. Retain precisely the products in the display. Both this operation and step 1 preserve the fine relation exactly. Only a failed block reduces it.

**Why certification survives regrouping.** A successful block certifies all fine pairs in all nonisolated cells. An isolated cell at that time can only be a singleton pair, and that pair meets every remaining fine pair in a coordinate. It stays isolated in the fine relation forever if it survives. Conversely a member of any nonisolated group cell has a disjoint fine neighbor. Thus the recorded prefix applies to every fine pair with a disjoint neighbor, irrespective of later changes of groups. When the $D$ digits of $A$ have been recorded on a prepared grid, list their completions and, if needed, read the $B$ bank to complete the isolated row. One can finish immediately on the successful grid. Each listed prefix together with its reads fixes $D$ private digits. There are at most $`2\cdot2^{a-D}\le L`$ attempts, exactly as in the two-digit case.

## Bounding the number of operations

The reason to merge groups is that a center can be subdivided many times. We prove there are at most $`240g`$ changes of groups in all. All counts below apply to every finite prefix of the computation.

Write $`x,y,u,v`$ for $`|X|,|Y|,|U|,|V|`$ just before a center operation. Use primes for the next such operation, skipping over every ordinary split or deletion in between. In particular $`x'\le x`$ and $`y'\le y`$. Call a transition expensive if $`10x'\le9x`$ or $`10y'\le9y`$. There are at most $`16g`$ expensive transitions since the product of projection sizes starts at $`2^{2g}`$, is nonincreasing and $`(10/9)^8\gt2`$.

Between these centers, the new row center $`U'`$ lies within a child of $U$, within the old singleton $U$, or outside $U$ entirely. The column rule is identical. Call a transition a departure if either axis goes outside. Both cannot go outside since the new center itself lies in the old relation. Otherwise call the transition nested.

### Few departures

On a departure outside $U$, all columns still present belong to $V$. Indeed the entire new center row meets every surviving column, and outside $U$ the old relation allowed only columns in $V$. Hence

```math
x'+u\le x,\qquad y'\le v .
```

For a cheap transition (one that is not expensive) this requires $`10u\lt x`$ and $`10v\gt9y`$. A departure outside $V$ requires the reverse size pattern.

After **any** cheap transition the next transition cannot be a cheap departure. Here are the two cases.

* If nested, both new centers have at most the rounded-up halves of the old center sizes. As both old centers were proper subsets of their projections, $`2u'\le u+1\le x`$ and $`2v'\le v+1\le y`$. Neither new center is more than nine tenths of its projection.
* Suppose the transition went outside $U$. The new column center is inside the old one. Its size satisfies $`2v'\le v+1\le y`$. If it is an immediate child then $`v\le2v'+1`$. If further subdivided, its last ordinary split acted on a largest group when at most two groups were present, hence $`y'\le4v'+2`$. Together with $`9y\lt10y'`$, $`y'\le v\lt y`$, either case gives $`y'\lt10v'\lt9y'`$. Thus this column center is neither small nor large enough for a cheap departure in either direction. The case outside $V$ interchanges axes.

Consequently every cheap departure except possibly the first transition follows an expensive transition. Counting also the expensive departures gives at most $`32g+1`$ departures.

### Charging nested runs

Consider $k$ consecutive nested transitions followed by a departure outside the row center. At that departure the column center still contains every column of the next grid, hence has size at least three. Every preceding nested step of this run reduced its size by at least a factor $`3/2`$ since $`\lceil v/2\rceil\le 2v/3`$ for $`v\ge2`$. Thus the total column projection size just after the departure is at most $`(2/3)^k`$ times the size at the start of the run. Charge the symmetric case to rows. These intervals have disjoint transition sets. Their combined $k$ is at most $`4g`$ since $`(3/2)^2\gt2`$.

The final nested run has length at most $g$. After that many successive halvings both centers would be singletons, for which no center operation occurs. Including the first center, the number $I$ of center operations satisfies $`I\le1+(32g+1)+4g+g\le38g`$.

### Ordinary splits and block failures

On either axis, between consecutive center operations, three consecutive ordinary splits reduce the projection by at least a tenth from the first to the third. Indeed a split of a largest group of size $z$ among at most two groups leaves each child of size at least $`z/3`$, thus at least a sixth of the projection then present. If less than a tenth is lost the two children of the first split must both still be present at the second. One of them is split. The other child and both new children must still be present at the third, precluding the third split. This uses the fact that a group between splits disappears as a whole.

Count disjoint triples within the $`I+1`$ intervals, including those before and after center operations. Each axis has at most $`8g`$ such triples and at most two spare splits per interval. Hence total grid changes are at most $`I+48g+4(I+1)\le240g`$. In each fixed grouping there are at most nine cells to delete. The number of failed blocks is at most $`9(240g+1)\le2200g`$.

## Calls and shared implementation

Take $`t=\lceil\sqrt{D/g}\rceil`$. Each block needs at most $t$ labels and eight tree transfers. The bound is

```math
q\le(\lceil D/t\rceil+2200g)(t+8)
       =d+O(\sqrt{dg}).
```

This description need never store $`2^g`$ strings. Initially use lexicographic order. Keep the three group lengths on each axis in $`g+1`$ bits each, with the nine live flags. Bisection and concatenation depend just on lengths, group indices and incidences. Record each group operation or deletion in a sequence of $`O(g)`$ instructions, each with $`O(g)`$ bits including the rank thresholds or offsets. Given a role prefix on a vertex, replay those instructions on its group and rank. A split compares the rank with the cut and subtracts the left length on the right. A concatenation adds the lengths of earlier pieces. A discarded value can be mapped to an absent flag. In reverse, a surviving final group and rank give its original prefix by reversing these operations. At most two such inversions are needed for listing.

Use a fixed control schedule for $`O(g+\lceil D/t\rceil)`$ steps, each performing one group operation or a block with at most one deletion. Group operations need no calls. To use identical step layouts one can pad even those steps by $`t+8`$ constant questions, adding only $`O(gt)=O(\sqrt{dg})`$ calls. Use the unpadded count above when no such extra slots are charged. Computing a group from an input prefix costs $`O(g^2)`$ binary gates. Updating the instruction history can use $`O(g^2)`$ gates per step. With the same multiplexers and vertex construction as in [the basic layout](banks.md#one-shared-layout), an unrolled shared circuit needs

```math
G=O\big(d(m+g^2)+d\ell+Lm\big)
```

gates and pins outside the specified primitives and $`O(G\log(N+G))`$ bits of indexed layout. The two banks each have $`(D-g)\ell`$ positions. This estimate prices the variable group tests even when the prefix space is much larger than the whole print.

## Checks

[Refine.lean](Refine.lean) proves the numerical inequalities for a cheap departure, its successor, the nested decrease and child survival. [groups.py](groups.py) exhausts all reachable size and incidence states with the prescribed tie breaking for two and three prefix digits, allowing even arbitrary deletions at a prepared grid. The fine-set invariant, the charging over runs, the implementation and the asymptotic result are hand deductions.
