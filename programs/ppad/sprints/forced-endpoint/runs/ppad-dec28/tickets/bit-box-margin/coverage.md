# How much margin follows from box coverage?

Use the [printed geometry](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) and the [relative vote](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/result.md#inputs-and-observations). For box side $S$ a positive multiple of 36 and $`t\ge2`$, put $`W=tS`$. The unit grid spans $`[0,2W]\times[0,W]`$ with southwest-to-northeast diagonals. All exterior labels are $2$ except $`0,1`$ at $`(W-1,0),(W,0)`$ respectively. The left and right halves each contain $`t\times t`$ boxes of $`S\times S`$ cells. A triangle with three different labels is full. Its sign is positive for a cyclic permutation of $`012`$ read counterclockwise, negative otherwise. Nonfull triangles contribute zero.

A box is occupied if it contains a full triangle. Its charge $`z_B`$ is its sum of signs. Call it charged if $`z_B\ne0`$. Require all charged boxes in each half to agree in sign, allowing distinct signs across halves. Every occupied box must be within Chebyshev distance $R$ in box indices of a charged box in its half, with $`0\le R\le t-1`$.

## Population bound

Let $d$ be the right charge and $T$ the actual number of full triangles. Each full face votes by its right-half bit XOR its negative-sign bit. Traversing an edge $`01`$ counterclockwise contributes one and $`10`$ contributes minus one. The sum around each triangle is its signed contribution and internal edges cancel in pairs. The exterior contributes one, so the left charge is $`1-d`$. Votes for one minus votes for zero give $`d-(1-d)=2d-1`$. The decision is $`[d\gt0]`$.

Write $`A=|2d-1|`$, $`L=\min(t,2R+1)`$ and $`\mu=A/T`$. Sign agreement gives

```math
 \sum_B |z_B|=|d|+|1-d|=A.
```

Here $d$ is integral, so $`d\le0`$ or $`d\ge1`$. In particular $`A\ge1`$. There are at most $A$ charged boxes. Each covers at most $`L^2`$ boxes in its half, with clipping at the boundary. Each box contains exactly $`2S^2`$ triangles. Thus

```math
 A\le T\le 2S^2 L^2 A,\qquad \mu\ge\frac1{2S^2 L^2}. \qquad (1)
```

This bound uses the number of **actual** faces even when many cancel inside one box. Polynomial $S$ and polynomial $R$ already give some inverse-polynomial margin. A specified larger margin need not follow. A box can also contribute at most $`4S`$ in absolute charge by its perimeter, and $`|d|\le W`$ by the seam.

## Approaching the bound on either decision side

For every allowed $`S,t,R`$ and each bit $b$, there is a board on which all full triangles are in literal half $b$ and

```math
 A=1,\qquad
 T=L^2\left(2(S-4)^2+4\frac{S-3}{3}\right)+4j+1,\qquad
 j=\left\lfloor\frac{L-1}{2}\right\rfloor. \qquad (2)
```

In particular (1) has the correct order and its leading factor is attained up to $`1+O(1/S)`$ uniformly in $`t,R`$ as $S$ grows.

**Region and charge.** Use the bottom $L$ rows of boxes in half $b$, in the first $L$ columns measured out from the seam. Index both from zero in this order. The center $`(j,j)`$ covers the entire square since $`\max(j,L-1-j)\le R`$. Default to $2$ away from the specified exterior. If $`b=0`$, the exterior edge supplies one incoming $`01`$ traversal to box $`(0,0)`$ of the square. If $`b=1`$, put $0$ at $`(W,1)`$. The left cell at $`(W-1,0)`$ then has words $`010,002`$ in triangle order, with no full triangle. The right box $`(0,0)`$ has the incoming edge down the seam from height one to zero. In each case the sole full face at the inlet has positive sign in the chosen half.

From box $`(0,0)`$ take $j$ steps away from the seam and then $j$ steps up. Across each shared side on this route label the unit edge at offsets $`S/2-1,S/2`$ from the lower or left end so that it reads $`10`$ counterclockwise in the departing box. The arriving box reads $`01`$. Leave all other unspecified box perimeter vertices at $2$. With the adjacent interior ring at $2$, every such edge has exactly two incident full faces of opposite signs. Different ports are separated. No other perimeter face is full. This leaves the only charge $`+1`$ at $`(j,j)`$, including when $`j=0`$. Outside the square there are no full faces.

**Interiors.** In each of the $`L^2`$ boxes, for local vertex coordinates $`2\le x,y\le S-2`$, set the label to $`(x+y+2)\bmod 3`$. The ring of $2$'s separates these vertices from every perimeter marking. Interior changes preserve every charge. Each cell entirely within this patch contributes two full triangles. Indeed the diagonal advances the colour by two and each other step by one. This accounts for $`2(S-4)^2`$ per box.

A fringe cell can contribute only via an edge of the patch with endpoints $`0,1`$, and contributes one for each such edge. A corner cell with only one patch vertex cannot contribute. Each side has $`S-3`$ vertices. In increasing coordinate order the starting label is $0$ on the bottom and left, $2$ on the top and right. The labels advance by one modulo three. In either case there are exactly $`(S-3)/3`$ successive $`01`$ pairs since $3$ divides $`S-3`$. This gives the remaining term per box in (2). Each of the $`2j`$ shared route edges adds two faces and the inlet adds one. This proves the exact count.

The constructions use binary indices directly. With $`u=\ell(2W)`$ the bit length, division by $S$ gives box and remainder in $`O(u^2)`$ binary gates by shift and conditional subtraction. Interval tests, comparisons with the route row and column, and midpoint tests on the incident boxes take $`O(u)`$ more. At a box boundary use either matching incidence of the marked edge. Reduction modulo three uses a running two-bit remainder. The labeller uses $`O(u^2)`$ bounded fan-in gates and $`O(u^2\log(u+2))`$ printed bits including indices and geometry, with a uniform polynomial-time writer. The construction does not unroll the route.

## What even unanimity leaves free

These two tests have $`R=0`$ and $`\mu=1`$. They work for either decision bit $b$.

* **One long connection.** Maintain labels $`0,1`$ in columns $`W-1,W`$ at every height from zero through $`W-2`$. All other vertices have label $2$ except that for $`b=1`$ give $`(W,W-1)`$ label $0$. Each complete intervening cell in the strip has words $`011,010`$ and passes the oriented crossing from its bottom edge through the diagonal to the top. At height $`W-2`$ it ends at a positive left face for $`b=0`$, or continues across the seam to a positive right face for $`b=1`$. There are $`2(W-2)+1+b`$ triangles on this directed connection, including its sole full triangle. Every other cell outside the terminal step lacks a $`01`$ edge in either direction or is one of the specified strip cells. The distance to a charged box from this answer is zero.
* **Many answers.** Start again with just the exterior and the same bottom inlet choice as in (2). At each $`y=3,9,\ldots,W-3`$ give seam vertices at heights $`y,y+1`$ labels $`b,1-b`$. Each pair adds two full faces of opposite signs in opposite halves, both voting $b$. Their cells lie in the same box row. All other possible full faces are excluded by the spacing of the pairs. The $`W/6`$ pairs and the inlet give $`T=1+W/3`$, all votes agree and each occupied box is charged. Both literal halves contain answers.

Both labellers need only $`O(u)`$ gates by comparisons and a residue modulo six. With $`S=36`$ and $t$ growing through powers of two, the lengths and counts in the respective tests are exponential in the address width and superpolynomial in printed length. The margin does not bound the population or force short paths. Long routes can contribute zero additional full faces along their interiors. Conversely, under literal half agreement $`d=0`$ or $1$ and the margin is $`1/T`$, as illustrated by (2).

## Evidence

[Cover.lean](Cover.lean) checks the sign sum within one half, the difference identity, the finite cover estimate given the two capacities, and the center calculation. For the cover estimate use $`|z_B|`$ for the unsigned mass at a charged box. The four printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. [coverage.py](coverage.py) inspects every triangle on 38 examples of (2) and 24 unanimous examples. It checks charges, coverage, margin, face counts and the number of faces containing both binary colours on the strip. The uniform circuits, boundary walk and general counts are hand proofs.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin
python3 -B "$ticket/coverage.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Cover.lean"
)
```

The [earlier coverage test](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#an-observable-valid-on-every-component) uses the perimeter of the neighborhood of a **supplied** face to get a sign. Here the same neighborhoods bound the entire unsigned population against the absolute net vote, without knowing any addresses. The many-answer test uses the [oriented seam pairs](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.md#placement). Independent review and priority remain open.
