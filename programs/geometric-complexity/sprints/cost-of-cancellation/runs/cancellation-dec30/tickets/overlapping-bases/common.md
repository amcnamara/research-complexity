# One positive lift on overlapping deletions

This is an adverse example for adding the costs in [the restricted-wall test](reuse.md). Put $D=n(n+1)/2$ and use binary logarithms unless indicated. The target is tractable and binary. It is a coordinate image of one explicitly exposed correlation face. It omits within-block products and gives no cheap lift of the full correlation polytope. Even after contracting the constraints that are tight throughout each restriction, **one common subspace can pay the exact one-test minimum for singleton blocks simultaneously**. All bases below still use original inequality indices.

## First compare two tests

Use the [tagged row](../wall-bases/binary.md) and [mass-dependent triangular lift](../wall-bases/exchange.md) at `a2a8a71b338d3bbf07d7e7921c1cef3a39d51ec0`. Here are the data and the change in the test.

* Put $`m=2^\ell-1`$ and $`a=\ell(\ell+1)/2`$. In a row take the convex hull $X$ of $`(x,\psi(|x|))`$ for binary words of length $m$, where $`\psi`$ lists the $`\ell`$ count bits and all their pair products. Omit the low count bit, recovered from the sum of the data and higher bits. The dimension is $m+a-1$. On weight one any affine relation must use equal data coefficients. After eliminating the sum, testing the full count cube at words of weights zero, one and two proves the assertion.
* With $r$ groups take a separate copy for every $(i,j,b)$ with $`1\le i\lt j\le r`$ and $`1\le b\le m`$. Form their join with a segment $e$ by giving each row and each segment endpoint its own tag. A vertex has one tag set and all entries outside that block zero. Omit one endpoint tag by the sum equation. The dimension is $`1+\binom r2 m(m+a)`$. A **block** below means one tagged copy of $X$. An **inequality** always refers to a row of the lift.
* First choose two different sets $S,S'$ of $h$ groups with $`4\le h\lt r`$, both containing groups 1 and 2. Expose by giving price $-1$ to each tag whose group pair is not contained in the chosen set, zero elsewhere. Then discard those tags and their blocks. Denote this primary price by $`u_S`$. Keep both endpoints and every entry of every retained block. Two intersecting tests share all blocks indexed by pairs in their intersection.

