# Nearly all the price directions of the original cycles

**Candidate for signed.** Keep the unmodified [cycle construction](../face-reuse/cycle.md) at `69f640cbca7ecb66fb06078ee910d523356ac8ba` on one [mixed display](../one-host/faces.md) at `40124242ad92d2a35a4b3fbfcd0c7ecbf5dfa20e`. Only rearrange the labels and the assignment of first ports. Take all $k$ resulting scalar supports, one per placement at any fixed common word of physical signs. In the [joint model](joint.md) with fixed outer depths and polynomial budgets in $m$, their simultaneous observation must have rank at least

```math
 (3/2-o(1))m^2 .
```

One such exposed cycle has dimension only $`\Theta(m)`$. For the fixed active labels below, all placements and signs together have varying directions in a space of dimension at most $`(3/2)m^2+O(m)`$. Reaching quadratic rank this way needs order $`m^{3/2}`$ outputs. We attain it. The estimates are along the sizes below, subject to the two candidate inputs in [the direct sum](joint.md).

## What is exposed

Use $`t\ge4`$ core groups, $`q=D_t=t(t+1)/2`$, $`p=q+2`$ peripheral groups, $`N=t+p`$, $`\ell=N-3`$ and $`r=N\ell`$ active labels, with $`m=4\lceil r/4\rceil`$. There are $`9m/2`$ matching rows, including the fixed triples for the labels. An edge indicator $E$ means that its two rows are paired. A link permits the pair or their two own exits. Both flags are $`1-E`$. The first two ports per label have old products of the bit and the row's own-exit flag. The third product is restored on the active labels. Choose any physical signs $`\sigma_b`$ and write $`f_b=(1-\sigma_b)/2`$.

First expose the signed diagonal by $`\sum_b\sigma_b(2w_b-x_b-y_b)`$ with bit $`x_b`$, third flag $`y_b`$ and restored product $`w_b`$. Then use each placement's old score within that face. We may project away the restored entries before the second step. The scalar required for this placement is the support of the resulting face in **all** displayed prices. For a common polytope addition, take these same successive faces and projections of both the sum and the addition, then subtract their supports. Face additivity gives exactly the specified scalar, with arbitrary projected completions of the addition. Each score exposes all maximizing configurations, including tied classes over their readings. A support identity of differences alone need not recover labeled maximizers of the individual summands.

For clarity, the cycle in group order has the $t$ cores followed by the $p$ peripheral groups. Each group is a chain of $`\ell`$ copies. Link third to next second, binding that second flag to its bit inside the chain. Link the last third to the next group's first second without binding. For every noncycle group edge assign one first port at each end bijectively and bind the lower group's flag. These are exactly the old preparations in the cited construction, independent of signs. Fix the unused rows and padding there as well. On simultaneous winners the first copy in each group is its logical bit. Later copies complement this bit by the parity of $f$ strictly earlier in the chain. Each outgoing third flag adds its own sign flip. Thus every $E$ on a link is a literal of one group bit. Every pair of groups has an old unbound endpoint reading the product of two literals. From raw singles $`U,V`$ and their old product $Z$, with respective complement indicators $`c,d`$, the logical product is

```math
 cd+(1-2c)dU+c(1-2d)V+(1-2c)(1-2d)Z .
```

The $N$ logical bits are arbitrary. This describes every winner up to reading fibers and determines all restored entries as well.

## Fix the product readers first

Call the core bits $`X_1,\ldots,X_t`$ and peripheral bits $`Y_1,\ldots,Y_p`$. Index the $q$ singles and pairs of the core by $`\nu=1,\ldots,q`$. We will impose $`Y_\nu=X_i`$ or $`Y_\nu=X_iX_j`$ as appropriate by the **same additional old price** in each placement. Leave the last two bits arbitrary. Use the negatives of the following nonnegative penalties.

```math
 (X_i-Y_\nu)^2,\qquad
 X_iX_j-2X_iY_\nu-2X_jY_\nu+3Y_\nu .
```

