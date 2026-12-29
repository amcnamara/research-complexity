# Full degree for sparse arbitrary probes

Use [the square, supplied list and observation rules](pairs.md#model-and-upper-bound) with $`f=2n-1-t`$. For **all caps and all list lengths**, the optimum is

```math
d=f\qquad\text{if}\qquad r+n+2\le H/6.
```

This also gives a linear lower bound on the number of vertex reads needed for degree zero with a single positive face and no others. On the succinct scale, for each polynomial read budget the construction below still uses polynomially many gates. The bound on the size of this family can grow with the read budget.

A public-slot placement in the [earlier seam proof](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md#putting-exactly-those-faces-in-place) reveals membership on the left at $`(2,7+3i)`$ for slot $i$. There a non-two label means left. Here the list is fixed before the reader starts. We delay the positions of the other faces while keeping every reported label.

## Fixed part and free votes

Begin with two on all interior vertices. Put $`\lfloor t/2\rfloor`$ neutral pairs on column $`H-3`$ by colouring heights $`7+3i,8+3i`$ zero and one as in [the fixed part of the switch construction](pairs.md#a-fixed-exterior-with-local-switches). The pairs are wholly on the right. If $t$ is odd keep the left exterior positive at cell $`(0,3)`$. If $t$ is even replace that face by the movable positive below. Supply exactly the fixed pairs and, when present, the fixed exterior face.

The unsupplied signs consist of $`k=\lfloor f/2\rfloor`$ pairs of opposite signs and, for even $t$, a single positive. Each unsupplied positive votes one on the right, each unsupplied negative votes one on the left. The goal is one transcript on which all $`2^f`$ choices are possible, with fixed addresses per side and sign. The right sum is then $`D=\sum v_i-k`$. For $`f\gt0`$ the threshold has full degree $f$ by [the coefficient argument](pairs.md#one-transcript-including-the-biased-case). The signed caps are attained and the reverse inequality is the general upper bound. If $`f=0`$ there is nothing to prove.

## Transporting the compulsory face

This part applies only when $t$ is even. It works even with $`n=1`$. Use integer lifts with colour $`(2+z)\bmod 3`$. Write

```math
u_a(y)=\min(0,\max(-3,a-y)).
```

This is a column with colours $`2,1,0,2`$ from heights $a$ through $`a+3`$ and two elsewhere. Place $`u_2`$ on column one. The edge of changing colours on the left exterior now faces copies of those colours, so its two adjacent cell triangles are nonfull. The other cells along that exterior also have at most two colours each.

With $`a\le b`$, one can change from $`u_a`$ to $`u_b`$ across just three horizontal edges. At offset $`0\le z\le3`$ use

```math
F_z(y)=\max(u_a(y),\min(u_b(y),z-3)).
```

It gives the desired columns at the ends. Each constituent varies by at most one along every edge, including the diagonal. Minima and maxima preserve that property. A triangle with integer lift range at most one cannot be full. The bottom and top stay two. Below and at height $a$ the lift is zero throughout. These properties and the corresponding assertions for the pair filler below are checked locally in [Route.lean](Route.lean).

### Keeping the end free

Maintain a fixed prefix of columns through $x$, with final column $`u_a`$. Initially $`x=1,a=2`$. All later columns are provisionally blank apart from the supplied faces. In that suffix no past request at a potential pulse site in columns through $W$ has height $`a+1`$ or $`a+2`$. More precisely, we enforce this for all $`x\lt X\le W`$. We classify each request as a trigger or an ordinary read.

* For an ordinary read respond with the current label. This applies unless $`x\lt X\le W`$ and the height is $`a+1`$ or $`a+2`$.
* In the exceptional case **before answering**, look for two consecutive columns strictly beyond $x$ containing no earlier ordinary requests. Scan disjoint pairs $`(x+1,x+2),(x+3,x+4),\ldots`$ to the first clean pair. Extend $`u_a`$ unchanged across the skipped columns. Use the clean pair as the two interiors of the three-edge transition. The next column ends the new prefix.
* Take $b$ to be the first of $`a+2,a+4,\ldots`$ for which no previous ordinary request has height $`b+1`$ or $`b+2`$. Make the transition to $`u_b`$. Respond to the trigger from the new prefix if it is there, and with two otherwise. Update $x$ and set $`a=b`$.

No old response is overwritten. The old suffix contained no previous reads hitting the repeated old pulse through $W$. The new pulse avoids every earlier ordinary read, and the two interior columns are clear of them. Each earlier trigger still in the suffix was answered two at a height at most the current $a$. All future transitions preserve zero lift there. This also proves the suffix invariant when the new trigger itself lands beyond the new prefix. Previously fixed columns are never changed.

After $c$ triggers and $o$ ordinary reads,

```math
x\le1+3c+2o,\qquad a\le2+2(c+o).
```

Every skipped column pair contains an ordinary read that can never be charged for another skip. The same holds separately for each skipped pair of heights since $a$ increases. These counts apply to the conceptual scan before committing a transition. Thus $`x\le W-5`$ and $`a+4\le H`$ under the stated budget. The already supplied right pairs cannot interfere.

At the end continue $`u_a`$ through either $`X=W-1`$ or $`X=W`$ and stop against a blank column. Both extensions preserve all answers. Each gives exactly one full triangle, the lower left triangle in cell $`(X,a+1)`$ whose counterclockwise colours are $`1,2,0`$. This is the independent positive vote. Its address in a given half is fixed for the entire leaf.

## Independent pairs in unused rows

The other $k$ pairs can be placed after the transcript. The $`H/6`$ bands $`[6j,6j+6]`$ have disjoint interiors. Discard a band if it has a query in its interior, or if its closed interval meets either of the two nonblank rows of the final pulse. This costs at most $`r+2`$ bands. There are at least $n$ left. Work only on columns from $`W-3`$ through $`W+3`$. There the movable pulse, when present, is already straight before it terminates. The two exterior columns adjacent to this construction are clear within each chosen band as well.

For each pair choose a distinct such band. In local heights $`0\le y\le6`$ let $`A=\min(y,3)`$ and $`B=\max(y-3,0)`$. Let $i$ be one for left placement of the positive sign and zero for right. Define $j$ likewise for the negative sign. Put column lifts

```math
u=iA-jB,\qquad v=-(1-i)A+(1-j)B
```

on the left and right bounding columns respectively. These satisfy $`-3\le v\le u\le3`$, with $`u-v=A-B`$. The lifts coincide at both ends of the band and give colour two there. Join at offset $`0\le z\le6`$ by

```math
G_z(y)=\min(u,\max(v,3-z)).
```

Again the edge bound excludes all full faces inside. Against the blank column outside, a pulse produces exactly the middle-edge face. The positive uses local cell height one and the negative uses four. The left placements use upper right triangles in column $`W-4`$. The right placements use lower left triangles in column $`W+3`$. Their signs follow from traversing the left bounding word upwards and the right bounding word downwards. Thus each address depends on a single placement, even when the two signs trade sides. Every edge across the join to another band or to the final pulse belongs to a cell with a blank boundary row in these columns.

This gives the required literal face indicators. A queried vertex in some discarded band, or one of the supplied faces at a known height, gives no restriction on any free vote. The argument concerns the original deterministic tree. The completed inputs all reproduce its answers, including the choice to stop early.

## Cost

A completed route needs its list of at most $r$ transitions, each specified by a starting column and two heights. Repeated columns between transitions need one interval record per run. The fixed faces and the chosen pair bands need $`O(n)`$ records. With $`p=\lceil\log_2(H+1)\rceil`$, comparisons and arithmetic on one record, including which of the constant-width offsets applies, use $`O(p)`$ bounded fan-in gates. Selection of the output can be made by disjoint cases with blank defaults. This gives

```math
O((n+r)p)\ \text{gates},\qquad
O((n+r)p\log((n+r)p+1))\ \text{printed bits}.
```

For odd $t$ the term $r$ can be omitted. Add $`O((t+1)p)`$ bits for the list and dimensions. The bounds include constants and allow padding. At $`L=\Theta(n^2)`$ even the entire stated budget gives polynomial size. At $`L=4\cdot2^m`$, $`n=\lfloor m/2\rfloor`$, every fixed polynomial budget in $m$ gives polynomial size, with a possible dependence of the exponent on that budget. For a size guarantee uniform in the read budget see the [factor-five theorem](pairs.md). No claim about inspection of the printed circuit follows.

[Replay](route.py) · [Height and budget checks](Route.lean)
