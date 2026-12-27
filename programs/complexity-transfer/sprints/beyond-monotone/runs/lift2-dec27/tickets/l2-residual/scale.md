# Compare the disjoint guarantee with adaptive overlap

Keep [the same family and prefix rule](counter.md). To quantify the loss independently of the goodness of the terminal algorithm, expose the first $d$ physical NOT producers of any DAG. Maximize the order of one successfully decoded single-label product satisfying (4). Take the minimum of this maximum over producer networks, without requiring a cheap terminal algorithm. For $`q=2^d`$ and $`v\ge8q`$ this value lies in

```math
 \left[\left\lfloor\frac{v}{4q}\right\rfloor,\quad
 \frac{\lfloor(15v-16)/q\rfloor+8}{3}\right].\qquad (18)
```

The bounds still hold if the products must be connected induced pieces, with the usual choice of any one fixed odd source charge for each. The same upper example works simultaneously at all prefix depths eligible in [the counter](counter.md#one-dag-saturates-all-prefix-depths). It has $`O(P\log^2 P)`$ binary gates, so any fixed superlinear polynomial bound on producer cost suffices. The upper bound even allows arbitrary connected source graphs and arbitrary independent encodings with single sink labels.

The upper endpoint is (2) and (6). For the lower endpoint put $`t=\lfloor v/(4q)\rfloor`$. Root a spanning tree. Detach a deepest descendant subtree of order at least $t$, keeping any connected $t$ vertices in it as one piece. Each detached subtree has at most $`1+4(t-1)\le4t`$ vertices, since the children individually fall below the threshold. The tree left is connected whenever nonempty. There are enough vertices to repeat this $q$ times. Taking induced graphs preserves connectivity.

Use [the checked saved-row argument](../l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate) at this prefix. For clarity, while testing a piece lift the full product on its internal edges, setting external and crossing addresses to zero except for internal addresses on earlier pieces saved from positive trials. Use slopes only within the current piece, put the current demands there, and meet all other vertices with zero demands. This is legal for the same fixed host charge by the offset argument. A different odd source charge on the piece itself can always use these same demands.

On earlier pieces give both parties the saved tuple indicators, lowering the negative image. On all future and unused vertices give both parties ones, raising the positive image. At current vertices retain only tuples zero on exterior incidences, using the current row indicators and enabled tuples there. A directed difference decodes to its own active vertex. Every later negative word is coordinatewise below a saved positive.

Increasing an input can only decrease the NOT word lexicographically, because the first changed NOT has its preceding bits fixed and a monotone producer in that substitution. Start at the zero comparison word. If the positive test in (4) fails, save the offending positive row and raise the comparison word to its actual prefix. The observation about later negatives preserves their half of (4). There can be at most $`q-1`$ strict increases, giving a successful product. No circuit copy for a failed trial is charged.

Thus even unrestricted adaptive choice of overlapping products has the same worst-case **order** $`\Theta(v/2^d)`$ as the disjoint guarantee for this extraction. The actual lower bound on the **cost** of the residual still needs hard pieces. For the same selector, when $`w_d`$ grows and $`2\le\lfloor w_d/15\rfloor\le v/2`$, every connected induced piece of that order can also meet (4) by [the centered realization](gap.md#sharpness-and-the-role-of-extra-bits). Order alone gives no hardness guarantee for such a piece.