Reduce binary squares to singles. The second is [Rosenberg's penalty](https://www.famnit.upr.si/wp-content/uploads/2024/09/endre-boros-qqubo-koper-2012-1.pdf#page=83). Its costs at $`Y_\nu=0,1`$ are respectively $`0,3`$ for two zeros, $`0,1`$ when exactly one input is one, and $`1,0`$ for two ones. Every core assignment extends with zero loss. Read these polynomials only at configurations and expand by the old affine formula on their hull.

Keep every core copy and its first-port assignment fixed. Within the peripheral complete graph set aside its ring in the given order, **including the virtual edge** from last back to first. This edge is a residual first-port link, since the actual cycle runs through the core. Each peripheral group has $`p-3`$ edges outside the ring to be assigned later. Its other $t$ residual incidences are the edges to cores, replacing the missing core edge at each end by the virtual edge. Use $`t-1`$ fixed initial copies and one fixed last copy for these $t$ incidences. Place a nonrequired one last, possible since at most two are required per peripheral group. Insert the $`p-3`$ remaining copies between these anchors.

The required core readers and both of their literals stay fixed. For a required core to peripheral residual edge, the core binds and the reader is an initial copy with a fixed earlier sign sequence. If the actual cycle edge from the final core to the first peripheral group is needed, its reader is the very first copy there and the sending core is fixed. The other returning cycle edge starts at an unused logical bit. These facts give one price for the entire sum of penalties, up to an irrelevant constant, for **every common physical word**. Prefix parities on the last copies need not stay fixed.

## Many private matching prices

Divide the remaining physical labels into $`p-3`$ layers of $p$ labels, with one from each layer in each peripheral chain. Two layers $`R,S`$ serve as buffers. The other $`L=q-3`$ ordinary layers are numbered in increasing order. Each has labels numbered $`1,\ldots,q`$ and two fillers. Pair layers to assign the peripheral edges outside the ring. For each cyclic step $`j=2,\ldots,\lfloor(p-1)/2\rfloor`$, use one layer at the source group $i$ and one at $`i+j`$ for the link, for every $i$ modulo $p$. For even $p$, the opposite matching uses the one remaining layer at both ends. Thus each first port is used once.

Select two ordinary layers whose indices differ by at least four. For each shift $`\delta`$ modulo $q$, make the following placements. Subscripts on selectable labels wrap among $`1,\ldots,q`$. The notation $`A_i`$ means a physical label, independent of its group.

1. For **each order** $`A,B`$, use chain order $`A,B,R,S`$ and then the remaining ordinary layers in increasing order. Use $`A,R`$ for step two and $`B,S`$ for step three. Put $`A_i,B_{i+\delta}`$ in group $`Y_i`$ for $`1\le i\le q`$. Mark as private the matching edge from the third row of $`A_i`$ to the second row of $`B_{i+\delta}`$.
2. For the **increasing order** $`A,B`$ only, use chain order $`A,R,B,S`$ and then the same sorted tail. Use $`A,B`$ for step two and $`R,S`$ for step three. Put $`A_i`$ in group $`Y_i`$ and $`B_{i+\delta}`$ in group $`Y_{i+2}`$ for $`1\le i\le q`$. There is no wrap in these $q$ steps because $`p=q+2`$. Mark the first-to-first edge of these two labels as private. Its binding endpoint is the lower group $`Y_i`$.

Fill spare positions bijectively within each layer. Use consecutive pairs from the tail for subsequent steps and its last layer for the opposite matching when needed. In both constructions each marked price is a matching indicator equal to $`Y_i`$ or $`1-Y_i`$ on this placement. In **every other placement** that indicator is identically zero. Indeed other mobile links involving two ordinary layers of the relevant port type have index distance at most three in the sorted tail, or stay within one layer. Interfaces with the head use a buffer or an anchor except for the designated type. The ordered third-to-second endpoints or the sorted first-to-first endpoints identify the selected layers, and two selectable subscripts identify the shift. Filler incidences cannot imitate them.

There are $`(L-4)(L-3)/2`$ eligible unordered pairs. Consequently

```math
 k=\tfrac{3}{2} q(L-4)(L-3),\qquad
 kq=\tfrac{3}{2} q^2(q-7)(q-6)=(3/2-o(1))m^2 .
```

On a box of radius $B$ in these $kq$ prices, assign each private edge its desired price with the literal's sign. Include the common negative penalty sum at multiplier $`1+2q\lceil B\rceil`$. In a given placement only its own $q$ perturbations can contribute. Unit penalty loss dominates them, and on zero loss the objective equals the corresponding core monomial score up to an affine shift. Every maximizing core word, both free bits in every combination, and all their reading fibers tie. This verifies the joint hypothesis with $`n=t`$. Taking a sublist works without changing any placement. The simultaneous support requirement itself is for unrestricted prices, even though the proof tests only these special scores.

## Scope, prices and a variant

For $`k'`$ unmodified cycles of this size and fixed active labels, all varying matching coordinates belong to the $`r(r-1)`$ possible third-to-second links between distinct labels and $`\binom r2`$ first-to-first links. Within one placement all these coordinates are affine in $N$ bits. All remaining varying reduced coordinates together use only $`O(m)`$ entries, namely bits, own exits and retained products. Hence the span of the union of all direction spaces has dimension at most

```math
 \min\{k'N,\tfrac{3}{2}r(r-1)\}+O(m).
```

In particular, taking every sign on a **single layout** still uses only $`O(m)`$ varying coordinates. Projection of prices onto a basis of the joint directions determines all support values up to affine translations, so no larger observation rank is forced with the unrestricted processing of [the model](joint.md). This dimension comparison gives no efficient implementation of that processing. Since $`q/N\to1`$, the construction reaches the leading term also for sublists with $`k'N/m\to\infty`$ up to the stated $k$.

The lower bound covers the tuple of **all** signs by taking any one common word. If words must instead be assigned independently to different placements with only one output retained from each, here is a variant with changed old bindings. Reserve the residual edge to group $`Y_{p-1}`$ for the last copy of every core, so no last first port is needed by the penalty. Prescribe every copy bit to equal its group bit except the last, which is to equal that bit flipped by its own $`f_b`$. Realize this by binding each internal receiving second flag equal or opposite to its bit according to the sending third flip and the prescribed copy parities. Equality uses the usual mismatch penalty, opposition its complement. No parity is forced around the cycle. Every last third flag now equals its group bit. All required product readers use unchanged literals and the marked edges remain signed literals, so the proof works with arbitrary independent words. This variant changes the old scores with the words. It makes no assertion for an adversarially thinned sign list with all original bindings held fixed.

Each placement has $`O(m)`$ sparse index entries and $`O(m\log(2m))`$ description bits. The old preparation uses bounded coefficients. The common penalty and its constant have total absolute coefficient sum $`O(q)`$, including expansions, so the restricted scores have $`O(B_0+\log m)`$ bits for a box with $`B_0`$-bit integral prices. One common offset on these fixed rows and $kq$ signed copies of distinct inputs suffice for the substitution. More explicitly this takes $`O(q+kq)`$ affine entries plus zero fill. The joint graph is charged as in [the direct sum](joint.md), independent of the number of paths to the outputs. General signed prices on the retained host including prefixes and auxiliary products convert by the [fixed table and selectors](../one-host/faces.md#objectives-and-ties) in $`O(m^2)`$ arithmetic by suffix sums with logarithmic extra bits. Normalized XOR scores use the same conversion with factor two, and raw moved counts a further factor four. These are common linear changes, preserving ties and the leading rank. For unit error one can scale a test up by those factors and divide the answers. The construction specifies face tests only.

## Replay

[cycles.py](cycles.py) checks 180 and 1,620 placements at $`t=4,5`$, respectively, using a deterministic mixed physical sign word for each size. It accounts for every link, checks fixed reader formulas, both literal orientations, all 1,800 and 24,300 private prices against every placement, and the eight penalty cases. It does not enumerate all sign words or prove the asymptotic statement.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-readers
python3 -B "$d/cycles.py"
```
