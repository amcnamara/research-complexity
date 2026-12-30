# The matching and third-port comparisons

Use the [experiment](../../../../EXPERIMENT.md) at `d3e8bf007d295f201c6dd7126941b1b8586c5724`. The face descriptions and directions below build on the [first return](../lift-invariance/result.md) at `e1b104c1b15018cc140d137882fe678b277cfa63`. The change here is the realization and how many choices can survive when *every* proper sublist of one long circuit is available.

## Fixed meaning of a score

Fix the entire triangular label list, its order, all predetermined targets and inventories before supplying coefficients. In the mixed test fix the positions of the ports too. There is a separate literal control for every original label, including omitted positions. Additional designated marks have a specified conversion to those same readings. For a list under comparison, deleting a position removes the test slot from that paired comparison. Its control and score reading remain available. If the experiment uses a smaller circuit, all paired lists omitting at least one of its slots can include **all outside tests**.

The original variables are bits $`a_{ij}`$ for directed pairs and row prefixes $`s_{i,0},\ldots,s_{i,n-1}`$. Singles and the XORs of reciprocal pairs, consecutive directed entries and all pairs within $`(s_{i,t-1},a_{ij},s_{i,t})`$ give the score dictionary. The optional products are interconvertible via $`2uv=u+v-(u\oplus v)`$. All formulas hold pointwise on the entire assignment space before imposing any face. Every connected cover keeps its own identity and every score, in both directions, including at ties.

For integer product scores double the score and threshold to get integer coefficients on XORs and singles. A literal order $`D=1+120b`$ requires multiplying the new threshold by $120$ and adding the sum of the new weights. Complemented entries replace $D$ by $`122-D`$, negating the corresponding coefficient and accounting for the constant. With the common scale the raw order is $`961+115320b`$, so use scale $115320$ and offset $961$ times the sum of weights instead. For $s$ retained positions and at most $w$ bits per input weight or threshold these conversions need $`O(s)`$ small-integer additions and multiplications and $`w+O(\log(2s))`$ bits per result. Sparse wiring needs $`O(s\log(2s))`$ bits. Opposite conversions are rational of constant denominators or use the corresponding common scale. The error is zero for signed objectives.

In each matching row impose initial zero, final one and the recurrence that the prefix increases by the directed bit. Use squared deviations on the binary generators, expanded in the retained coordinates. A row has exactly one chosen index. For a prefix step the product of the old prefix with the increment is zero, with the new prefix it is the old prefix, and the increment times the new prefix is the increment. Consecutive increments have product zero. For bit rows set all prefixes to zero and consecutive directed entries equal by squared deviations. All internal products then reduce to zero or the bit. Require reciprocal equality on pairs of matching rows, giving one shared indicator per such edge. The squared penalties are nonnegative, so their zero sets give the full exposed faces. Impose these before a secondary score. If combining integer scores, use a penalty multiplier above twice the sum of absolute secondary weights after conversion. This keeps all and only the optimal feasible generators.

The resulting matching face uses only edge indicators. With bit rows present, retain all singles, within-row pairs, reciprocal matching pairs and the prescribed cross products. The variables then encode bits, a partial matching of the matching rows, and one exit to a bit for each unpaired matching row. In either case the retained readings on that face can be written with $`O(n^2)`$ unit-size sparse operations using the shared prefix recurrences. Listing each partial sum separately would use $`O(n^3)`$ entries. The original indicators occur as singles. A projection forgetting some products gives those positions weight zero. When a projected point has several preimages, the entire maximizing fiber remains.

## Matching

Let $n$ be even and at least four. The following tests use literal orders.

**Every active label at a target.** In the full matching face take the pairs $`(1,2),(3,4),\ldots,(n-1,n)`$. In every cell $`i\lt j`$ the prefix of row $i$ after $j$ includes its partner. This supplies the active singleton needed for the [additional selectors](realization.md). There are $n$ positive increments and $`n^2/2`$ positive prefixes, since the partner indices are a permutation and half the partners are larger than their row. Each positive prefix gives two active XORs in the corresponding step triple. Consecutive increments give $`2n-4`$ active XORs since four choices are at an end. Reciprocal XORs vanish. Thus the complete active list has

