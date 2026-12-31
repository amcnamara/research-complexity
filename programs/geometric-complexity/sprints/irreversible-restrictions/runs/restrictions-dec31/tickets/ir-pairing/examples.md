# Two minima and a test for complete rigidity

The [table operation](../ir-contraction/reweight.md#one-common-table-one-count) at `71f485bfa4c307030fe8b4e699ac855a0fdf1631` can erase inequalities on both sides with no further signed saving. It can also give a cheaper circuit by matching **different** gate labels across sides. These tests use the actual binary singles and pair products with one label fixed to zero. Each uses one parent graph and one child at all prices. The alternative tests are separate.

## Why the starting graphs are minima

We have $`G(1)=1`$, $`G(2)=3`$, $`G(3)=7`$. For these small sizes the upper bounds are the binary comparison trees on the words. For the first two lower bounds use full affine dimension $`D_n`$ and the raw gap rows in [equation (1)](rigidity.md#price-one-actual-child). A direction killed by all raw gap rows makes the output linear on its line. A full-dimensional support has positive width on every nonzero direction. Thus at least $`D_n`$ gates are needed. Full dimension follows by evaluating an affine relation at zero, the singletons and the pairs.

For three labels, use the pivot argument in [the matching control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/triangular-matching/charge.md#actual-lower-bound-in-physical-units) at `fdf7bc310a189c7c4b1ebb665b0c015f4115b6a0`. With just six maxima the matrix of raw gap rows would be invertible. Any desired gaps can then be prescribed by solving for the raw terms after subtracting the earlier hinges. For each $i$ choose its gap zero and all others strictly of prescribed signs. Vary just the raw term of gate $i$, fixing the other raw terms. The jump of the slope of the output is the backward width at $i$ with constants equal to the output coefficients and later endpoints chosen by those signs. Convexity makes it nonnegative. Thus every binary suffix has nonnegative width. By backward induction the intervals extend over every feasible suffix, since an affine function of the suffix takes its extrema at binary endpoint choices. Elimination gives the support as the image of these six intervals plus a translation. The map is invertible, so the hull would have at most twelve facets.

But the eight words have just one affine dependence up to scaling, equality of the sums of even and odd words in the displayed coordinates. Indeed each coordinate occurs equally often on each side and dimension is six. Omit one word of each parity. The remaining six are affinely independent. A nonzero affine equation vanishing there takes equal nonzero values on the omitted pair, by the dependence. This gives sixteen distinct facets, a contradiction. All arguments apply after the all-space bias limit, so unrestricted redesign cannot improve the three stated minima.

## Six lost inequalities and no additional maximum saved

Take $`h_2=\max(0,x,y,x+y+w_{12})`$ with single prices $x,y$. Compare $0$ with $x$, and the result successively with $y$ and $`x+y+w_{12}`$. Expose by $y=-1$ with other prices zero, keeping the first label. The last two gates are strict, leaving $`r_1=[x]_+`$, already minimum.

Use the [reviewed single last cap](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` on this full child. Append $`r_2=[r_1]_+`$. This is one extra row of the recurrence. The physical child can bypass it. Take $`0\le t_2\le c`$ with $c=1,2$, $`0\le t_1\le1+t_2`$, and project to $`t_1`$. At prices $`-1,1`$ choose respectively the lift points $`(0,0),(1+c,c)`$. The first choice uses a persistent tie at the cap. The projected bodies are the intervals $`[0,1+c]`$. In the two by two tables the only nonzero products are as follows.

| Row label | Price | Marked column | Contribution |
|---|---|---|---|
| First lower | $-1$ | Right | $`1+c`$ |
| First upper | $1$ | Left | $1$ |
| Last upper | $1$ | Left | $c$ |

For respective desired lengths $`L=0,1`$, weight the first lower by $`L/(1+c)`$, the last upper by $`L/c`$ and all other rows by zero. Both tables lose two on both off-diagonal entries, a common affine slack change. Eight inequality labels become two. One of the four terms per side was already zero. The two new bodies are a point and the unit interval. Their support difference is $`[x]_+`$.

**No** strictly positive common triangular system with shared linear projection and arbitrary translations realizes these new bodies. Strict widths give full dimension upstairs on each side. The two image dimensions are therefore the same rank. Here they differ. Yet the two remaining multiplier functions are $`[-x]_+`$ and $`[x]_+`$, a single complementary pair in [the signed rule](pairing.md#pair-the-multiplier-columns). The size is exactly one. Starting at three, we saved two by exposure and zero further. Counting the appended hinge as work that had already been paid by the minimum would be an error.

## Two vanished lower endpoints can require one new interval

On a second minimum graph for the same target and same exposure, take

```math
 r_1=[x]_+,\qquad r_2=[-x-w_{12}]_+,\qquad
 r_3=[x+y+w_{12}+r_2-r_1]_+,\qquad h_2=r_1+r_3 .
```

Only the last gate is strict. The actual child prices give $`r_1=[x]_+`$ and $`r_2=[-x]_+`$. Use (2) of [the triangular rule](rigidity.md) with parent constants $`(4,1,2)`$ and $`(5,1,3)`$. Earlier widths are $`b_1^\epsilon-t_3`$ and $`1+t_3`$. The strict choice fixes $`t_3=0`$ in both, so the remaining intervals have lengths $A$ and one, $A=4,5$, with projection $`t_1-t_2`$. At the two ordered endpoints of $`[-1,A]`$ the first upper contributes $A$ at price one in the left column and the second upper contributes one at price minus one in the right column.

Set both lower weights to zero on both sides. Weight the first upper by $`L/A`$ and the second upper by $L$. For $`L=1,2`$ respectively the new intervals $`[0,L]`$ subtract four from both off-diagonal entries on each side. This meets the simultaneous test. At the marked columns all reweighted lower slacks are zero. Fixing both old coordinates at their lower endpoints would give a constant. Instead use the two upper multipliers as opposite ends of **one** interval, with the first as upper and the second as lower. Its length is $L$. The child uses one maximum. The projected columns of the old pair were dependent. Here the strong equations (3) of the independent-hinge case do not follow from the table identity.

### A failed extension off the marked endpoints

Use these last two new tables. Try to rebuild each with a second interval. Mark $`t_2=0`$ at both endpoints, $`t_1=0,L`$ respectively, and take zero multipliers for both slots of coordinate two. Project to $`t_1`$. The marked slack products still fit. Both of these proposed systems satisfy the marked width equations (10) of [the test](pairing.md#compute-the-missing-equations-from-the-marked-coordinates).

```math
 0\le t_2\le L,\qquad 0\le t_1\le L+\eta t_2,\qquad \eta\in\{1,-3\}.
```

For $`\eta=1`$ all widths are positive, yet the unmarked corner reaches $`2L`$, exposing a new right endpoint. The actual support difference is twice the required value at price one. The second gap discrepancy (8) is $`-[x]_+`$. For $`\eta=-3`$ the suffix $`t_2=L`$ does not even extend. Centered lower coordinates span only the first axis. The marked primal equations alone certify neither the proposed recurrence nor feasibility of unlisted endpoints.

## Six tied gates become three with no index lost on both sides

Use a minimum parent for $`h_3`$. Put $`x=w_1,\ y=w_2,\ z=w_1+w_2+w_{12}`$. This is an invertible coordinate change for the three child prices. For words with last bit zero, take the chain

```math
 a=[x]_+,\qquad b=[y-a]_+,\qquad c=[z-a-b]_+,\qquad F=a+b+c .
```

It compares the four word scores in order. For the other four words put $`x'=x+w_{13}`$, $`y'=y+w_{23}`$, $`z'=z+w_{13}+w_{23}`$. Reverse the first comparison's orientation and retain its raw bypass,

```math
 d=[-x']_+,\quad e=[y'-x'-d]_+,\quad g=[z'-x'-d-e]_+,\quad
 H=x'+d+e+g .
```

The output $`F+[w_3+H-F]_+`$ is exact and costs seven. At $`w_3=-1`$ with all other coordinates zero, the seventh gate is strictly off. Keep the ordinary projection onto the first two singles and their pair. All six earlier gates tie and the two chains receive the same child prices. Keep all six in the starting count for the table test. Dropping the second chain as dead work would already reach three, so this is **one** way to earn that saving.

For a triple $B$ let $`T(B)`$ have widths $`B_i-\sum_{j\gt i}t_j`$. Set $`A=(8,6,4)`$, $`B=(9,7,5)`$. Use parent minus constants $`(A,B,2)`$ and plus constants $`(B,B,3)`$ in (2). At a seventh coordinate $u$ the first chain subtracts $u$ from each of its constants and the second adds $u$ to each of its constants. These have positive last entries and successive drops at least two, so all widths are positive on all feasible suffixes. The actual exposure fixes $u=0$.

The first chain projects by the identity. The second projects $t$ to $`(-t_1-t_2-t_3,t_2,t_3)`$, so its image is $`T(B)-B_1 e_1`$ by reflecting the first interval. The starting child images are

```math
 Y=T(A)+T(B)-B_1 e_1,\qquad X=T(B)+T(B)-B_1 e_1 .
```

All triples have the same binary masks after that reflection. The facet normals are the negative unit vectors and the three tail sums of unit vectors. For the identity chain these are exactly the lower and upper unit multiplier tests. The reflected chain swaps the two tests at coordinate one. For each marked vertex the corresponding multiplier products on the positive first chain are thus the same as those on the negative second chain up to the slot swap.

Erase every positive first-chain term and every negative second-chain term. Retain the other weights at one. The common subtraction is the slack matrix of $`T(B)`$. Of 24 inequality labels 12 remain. No index lost its rows in both systems. The two remaining systems appear to use disjoint operations. Reflect the second chain back, using the common translation $`-B_1 e_1`$ on the images $`T(A),T(B)`$. The lower slack coordinates now span three dimensions by differences, and (10) holds for the common tail coefficients and identity map. The [pairing rule](pairing.md) requires no discrepancy repair. The exact signed cost is three maxima, giving net loss $`1+3=4`$ against the minimum seven. Counting only the intersection of erased old gate labels misses this reassembly. The argument makes no claim that this recoupling beats the best other redesign.

## A sufficient test for zero kernel even with independent weights

In the [normalized presentation of (5)](rigidity.md#rigidity), suppose terminal $j$ has some predecessor with nonzero coefficient and can switch alone between two marked masks. Take the largest $i$ with $`a_{ij}\ne0`$. For $`h\gt i`$ other than $j$, the recursion for $`t_h`$ cannot use $`t_j`$ even indirectly. The last edge of such a path would enter $j$ from a predecessor larger than $i$. Thus these marked coordinates are unchanged between the masks. In (3) at $i$ subtract the two column equations. Write $`d^\epsilon`$ for its weight change on the common bit. The width changes by $`a_{ij}b_j^\epsilon`$ when bit $j$ goes from zero to one. The right hand side changes by $`a_{ij}\delta_j`$, so

```math
 d^- b_j^- = d^+ b_j^+ = \delta_j,\qquad
 d^- U_i^-(x)=d^+ U_i^+(x)
```

at one of the marked columns $x$. The second identity follows from the common shifts in (3) by descending induction. For generic strict padding,

```math
 b_j^+ U_i^-(x) \ne b_j^- U_i^+(x).
```

The coefficient of $`b_i`$ in the difference is $`c_j\ne0`$, since $j$ is terminal. Avoid these finitely many further equalities. Hence $`\delta_j=0`$. If this holds for every terminal, the whole kernel is zero by the injectivity in (5). This applies to the reassembled simplex chain. In fact there the two triples above already give unequal ratios at the all-lower column for the last gate and its last predecessor.

## Checks

[checks.py](checks.py) uses rational arithmetic. At normals stacked as $`(-I,H)`$ with $H$ the matrix of tail sums, a common change is affine precisely when its upper block plus $H$ times its lower block has identical columns. The script imposes equality across sides as well and computes the two kernel dimensions, first with independent weights and then with endpoint weights synchronized across sides.

| Table | Before | Reassembled |
|---|---|---|
| Opposite line hinges | $`(5,1)`$ | $`(1,0)`$ |
| Two simplex chains | $`(9,1)`$ | $`(0,0)`$ |

It checks the listed changes, reflected corner map, ranks and unmarked failures. [Terminal.lean](Terminal.lean) checks `zeroShift`, the algebraic conclusion for unequal ratios. The minimum arguments, all-price identities and sufficient test above are hand proofs.
