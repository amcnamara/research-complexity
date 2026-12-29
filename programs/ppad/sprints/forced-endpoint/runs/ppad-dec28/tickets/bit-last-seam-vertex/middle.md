# After learning the first crossing

The [public-column shortcut](anchor.md) distinguishes two return groups by reading a horizontal segment. Here is an exact cost in a conditional variant with **no** public interior integer. It allows probes at the central heights all the way to the right exterior, including the column one step before it.

Use the [collar square and profiles](collar.md). Write $`A=W+1`$, $`F=3a`$, $`H=4a=2W`$. Fix **any** $`i\in I=[a+1,F]`$ and a compatible left path through the site $i$ on the seam. Give the reader these data and the promise of a return. We have $`C_{ij}`$ on column $A$ and either $`C_{ij}`$ or $`P_i`$ on the seam, with $`j\in J=[1,a]\cup[F+1,H-1]`$ unknown. To the right of $A$ allow all unit-step lift extensions with zero exterior.

**Conditional theorem.** With these data, the exact remaining cost is $`W-1`$ if the allowed addresses are
```math
x\le A\quad\text{or}\quad y\in I\quad\text{or the prescribed exterior}.
```
The upper bound reads $J$ on the seam. The lower bound permits any distribution of the reads among the allowed addresses. In particular spending $W$ reads **first** to inspect $I$ on the seam and then using only these addresses cannot save the last probe. This does not justify adding $W$ to the conditional cost for arbitrary orders.

## Information still hidden on the right

Call $`j\le a`$ the lower group and $`j\gt F`$ the upper. Put $`c=3`$ for the lower group and $`c=0`$ for the upper. On $I$ the initial lift is $`P_i+c`$. Choose

```math
b=\begin{cases}-3&i\le a+2,\\-1&i\ge a+3.\end{cases}
```

Between $A$ and $F$, for $`y\in I`$, prescribe
```math
h(x,y)=\min(b+F-x,\max(b+x-F,P_i(y)))+c .
```
At $A$ this is the initial lift. Indeed $`|P_i(y)-b|\le a-1`$, the distance to $F$. At $F$ the lift is constant $`b+c`$. The observed colours are independent of the group here. From $F$ to $H$ take any word of $a$ unit steps starting at $`b+c`$ and ending at zero, identical on all rows of $I$. Each queried vertex here reports at most one colour of the word. All its values have magnitude at most $`H-x`$.