These are whole-group deletions on the original labels of the projected face. Indeed [the binary realization](../wall-bases/binary.md#realization-on-correlation-labels) uses, per group, $m$ data labels, $a$ count and auxiliary labels and two flags. Its face has one selector group with a single one in position $b$ and a later payload group with arbitrary data and encoded count. Other groups are zero. The tags and block entries are singles or pairs. Adjoin two endpoint labels by first minimizing $`vw+(v+w)\sum_j x_j`$ on the correlation words, where $x$ lists all other bits. The zero set is the two endpoints and the base at $v=w=0$. Expose the indicated face on the base while keeping both endpoints by adjusting their prices. Unused bits are zero. This gives a face of a face and hence a face. Fixing all labels of an omitted group to zero there deletes exactly the blocks selected by the negative tag test, even for empty payload. The test on the image uses the displayed tag price, on **both** summands.

### Strict triangular blocks

Sort the data prices by a fixed network of $`N=O(m\log m)`$ comparators. For each size take the sum of the largest prices plus the score of the count features. Maximize over sizes. This computes $`h_X`$, including all tied sizes and orders. Use one signed binary maximum per comparator, obtaining the other output by subtraction. There are $m$ further binary maxima across sizes. The empty choice gives zero.

In a strict block write the resulting calculation with one extra final hinge as

```math
 z_j=v_j\cdot w+\sum_{i\lt j}A_{ji}r_i,\qquad r_j=\max(0,z_j),\qquad r_L=h_X(w).
```

Here $L=N+m+1$ locally. At mass $`t\in[0,1]`$ take $`0\le p_j\le V_j=\beta_j+\sum_{i\gt j}A_{ij}p_i`$ with $`\beta_L=1+t`$, projecting by $`\sum_j p_jv_j`$. Use the same earlier widths at every mass. Starting at $`M_L=2`$, set $`s_j=\sum_{i\gt j}|A_{ij}|M_i`$, $`\beta_j=1+s_j`$ and $`M_j=1+2s_j`$ backwards. Thus $`1\le V_j\le M_j`$. In

```math
 \sum_j\beta_j r_j-\sum_j p_j(v_j\cdot w)=\sum_j (V_jr_j-p_jz_j)
```

each term on the right is nonnegative and vanishes precisely at the upper bound for positive sign, lower for negative sign, with the full interval allowed at zero. Backwards choices realize all such optimizers. Thus if the mass-zero image is $`Q_i`$ for this block, the image at mass $t$ is $`Q_i+tX`$. This is the [one-moving-facet construction](../uniform-cost/cubes.md) with a variable cap. Nonnegative row and endpoint masses sum to one. The negative term has zero tags and independent mass-zero images on the strict blocks. The resulting positive image is exactly the sum of the target and that negative term, since at fixed masses the blocks are independent.

First use strict blocks **everywhere**. On either test the negative term retains every surviving strict factor. A tag penalty does not choose a point of any negative factor. On the open wall of the segment any block prices can be prescribed by making the target tag prices sufficiently negative. Each strict block supplies at least $m!$ distinct negative winners. Indeed, two different strict input orders must have opposite decisions at some comparator, since one wire permutation cannot sort both. At the corresponding hinge the mass-zero optimal sets are disjoint by $`V_j\ge1`$. A common maximizing image would have every preimage optimal in both sets. Within each strict order choose a generic price giving a unique output vertex. Projection perpendicular to the segment retains the full negative product.

In particular a common block can use the **same** negative vertex on both tests, and can also require different ones. But each test has $`\log J_S\ge\binom h2 m\log(m!)`$. At constant retained fraction in the regime below this fails the small-winner hypothesis.

### Mixed blocks on the same two projections

Keep exactly the $m$ blocks indexed by $(1,2,b)$ strict. Use ordinary homogeneous sorting lifts on the remaining blocks, described below. Fix this pair and this lift once. Now the entire negative product survives on both tests. Each negative vertex $q$ gives the same original edge $f=e+q$ above the corresponding projected edges. The counts satisfy

```math
 m\log(m!)\ \le\ \log J_S=\log J_{S'}\ \le\ 2mL .                     \qquad (6)
```

The upper bound counts tight sets in the negative lift. The same $q$ works on the whole respective closed cone whenever the projected edge for $q$ is tested. This construction allows arbitrary choices of $q$ in the two tests.

For each ordinary block take masses $`\lambda_k\ge0`$, $`0\le k\le m`$, with $`t=\sum_k\lambda_k`$. The terminal wires are the mixture of sorted binary prefixes at these weights. Read the count features with the same weights. For each comparator with inputs $x,y$ and high and low outputs $H,B$, impose

```math
 x+y=H+B,\qquad H-x\ge0,\qquad H-y\ge0.
```

The input pair is a mixture of the output pair and its swap. Reversing the network thus stays in the scaled row hull at positive mass, since count features are invariant under permutations. Actual sorting realizes every generator, and zero mass forces all wires zero. This is the ordinary lift of $tX$. The construction uses [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [Kaibel and Pashkovich, v1, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8). The size indicators already have this sorting lift in [Pashkovich, p. 28, the application after Theorem 2.9 and Proposition 2.16](https://pure.mpg.de/rest/items/item_2520121_2/component/file_2520193/content#page=34).

The linear hull of an ordinary cone has dimension $N+m+1$. Use the masses and the first slack at each comparator as free coordinates before inequalities. All wires are determined backwards. Strict feasibility follows by choosing all masses positive so terminal values are strictly decreasing. Reverse a strict sorting trajectory, initially using the prescribed permutations of those distinct values, then perturb each backwards swap fraction slightly into the open unit interval. At every comparator the prescribed high output remains strictly larger by continuity and finiteness. All inequalities become strict.

At a lifted preimage of $f$ all ordinary blocks vanish because their tags are zero. Their whole lists of $2N+m+1$ inequalities are active. The active strict-block bounds are independent by triangularity, with at most one bound tight per variable. They are independent of the strict tag nonnegativities and of the ordinary blocks. An endpoint tag can be eliminated using the sum equation and neither endpoint nonnegativity is tight throughout $f$. These statements are in the affine hull, since positive tags and interiors in all blocks are feasible. Thus an original active basis consists of mandatory strict rows and a basis of each ordinary block.

On the entire primary exposed face the only inequalities tight throughout are all the inequalities of the omitted ordinary blocks. This follows by positive masses and interior choices in every retained block. Contracting the parent as in [the row test](reuse.md#faces-and-row-labels) deletes whole direct summands. Every retained ordinary block has **exactly the same** active normals on the two tests wherever it occurs. Different prices can require different bases even on one shared block.

## The whole family and the scale

Take all $h$-subsets containing groups 1 and 2. Write

```math
 T=\left(\binom r2-1\right)m,\qquad U=\left(\binom h2-1\right)m,\qquad K=\binom{r-2}{h-2}.
```

There are $T$ ordinary blocks, $U$ retained per test, and $K$ tests. For large $n$ set $`\ell=\lfloor\log(n/\log^2 n)\rfloor`$, $`r=\lfloor(n-2)/(m+a+2)\rfloor`$ and $`h=\lfloor\alpha r\rfloor`$ with fixed $`1/2\lt\alpha\lt1`$. Then $`r=\Theta(\log^2 n)`$, $rm=(1-o(1))n$ and $`\log m=\log n-O(\log\log n)`$. The parent dimension is $(1-o(1))D$, and every test retains $`(\alpha+o(1))n`$ labels with dimension $`(\alpha^2+o(1))D`$. Every pair shares at least $2h-r$ groups, hence $`\Omega(T)`$ ordinary blocks. Every ordinary block occurs and is also absent somewhere. There are $`2^{\Theta(\log^2 n)}`$ tests.

Uniformly $`\log J_S=O(m^2\log m)=o(D\log D)`$ by (6). The positive cost is

```math
 b=T(2N+m+1)+m(2L+1)+2=O(D\log D).
```

This counts both endpoints, every strict tag and all masses. For a scalar target support, compare all shifted block supports and both endpoint scores. The cost is $(T+m)(N+m)+(T+m+1)$ physical binary maxima on the original graph, once, irrespective of the number of restrictions. Any sorting network of the stated size suffices by [Ajtai, Komlós and Szemerédi](https://doi.org/10.1007/BF02579338). With prefix sums, size scores and tag comparisons, $`O((T+m)m(\log m+a))`$ arithmetic or wiring entries suffice, with depth at most the operation count. The ordinary lift has the same sparse entry order. The strict descriptions have $O(mL(L+m+a))$ dense slots in total besides tag wiring. With signed additions and binary comparisons, a row computation of $`s_0=O(m(\log m+a))`$ operations expands to integer coefficients of $`O(s_0+1)`$ bits, so the displayed padding recurrence takes $`O((s_0+1)^2)`$ bits per width. These are existence bounds with fixed networks, without a uniform printer premise.

Replacing the remaining strict blocks by ordinary blocks and dropping the printed negative product gives $`Q=\{0\}`$ at cost $(T+m)(2N+m+1)+2$ positive inequalities. That variant has $`J_S=1`$. It also works with **all** $h$-subsets, using $`T=\binom r2 m`$ and $`U=\binom h2 m`$, with no mandatory group. The cheaper winner count here comes with an explicit residual lift.

## Exact cost of common exceptions or directions

Work first in the mixed lift at any fixed $f$. Take $s=1$ in the block condition. After setting aside exceptional inequalities and quotienting, this means all the remaining **nonzero** columns are independent. Use slack forms as columns, the negatives of outward normals, with the same linear dependencies. Call $W$ a common space when the **same original subspace** is mapped into each contracted normal space. The common list $E$ is likewise restricted to the surviving inequality indices.

The minima for this lift are

| Allowed resource | One contracted test | All contracted tests with one choice |
|---|---|---|
| Only exceptional inequalities | $UN$ | $TN$ |
| Only quotient dimensions | $U(N+m-1)$ | $U(N+m-1)$ |

**Exceptional inequalities.** In an ordinary block all the mass forms and either one of the two slack forms per comparator are a basis. Indeed the missing input is solved backwards at each gate, with coefficient of modulus one on its free coordinate. The nullity is $N$. Each block occurs on some test and retained blocks are direct summands. Thus one must remove $N$ columns in each appearing block and can remove the very same side of every comparator throughout. This gives the first line.

**Quotient lower bound.** Every comparator slack occurs with nonzero coefficient in a dependence. The two slacks sum to $H-B$, expressed using terminal masses and later comparator coordinates alone. Any column occurring in a dependence must vanish in a quotient with independent nonzero images. The span of the comparator slacks in one block has dimension $N+m-1$. To see this, set all of them to zero in the linear hull. Both inputs and both outputs of every comparator must agree. The network connects all wires since a component missing the first position could not deliver a lone one to that position. Hence all terminal wires agree, which forces $`\lambda_1,\ldots,\lambda_{m-1}`$ to vanish. Precisely $`\lambda_0,\lambda_m`$ are free. Conversely those two parameters and constant wires realize this kernel. The two remaining mass forms are independent modulo the comparator span. This proves the second line locally and the corresponding simultaneous lower bound.

**One subspace for every test.** Choose identical coordinates on these $p=N+m-1$ dimensional comparator spans. Give the $T$ ordinary blocks distinct real numbers $`z_i`$. In their direct sum take

```math
 W=\left\{\left(\sum_{j=0}^{U-1}z_i^j v_j\right)_{i=1}^T:v_j\in\mathbb R^p\right\}. \qquad (7)
```

Projection onto **any** $U$ blocks gives the full product of their comparator spans. Indeed a polynomial of degree below $U$ vanishing at $U$ distinct numbers is zero, applied coordinate by coordinate. Thus $W$ has dimension $Up$. The primary contraction is exactly projection away from the omitted blocks. This proves the common upper bound, even with no ordinary block retained on every test. The directions describe the normals, with no extra inequalities or solver supplied to the representation. Before primary contraction the same edge has all $T$ blocks and requires $Tp$ directions with no exceptions. Confusing these two questions would change the minimum.

**Mixing the two resources.** On one test with $`\ell_S`$ exceptions and $`q_S`$ quotient dimensions one must have $`\ell_S+q_S\ge UN`$. Indeed the columns are the disjoint union of two independent lists, one basis and the opposite comparator sides. At most $`2q_S`$ columns can vanish. The other surviving nonexceptional columns must fit in rank reduced by $`q_S`$, proving the inequality by subtraction. For a common choice with $`|E|=l`$ and $`\dim W=q`$ this gives $`l+q\ge UN`$. For the sharper statement one may disregard mandatory strict columns and intersect the induced quotient kernel with the ordinary span. They are the only blocks needed for the nullity argument. The probability an ordinary block survives a uniform test is at most $`\theta=(h-2)/(r-2)`$, since at least one nonmandatory group is involved. Average over the tests to obtain

```math
 q+\theta l\ge UN .                                                  \qquad (8)
```

Consequently even with the two resources combined the joint minimum is between $UN$ and $U(N+m-1)$, a relative gap $`O(1/\log m)`$ since $`N\ge\log(m!)`$. The latter follows by strict order separation. For the ordinary variant on all subsets use $`\theta=h(h-1)/(r(r-1))`$. These are exact or asymptotically sharp costs for the stated **normal configurations**. Arbitrary redesign need not preserve those configurations.
