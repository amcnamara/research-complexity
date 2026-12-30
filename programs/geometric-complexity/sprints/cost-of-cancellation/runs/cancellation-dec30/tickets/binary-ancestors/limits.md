# Two limits on the quantifiers

For the [binary split graph](control.md) the [arbitrary-redesign result](redesign.md) forces hard **incoming** path sums on a cell chosen after the graph. The following two exact minimum graphs explain the distinction between this conclusion, a preassigned cell and a charge on the scalar output. Each graph uses the same original incidence coordinates and all the maximizing cases, including ties.

## Prescribing the signs before the designer acts

Give the designer a proposed mask $`T\in\{0,1\}^m`$ of positive independent-coordinate prices. Compute each $`t_i`$ as

```math
 t_i=T_i x_i + [(1-2T_i)x_i]_+ .
```

Keep the same sequential comparisons of the scores $`B_j`$. This costs exactly $d$ maxima, and the scalar function has not changed anywhere.

Consider any open cell with actual mask $R$, allowing all possible strict comparison histories. Let $`h(R,T)`$ count differing positions. For **any** $s$ selected clique comparisons some nonzero combination needs at most

```math
 h(R,T)+\lfloor r/s\rfloor                                             \qquad (7)
```

raw rows. Selecting even one independent-coordinate comparison instead would already give support one.

To prove (7), put $`L_j^R=y_j-A_j D_R x`$ on this mask, with $`D_R=\mathrm{diag}(R)`$ and $`L_0^R=0`$. Use $`L_j^T`$ analogously. Identify linear forms with their rows. The raw clique rows are $`L_{j-1}^T-L_j^T`$. The gap at comparison $j$ is $`L_{b_j}^R-L_j^R`$, where $`b_j`$ is the previous winner among indices zero through $`j-1`$.

Sort the selected indices and prepend zero. Some consecutive pair $`i,j`$ on this list has $`j-i\le\lfloor r/s\rfloor`$. If $`b_j\ge i`$, take the gap at $j$. Otherwise $`i\gt0`$ and $`b_j=b_i`$ because the earlier winner is still the winner just before $j$. Subtract gap $i$ from gap $j$. Either way the result is $`L_b^R-L_j^R`$ for some $`i\le b\lt j`$, nonzero by the $`y_j`$ coefficient. Its counterpart at $T$ telescopes over $`j-b`$ raw clique rows. The difference is supported on the changed signs and costs at most $`h(R,T)`$ signed unit rows. This proves (7).

Thus even allowing the whole cell to be chosen after redesign, fixing the independent signs beforehand permits only constant minimum support when $`s=\Omega(d)`$. The same holds at **every** incident cell of any preassigned exposing price from the mask family since none of its independent prices vanish. This leaves open the use of many different preassigned masks.

## Requiring nonzero dependence through to the output

Instead compute $`t_i=[x_i]_+`$ as originally and combine $`B_0,\dots,B_r`$ by a balanced binary tree of maxima, recursively splitting the list as evenly as possible. Each node with child scores $U,V$ returns $`V+[U-V]_+`$. This still costs $`m+r=d`$ including all the independent-coordinate activations.

On any strict cell the coefficient through a parent from its winning child score is one and from its losing child score zero. This follows by summing the direct and comparison routes for $V$. Each internal activation enters its node score with coefficient one and has no other users. Consequently precisely the internal nodes on the winning leaf's path have nonzero downstream coefficients. Their number is at most $`\lceil\log_2(r+1)\rceil`$. All remaining labels of the first layer have raw support one. Thus **no** linear-size set of gaps with superconstant minimum support can also require nonzero downstream coefficients on the same cell in every minimum graph.

There is no loss of hard incoming sums here. On the all-positive independent mask, every node compares two winning options from disjoint subtrees. The resulting differences on the $`r+1`$ option indices form a tree, by joining the two child trees with one edge at each merge. Their projections to the $r$ clique coordinates are independent, as seen by eliminating nonbaseline leaves. Every nonzero combination therefore gives a nonzero coefficient vector on the nonbaseline options. Its independent part has support greater than $`m/8`$ by (1) of [the control](control.md). Raw clique rows are pure clique rows, since the independent inputs enter those scores only through the positive parts. All these gaps tie together when all option scores agree. So the incoming and outgoing tests really differ on the same graph and same execution.