```math
N=\tfrac32 n^2+3n-4,\qquad
d=N-\lfloor n(n-1)/4\rfloor-1
```

with $`11^d`$ relation choices. All other assignments can even have their full paired lists compared. This target belongs to the elementary bipartite face with only odd-to-even pairs allowed. It can be uniquely exposed as a configuration by rewarding its edges, or be one of the tied permutations at zero objective. All its covering classes get the same relation. This statement makes no uniqueness assumption on covers.

**One relation throughout a large tie on independent coordinates.** Take $`n=4b`$, $b$ positive even, $`h=2b`$, and forbid pairs within either half. The upper-index half maps bijectively to the lower-index half. The hull is doubly stochastic with $`h^2`$ nonnegativity inequalities and $`2h`$ sum equations. Indeed the support satisfies Hall's condition by the sums. Subtract the smallest entry of a supported permutation along that permutation, and if necessary renormalize and continue on smaller support. In the first $`h-1`$ upper rows the first $`h-1`$ prefixes are independent affine coordinates. Differences and row sums reconstruct those rows and column sums reconstruct the last. The uniform positive matrix gives relative interior.

Use the rectangle of prefix positions

```math
h+1\le i\le h+b,\qquad b\le t\le h-1 .
```

Traverse its $`N=b^2`$ sites $`(t,i)`$ back and forth in adjacent rows and use a single width-two circuit. Adding these prefixes ties precisely $`(b!)^2`$ permutations at full activity. The first $b$ upper rows must use the first $b$ partners in some order. Each of $`11^{b^2/2-1}`$ joint relations can be installed by designation alone, simultaneously on **all** those maximizers. Any proper sublist of the rectangle, with all outside tests present, has an isometry that works in the anchor frames on every class. This gives linear information in the size of an affinely independent chart.

## Two and three ports on the same configurations

Let $`m\in4\mathbb Z_{\gt0}`$, $`n=11m/2`$ and use the first $m$ rows for bits. For bit $i$ its three designated rows are $`j(i,t)=m+3(i-1)+t`$, with $`1\le t\le3`$. The projected lists $`D_2,D_3`$ keep respectively two and three cross products per bit, or their XORs. The third-port score changes the list by $m$ entries. No feasible configuration is removed.

Take a further exposed face by zeroing all matching edges. Each port exits only to its own or the cyclically next bit. Each remaining row, called a center, exits to the first bit. These restrictions zero nonnegative indicators. The resulting local variables at a bit are that bit $x$ and three independent own-exit flags $`y_1,y_2,y_3`$. Each factor has all $16$ binary states. Every retained coordinate is affine in their state indicators, including the products. The hull is an image of a product of simplices with $`16m`$ nonnegativity inequalities and $m$ sum equations. The cross XORs are independent modulo affine functions of the singles on this face. A mixed difference in the bit and the corresponding own-exit flag isolates a single coefficient with multiplier $-2$.

The direction adding all three XORs per bit ties $`2^m`$ configurations at full activity, since the flags must complement the bit. Adding just the first two ties $`4^m`$, since the last flag is unrestricted. Extending that direction by zero on the third positions preserves this whole tie on $`D_3`$.

**One literal circuit on the port list.** Pair successive bit rows $i$ odd and $`i+1`$. Denote a slot by its bit row and port number. Put the following three groups consecutively in each pair, then continue the **same** circuit through all pairs.

```math
\big((i,1),(i,3)\big),\quad
\big((i+1,1),(i+1,3)\big),\quad
\big((i,2),(i+1,2)\big).
```

