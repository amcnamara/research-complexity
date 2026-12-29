# A product test on an entire set of genuine addresses

Use the [twenty-six comparisons](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/Cover.lean) from zero through 25 and the [fixed geometry](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md#inputs-and-cost). Bit $`2i`$ tests label one and $`2i+1`$ tests label two, both set outside. Start with site zero at $`(-9,-9)`$ and proceed east first around the square counterclockwise. The selection is fixed for **all** candidates and both selectors. A row is missed if none of its bits is supplied.

For each size take one [auxiliary graph](index.md#graphs-and-the-cut) $G$ with $n$ vertices and $`f=O(n)`$ edges and put $`p(x)_{uv}=x_u x_v`$. We use one graph of local proposals for all selections and two address changes, each acting as identity on **any** selected suffix or fixed layout data.

* A three-input involution realizes [the hypotheses of the counting bound](index.md) for every missed row.
* A linear two-input involution does so for every missed row except possibly $`2,5,10,13`$.

Both have the same inverse as forward map. In either case a single graph and a single change precede the choice of layout, read order, preparation or randomness. The graph and change do not depend on the failed row. The test inputs used in the proof may depend on that row. The hard family has only blue endpoints.

## Proposal construction

Pin [the complete mode table and proposals](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md#local-proposals) at `ec5fe6f210eba371b7b05dde9d4431155740303f`. Keep all its arrows, tags, bands and the source convention. Make exactly one substitution in its proposal rules. Wherever a flag uses the vector $`\delta U`$ of edge parities, use $`p(U)`$ instead. This is a change of each two-argument truth table with the same wiring.

More explicitly the fields and lengths in descending significance are

```math
(c,g,r,s,U,W,Z,Q,T,h),\qquad (1,1,5,1,n,f,f,n,f,3),\qquad m=11+2n+3f.
```

All tested indices have $`c=0,g=1,h=4`$. The mode $r$ is the row number. The tag and band updates are controlled by $`c,g,r,h`$ and, where needed, $s$. The conditional successor flag at the additional arrow's tail is now $`W:=p(U)`$. For the moving arrow $`1\to0`$ in relative tag offsets, the successor at tags five and seven writes $`Z:=\neg(W\oplus p(U))`$ and the predecessor at tags four and six writes $`Z:=\mathbf1`$. Exchange these two updates on reversing the arrow. The other flag values are copied.

As in the linked construction the distinguished input has $`P(0)=P(1)=0,\ S(0)=1`$. The flag updates do not affect this check. At colour one the unchanged direction at each tag is identity, so there is no red nonloop mutual edge. The maximum input counts for tag, band, $W$ and $Z$ outputs are respectively $`10,11,11,11`$. For example a $Z$ output uses five mode bits, two tag bits, the two old flags and two $U$ bits. Hardwiring one mode removes five controls and gives locality six for a prescribed bad selection.

## Physical word

The actual square corner is $`X=48N+16i+a,\ Y=1+16j+b`$ with $`N=2^{m-1}`$, tile indices $`i,j`$ and [the specified offset and selector for each type](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md#interior-comparisons). The fields in the changes below mean the indicated bit positions shifted by four, on the **whole cube**. For these test indices the high bits put both in the interior below $N$. The horizontal translation preserves the data fields and even the vertical carry at $`b=15`$ changes only tag four to five. Thus the fields are literal parts of the complete addresses.

For both changes use

```math
Y_U^*=Y_U\oplus X_U,\qquad Y_W^*=Y_W\oplus X_W,\qquad Y_Q^*=Y_Q\oplus X_Q.
```

For the three-input version additionally set $`Y_T^*=Y_T\oplus p(X_Q)`$. For the two-input version leave both $T$ fields unchanged. All other positions stay fixed. The controls never change, so each map squares to identity, preserves zero and leaves the first letter intact. The optional star produces linearly many uses of one bit in the three-input version. The same lower bound also works without the star.

**Diagonal rows.** For every $`x\in\{0,1\}^n`$ take $`i=j`$, with $`s=0,U=x,W=Q=T=0`$, and $Z$ all ones for a moving arrow or zero otherwise. In either recoding the only variable physical positions are the $n$ slots $`X_U=x`$. These words are independent of what the change does to $T$ because $`X_Q=0`$.

* In each of the [eighteen conditional modes](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md#eighteen-tests-by-one-conditional-arrow), mutuality of the extra arrow requires $`W=p(U)`$. Its predecessor copies $W$, so at $`W=0`$ it is present exactly for $`I(x)=[p(x)=0]`$. No reverse proposal can supply a different tail on failure. Common arrows remain unchanged. The verdict is $`1-I(x)`$ in modes $`3,4,11,12,22,23`$ and $`I(x)`$ in the other twelve.
* In the [moving modes](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md#four-tests-by-moving-the-mate) $`20,21,24,25`$, the actual pair connects the all-ones block at one end to $`\neg p(x)`$ at the other. Whenever a product is one the mate moves to a strictly lower block beyond the local window. The reverse rule requires the all-ones block at the fixed end. Thus the old local mate has no replacement edge. The optional common arrow remains in the all-ones block. The verdict is $`I(x)`$.

**Crossing rows.** Use the three-input version for $`2,5,10,13`$. Keep $`U=W=Z=0`$ and take $`Q=x`$ on both axes. The band, side and selector are [as in the four through modes](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md#four-tests-by-crossing-the-diagonal). Set

```math
X_T=\begin{cases}
\mathbf0 & r=2,5,\\[0pt]
\mathbf1 & r=10,13,
\end{cases}
\qquad
Y_T=X_T\oplus p(x).
```

Now the only variable physical positions are $`X_Q=x`$, because $`Y_T^*=X_T`$. At independence the indices agree and the specified side is active alone. Otherwise the tile indices differ by at least eight. Their order is always $`i\lt j`$ for the first two modes or $`i\gt j`$ for the last two. The single route continues through the window toward the other band, giving a negative instance. This realizes $`I(x)`$ with the prescribed crossing direction on **every** assignment.

In each of the 26 modes these are exactly the two local pictures of the pinned realization. Only consistency versus inconsistency mattered in determining the arrows, the side of the moving mate and the order of the crossing. The [true 144-bit observations](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md#all-supplied-labels-and-cost) therefore differ precisely on the numbered row. Outside the row they are constant over all $x$, even when all those positions are supplied. The product family gives a common truthful domain for the whole random experiment. The proof never asks for behaviour on a false completion.

## Consequence and checks

For a missed row in the relevant list, apply [(1)](index.md) after choosing the sequence. The hard cube has dimension $`n=\Theta(m)`$. Hence $`D+\log_2 w=\Omega(m)`$ for distinct repeated physical positions $D$ and width $w$. Arbitrary shared preprocessing independent of the candidate can be given to both sides of that argument. The local graph and the two changes use $`O(m)`$ bounded tables and $`O(m\log(m+1))`$ printed bits. The full sign and label geometry is unchanged.

[products.py](products.py) reuses the pinned implementation by overriding its edge function. On the diagonal the parent two-input change to the $T$ fields is exactly identity for $`X_Q=0`$, as used here. The test computes mutuality, signs, actual corner and all observations for every variable assignment on a cycle with an extra star, and checks every balanced cut. [Products.lean](Products.lean) proves the selected pair query for an induced matching and checks cancellation and coincidence in the changed field. These checks do not formalize the routing argument.
