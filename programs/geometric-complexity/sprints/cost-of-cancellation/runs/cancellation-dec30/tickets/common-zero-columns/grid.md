# A test on the columns of a zero rectangle

**Author bound.** Fix the hull $`C_n`$ of singles and distinct unordered pair products of binary words, in dimension $`D=n(n+1)/2`$. Take $`C_n+Q=R`$ for arbitrary nonempty real polytopes. For every tested price $w$ and every distinct sum $`z=p(y)+v`$ of a word point and a point of $Q$, use one common nonnegative factorization

```math
 h_R(w)-w\cdot z=F(w)Z(z),\qquad F(w), Z(z)\ge0,\qquad
 F(w)\in\mathbb R^{1\times b},\quad Z(z)\in\mathbb R^{b\times1}.       \qquad (1)
```

This holds for any positive lift of width $b$ in inequalities, with equations free and possibly unbounded fibers. Pick one preimage per sum, use its inequality slacks for $Z$, and take optimal dual multipliers for each price. The finite optimum is attained. Equalities make no contribution. All results below allow choosing the entire pair and the factorization anew. They also apply to a common table alone with the correct numerical right sides. They use no budget on $Q$.

We write $`F_X(w)`$ for the whole maximizing face on $X$, distinct from the row function $F$. At each boundary row, on every word winning there and every winning translate $v$, all coordinates of $Z$ priced positively by $F$ vanish. We ask about **the same columns on further tests**, including tests on which that particular $v$ loses.

## A rectangular grid of winners

