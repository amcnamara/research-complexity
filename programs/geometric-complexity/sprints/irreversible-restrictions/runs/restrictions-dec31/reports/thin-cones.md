# The least reconstruction energy can be arbitrarily large on actual lift faces

**Supervisor test of [faces](../../../../../OBLIGATIONS.md) and [the grouped energy bound](normal-cost.md). Both rates remain Open.** The previous circuit example at `0557fe7a7b2b1f96a39cf87c217b17442ce485f7` forced large *actual* coefficients on one patch. Here the positive lift uses its own irredundant facets in the original space. Even the **best** alternative coefficients on the tight rows can fail. The examples concern supplied pairs. Neither is required to minimize the sum of lift sizes.

Use the [sprint model](../../../SPRINT.md) and the register, signs and mixed extraction $X$ of [the first test](normal-cost.md#one-register-and-one-child). Write $`D=D_m`$. For every sufficiently large $m$ and every finite threshold $`B\gt0`$ the following are possible, using two different common summands.

| Scope of one supplied pair at that size | Failure of the bound $`\mathcal E\le B`$ |
| --- | --- |
| Every sign, **every generic price** in its register cone | All reconstructions using singleton groups |
| Every sign, **a relatively open patch** of its register cone | All reconstructions allowing groups of up to $`r-1`$ rows. The added body has a lift with $`O(D)`$ inequalities. |

Each pair is $`(Q,R)`$ with $`R=C_m+Q`$. Use a specified presentation for $Q$ and the full facet description for $R$. The dictionary uses the rows of $R$ tight throughout the exposed face, exactly as in (6) of the earlier test. There are no hidden coordinates on this side, so the linear right inverse there is unique. Row scalings do not affect the spans. The obstruction holds even if we can group and choose arbitrary matrix summands *after* seeing both the sign and the price.

## Which directions a tight row can have

Let $`x,y`$ have $`p,r`$ bits, let $z$ encode $U$ on $`k=\lceil2\log_2(m+1)\rceil`$ bits and set

```math
 L=p+a^\top x-U,\qquad q_a=-L^2,\qquad
 H_a(b)=L b^\top y/\sqrt p,\qquad J_a b=a b^\top/\sqrt p .
```

Here $`a\in\{-1,1\}^p`$. Reduce squares and drop constants. The maximizing face $`F_a`$ at $`q_a`$ has one completion $`U=p+a^\top x`$ per retained word. Its normal span $`E_a`$ consists of all scores constant there, since small perturbations of $`q_a`$ in those directions preserve the strict gaps to all outside words.

For $`w\in E_a`$ we have $`Xw\in J_a(\mathbb R^r)`$. Indeed the $y$-pair coefficients vanish by varying $y$ freely. Each coefficient of a single $`y_j`$ has the form $`c+d^\top x+e^\top z`$ and vanishes on completions. Thus $`d^\top x`$ depends only on $`a^\top x`$. Flip the negatively signed bits. The latter sum becomes Hamming weight up to translation, and testing the singleton words makes all the transformed coefficients equal. Hence $d$ is proportional to $a$. Conversely $`X H_a=J_a`$. Use the **same** visible map for all signs,

```math
 \rho(w)=\sqrt p\,(Xw)_{1,:}^{\,\top},\qquad Xw=J_a(a_1\rho(w))\quad(w\in E_a).
```

In particular $`\rho`$ maps $`E_a`$ onto $`\mathbb R^r`$. For a price in the relative interior of the register cone, its positive face is $`F_a+F_Q`$. The normal cone of that sum face equals the intersection of the two normal cones. This follows by fixing one summand at a time in the supporting inequality. Consequently every tight facet normal of $R$ belongs to $`E_a`$. Their mixed blocks span the required space on each of our open patches, since the intersection has relative interior in $`E_a`$.

Let $t$ be their number. Suppose there is a unit $`u\in\mathbb R^r`$ such that for every allowed group and every vector $v$ in the span of its $`\rho`$ images,

```math
                    |u^\top v|\le\eta\lVert v\rVert_2 .                    \qquad (8)
```

In any reconstruction $`\sum_j Z_j=J_a`$, the vector $`Z_j u`$ lies in the mixed span of its group. The numbers $`c_j=\langle J_a u,Z_j u\rangle`$ sum to one and have $`c_j^2\le\eta^2\lVert Z_j\rVert_F^2`$ by (8) and isometry. Thus

```math
               1\le t\,\eta^2\mathcal E,\qquad
               \mathcal E=\sum_j\lVert Z_j\rVert_F^2 .                    \qquad (9)
```

This counts at most $t$ groups in one partition. [ThinCone.lean](ThinCone.lean) proves this scalar estimate with the actual number of groups, allowing arbitrary signed contributions.

## All generic prices with single rows

Take a regular polygon with $`N\ge 4`$ sides and embed it by the transpose of the first two coordinates of $`\rho`$ to form $Q$. For generic $w$ in the cone, that two-dimensional price is nonzero and lies strictly inside a vertex sector, by surjectivity. Every tight normal of $R$ projects into the same closed sector, of angle $`2\pi/N`$. Use a unit vector $u$ in this plane perpendicular to its bisector. Then (8) holds for each singleton span with $`\eta=\pi/N`$, even for a zero projection.

The intersection defining the positive normal cone uses at most $`2^m`$ inequalities for outside words, the equations for $`F_a`$ and two sector inequalities. Its extreme rays are the tight facet normals up to positive multiples. Indeed the cone is generated by those normals by finite polyhedral duality, and each is indispensable by moving on its facet to a point strict on all other facets. Every ray is specified by an active subset within the equation space. Hence $`t\le 2^{2^m+2}`$ independently of $N$. Taking $N$ large proves the first assertion. This uses an expensive polygon. Two vectors in a narrow sector can already span the whole plane.

## Large groups on one patch per sign

We now arrange that the tight rows project along very few prescribed lines. For $`i=1,\ldots,r`$ use the independent vectors

```math
 b_i=(1,i,\ldots,i^{r-2},\epsilon i^{r-1})^\top,\qquad
 K=\mathrm{conv}(0,b_1,\ldots,b_r),\quad 0\lt\epsilon\le1 .
```

Independence follows by polynomial interpolation at distinct integers. For any subset $I$ of at most $`r-1`$ indices use the monic polynomial
$`t^{r-1-|I|}\prod_{i\in I}(t-i)`$. At its roots in $I$ it expresses the last coordinate of each $`b_i`$ as $`\epsilon`$ times a fixed linear combination of the first $`r-1`$ coordinates. This holds throughout their span. Thus (8) holds with $u$ the last coordinate vector and $`\eta=\epsilon C_r`$, where $`C_r`$ bounds the norms of the lower coefficient vectors over all subsets. It is enough to have every tight $`\rho`$ image on one of these lines or zero.

### A single collection of cuts for all signs

Split $w$ into $`w_0`$ with no $y$ and $`w_1`$ containing $y$. The vanishing conditions above split $`E_a`$ as a direct sum on these two parts. Write $`s(w)`$ for the coefficient of the low register bit alone divided by $`2p-1`$. Thus $`s(q_a)=1`$. In the second part let $T$ first drop the mixed $`x,y`$ coefficients and then quotient by the $r$ directions $`(p-U)y_j`$, using fixed linear coordinates on the quotient. We have $`T H_a=0`$. On the subspace of second parts in $`E_a`$ with $`\rho=0`$, $T$ is injective. The mixed coefficients there vanish and no nonzero combination of $`(p-U)y_j`$ vanishes on every completion, as a singleton $x$ already witnesses.

Choose positive small $`\gamma,\delta`$. Use the following central hyperplanes in the whole price space.

* Use $`s=0`$. For each coordinate of $`w_0`$ and each value $v$ it takes in **any** $`q_a`$, use the two planes $`(w_0)_i=(v\pm\gamma)s`$. Each coordinate has at most four possible values by expanding the square.
* For each coordinate of $`T w_1`$ use $`(T w_1)_i=\pm\gamma s`$.
* Use the $`r+1`$ facet planes specifying $`\rho(w)\in\delta s K`$ for $`s\gt0`$, homogenized in $s$.

Use as $Q$ the sum of the segments from zero to one defining normal vector per plane. Its support is the sum of the positive parts of those forms. This is a projection of a box with two inequalities per segment. A strict sign chamber gives a vertex whose normal cone is exactly the closed chamber, by termwise maximization. There are $`O(D)`$ segments.

### Why intersection produces the required lines

For each sign take the chamber with $`s\gt0`$, the small box around $`q_a`$ in $`w_0/s`$, the small box around zero in $`T w_1/s`$ and the interior of $`\delta K`$ in $`\rho(w)/s`$. Make $`\gamma`$ less than half the minimum positive spacing of the finitely many coordinate values. The planes for other values then do not cut this box. On $`E_a`$ in the slice $`s=1`$ its closure is a **product** in the coordinates

```math
                 (w_0,\ v=w_1-H_a(a_1\rho(w)),\ \rho(w)).
```

Indeed $v$ lies in the kernel of $`\rho`$ in the second part, and $`T v=T w_1`$. The first factor is the box intersected with the first subspace and $`s=1`$. The second is the inverse image of its box on that kernel, bounded by injectivity. The third is exactly $`\delta K`$. These factors have relative interiors with all cuts strict. For the first two take the center, and for the third an interior simplex point. At $`s=0`$ the same weak conditions in $`E_a`$ force $`w=0`$.

For sufficiently small $`\gamma,\delta`$ the entire product lies in the relative interior of the normal cone of $`F_a`$. Its only limit as both shrink is $`q_a`$, uniformly over the finitely many signs at fixed size, since the $`b_i`$ are bounded independently of $`\epsilon`$. Thus intersecting with the register normal cone adds no cuts in this slice. Each extreme ray of the intersection goes through a product vertex, whose last component is either zero or $`\delta b_i`$. This proves the line assertion for all tight facets on that patch. With $`L_0=O(D)`$ planes the slice has at most $`2^{L_0}`$ vertices by the active subset bound. Choose $`\epsilon`$ small enough that $`2^{L_0}\epsilon^2 C_r^2 B\lt1`$. Now (9) proves the second assertion.

## Cost and first missing implication

With $`L_0`$ segments the second presentation costs $`M=2L_0+\#\mathrm{facets}(R)`$. In the first use $N$ polygon inequalities in place of $`2L_0`$. On either patch expose both sides, impose the face equations, and convert the $t$ tight positive rows to equations. The negative face is a vertex and can be replaced by its translation for free. After deleting the register coordinates the positive face is a translate of the full $`C_{m-k}`$. This is one legal child for all prices at cost at most $`\#\mathrm{facets}(R)-t`$. No loss on another patch enters. Discarding the entire common addition and using the $`2^{m-k}`$ nonnegative barycentric coordinates with sum one also suffices.

These costs do not force (2) against $`V(m)`$. The facet presentation may have huge excess, and large energy alone gives no upper bound on actual deletions. The grouped case leaves other prices available. A uniform energy bound for *every* supplied presentation fails in the scopes stated above. The outstanding quantitative question is whether some choice of patch and grouped reconstruction at **true minimum** pairs meets the bounded energy condition of (7), or whether failure produces a different paid child. The test alone has no route past the dimension scale for arbitrarily high degrees. Neither a lower bound for $G$ nor any class conclusion follows.

This test uses visible facet normals of actual sums. Compare the [matrix-only test](../tickets/ir-recurse/subspaces.md) at `84256cd220b5ec5739d76f49bfd178853459c594` and the [common polygon](../tickets/ir-lift/polygon.md) at `2035b9d1f87a42f7e0cd528a14b1859aa711c06d`, which protects the size of two fixed bodies. Here the polygon controls the angle of tight directions. No stability transfer or priority claim is being made. The geometric proofs are by hand and await independent review.

```sh
f=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports/ThinCone.lean
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f")
```
