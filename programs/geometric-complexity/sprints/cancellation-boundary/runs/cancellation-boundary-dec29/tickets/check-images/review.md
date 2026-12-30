# A fixed addition survives adversarial images

**Confirmed for check-images.** I checked [vary-selector](https://github.com/amcnamara/research-complexity/blob/3f4cf0acfbd04c10782285618089db6f81e4c054/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/windows.md#L1-L20) at `3f4cf0acfbd04c10782285618089db6f81e4c054`. All four default-pin hashes matched. The claim holds for arbitrary interleavings of whole maximizing faces and real linear maps, including choices made after seeing the addition. The lower bound concerns the support of the resulting specified sum. One may still remove an entire common addition when changing representations.

I had reviewed the boundary, host, price, depth and direct transfer claims. I knew the line counting argument and had seen summaries of protection with a fixed selector. I recorded this exposure and my tests before opening this proof. The main independent check below recovers the two output coordinates by parity. I also tested whether a kernel, a rational shear or a tied face could make the apex win. See [verification and related work](checks.md).

## Choosing the polytope first

Let $`c(x)`$ record the $n$ binary singles and unordered distinct products, $`C_n`$ their hull, $`D=n+\binom n2`$, $`0\le k\le n-2`$, $`m=n-k`$ and $`M=2^p`$ for integral $`p\ge1`$. Let $`\ell`$ have weights $`2^{i-1}`$ on singles $`1\le i\le n`$ and zero elsewhere. It separates all source words. Let $e$ be the first single unit vector.

For each of the following ordered pairs of directions $`(U,V)`$ in $`\ker\ell`$, include a summand

```math
P(U,V)=\mathrm{conv}\{iU+i^2V\mid i=0,\ldots,M\}.
```

* For $`n\ge3k+5`$ fix disjoint blocks of $`k+1`$ and $`2k+4`$ input positions once. Use a vector $`r\in\{-1,0,1\}^{k+1}`$ on the first and vectors $`s,t`$ on the second with each $`(s_i,t_i)`$ chosen from $`(0,0),\pm(1,0),\pm(0,1),\pm(1,1)`$. Write $`rs^\top,rt^\top`$ in the respective cross products, with zeros elsewhere. This gives $`J=3^{k+1}7^{2k+4}`$ choices, allowing repetitions.
* Otherwise take every ordered quadruple of distinct source vertices $`q_0,q_1,q_2,q_3`$. Write $`g_i=q_i-q_0`$. Use $`U=g_1-\ell(g_1)g_3/\ell(g_3)`$ and $`V=g_2-\ell(g_2)g_3/\ell(g_3)`$. There are at most $`J=2^{4n}`$ choices and no denominator vanishes.

Add all these summands to the image of $`[-3,3]^D`$ by $`z\mapsto z-\ell(z)e`$. The resulting base $K$ spans $`\ker\ell`$, since the map is the identity there and every summand contains zero. Take $`T=\mathrm{conv}(K\cup\{e\})`$. This is a full-dimensional rational pyramid.

For indecomposability, every vertex in a Minkowski decomposition has a unique splitting since its exposing face is a sum of singleton faces. On an edge each summand takes a fraction of the edge vector. The three fractions for one summand agree around any triangle by linear independence of two sides. Each base edge forms a triangular face with the apex. Connectivity of the base graph gives the same fraction on every edge. A summand therefore agrees on all split vertices with a translate of a nonnegative multiple of $T$. These splits include every summand vertex by a generic exposing direction. This proves the standard indecomposability claim, also [Wang and Yost, Theorem 2(i)](https://doi.org/10.1515/advgeom-2026-0006).

**Lift price.** Start with $`x=y\in[0,1]`$. Repeat $p$ times

```math
0\le u\le 1-x,\qquad x'=x/2+u,\qquad y'=y/4+u .
```

On an old normalized grid point $`(z,z^2)`$ the endpoints give the parabola points at $`z/2`$ and $`1-z/2`$. Both endpoint maps are affine on the old hull. Every intermediate output is on its endpoint segment, and the projected lift is convex. This proves exact refinement at every step. Output $`Mx_pU+M^2y_pV`$. The fold uses $`2p+2`$ inequalities per summand, in agreement with [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3).

Form the product with the box. Scale all right sides by one common mass $`0\le\lambda\le1`$ and add $`(1-\lambda)e`$ to the linear readout. At zero mass all variables of the bounded factors vanish. Positive mass rescales to the base. This costs at most $`2D+2+(2p+2)J`$ inequalities with equations free. There are $`O(D+J(p+1))`$ variables and rows including the equations. Even dense output uses only polynomially many bits in $`D,J,p`$ since all coefficients have $`O(n+p+1)`$ bits. For $`k=O(\log n)`$ the first list applies eventually and has polynomial size. Polynomial $p$ thus gives polynomial total description length.

## Finding a surviving summand after the choices

Take any finite sequence of whole maximizing faces and real linear maps carrying $`C_n`$ exactly onto $`C_m`$. Apply it with the same scores to $T$ to get $`T'`$. Consider a finite real network with signed affine gates, biases, constants, maxima and arbitrary reuse, computing $`h_{T'+S}`$ to unit absolute error at every integral price of infinity norm at most $`12M+6`$.

For a whole maximizing face $`F_X(w)`$ and a linear map $A$ one has

```math
F_{AX}(w)=A F_X(A^\top w).
```

Indeed the entire fiber of a maximizing image point maximizes the pullback. Thus move maps to the end, retaining the chronological list of pulled scores. Use $A$ henceforth for the composite of all the maps. Each cut of a finite hull keeps precisely the maximizing generators and their convex hull. Pick one surviving source generator for each of the $`2^m`$ distinct target vertices. They exist by extremality and have distinct images. All pulled scores annihilate their differences.

**Large case.** Fixing one common tail leaves at least average density $`2^{-k}`$ of chosen words in the two blocks. There are $`a=2^{k+1}`$ rows and $`b=2^{2k+4}`$ columns, so at least $`2b`$ marks. If column $j$ has $`d_j`$ marks then

```math
\sum_j\binom{d_j}{2}\ge\sum_j(d_j-1)\ge b\gt 2\binom a2 .
```

Some two rows occur together in three distinct columns. This unordered count independently checks the [pinned incidence threshold](https://github.com/amcnamara/research-complexity/blob/3f4cf0acfbd04c10782285618089db6f81e4c054/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/windows.md#L28-L44). Write $`X_j,Y_j`$ for the two selected source generators in column $j$, indexing these columns from zero. Take

```math
U=(X_1-Y_1)-(X_0-Y_0),\qquad V=(X_2-Y_2)-(X_0-Y_0).
```

All coordinates cancel except cross products. Those are the row difference times the two column differences from the same binary column. The shared reference bit excludes opposite nonzero signs, giving exactly the seven allowed choices per position. This pair is on the fixed list.

**Independent parity test.** The mask obtained by adding the coordinates of any two distinct target vertices modulo two determines the unordered pair. Pick a differing single $i$ and put the word with bit one there first. The products touching $i$ give every other bit of that word in the mask. Its partner follows from the single entries. Thus the three target pairs have three different masks. Subtract the first from each of the other two modulo two. The results are distinct and nonzero, hence independent over the two-element field. They are precisely the reductions of $`AU,AV`$, whose entries are integers in $`[-2,2]`$ as differences of differences of binary outputs. In particular some two rows of these columns form a matrix $H$ with **odd determinant**, even for a real map.

Use just these two terminal coordinates for the price

```math
v(j)=\mathrm{sign}(\det H)\,\mathrm{adj}(H^\top)(6j,-3)^\top,\qquad 0\le j\le M .
```

All other entries are zero. At integral $j$ the prices are integral with norm at most $`12M+6`$ by the entry bound. They evaluate on $`AU,AV`$ as $`d_0(6j,-3)`$ with $`d_0=|\det H|\ge1`$. Two distinct terminal words agree on the two tested coordinates since there are only four binary patterns and $`m\ge5`$. Their source difference ties on every pulled probe.

**Small case, including two terminal bits.** Take the chosen preimages of $`00,10,01,11`$ with remaining bits zero, in that order. Every pulled face score kills the listed $`U,V`$. On the first two terminal singles and their product take prices $`(6j,-3,-6j+3)`$ with zeros elsewhere. This kills $`Ag_3`$, so both rational corrections disappear. The evaluations are therefore $`(6j,-3)`$, giving scale one. The integral prices meet the same radius bound and the tied difference is $`g_3`$.

## Why the apex and an extra summand cannot erase the test

Suppose a nonzero source score $w$ kills a difference $g$ of two distinct source generators. Write $`a=w(e)`$ and $`r=w-a\ell`$. The projected box has support $`3\lVert r\rVert_1`$. Since $`|\ell(g)|\ge1`$ and $`\lVert g\rVert_\infty\le1`$,

```math
|a|\le |a\ell(g)|=|r(g)|\le\lVert r\rVert_1 .
```

The residual cannot vanish since that would also force $a=0$ and $w=0$. The base therefore strictly beats the apex.

If one exists, the first nonzero pulled face score removes the apex. Every pulled score kills both directions of the selected polygon. Maximizing over a sum keeps the sum of all maximizing faces, so the whole selected polygon survives with the restricted remainder. If all pulled scores vanish, the pyramid is still present before mapping. Each pulled probe is nonzero by its evaluation on $V$ and ties the difference identified above. It too strictly favors the base. In this case the base support suffices on the samples alone.

The selected polygon contributes $`3d_0j^2`$ since its value at index $i$ is $`3d_0(j^2-(i-j)^2)`$. Every other contribution, including the support of any nonempty terminal polytope $S$, is the restriction of a convex function of $j$. The second differences at interior integers are at least six. Unit pointwise errors can reduce them by at most four. Hence each disjoint open interval $`(2i,2i+2)`$ for $`0\le i\lt M/2`$ contains an interior change of slope. Continuity rules out a change confined to the endpoints.

Start with one affine interval on the price line. At level $i$ each incoming slot is affine on each common interval from earlier levels. All affine combinations including signed reuse and biases preserve that property. The maximum of $s$ affine slots uses at most $s$ intervals there, since each winning set is an interval and identical lines can be merged. Each gate adds at most $`s-1\le\binom s2`$ interior cuts. Taking their union over physical gates multiplies the count by at most $`1+B_i`$. Longest paths start at inputs **and constants**, so no maximum at this level depends on another at the same level. Here $`B_i`$ is the sum of $`\binom{s}{2}`$ over the arities of the physical maxima at level $i$. Let $d$ be the maximum level before the free final maximum, with $d=0$ if there are no paid maxima. The last envelope over $`L\ge1`$ outputs multiplies the count by at most $L$. This proves

```math
1+2^{p-1}\le L\prod_{i=1}^d(1+B_i).
```

Only values on the specified terminal box enter this argument. No small rational description of the image maps, preservation of approximation through taking faces or lower bound for the difference of two supports follows.