Work on the edge and join of [the one-edge experiment, Sections 1–2](../../reports/2026-12-30-100827-visible-chains.md#2-the-wall-and-its-observable-points) at `afe712a79fcef49b23a46c522943143dcc62852c`. Here are the conventions needed for the proof.

* After the indicated change of binary coordinates the endpoints are $`(1,0,a),(0,1,c)`$. The price $`-st-s\,d_H(z,a)-t\,d_H(z,c)`$ on words $`(s,t,z)`$ exposes the two endpoints together with the base $s=t=0$. The base readings $`\beta=p(z)-s p(a)-t p(c)`$ and height $H=1-s-t$ vanish on the endpoints. Extend quadratic scores on base bits by applying their linear part in moment coordinates to $`\beta`$ and their constant to $H$. Ignore global constants. The same proof works directly on such a join.
* A boundary price retains both endpoints, possibly with additional winners. In the hyperplane of prices tying those endpoints, project $Q$ orthogonally to that hyperplane. Fix one representative in $Q$ of each projected vertex exposed uniquely on the open edge wall near the joining price. Denote this finite list by $V$. Write $`T_w=V\cap F_Q(w)`$ for the trace. Every boundary price in a smaller neighborhood has a winner from $V$. Indeed tilt toward the edge, losing the base by its positive height, then perturb generically in the hyperplane. Take a constant subsequence of projected winners in the limit. The whole fiber ties because the price annihilates the projection kernel.
* Subsequent tests always keep both endpoints. Realize each test by a small positive multiple of a new price, preserving previous strict losses on all vertices of both polytopes. This works for any finite list, with no promise of a uniform radius for unknown real data. The trace of a refinement is a nonempty subset of the original trace.

Suppose a boundary row $w$ or a refinement of it has as its surviving base words a grid with categorical variable $l$ and $f$ independent free bits $x$. The category fixes all the other bits. There are $r+p$ categories, $r$ ordinary categories $i$ and $p$ reference categories $`d_t`$ for $`1\le t\le p`$. Take $`p\ge2`$ and $f=p+q$ with $`r,q\ge1`$. Require that any price on the category, and its product with any one free bit, can be read linearly on these words. Indicators of a one-hot selector work. So do consecutive differences of prefix bits, using height for a constant on the base. All singles and products of free bits are available. In fact only the three pair sums in the proof are needed. Additional free bits can be fixed to zero first.

On this grid write $`Z(l,x,v)=Z(p(y(l,x))+v)`$. For any fixed $v$ the mixed differences are

```math
 Z(l,x',v)-Z(l,x,v)-Z(l',x',v)+Z(l',x,v).                         \qquad (2)
```

A coordinate has all differences zero just when it is a function of $l$ plus a function of $x$ at this $v$, by fixing a reference row and column. Neither function has to be affine. In particular this tests arbitrary separate preprocessing.

## Tying four columns at once

Use $p$ free anchor bits $`U_a`$ and $q$ free item bits $`Y_j`$. Write $`s=\sum_a U_a`$. Independently choose an array $`\lambda\in[p]^{r\times q}`$. In ordinary category $i$ put

```math
 A_i(s)=\sum_j[s-\lambda_{ij}]_+,\qquad
 g_i=\sum_j(s-\lambda_{ij})Y_j-
       \sum_{a=1}^p(A_i(a)-A_i(a-1))U_a-
       M\sum_{a\lt b}(1-U_a)U_b,\qquad M=pq+1 .                    \qquad (3)
```

In a reference category $`d_t`$ use

```math
 g_{d_t}=(s-t)\sum_jY_j
 -M\sum_{a\lt b}(1-U_a)U_b
 -M\sum_{a=1}^p |U_a-\mathbf1\{a\le t\}| .                        \qquad (4)
```

In the two displays the sums on $`a\lt b`$ range over increasing anchor indices. The pair terms are identical across all categories. They are the cross sum between anchors and items and $M$ times the within-anchor sum. All remaining terms are constants or linear terms per category. Thus this is one available quadratic score. The last term of (4) is affine on bits. All categories have maximum zero. Skipping a predecessor in (3) or missing the fixed prefix in (4) costs more than any possible gain. At an ordinary prefix the second sum telescopes, so every item with $`s=\lambda_{ij}`$ is **free**, and all others take their preferred values. At the reference prefix every item is free. These ties differ from the unique item choices of the outer array.

Realize (3)–(4) at price $`w_\lambda`$ after the grid restrictions, scaling the final increment by $`\epsilon_\lambda\gt0`$. For **each** $`\lambda`$ choose any one optimizing $`v_\lambda`$ from the remaining trace. For cell $`(i,j)`$ take the prefix of length $`t=\lambda_{ij}`$. Set the other items at any optimizing choices for $i$. Let $`x^0,x^1`$ differ in just item $j$, with values zero and one there. Form $`u_{\lambda,ij}`$ by (2) at $`(l,l',x',x,v)=(i,d_t,x^1,x^0,v_\lambda)`$. All four columns are winners at $`w_\lambda`$. For **any** other array $`\mu`$, even if its own negative optimizer differs,

```math
 F(w_\mu)u_{\lambda,ij}=\epsilon_\mu(\mu_{ij}-\lambda_{ij}).         \qquad (5)
```

Indeed both the support and the fixed translate cancel. All earlier prices were constant on these words. Under $`\mu`$ the ordinary item increment in the score is $`t-\mu_{ij}`$ and the reference increment is zero. Slack has the opposite sign. This proves (5) without subtracting nonnegative ranks. The value would be zero for every $`\mu`$ on a direct product with only separate column functions. One changed tag already witnesses the error.

## Independent directions and the slots that must be used

Take any nonempty set $`\mathcal L`$ of arrays. Let $W$ span their $`u_{\lambda,ij}`$ in $`\mathbb R^b`$. Let $J$ be the union of their coordinate supports, $`m=|J|`$. Allow all the choices of optimizing translates and other tied items above to depend on the array. Keep the column vector of a given sum fixed. Write $`k=\dim W-rq`$. Then

```math
 |\mathcal L|\le\sum_{j=0}^{k}\binom mj,\qquad
 m\ge\dim W=rq+k.                                                    \qquad (6)
```

For the $rq$ independent vectors at each one array, the image under the linear price readings is the list of moment differences, up to sign. To justify this even for a factorization, evaluate the table at small perturbations of the joining price by each product of an ordinary category indicator with an item bit. Each evaluation on a four-corner difference gives minus the corresponding alternating moment, times the step. A common negative translate cancels and the joining price was constant. Equivalently use all prices in (1). Thus a linear map on $W$ sends these $rq$ vectors to the distinct coordinate units. When using a restricted test list include these readings. No indicator needs to be binary off the grid.

For each $`\lambda`$ take the coordinate functionals on $W$ with indices in $J$ whose row factor at $`w_\lambda`$ is positive. They kill the $rq$ vectors for that array **separately**, since each of the four nonnegative columns vanishes on every such coordinate. A basis from this list has size at most $k$. Its index set determines $`\lambda`$. If two such sets coincide, the whole positive support for $`\mu`$ restricted to $W$ kills all the vectors for $`\lambda`$, contradicting (5) at a changed entry. This proves (6). In particular **each** such basis consists of surviving slots after deleting all positively priced coordinates of the boundary and any preceding refinement. A coordinate deleted there vanishes on the whole grid at every chosen translate.

For the complete family, with $`p,q,r=\Theta(n)`$, (6) gives $`m\ge rq\log_2 p=\Omega(D\log D)`$ regardless of $b$. If $`b=O(D\log D)`$ then $`k=\Omega(D\log D)`$ by the binomial estimate $`\sum_{j\le k}\binom mj\le(\mathrm e m/k)^k`$ for $`1\le k\le m`$. Even restricting to a fraction $`2^{-o(D\log D)}`$ of arrays still gives both orders. In fact most arrays need this order of basis size in the full $W$, by counting the smaller index sets directly. The joint space then has $`\Omega(D\log D)`$ dimensions in the kernel of the entire visible moment map, since the latter has rank at most $D$. This concerns common **column** readings across arrays and does not assign that rank to any one array.

## Availability under intersections of traces

If several boundary rows retain the same grid and their traces have nonempty intersection, take a positive convex combination of the prices. Intersections on both sides are nonempty, so the new winning faces are exactly those intersections by nonnegative additivity of deficits. Use the same further restrictions to the grid if needed. Take all $`v_\lambda`$ in the common trace by the edge argument above. Then $J$ avoids the **union** of the deleted slots. In particular, at least $`rq\log_2 p`$ mixed slots must remain in the common complement. For disjoint traces (6) applies separately. The two costs cannot simply be summed.

The threshold construction is adapted from [the visible chains](../../reports/2026-12-30-100827-visible-chains.md#3-a-face-with-many-independent-chains). The coordinate-basis step is related to [the joint rank argument for signed graphs](../all-continuations/joint.md#2-joint-rank-on-the-secondary-prices) at `276901fd1ba97248bca4a3ee77a43f2ca5226cac`. Here the signed vectors are actual differences of columns in a nonnegative product, with no gate realization or restrictions on preimages. The essential extra test is simultaneous indifference in the reference category and the priced category, leaving only the mixed part visible.