Except when **both** $`i\le a+2`$ and $`j\in\{F+1,F+2\}`$, these prescriptions extend. The following are the distance checks for the [integer extension](gap.md#six-horizontal-steps).

* On the central rectangle the expressions are one-Lipschitz, including the diagonals. For $`A\le x\le F`$, clamping to an interval shrinking towards $`b+c`$ preserves the bounds from top and bottom. The magnitude is at most $`F-x+|b+c|\le H-x`$. Beyond $F$ the magnitude is at most $a$, within the distance to top and bottom.
* For an initial point $`(A,z)`$ with $`z\gt F`$ its lift differs from $`b+c`$ by at most $`a-1`$. For $`z\le a`$ the bound is $`2a-z=(a-1)+(a+1-z)`$. This extra distance is available because going right and up takes the sum of the two coordinate changes. The declarations `middle`, `below` and `above` in [Middle.lean](Middle.lean) check the three word bounds.
* At a central point before $F$ the unclamped expression is already compatible with the initial column by its vertical separation. If clamping changes the value, the extra room $`F-x`$ about $`b+c`$ accounts for shortening the distance by $`F-x`$. Past $F$, the word can depart from $`b+c`$ by at most $`x-F`$. Thus all cross constraints hold.

## The horizontal replies

The word has $a$ edges, with $`3\mid a`$. Work modulo three and add two for actual colours. Its two target increments are $`-b-3`$ and $`-b`$, consecutive in their residue class. Until $`a-1`$ interior reads, one can preserve **both** targets, including for $`b=-1`$ where the endpoints differ.

Here are details for the possible nonmaximal initial interval. A gap of length $s$ and colour difference $d$ has all sums in steps of three between
```math
-s+((s+d)\bmod3)\quad\text{and}\quad s-((s-d)\bmod3).
```
On a gap of maximal width $`\lfloor2s/3\rfloor`$ in units of three, use the [parent split rule](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/gaps.md#a-reply-to-every-split). Both new gaps remain maximal, and a lost unit can be taken from either end of the total interval. If a unit must be lost, choose an end outside the two target values. As long as any interior site remains unread there is at least one unit of width **after** the split, so such an end exists.

A length divisible by three with different endpoint colours is deficient by one unit. When both child lengths are divisible by three, copy one endpoint to obtain one maximal and one deficient gap. Otherwise the lengths are one and two modulo three. Choose the colour different from the other endpoint of the second gap. Both children are maximal. In each case the sum of the child widths is the previous width, so the whole increment interval survives. Every deficient gap has length at least three and positive width. This proves the claimed rule for both starting residues.

## Accounting for the last exceptional site

Count as $m$ every read at a nonexterior position with $`x\gt A`$ and $`y\in I`$. All $`x\le A`$ probes are handled with the given left path, $`P_i`$ on the seam and its copy at $A$ for now. Mark the heights in $J$ queried in either of these two columns. At most $`W-2-m`$ heights can be marked under the proposed budget of $`W-2`$. We will choose an unmarked $j$ at the end.

* With $`m=0`$ every $j$ is available before marking. Simply taper the selected pair to zero.
* As long as $`2\le m\le a-2`$, the two groups remain available in the horizontal word. Losing even both exceptional upper heights leaves at least $`W-1-2`$ sites before marking, more than $`W-2-m`$.
* Just before a read taking $m$ to $`a-1`$, commit to the lower group and complete a compatible word. Respond to all later reads accordingly. At the end at most $`a-1`$ heights have been marked, and the lower group has $a$.
* When $`m=1`$, it suffices to lose at most one site. We detail the repair for $`i\le a+2`$ below.

Consider any upper-group completion of the central data for $`j=F+3`$. Let $v$ be the lift at the sole queried site $`(x,y)`$ of the central rectangle to the right of $A$, and set $`d=x-A`$. To replace $`F+3`$ by $`F+2`$ we need to preserve only that one colour and the initial column data outside $J$ or at marked heights. The new initial word increases by one at $`F+2`$ and by two at $`F+3`$, unchanged elsewhere. Its new value at $`F+2`$ is $`a-4`$, already present at $`F+1`$ with no greater distance to the query. Its value at $`z=F+3`$ is $`a-3`$.

If $v$ is now incompatible then $`v\lt a-3-\max(d,z-y)`$. The old constraint from $`F+1`$ gives $`v\ge a-4-\max(d,z-2-y)`$. Hence $`d\ge z-y\ge3`$ and $`v=a-4-d`$. Replace $v$ by $`v+3=a-1-d`$, preserving its colour. This is within the right boundary constraint and has magnitude at most $a$. It is at most $`a-3`$. On $`[y,y+d]`$ every initial value is at least $`a-3-d`$ by the unit steps and the value at $z$ in that interval, restricting the interval to the square. The distance to the query is $d$ throughout it. Farther away the distance grows by one for each step, enough for all other initial sites. Raising $v$ has already restored the other side of every inequality. This proves compatibility and extension, also checked in part by `exception` and `adjust`. Thus only $`F+1`$ need be dropped for one read.

There is now always an unmarked return height. Put the selected pair on $A$ and use the [two return stops](collar.md#all-the-returns). The two grids agree on all probes and have their unique positives on opposite sides. The right rectangle can be described by the two heights, clipping formula and a list of $a$ word values. For the complementary regions use the distance extension from their perimeters as in [the hidden rectangle](anchor.md#how-much-of-the-row-can-be-made-uninformative). This gives $`O(HP)`$ gates and $`O(HP\log(HP+1))`$ printed bits for each grid with $`P=\lceil\log_2(H+1)\rceil`$.

[Replay](middle.py) checks 80,948 histories for the horizontal word, including every ordering with one interior position remaining for lengths three, six and nine and 64 longer orders at lengths 288 and 576. It checks central colours, extension inequalities and all full faces for 84 small grids of side 48, including the exceptional reply. The first version of the replay selected a split by its total width alone, allowing nonmaximal children that failed on a subsequent query. The recorded version checks the specified child widths. The adaptive counting argument and global geometry remain hand proofs.
