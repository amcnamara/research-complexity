# A single movable positive with many seam reads

Use [the same observation model](pairs.md#model-and-upper-bound). Suppose $`t\le2n-2`$. If $`r\le H-2`$ and the reader makes at most $q$ reads away from the seam with

```math
25q+24\le W=H/2,
```

then degree zero is impossible. Thus when $`f=1`$ or $`U=1`$ the optimum under this extra restriction is exactly one. This includes every sublinear budget away from the seam at large side length, even if nearly all seam sites are read. The proof leaves open what a linear number of reads away from the seam can do beyond this bound for $`1\le f\le3`$.

Use $`\lceil t/2\rceil`$ fixed neutral pairs on the right in column $`H-3`$ as in [the sparse construction](route.md#fixed-part-and-free-votes). Supply any fixed $t$ of these faces. We arrange **just one other full triangle**, positive, which can lie on either side with the same transcript. This respects the cap. In particular $`n=1,t=0`$ works with no cancellation.

## Columns

Use colour $`(2+z)\bmod3`$ for lift $z$. Let the base lift $B$ be the periodic word $`0,1,1,0`$ from height zero through $H$. Partition interior heights by the sign of the [two-site blocks](pairs.md#a-fixed-exterior-with-local-switches). Call $i$ positive if $`i\bmod4\in\{0,1\}`$, and $j$ negative if $`j\bmod4\in\{2,3\}`$. These sets have sizes $`W-1`$ and $W$.

* $`P_i`$ equals $B$ below $i$, takes value $`-1`$ at $i$ and equals $`B-3`$ above it.
* $`N_j`$ equals $B$ below $j$, takes value two at $j$ and equals $`B+3`$ above it.
* $`C_{ij}=P_i+N_j-B`$.

Modulo colour, these words change just the indicated sites to one. The lifts lie in $`[-4,4]`$. Their steps have absolute value at most one. At an edge with a single switched endpoint this follows by the adjacent base colours. Two switched endpoints can touch only across a flat base edge. Their resulting lifts coincide there. The words $`B,C_{ij}`$ have endpoints zero and zero, and $`P_i`$ has endpoints zero and $`-3`$.

Any two of these bounded lifts $u,v$ with equal endpoints can be joined across eight horizontal edges in **either** direction without a full triangle. At offset $`z=0,\ldots,8`$ from the starting column use

```math
J_z(y)=\min(\max(u(y),\min(v(y),z-4)),\max(v(y),4-z)).
```

This goes from $u$ to $v$, preserves common values and changes by at most one along every edge, by the min/max argument of [the three-edge join](route.md#transporting-the-compulsory-face). Repeating a column also gives no full triangle. [Turn.lean](Turn.lean) checks the local changes, amplitude, join and scalar budget.

There are two useful **abrupt** changes between neighbouring columns in increasing horizontal order. Going from $`P_i`$ to $B$ creates exactly one positive in the intervening strip. Going from $`P_i`$ to $`C_{ij}`$ also creates exactly one positive. In the first case the left column is switched in a positive block and in the second the right column is switched in a negative block. These are the two positive entries of the [four-triangle calculation](pairs.md#a-fixed-exterior-with-local-switches). In the second case both columns agree on the positive block. An adjacent switch across a flat edge introduces no extra face.

## Replies

From column one with lift $`u_2`$ of [the sparse construction](route.md#transporting-the-compulsory-face) join to $`P_1`$ at column nine. This takes care of the left exterior. Put $B$ provisionally in later columns through $`H-6`$. Thereafter use blank columns and the fixed right pairs. The transition between $B$ and blank involves only two colours. The seam is strictly between the left and right working regions.

A fresh height is an interior row with **no** previous read anywhere. Each read destroys at most one fresh height. In the first phase maintain a fixed left prefix ending at a column $`a\lt W`$ with word $`P_s`$. Later columns up through the central portion are still provisionally $B$. In the interval $`a\lt x\lt W`$ no earlier request has hit row $s$. There is no such invariant on the seam itself.

### Extending a fixed region

In either phase we sometimes replace the active switch $s$ by $s'$ farther toward the seam. The initial direction is rightwards. In phase two the direction is leftwards. The scan and its join stay **strictly on the active side**. The replacement is from $`P_s`$ to $`P_{s'}`$ in phase one, and from $`C_{is}`$ to $`C_{is'}`$ in phase two, keeping $i$ fixed.

Examine consecutive disjoint groups of eight further columns. Skip a group containing any earlier request by repeating the current column through it. At the first clean group extend by the eight-edge join, ending at its last column. Skip costs and available room are counted below. Repetition changes only the current active row from the provisional labels, and that row has no earlier request in the working interval. The replacement row is chosen free of prior requests there.

For an ordinary request in the working interval at the active height, **before answering**, extend with a replacement of the same sign avoiding all earlier off-seam requests and the height being asked. Such a replacement exists since $`q+1\lt W-1`$. Give the new label in the fixed portion or the provisional label otherwise. The request cannot violate the new invariant. Answer every other ordinary request from current labels. In particular a seam read need never trigger such an extension. The exception to the ordinary rule is the next event.

### Turning back

When the first request would use up the last fresh positive height $i$, do the following **before** answering it, wherever it is. Extend the left prefix once to $`P_i`$. Choose a fresh negative height $j$. It exists since at most $`H-2`$ reads in total are allowed and $i$ is about to be used up.

From column $`H-6`$ scan disjoint groups of nine columns toward the seam until a group contains no earlier request. In this group join from $B$ at the right end to $`C_{ij}`$ at the left end, denoted $b$. Keep the region farther right unchanged. Between the new left prefix and $b$ put $`P_i`$ **including on the seam**. This changes a provisional $B$ only at fresh height $i$, so all old answers stand.

Now fix the right suffix from $b$ onwards. Phase two keeps its leftmost word $`C_{is}`$, initially with $`s=j`$. The working interval is $`W\lt x\lt b`$, and the provisional word there is $`P_i`$. There is no earlier request at the active height $s$ in this interval. The turning request itself is at $i$, so we can answer it and continue with the ordinary rule, now extending toward the left.

## Two completions

If no turn occurred, some positive height is still fresh. Extend the prefix once to use it, then repeat that final column through either $`W-1`$ or $W$ before changing abruptly to $B$. The two possible positive faces are on opposite sides.

If a turn occurred, all remaining fresh heights are negative, and there is at least one. Extend the right suffix once to use such a height, then repeat its last word down in column index through either $W$ or $`W+1`$, leaving $`P_i`$ to its left. These are the two possible locations of the second abrupt change. Again the face is positive and can lie on either side. The repeated column in both cases changes provisional labels only on the fresh row. This proves consistency of the complete transcript, including the last read. The two right signed totals are zero and one.

## Accounting

A side uses at most $q$ ordinary extensions and one final extension, counting the extension just before the turn as final on the left. The skipped groups on that side are disjoint, so at most $q$ groups of eight are skipped. The right turn uses at most $`9(q+1)`$ columns. Thus, even counting the skipped groups separately, the bounds on distance from the respective exterior are

```math
9+16q+8\le W-1,\qquad 6+9(q+1)+16q+8\le W-1.
```

The scans can therefore always be completed strictly before the seam. This proves the promised invariant, including that a seam read cannot block those scans. The cost of a completed label circuit is $`O((n+q+1)p)`$ bounded fan-in gates with $`p=\lceil\log_2(H+1)\rceil`$. A record for one horizontal interval of repeated columns or one join needs only constantly many addresses, signs and height comparisons. Constant-width offsets, the two low height bits and the lifts of bounded magnitude suffice. The fixed pairs take $`O(n)`$ records. Wire names add a factor $`O(\log((n+q+1)p))`$ in printed bits, plus the dimensions and supplied list as before. This bound is independent of the number of seam reads.

[Replay](turn.py) · [Formal coverage](Turn.lean)
