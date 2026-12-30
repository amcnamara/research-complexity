# Three ties on one display, before and after changing the pair

This is a finite test of [the local contact bound](contacts.md). Use the [simultaneous readings](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) at `bd8ae21306fee3b65393bfeaf35a3c0badacad3c` and the [full coordinate maps](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/faces.md) at `8e1ef549228e75845525898c0b52a5d73d57f770`. The host review covers the readings. The maps and this use of them have separate proof status. The two cubic directions come from [the boundary review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-boundary/review.md) at `bf4e11d21a9b9b78b14fe65f55f219932a77f82f`.

## Use the same 3,003 coordinates

Fix all $`13\binom{22}2`$ singles and measured products, with no deletions. Each row has the 21 directed bits $`a_{ij}`$ in increasing neighbor order and 22 prefix bits $`s_{i,t}`$ starting at time zero. Within each row keep products at distance one and two in the interleaved list beginning and ending with a prefix. Also keep every reciprocal product $`a_{ij}a_{ji}`$. We use the hull of the resulting binary readings. Replacing each product $`z`$ by the normalized XOR $`a+b-2z`$ and keeping both singles is invertible. Its inverse divides $`a+b-\mathrm{XOR}`$ by two. Transport prices by the transpose, multiplying by two to clear denominators if needed. A sum transports linearly on **both** terms. Perturbation statements below use the product coordinates.

For a set $`I`$ of bit rows use the following affine energy on this display, writing $`J`$ for all other rows and omitting the row index inside sums.

* On bit rows add $`\sum_{t=0}^{21}s_t+\sum_{t=2}^{21}(a_t-a_{t-1})^2`$.
* On other rows add $`s_0+1-s_{21}+\sum_{t=1}^{21}(s_t-s_{t-1}-a_t)^2`$.
* For every unordered pair in $`J`$ add $`(a_{ij}-a_{ji})^2`$.

Reduce squares of bits to singles. Every remaining product is present. Energy zero forces a repeated bit with zero prefixes on bit rows and one selected neighbor with correct prefixes on every other row. Choices between two rows of $`J`$ must be mutual. The remaining choices are exits to bit rows and may repeat.

In the zero-energy hull, on a matching row let $`A_t`$ indicate the chosen neighbor and $`S_t=\sum_{h\le t}A_h`$. The prefix pair equals $`S_{t-1}`$, the previous prefix times the increment is zero, the current prefix times the increment is $`A_t`$, and successive increments multiply to zero. In a bit row adjacent directed products repeat the bit. Reciprocal products give edge indicators, bit products or products of a bit with an exit. These formulas on generators extend **linearly** to mixtures. The inverse reads a bit from its first directed singleton and edges and exits from the indicated directed singleton, retaining the other reciprocal products. In particular the matching test must charge the auxiliary prefix pair.

Each test first minimizes the corresponding energy $`E`$ and then maximizes a specified secondary linear score $`f`$. This is one price after dropping the constant in $`f-(1+\|f\|_1)E`$. The coefficient norm is taken after assigning the listed reduced terms to the chosen host coordinates. A losing energy costs at least one and the secondary range on binary points is at most $`\|f\|_1`$. With integer coefficients the gap to any losing generator at the combined price is at least one.

## Three centers

**Matching.** Take $`I`$ empty. Reward the nine fixed edges $`(5,6),(7,8),\ldots,(21,22)`$ by one each and subtract $`s_{1,1}s_{1,2}`$. This last product equals $`e_{12}`$ on the matching face. Nine is attainable and forces all nine edges. On the four remaining labels the matchings $`(13,24)`$ and $`(14,23)`$ both win. The third matching loses by one. The same two choices win on the separate four-row display. Padding here puts both on the common 22-row display.

**Cubic.** Take $`I=\{1,2,3,4\}`$. Rows 5 through 16 are the three incidence ports per label in label and neighbor order for $`K_4`$. Rows 17 through 22 are one center per edge in lexicographic order. Write $`x_i`$ for the bit, $`y`$ for its port's own exit, and $`z`$ for that port's pair with the assigned center. All twelve $`x_i y`$ are existing reciprocal coordinates.

