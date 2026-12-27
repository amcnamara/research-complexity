# The width of every graph accepted by the square construction

WIDTH · [Exact balance](../../../../SPRINT.md) · [Realization](../../../../../../OBLIGATIONS.md) · candidate deduction

Fix **the one-isolate port construction** for a finite blank machine $M$ with one-sided tapes. Write $c$ for its fixed half-cell cost. For every legal accepting time $t$ let $s=t+1$ and $`n=2cs^2`$. Every balanced simple subcubic graph $G$ on exactly $n$ vertices has **the same treewidth** $`W_s`$. It is independent of the accepted history, the alphabet size and even the machine once $s$ is fixed. In particular the minimum equals the maximum. With width measured by largest bag size minus one,

```math
 W_1=W_2=2,\qquad 2s-2\le W_s\le 2s\quad(s\ge 3).
```

Thus for this compiler the answer at every accepted size is $`\sqrt{2n/c}+O(1)`$. The lower bound also gives a size cutoff $`n\le 2c\lfloor(k+2)/2\rfloor^2`$ for witnesses of width at most $k$. The spectral identity by itself would not justify this argument.

## Input from the earlier proof

Use [coverage and the square argument](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md#the-last-nonisolated-vertex), checking the [ports](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) and [modified tails](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md). The same graph is used for all singleton choices of $F$. Exact half, the degree bound and the sentence force one isolate, disjoint voting cells covering the rest, and matched horizontal and vertical permutations forming one modular square. In brief, once the isolate votes, the number of corners plus the uncovered nonisolated count plus twice the missing eligible votes equals one. A lone uncovered point cannot meet a checked tip without bringing an entire destination cell. The unique corner and the two marked directions in every orbit force one orbit with no shear. Counting the sign zeros makes the two periods equal. The side is determined by the size. These are premises from the reviewed construction, independent of the present width deduction.

## What remains after deleting pendant trees

In each cell keep the horizontal and vertical hubs $H,V$. The joined arms with codes $4,5$ connect the horizontal hubs along each row. Codes $7,8$ connect the vertical hubs along each column. The two other arm joins, through the root, connect $H$ to $V$ within the cell. Their interiors are disjoint. Exact neighbourhood checks leave only side leaves, the root tails and the isolate outside these chains. In particular no unused edge is available for a shortcut when the input is adversarial.

Let $`D_s`$ be the simple graph with these two hubs per position, edges along the horizontal and vertical cycles on the corresponding hubs, and a matching between the hubs at each position. Suppress loops and merge parallel edges. Then

```math
 W_s=\max\{2,\mathrm{tw}(D_s)\}.
```

Indeed $`D_s`$ is a minor, by pruning and contracting chains. Deleting an edge cannot increase width, and contracting it replaces its endpoints by one entry whose bag set is the union of two intersecting subtrees. There is always a cycle in the expanded graph, even when $s=1$. A cycle has a triangle minor, which requires a bag of three by intersection of the three vertex subtrees in a tree.

Conversely take a bag containing endpoints $a,b$ of a chain (one vertex suffices for a loop). From that bag hang a path of bags of size at most three. Keep $a$ and follow successive pairs along the chain from $b$ back to $a$. This works separately for parallel paths. Restore pendant edges with two-vertex bags, and the isolate separately. At side one $`D_s`$ is an edge. At side two it is an eight-cycle of width two, by keeping one vertex throughout the path along the others.

## Bounds for the common graph

For $`s\ge 3`$ contract the matching. This gives the ordinary toroidal grid $`C_s\square C_s`$. Its width is at least $2s-2$ by [Kiyomi, Okamoto and Otachi, Discrete Applied Mathematics, 2016](https://doi.org/10.1016/j.dam.2015.06.027), as stated in [Aidun et al., v2, 2 November 2019, Theorem 1.2, square case](https://arxiv.org/pdf/1808.09475v2#page=2). This published bound suffices. Separately, [Gima, Morimoto, Okada and Otachi, v1, 20 May 2026, Theorem 1.1](https://arxiv.org/pdf/2605.21015v1#page=1) would raise the lower endpoint to $2s-1$ for $`s\ge5`$ (external preprint, unaudited). The contraction need not preserve width in reverse.

For the upper bound, index rows cyclically from zero. Keep the entire row zero of $V$ hubs along a path of bags. Add row one of $V$ hubs, then change the current row from $i$ to $i+1$ one column at a time through row $s-1$. Add the new hub before removing its predecessor. At most $2s+1$ vertices are live. This covers each vertical edge, including the wrap to row zero. Each $V$ hub is live on an interval. At a time when the whole $V$ row is present, attach one leaf bag consisting of that row and its entire $H$ row. Do this once per row, including row zero. This covers horizontal edges, wrap edges and the matching. No $H$ hub needs to be kept along the path. The bags have width at most $2s$ as claimed.

## The decision control

Use an initially accepting state with optional stopping and one enabled transition that waits in place on blank tape. Exactly all $`t\ge0`$ are possible. With a forced final halt instead, use a loop and a transition to a halt, giving precisely $`t\ge1`$. Compile once. Reject zero, divide the input size by the fixed $2c$, require zero remainder and test if the quotient is a square with root at least one or two respectively. For $`m=\lceil\log_2(n+2)\rceil`$, fixed-divisor division and binary search with schoolbook squaring take $`O_M(m^3)`$ bit operations and $`O_M(m)`$ working bits. On unary input add $`O(n+1)`$ time by counting in binary with the low end accessible, returning there after each carry. The total carry length is linear. Charge the fixed effective compilation separately. There is no graph input, graph output, error or advice by size.

Every accepted size still forces large width. Even producing a wide graph can be cheap here. One can write the waiting history and the [row fields](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used) directly. After at most $s$ updates the slope has numerator and denominator with $O(s)$ bits by the multipliers two and one third. Floors and the fixed ports therefore take polynomial time in $n$, including the $`O(nm)`$ bits of an adjacency list. No time lower bound follows for arbitrary size decisions. The [polyhedral proposal](https://github.com/amcnamara/research-complexity/blob/4eacc197c3aec6ff58b90d88d140776c08a048ec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-polyhedral/result.md) uses paired sheets and different ports. This common graph argument does not apply there.

## Checks

Run `python3 -B rows.py` here with the historical ticket tree at `96da699cad6b69a26b11155aaf0a87ba2b5b401c` for `logic-clock-squares` and `logic-symmetry-degree`. The [check](rows.py) takes the earlier shuffled fixtures, reuses the last corner point as the isolate, peels pendant trees and verifies the complete multiset of chains. It rebuilds the bags and checks edge coverage and exactly one component top per vertex. On sides one through three it also reruns the earlier singleton reader. Larger fixtures use the intended successful set. Alphabets restricted to fixtures only test the geometry.

| Side | Vertices and forgets | Chains | Constructed width | Introductions |
|---|---|---|---|---|
| 1 | 198 | 3 | 2 | 228 |
| 2 | 984 | 12 | 2 | 1125 |
| 3 | 2790 | 27 | 6 | 3192 |
| 4 | 6240 | 48 | 8 | 7056 |
| 5 | 12550 | 75 | 10 | 13980 |
| 7 | 38710 | 147 | 14 | 42112 |

Count changes toward the root, with empty leaves. Splitting multiple changes and duplicating branch bags for binary joins preserves these totals. This is a finite consistency check. The universal width and decision arguments are by hand. The earlier review covers the compiler. The present deduction has no independent verdict or priority claim.
