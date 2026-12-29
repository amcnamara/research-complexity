# Opposite completions need not be local changes

In [the fixed square](cone.md) let $`1\le m\le H-13`$. There exists a transcript of $`7+\lfloor m/2\rfloor`$ distinct observations, **just one on the seam**, for which the minimum Hamming distance between completions on opposite sides is exactly
```math
2m+4.
```

The minimum is over all pairs obeying the sole-positive promise. In particular at $`m=H-13`$, $`H/2`$ reads force $`2H-22`$ changes. The transcript can be padded to $`H-2`$ observations off the seam except for the original one, preserving this distance. A single further read would distinguish the sides on the unpadded transcript. This separates existence of ambiguity from existence of an unread seam vertex whose change alone witnesses ambiguity. It does not give a worst-case adaptive saving.

## The observations

Use coordinates relative to $`(W,H-4)`$. Observe these six vertices.

| Point | $`(-1,0)`$ | $`(-1,1)`$ | $`(-1,2)`$ | $`(0,2)`$ | $`(1,2)`$ | $`(2,1)`$ |
|---|---|---|---|---|---|---|
| Colour | 0 | 1 | 0 | 2 | 1 | 0 |

Also prescribe colour two at $`(1,-t)`$ for every even $t$ in $`[0,m-1]`$ and at $`t=m-1`$, counting the last once. Call these points the pins.

Write $`z,u,v`$ for the unknown colours at $`(0,0),(0,1),(1,1)`$, respectively. Consider the following counterclockwise colour triples, separated by side.

```math
\begin{aligned}
L&=(0,z,1),\ (u,1,z),\ (1,u,0),\ (2,0,u),\\[0pt]
R&=(z,2,u),\ (v,u,2),\ (u,v,2),\ (1,2,v),\ (v,0,1).
\end{aligned}
```

For example the two triangles on the edge joining $`(0,1)`$ and $`(1,1)`$ have opposite orders of the same three labels. They must both be nonfull. Testing for no negative and at most one positive among all nine gives precisely the following possibilities. [Pins.lean](Pins.lean) checks all 27 cases.

| $`(z,u,v)`$ | Positive face | Sum of increments on $`0,z,2`$ |
|---|---|---|
| $`(0,0,0)`$ | Fourth of $R$ | $`-1`$ |
| $`(0,0,2)`$ | Fifth of $R$ | $`-1`$ |
| $`(1,1,1)`$ | Fourth of $L$ | 2 |
| $`(1,2,1)`$ | Third of $L$ | 2 |

In particular each completion has used its positive already, just between relative heights one and two. Measuring $z$ would give the side. Both $u$ and $v$ must also differ across any pair on opposite sides.

## Disjoint paths force the other changes

Use the [directed increments](winding.md) in $`\{-1,0,1\}`$. Their sums are path independent in a rectangle with no full face.

First the increments from $`(-1,2)`$ up to the top exterior sum to minus one. Indeed let $a,b$ be the two upward sums from $`(-1,2),(1,2)`$ to the top. Each has magnitude at most two. The top edge is constant and the bottom of this little rectangle reads $`0,2,1`$. Hence $`a=-2+b`$ and $`a\equiv2\bmod3`$, forcing $`a=-1`$. Descending from $`(-1,2)`$ to $`(-1,0)`$ gives zero. Consequently the sum from the same exterior point to the first pin, through $`(-1,0)`$ and $z$, differs by three between the sides. That difference persists along all pins. Each intervening vertical segment has length at most two, with the same colour at its ends, so its sum must vanish.

In the rectangle at and below relative height zero, integrals from any pin to any exterior point of the rectangle on the square boundary therefore differ by three in magnitude across the two completions. To see this, close the route from the top through the pin back to the top along the square exterior. If the endpoint is on the right, use the bottom and left exterior to return. The upper reference path to $`(-1,0)`$ and a return to its left enclose no full face. Indeed the only possible full triangle is above height zero and strictly to the right of the vertical line through $`(-1,0)`$ in its interior. The whole return walk has zero circulation in either completion. All exterior labels are common. Thus a path starting at a pin must encounter a disagreement after its start, since identical colour words would give identical increments.

Use these routes, disjoint after their starts.

* On each pin row go horizontally from the pin to the left and to the right.
* On a skipped row use the diagonal from the pin below to relative column zero on that row and continue left. From the pin above take the diagonal to column two on that row and continue right.
* From the last pin take one downward step and continue to the bottom. Also take a downward right diagonal and continue vertically to the bottom.

These give $`2m+2`$ distinct disagreements in the lower rectangle. With $u,v$ this proves the lower bound. No assumption on the unobserved labels, including the presence of closed paths, was used.

## Attaining the distance

Keep the given exterior. Use relative coordinates for the following segment and surrounding vertices.

* Give the whole segment $`(1,-t)`$, $`0\le t\lt m`$, colour two.
* Give all its neighbours outside the segment the same colour $c$, either zero or one. These are the $m$ points in column zero at the segment heights, the $`m+1`$ points in column two from $`-m`$ to zero, the point $`(1,-m)`$, and the two points of $u,v$.
* Put colour two at $`(0,2),(0,3)`$ and one at $`(-1,1),(1,2)`$.
* In **absolute** coordinates give colour one to the interior sites with $`y=1`$, with $`x=H-1`$, or with $`y=H-1`$ and $`x\ge W+1`$. Use zero for all remaining interior sites.

Every triangle touching the segment sees at most two colours. No triangle at an exterior two sees both zero and one. Along the bottom and right the interior layer is one. Along the top the change from zero to one goes through two, and at the two left corners the adjacent interior agrees with the left edge. Around relative $`(0,3)`$ the neighbours starting below and going counterclockwise read $`2,1,1,2,2,0`$, with no adjacent zero and one. Around $`(0,2)`$ they read $`c,c,1,2,0,0`$. There is just one positive, on the right for zero and on the left for one. These cases cover every possible full triangle because one of its labels must be two.

The two grids differ exactly on the stated $`2m+4`$ neighbours. Fixed-coordinate comparisons and interval tests give $`O(P)`$ bounded fan-in gates and $`O(P\log(P+1))`$ printed bits, where $`P=\lceil\log_2(H+1)\rceil`$. To pad the transcript use the necessary number of interior vertices in absolute column one from the bottom up. The same pair still works.

[Replay](pins.py) checks all local triples and 31 pairs, with a small control at $`H=36`$ and both $`H=1152,2304`$. It checks the padded answers, 14,342 routes for disjointness after their starts and one disagreement each, and 106,287,552 triangle positions. [Pins.lean](Pins.lean) checks the table, upper and pin sums, the implication from identical path words and the large-size arithmetic. The geometric proof including the routing is by hand.