Place each XOR at its bit-row endpoint. Consecutive slots have grid distance at most five. Each group has an anchor then a $b$ slot, and the very last $b$ is fixed. This gives $`N=3m`$, $`d=3m/2-1`$, all $m$ third positions variable. The $`11^d`$ relations persist throughout the three-port tie. Every proper port sublist admits its paired comparison across all classes. In particular the complete two-port projection does. For the stricter test, freeze every pointer except those at the third positions. Exactly $`11^m`$ choices remain, the maximum for this many eleven-option slots. The two-port designations are now physically identical. Only $`10m`$ extra curves beyond one per circuit slot are needed for this restricted variation. The larger inventory can instead be kept with its other pointers fixed.

**Every active label at a target.** Use all bits one and every port exiting to the cyclic successor, with centers as above. In each triangular cell the smaller index is a bit row with directed value one, or it is a matching row whose prefix after the larger index already includes its exit. Thus the additional-selector construction applies to the whole $`D_3`$ dictionary. Each bit row contributes $`3(n-1)`$ active labels internally. A matching row exiting at $t$ contributes $`3+3(n-t)-\mathbf1_{t=1}`$ including the isolated increment and its consecutive XORs. The sum of the exit indices is $`3m(m+1)/2+3m/2`$, and $`3+3m/2`$ exits have index one. Add $`3m`$ active port XORs and zero active matching reciprocal XORs. This gives

```math
N=345m^2/4+3m-3,\qquad
d=N-\lfloor n(n-1)/4\rfloor-1 .
```

There are $`11^d`$ choices on this one active list. On $`D_2`$ a missing third position always supplies a deletion isometry independent of the assignment. Again one can freeze the entire two-port designation and still have $`11^m`$ settings. Here the full relation distinguishes them on the specified target, while the port-only construction works on the whole tie.

**Entire lists.** If all positions of the complete triangular dictionary or the entire $`D_3`$ dictionary must be used, the [literal-zero obstruction and affine variants](realization.md) apply. For either full list of even length $N$, complementing selected test readings at a fixed target gives $`11^{N/2-1}`$ possibilities there. Multiplying all maximum orders by $961$ gives $`31^{N/2-1}`$ throughout **every** tie at every objective. The respective figures for the mixed list with only third designations varying are $`11^m`$ and $`31^m`$. Full-list invisibility is relative to the indicated list. If the circuit occupies $`D_3`$, dropping a label outside $`D_3`$ leaves that circuit intact. At $`m\in16\mathbb Z_{\gt0}`$ all sizes for both faces are compatible, including even $`b=n/4`$ for the rectangle. Reserve a constant number of separate installations in one inventory. Vary one experiment while holding the rest fixed, or use the disjoint rectangle and port lists simultaneously.

## Common addition and coordinates

In the [program model](../../../../../../CONTROL.md) take any *supplied* common pair $`K+Q=R`$ for one of these retained hulls. All settings of the same experiment can use that exact pair. Their support values, maximizing sets with all fibers and all auxiliary choices on each side are unchanged. The same is true for $`Q+Z,R+Z`$ for any common polytope $Z$. The maximizing face of a sum is the sum of the two maximizing faces. In particular at a direction perpendicular to a common segment both endpoints and the entire segment are allowed. A construction from supplied descriptions uses two copies of the description of $Z$, twice its inequalities and variables, and two sum projections with linear additional wiring in the output dimension. Include every equality, coefficient and index. No choice of a common maximizing witness needs to be communicated.

For $`x\mapsto Ax+t`$ use $`(AK+t)+AQ=AR+t`$ and the transposed direction. Pay for the entries, indices and bits of each map and the translation once on the right. Invertible changes preserve the tests under the known label correspondence. A projection can lose a test. The two-port deletion is a concrete example. None of these transformations introduces a setting-dependent coefficient. On the two elementary faces even $`Q=\{0\}`$ works with the displayed polynomial descriptions and wiring. The number of possible relations for a fixed host therefore cannot itself be charged as the number of inequalities needed for the score, even allowing polynomial losses. The linear bit count for reporting a relation is a separate resource.

[comparisons.py](comparisons.py) checks the active counts and layout distances, the two raw recodings, signed scores and tied sums with a segment on a single exposed factor. These tests and constructions at three ports concern exposed faces and changes of observation only.
