# Sharp observation thresholds across all legal inputs

Use the [window convention](window.md#exact-data-and-cost-convention) with no unchecked observations of centre labels. Here the proposals may be **any** valid-source instance of the [mutual-edge problem](../../../../../../CONTROL.md), including mixed colours. Use either of the two fixed fillings on the same grid. No initial promise of membership or diagonal alignment is needed. Additional data in this section are truthful. The primary problem has no separately checked padding.

## Worst case over the printed descriptions

Each row gives **all** useful shell radii for a uniform bound with arbitrarily chosen bounded-locality changes of names. The intervals include both endpoints.

| Filling | Maximum norm about the square corner | Minimum maximum-norm distance to a face vertex |
|---|---:|---:|
| Original rim | 2–9 | 1–8 |
| Centred | 1–17 | 1–16 |

* If the supplied annulus contains even **one** radius in the indicated interval, every valid input admits an exact constant-width scan with zero repeats, after **every** relabelling of fixed inverse row size. This part uses no locality of the proposals.
* If it misses the interval, [the fixed paired family](hidden.md) forces $`\Omega(m)`$ distinct repeats at polynomial width in raw names with implicit offsets. It does so after every bounded two-way local change given $`o(m)`$ trusted label bits. With any allowed polynomial quantity of truthful labels the worst choice of names still forces this cost, since identity is available. Even [absolute copies can be erased](copies.md#supplying-actual-coordinates).
* For every fixed proposal locality $K$, $`O_K(m)`$ extra reads suffice on **all** instances before relabelling. A bounded inverse changes the constant. If allowed to **choose** the relabelling with any fixed caps, $`\Omega(m)`$ trusted label bits suffice for zero repeats on all these inputs, even in the hidden case. The caps for this conclusion can depend on $K$ and the lower ratio of label bits to $m$. The hard side uses $`K=6`$.

Thus for ordinary trusted annuli with implicit offsets there are two independent ways to obtain zero repeats. A short shell can determine local signed contributions, or enough trustworthy slots can be repurposed. The latter assertion quantifies over designs of the change of names. It does not assert a saving for every prescribed change.

## Locating the only possible contributors

Use coordinates relative to a **tile corner** $`(A+16i,1+16j)`$. The potential full positions, as triples of the two relative coordinates and selector, are

```math
B=(7,0,0),\quad R=(15,7,1),\quad
T=(7,15,1),\quad L=(0,7,0),\quad U=(7,5,0).
```

Here the four rim letters name bottom, right, top and left. Use $U$ alone in the centred filling. Write $t$ for the one available radius used in the proof. By [routing and the original rim rule](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#filling-a-tile) and [the centred modification](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/center.md#route-the-last-crossing-to-a-fixed-triangle), every full face is in a diagonal tile of index $`v\ne0`$. On the rim, a positive contribution is at $B$ or $T$, a negative one at $R$ or $L$. A tile gives at most one full face.

Test all possible triples $`(a,b,o)`$ for the chosen filling. Require the actual selector, and

```math
X-A-a=16i,\qquad Y-1-b=16j,\qquad i\equiv j\pmod4
```

for some integers $i,j$. Only the six low bits on each axis are needed. For this proof allow virtual tiles outside the array. The test does not assume the two integers are equal or in range.

For corner distance $`t\ge2`$ take the square contour of radius $t$. For nearest-vertex distance $`t\ge1`$ take the rectangle from $`(-t,-t)`$ through $`(t+1,t+1)`$ relative to the proposed square, cutting off just the northeast corner for selector zero and the southwest corner for one. Use the unit grid diagonal for this cut. Every boundary vertex is on the supplied shell and none is a centre vertex. A grid triangle is enclosed if and only if its three vertices are within the stated distance. This follows by comparing integer points in the rectangle with the three radius-$t$ squares about the proposed vertices. Exactly the cut corner is missing. Reject an incomplete contour. No genuine full face here needs one. For the rim $`Y\ge17`$ and for the centre $`Y\ge22`$. Even at $`v=2N-1`$ the maximum possible $`X+Y`$ is $`112N-9`$ on the rim and $`112N-19`$ in the centre, leaving the required margin at $`L_{\rm grid}=128N`$. The left boundary is farther still.

Compute the signed count by [boundary cancellation](window.md#what-a-boundary-sum-can-decide). If a full site in tile $`(v,v)`$ contributes, both $`v-i`$ and $`v-j`$ have absolute value at most one. Indeed their multiples by 16 have magnitude at most $`9+15`$ on the rim and 17 for the centre. The congruence makes them equal. Thus the **only** possible tiles are the proposed tile and the two translates by $`\pm(1,1)`$. This also excludes off-diagonal impostors without reading back full tile indices.

On the rim no other site of the same sign in the proposed tile can be inside, by separation 15 along an axis. In the centre there is just one site. For other tiles the complete possibilities are these.

| Contour and filling | Other enclosed candidate |
|---|---|
| Rim, nearest 1–8 or corner 2–8 | None |
| Rim, corner 9, proposed $B$ | $R$ in the preceding tile |
| Rim, corner 9, proposed $L$ | $T$ in the preceding tile |
| Rim, corner 9, proposed $R$ or $T$ | None |
| Centred, either metric through 15 when a contour is used | None |
| Centred, corner 16 | $U$ in the preceding tile |
| Centred, nearest 16 or corner 17 | $U$ in each adjacent tile |

For example, to check the rim corner rows, for a candidate at $`(a',b')`$ in translate $`k=\pm1`$, require both $`16k+a'-a`$ and $`16k+b'-b`$ to lie in $`[-t,t-1]`$. For the cut rectangle also check its missing corner. [uniform.py](uniform.py) enumerates these comparisons, including all proposed types and all the indicated radii.

## Subtracting a neighbouring sign

Every correction below reads labels on the chosen shell. Coordinates in a correction are relative to the **neighbour's** tile corner. In a virtual tile outside the array treat the table as zero. This works without detecting virtuality. At the offsets used, no outer tile wall carries a nonzero label except the bottom source entry. A preceding tile in these corrections has bottom at height at least one by the residue and complete-contour checks. A virtual tile to the left, right or above cannot expose the bottom source marks.

* Rim at nine, proposal $B$. The preceding $R$ site contributes minus one exactly when the labels at $`(14,7),(16,7)`$ are $`(0,2)`$. For proposal $L$, the preceding $T$ contributes plus one exactly when the labels at $`(7,14),(7,16)`$ are $`(0,2)`$. These pairs have displacements $`(-9,-9),(-7,-9)`$ and $`(-9,-9),(-9,-7)`$ respectively from the proposed square.
* Centred at sixteen. For every adjacent position in the table, **all three** vertices are on the supplied shell, so compute its sign directly, treating a repeated label as zero contribution.
* Centred at corner distance seventeen. In the preceding tile take $`(6,4),(6,5)`$. Values $`(2,0)`$ mean minus one and $`(1,0)`$ mean plus one, with zero contribution otherwise. In the next tile take $`(8,3)`$. Label one means minus one, two means plus one and zero means no contribution. The relative displacements are $`(-17,-17),(-17,-16)`$ and $`(17,14)`$.
* Centred at corner distance **one**. A whole contour is unavailable. Use the same two-point test $`(6,4),(6,5)`$ in the proposed tile, directly. These positions have displacements $`(-1,-1),(-1,0)`$. Neither is a withheld vertex.

The finite local rules are checked for **all 27** allowed words, including balanced words at crossings, in [uniform.py](uniform.py). On a real tile the signed value is the sum of its four port signs. For the rim tests just the specified one-sided word counts. The centred rules give the sum in every case.

After subtraction, require the expected sign for the rim proposal, or a nonzero value at the centred proposal. There cannot be two full sites in the proposed tile. A remaining nonzero result of the appropriate sign therefore corresponds exactly to the proposed triangle. All preceding and following tests use the proposed **offsets** only, including for a proposal that would decode outside the actual tile array. In particular the procedure does not need an oracle telling it a candidate is on the diagonal.

These tests consult a constant number of address and observation positions over all the alternatives. After any permitted $H$ take the union of their inverse supports. Read that union once, storing all its bits, and evaluate the finite tests. With $b$ fixed this is constant width and zero repeats. All other positions may be inspected once in the very same order.

## A fixed bare scan for arbitrary local proposals

Use the bit $`[X\ge L_{\rm grid}/2]`$ and the remaining low data of $`\lfloor X/16\rfloor`$ for the candidate $v$. Verify that the high three bits of $X$ are 011 or 100, so $`\lfloor X/16\rfloor=3N+v`$ with $`0\le v\lt2N`$. Require $`v\ne0`$. For each candidate triple check $`X\bmod16=a`$, $`Y=16v+1+b`$ and the selector. The vertical equality can be checked low to high by one carry. In particular a top entry can carry through all the payload bits.

For proposal locality $K$, evaluate the two mutuality equalities by output index, retaining running flags. A bit of either composition needs at most $`K^2`$ inputs of $v$. Compute the comparisons of $`S(v),P(v)`$ with $v$ in significance order as well. Require just one mutual incident direction, omitting loops. On the rim use right or left according as the successor of a departing vertex is larger or smaller, and bottom or top according as the predecessor of an arriving vertex is smaller or larger. In the centre use the single prescribed site. This handles the entire membership test in $`O_K(m)`$ core reads and constant width. Each step can be scheduled from the description before the address is given. Substituting inverse rows gives the claimed upper bound. The labeller and the tables still have $`O_K(m\log(m+1))`$ printed bits.

## A long annulus gives storage even on arbitrary inputs

Here $B_{\rm obs}$ counts the bits of the ordinary two-bit label list with the fixed blanks specified in [the data convention](window.md#exact-data-and-cost-convention). Suppose $`B_{\rm obs}\ge\delta m`$ eventually for a fixed positive $`\delta`$. We construct a bounded two-way local change individually for each description. A truthful list is enough, with no extra padding and no assumption of distant empty tiles.

Fix one candidate triple $`(a,b,o)`$ and work conditionally on its selector and the two axis residues modulo 16. Take a supplied shell of radius $`t\ge34`$. Put $`u=t`$ for corner distance and $`u=t+1`$ for nearest-vertex distance. Both positive sides contain the following offsets for $`1\le i\lt t`$,

```math
(u,i),\qquad (i,u).
```

At least one of $`a+u,b+u`$ avoids the two residues 7 and 8 modulo 16. Indeed $`a-b`$ is never 0 or $`\pm1`$ modulo 16 for any of the five candidate types. If the first avoids them, take $`(u,i)`$ with $`b+i\equiv0\pmod {16}`$. Otherwise take $`(i,u)`$ with $`a+i\equiv0\pmod {16}`$. These points lie on tile lines away from both possible marks, or outside the tile array. Their heights are positive. Even across the source strip every such site has label zero or is outside the board. Both code bits agree, since the two possibilities are 00 and 11.

This gives at least $`\lfloor(t-1)/16\rfloor\ge t/32`$ usable positions per shell. There are at most $`16t`$ slots on such a shell. Smaller shells and direct exclusions cost only a constant. Consequently each type has a positive constant fraction of the list available, including for a single long thin shell. Choose disjoint sublists for the at most four types by taking a sufficiently small fixed fraction greedily. If the layout depends on the selector, choose disjoint **physical slots** under the respective layouts.

Take the bare scan just proved, width at most $W$ and length at most $`C_Km`$. Split time into successive groups of at most $k$ reads. On each group the whole map from entering states to leaving states is described by $`W\lceil\log_2 W\rceil`$ bits after numbering the states. Each bit $f$ depends on at most $k$ original address names, regardless of repeats within the group. Choose a fixed $k$ large enough in terms of the capacity fraction, $`\delta`$ and $K$ so that each type's sublist holds its own complete set of maps.

For every such bit and associated site change the first code bit by

```math
(z_1,z_2)\longmapsto
\left(z_1\oplus f(\text{address})\oplus f(0),\ z_2\right).
\qquad (3)
```

This is a whole-cube involution. All addressed bits read by $f$ stay fixed. Its two row caps are at most $`k+1`$ and it fixes zero and the first letter. The operation never queries the proposed labels. On a matching template, XOR of the two new code bits with $`f(0)`$ recovers $f$. Other types need no promise about those bits of this particular sublist.

Read the primary address once to identify the applicable residues and selector. Reject if there is no candidate. Read all sublists in a fixed order, using just the matching type to advance the state, one map at a time. The scan stores only a constant number of bits depending on $K$ and $`\delta`$. This is correct even on a matching **no** address, because the equality of the two original bits followed from the residues and the true observations alone. There are no rereads. The group tables can be printed by enumerating at most $`2^k`$ local inputs per group. For fixed parameters the change of names, inverse and order with transitions have $`O_{K,\delta}(d\log(d+1))`$ printed bits.

[uniform.py](uniform.py) tests both positive-side choices over 96 consecutive large radii for each metric and each candidate, checking the periodic residues against every filling, as well as (3) for each two-input truth table. The support and printed-cost arguments are by hand. This construction explains why even a collection of redundant true symbols can affect a space bound that charges every read.

[meshes.py](meshes.py) compares the contour predictions with the actual full faces on small complete synthetic boards, including proposals in the outer margins. [Contour.lean](Contour.lean) proves the equal-displacement implication, the necessary rim and centred containment cases, existence of a side avoiding both marked residues for every shift, and the two Boolean identities behind (3). Identifying the observed contour, the neighbour traces and the available slots remains a separate geometric argument.
