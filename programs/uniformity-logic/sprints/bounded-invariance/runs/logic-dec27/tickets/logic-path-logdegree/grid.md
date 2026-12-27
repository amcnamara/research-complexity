# Reading a computation in the forced table

Assume the [gate and address checks](layout.md), so every one of the $`m=k-3`$ selectors passes and each word of length $`h=2a`$ occurs exactly once. The number $`a\ge1`$ is fixed in the description. Use the first $a$ letters of a word for tape position and the remaining $a$ for time, both in increasing significance. This gives a square of side $`m^a`$. We still need an order on letters, checked steps between addresses and one consistent tile at each address.

## An order and a cyclic successor without extra names

At each selector require its neighborhood in $R$ to be nonempty and strictly comparable by inclusion to that of every other selector. Given $F$ naming that selector, put $`J=R\cap N(F)`$. An earlier selector must miss $`R\setminus J`$ and lack at least one member of $J$. A later selector meets $`R\setminus J`$ and sees every member of $J$. These unary tests exclude duplicates and incomparable sets. The certified neighborhoods therefore give a strict total order on $I$.

For any nonempty unary subset $S$ of the selectors the least element is

```math
 S\setminus N(R\setminus\mathrm{Every}(S)).
```

Its columns are common to all members. The greatest selector of $I$ sees every member of $`R\cap N(I)`$. Use the least later selector as the cyclic successor of $F$ when there is one and the least selector otherwise. All the indicated extrema are required singletons. The [implementation](compiler.py) checks the first, last and cyclic successor at each selector. Nonempty sets of nested columns suffice even when columns are repeated.

## Successors and tiles

A directed step on axis $X$ or $Y$ goes from one point of $`W_h`$ through the outgoing and then the incoming role for that axis to a point of $`W_h`$. Existence of such a step into any unary subset of $`W_h`$ is a unary test, using three neighbor operations in reverse. The definition uses all such paths.

* For each axis require a step exactly when that coordinate is not all maximal. At the all-maximal boundary forbid any step. Initial boundaries use all least letters.
* At the selector under test, on **every** step and for each digit whose source is this selector, require the same target digit unless the digit is on the step axis and all lower digits of that axis are maximal. In the latter case require its cyclic successor. Test by forbidding a source meeting the condition and having a step to the complement of the required target set among the leaves. The digit sets are the formulas $`D_{j,h}`$ of the layout. A conjunction over no lower digits is true.

Since every selector is tested, all the lower maximal digits wrap to the least, the first smaller digit advances, and the rest stay fixed. The other coordinate is unchanged. The boundary rule excludes total wrap. Each required step thus reaches exactly the unique leaf of the intended address. Multiple paths cannot lead to conflicting entries.

Use [the finite triple rule](../logic-path-radix/grid.md) and [its translation](../logic-path-radix/tiles.py) pinned at `cfad8bd783934af14f5aa207414ef4dde196b6a7`. A symbol contains the tape letter and, at the head, the full chosen outgoing rule including its source state. The tile is the triple of consecutive symbols centered here, with a missing symbol precisely at each missing neighbor. Require at most one head per triple and no head at the center moving through a missing boundary. On every horizontal step the overlaps of length two agree. On every vertical step the lower tile's center after omitting the outgoing choice agrees with the update from the upper triple. A central head writes its letter and a head moving in or staying contributes its new state. At time zero require blanks and only the starting head at position zero. At the last time require each head to be accepting. The checks exclude forbidden tile pairs by the same unary path tests.

Overlap makes each row a consistent string of symbols. From the initial row the step rule keeps exactly one head, with a single shared nondeterministic choice at its old position. Hence acceptance occurs by $`m^a-1`$. For the converse use any such computation, padding an accepting state by stationary loops. It cannot have visited a tape position beyond $`m^a-1`$. The resulting triples give the required entries.

## Realization with the stated degree

Take $`m\ge4`$. Build the five arms, gate and common extra neighbor. Add $m$ selector vertices adjacent to the gate and $m$ columns. Selector $i$ for $`1\le i\le m`$ sees the first $i$ columns. Build a tree of all words of lengths zero through $h$ with edges to immediate extensions. Join the empty word to a point of each auxiliary role. Each directed grid step uses its own two new connection points. Give each leaf its tile role.

To convey letters, for each selector reach all nonempty words ending in that letter by a tree with exactly $h$ successive internal levels of roles $`Z_1,\ldots,Z_h`$. There are $`1+m+\cdots+m^{h-1}\le m^h`$ destinations per letter. Group consecutive destinations in batches of at most $m$, give each batch a parent, and repeat upward for $h$ levels. There is exactly one top point per selector. Join it to that selector. These disjoint trees give exactly the desired last-letter tests. For a signal role at depth $j$ there are at most $`m^j`$ points in total since one selector has at most $`m^{j-1}`$ there. Thus there are at most $`2m^h`$ signal points, $`2m^h`$ words, $`4m^h`$ connection points and $`m+2`$ columns and auxiliaries. The total is at most $`9m^h`$.

Encode these roles on arm two. For role number $j$ reach all its points from step $j$ by a tree of depth $`p+1-j`$, using fresh internal points and the same backward grouping. Even the shortest allowed depth $`h+4`$ has room for all $`9m^h`$ points at branching $m$. Use no tree for an empty role. All data, selectors and the common extra neighbor are at depth $`p+1`$. Every edge changes the intended depth by at most one and every vertex has a path to the center of exactly that length. Thus shortest paths recover those depths, and increasing paths through nonframe points identify each role correctly. All remaining vertices are isolates.

| Point | Maximum degree in this realization |
| --- | ---: |
| Center and ordinary arm points | $5$ |
| Gate, other attachment steps | $`m+3`$ |
| Internal points of the role trees | $`m+1`$ |
| Selectors, columns, signal points | $`m+2`$ |
| Empty word or other nonleaf word | $`m+3`$ |
| Leaf, including up to four step incidences | $7$ |
| Other auxiliary and connection points | $3$ |

In particular every nonempty word gets one edge for its letter and one for its role. A selector uses one edge to the gate, at most $m$ for columns and one for signals. The maximum degree is exactly $`m+3`$. The three fixed votes and all $m$ selectors succeed.

## Ambient size and cost

Counting each coded point with its path costs at most $p$ vertices per point. The live size is thus at most

```math
 B(m)=2+\sum_{j=p+2}^{p+6} j + m+9p\,m^h .
```

The first two positions are the center and the common extra neighbor. Compute $`m_0`$ by increasing search from $`\max(4,3h)`$ until $`B(m_0)\le2^{m_0+2}`$. This terminates by exponential growth. For $`m\ge3h`$ the ratio $`(1+1/m)^h`$ is at most $`\sum_{i\ge0}(h/m)^i\le3/2`$ by the binomial expansion. Hence $`B(m+1)\le2B(m)`$ throughout, so the inequality persists. All $n$ with $`2^{m+2}\le n\lt2^{m+3}`$ fit by adding isolates. There are $`k=m+3`$ true starts and $`n-k\ge k`$ false ones. This finishes the [two size assertions](layout.md).

The constructor uses no arithmetic or powers as predicates. It unfolds finite lists of tests in the two-name syntax. [compiler.py](compiler.py) has an ordinary tree writer and uses subterm sharing only to build the syntax and exercise controls. In the reduction a description is built and completely emitted at its actual length, a computable cost depending only on $`P,a`$. No graph is written by the reduction. Its unary query length and small values of $m$ are accounted for in the inspector comparison.