* In the first direction subtract one for every forbidden pair or exit and subtract $`\sum (x_i-x_i y)`$ over ports. Only assigned port-center pairs and own port exits are allowed. At score zero every center pairs with one endpoint and a selected bit forces all its own exits. Thus the selected labels are empty or a singleton. Each edge with no selected endpoint gives two choices, independently. Counts over the five patterns are $`64,8,8,8,8`$.
* In the second direction add $`\sum(x_i+2y-2x_i y+z)`$. Each of the twelve terms is at most two. At equality an unselected incidence takes its own exit and a selected one pairs with its center. Again the patterns are empty or a singleton. There are six or three idle centers respectively. These may exit to any bit or pair with each other. With $`T_0=1`$, $`T_1=4`$, the first idle center gives $`T_h=4T_{h-1}+(h-1)T_{h-2}`$. The counts are $`8671,76,76,76,76`$.

Both tests project to the same simplex of bit patterns. At full visibility every different configuration has different singles and hence a different vertex. Counts are of configurations, without claiming unique covering spaces.

## One fixed pair and its alternatives

For each of the three integer prices use the corresponding true winning hull $`F_i`$ and the cube cut one unit below its optimum. Take the convex hull of the two branches. Intersect these three controls in the **same** 3,003 coordinates to get $`T`$. This is a special case of [the neighborhood argument](contacts.md) with negative point. Simplex lifts on the displayed finite winning lists give at most

```math
 2+96+8975+3(2\cdot3003+3)=27100
```

inequalities. All branch coordinates and price bounds are rational. For this fixed test the winner lists use at most $`9073\cdot3003`$ binary entries. The three price systems are fixed before all secondary perturbations. The pair $`(T,\{0\})`$ contains the whole target and has exactly the correct support and full face on the three open unit balls, including the two different completion counts.

The same display can carry the [prefix tests and two-clique control](intersection.md) simultaneously. Use energy with all rows designated bit rows. Its face is an embedded $`C_{22}`$ by the dictionary, and the linear embedding takes the entire reduced cube into the display cube by copies and zeros. Take the intersection of the selected reduced controls and embed it on that zero-energy plane. Adjoin the losing cube branch by convex hull as above. This adds the reduced inequality costs and at most $`2\cdot3003+3`$ more inequalities. Pull each reduced score to its single chosen copy of each coordinate. Multiply the primary penalty by any factor strictly above the pulled-back score norm. The losing branch then cannot win and all ties are retained on the claimed prices. Intersect this control with $`T`$. It imposes no constraint on the true winners of the earlier three tests. Only a polynomial list of splits has the polynomial size guarantee from that summation.

Change the pair by adding a unit cube $`K`$ on the adjacent directed products in rows 5 through 22. There are $`18\cdot20=360`$ axes, all zero on every one of the three winning lists and absent from all three combined prices. The cube costs 720 inequalities on each side, or it is the projection of 360 disjoint bipartite four-cycle matching switches with one marked edge apiece. At each center every cube point ties. The positive winning sum now has exactly $`2^{360}`$ times as many vertices by direct product in these coordinates, and the negative winning face has $`2^{360}`$ vertices. The scalar difference has not changed anywhere. Subtracting unrelated tied labels can give a negative coordinate or a spurious one. Subtracting the matching label gives precisely the original reading. The product factors can be deleted as printed, recovering the old pair. For arbitrary common polytopes the equality of differences and the exposed sum identities persist. The vertex multiplier uses the specific independent axes here.

The multiplicities therefore cannot price the minimum scalar work by counting supplied vertices. The example uses a fixed four-label cubic test. No efficient family is inferred for general cubic instances or all prices on the host.

## Exact replay

Run `python3 -B display.py` here. The script verifies both source digests from the coordinate-map revision above. It populates directed bits and prefixes, computes all products directly, checks the two inverse maps on the listed readings, evaluates the combined scores, checks the free axes and tests the two possible subtractions on one switch. It obtains three padded matching scores with exactly two winners, 96 first-direction and 8,975 second-direction cubic winners. Completeness follows from the equality conditions above. The script enumerates the specified completions only. These are author checks.
