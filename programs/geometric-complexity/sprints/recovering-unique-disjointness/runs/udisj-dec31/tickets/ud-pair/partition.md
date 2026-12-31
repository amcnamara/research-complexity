# How many directions must cross a partition of the inequalities?

**PAIR · author candidate for [faces](../../../../../../OBLIGATIONS.md).** [Experiment](../../../../SPRINT.md) · [controls](../../../../../../CONTROL.md). Start from any $`C_n+Q=R`$ after redesign. Here $`C_n`$ is the hull of binary singles and distinct pair products in dimension $`D=n(n+1)/2`$. Count $a$ inequalities in a real lift of $Q$ and $b$ in one of $R$. Allow free equations, affine projections and unbounded fibers. All logarithms are binary unless a base is indicated.

**Result.** If both costs are polynomial, each lift must transmit $`\Omega(D)`$ independent directions across *every* partition of its physical inequalities into groups of at most $cD$ inequalities for an absolute $`c\gt0`$. The test uses the same lift throughout. For any polynomial list of such partitions of the two lifts, **one exposed face** witnesses all these charges simultaneously. In particular, with branchwidths defined below,

```math
         a\,w_Q=\Omega(D^2),\qquad b\,w_R=\Omega(D^2).                 \qquad (1)
```

Thus if even one width is $`o(D/\log D)`$ the combined size is $`\omega(D\log D)`$. Width $`O(\sqrt D)`$ on one side suffices for order $`D^{3/2}`$. The widths can be large. There is no unrestricted gain in (1).

## 1. The charge and the finite alternative

For either lift let $L$ be the direction space of the affine hull of its feasible **slack vectors**, one coordinate per original inequality. Its slack set equals its affine hull intersected with the nonnegative orthant. Indeed the image of the equation space under the slack map is affine, and each nonnegative point in that image comes from a feasible point. The affine output factors through the slacks. A vector killed by the slack map in the homogeneous equation space would otherwise give a line in the bounded output. Write $P$ for the linear part of this factored output on $L$.

For a partition $`\mathcal B`$ of the slack labels put

```math
 L_J=L\cap\mathbb R^J,\qquad
 \kappa(L,\mathcal B)=\dim L-\sum_{J\in\mathcal B}\dim L_J,           \qquad (2)
```

where $`\mathbb R^J`$ means vectors supported on $J$. This counts dimensions modulo moves confined to individual groups. The argument below counts the rank of the shared output only once. If $L'$ is the slack direction space of the full preimage of an exposed face, then $`L'=L\cap\mathbb R^I`$ where $I$ contains exactly the labels slack somewhere on that face. At a relative interior point, any such direction is feasible for a short step of either sign, so it preserves optimality. Consequently

```math
 L'\cap\bigoplus_{J\in\mathcal B}L_J
       =\bigoplus_{J\in\mathcal B}L'_J,\qquad
 \kappa(L',\mathcal B)\le\kappa(L,\mathcal B).                       \qquad (3)
```

The equality holds because the restriction to $I$ acts separately on each group. An arbitrary subspace in place of this face restriction need not work.

Take positive integers $g,r$ with $`8\mid r`$. Set

```math
 s=r/8,\quad t=gs,\quad m=4gr=32t,\quad
 H=m^2/32,\quad d=t^2,\qquad 2m+2t\le n .
```

List partitions for either or both lifts. It suffices that each group has $`\dim P L_J\le H`$, automatic for size at most $H$. Allow $M$ groups in total, counting one extra for the zero subspace, with

```math
             M\lt 2^{r/16},\qquad Mt\lt 2^{m/4}.                      \qquad (4)
```

There is a common exposing price, chosen after the lifts and the list. Let $`L'_Q,L'_R`$ denote the two restricted spaces. Every listed positive partition has $`\kappa(L'_R,\mathcal B)\ge d`$. For each integer $`k\ge1`$ write

```math
 p_k=\binom{k+1}2,\qquad f_k=\sum_{i=1}^4\binom ki .
```

For each listed negative partition either

```math
 \kappa(L'_Q,\mathcal B)\ge d-ts(p_k-1),                              \qquad (5)
```

or a refinement projects $`C_n`$ to $`C_k`$ and $Q$ to a point. In this second case one gets **zero residual** and

```math
              b\ge (D-f_k)_++\left\lceil(3/2)^k\right\rceil.           \qquad (6)
```

Here $`x_+=\max(x,0)`$. The same primary price works for all $k$. The refinement can depend on a deficit. In particular one may test $`k=\lceil24\log D\rceil`$ exactly as in the sprint, or just use the first $k$ with $`(3/2)^k\gt b`$. No inequality costs are added over these choices.

## 2. Selecting binary columns in batches

Take two data banks of $m$ bits each. Let $A$ read the $`m\times m`$ matrix of products across them. List the subspaces $`K=AP L_J`$ for all groups, including the extra zero space. Each has dimension at most $H$. We need binary matrices $`U,V\in\{0,1\}^{m\times t}`$ with columns $`u_i,v_j`$ such that all $d$ matrices

```math
                      u_i v_j^\top,\qquad 1\le i,j\le t               \qquad (7)
```

are linearly independent modulo each listed $K$. In addition, the left columns come in $g$ batches of $s$ columns. Different batches must have **disjoint row supports**. This extra requirement will permit many left choices at once.

At the start of a batch enlarge each $K$ by all matrices $`u_i v^\top`$ for earlier columns and arbitrary real $v$, calling the enlarged space $B$. Its dimension is at most $`H+tm=m^2/16`$. For each $B$, fix a set of $`\dim B`$ coordinate readings injective together on $B$, and write $`d_a`$ for the number in row $a$ divided by $m$. Thus $`0\le d_a\le1`$, $`\sum_a d_a\le m/16`$.

Choose $r$ rows without replacement among those unused by earlier batches. Even on the last draw at least $`m/2`$ rows remain available since $`gr=m/4`$. For any one $B$, conditional on earlier draws, the expected next $`2^{d_a}`$ is at most $`1+\mathbb E d_a\le9/8`$ by convexity. For the chosen set $I$,

```math
 \Pr\left[\sum_{a\in I}d_a\ge r/4\right]
 \le (9/8)^r\,2^{-r/4}\le 2^{-r/16}.
```

By (4) one set $I$ works for all the spaces. Fix it before taking the next batch. Each $B$ restricted to matrices **supported** on those rows has dimension at most $`rm/4`$, by injectivity of the readings that remain there.

Choose the $s$ columns of this batch successively within $I$. For each space include the arbitrary right products of the columns chosen so far in this batch as well, giving $`B_i`$ just before choosing column $i$. Its subspace supported on $I$ has dimension at most $`rm/4+sm=3rm/8`$ because the added spaces are themselves supported there. For $u$ supported on $I$ put

```math
                     E_i(u)=\{v:u v^\top\in B_i\}.
```

The span of the $u$ with $`\dim E_i(u)\ge m/2`$ has dimension at most $`3r/4`$. Indeed choose a basis from such $u$. Their spaces of products with their respective $`E_i(u)`$ sum directly by independence in the left factor. An $h$-dimensional subspace contains at most $`2^h`$ binary vectors by independent coordinate readings. Thus $`M2^{3r/4}\lt 2^r`$ leaves a binary column $`u_i`$ outside all exceptional spans. Complete the batches this way.

Choose the right columns successively outside every $`E_i(u_i)+\mathrm{span}\{v_l:l\lt j\}`$, retaining the spaces from just before each left choice. Each dimension is at most $`m/2+t\le3m/4`$, and (4) leaves a binary choice. In a nonzero relation modulo $K$, use the last left index with a nonzero coefficient. The corresponding combination of right columns belongs to $`E_i(u_i)`$, contrary to the exclusion at the last right index used. This proves (7). Randomness was used only to prove existence.

## 3. One face charges every listed partition

Use $t$ selector bits $x$ on the left, in the same batches, and $t$ selector bits $y$ on the right. The desired assignments allow zero or one left bit in each batch independently and exactly one right bit. The data words are $`\xi=Ux`$ and $`\eta=Vy`$. These are binary by the disjoint row supports on the left and the single right choice. For spare bits $z$ take the negative of

```math
 \sum_{\text{batches }B}\sum_{i,j\in B,\ i\lt j}x_i x_j+
 \left(\sum_j y_j-1\right)^2+
 \|\xi-Ux\|_2^2+\|\eta-Vy\|_2^2+\sum_l z_l .
```

In the first sum both indices belong to $B$. Dropping the constant and replacing binary squares by singles gives a valid price. Every summand is nonnegative on every binary word, and the zeros are exactly the desired assignments. Write $S$ for this target face and $W$ for the image of its directions under $A$. The zero matrix and all matrices (7) occur as readings, and all readings are their sums. Hence $`\dim W=d`$ and $`W\cap K=0`$ for each listed space.

Choose a price $w$ exposing $S$ generically within its normal cone. The strict exclusions of all other vertices hold on a relatively open set in $`\mathrm{span}(S-S)^\perp`$. Avoid the finitely many proper tie hyperplanes there for vertex pairs of $Q$ whose difference is outside $`\mathrm{span}(S-S)`$. Writing $`Q_w,R_w`$ for the resulting exposed faces gives

```math
 R_w=S+Q_w,\qquad AP_Q L'_Q\subseteq W,\qquad AP_R L'_R=W.           \qquad (8)
```

Indeed all differences on $`Q_w`$ are target face directions, and the sum contains a translate of $S$. In either lift every $`AP L'_J`$ lies in $`W\cap K`$, hence vanishes. Thus $`\dim AP L'\le\kappa(L',\mathcal B)`$ for **each** listed partition. This proves the positive claim. Write $`h=d-\dim AP_Q L'_Q`$ for the negative deficit.

## 4. Turning the deficit into one exact table

Identify $W$ linearly with $`\mathbb R^{t\times t}`$ by mapping (7) to its matrix units. The reading of a target assignment becomes $`xy^\top`$. The annihilator of the negative direction image has dimension $h$. Choose $h$ coordinate positions on which this space of forms reads bijectively, and take the basis of forms with identity coefficients on those positions. These are the pivots. Each form composed with the identification and $A$ is constant on $`Q_w`$. Extend the identification linearly off $W$ if needed.

If (5) fails then $`h\gt ts(p_k-1)`$. Some right column $j$ has more than $`s(p_k-1)`$ pivots, necessarily in at least $`p_k`$ distinct left batches. Keep one such pivot from each of $`p_k`$ batches. Fix $`y=e_j`$ and all unselected left bits to zero. The selected $`p_k`$ bits are now completely free. Their matrix has zeros away from the selected pivots, so the associated forms read these bits exactly, regardless of their coefficients on nonpivots.

Reserve $k$ bits as inputs. On the rest impose the individual unordered pair products. For bits $u,v,z$ the penalty

```math
                       uv-2uz-2vz+3z
```

is $uv$ at $z=0$ and is $`3-2u-2v+uv`$ at $z=1$. It is nonnegative and vanishes exactly at $`z=uv`$. Use the original selector bits in this penalty. All fixings and penalties therefore give a quadratic refinement retaining exactly the desired $`2^k`$ words. Take a sufficiently small positive perturbation of $w$ realizing this refinement. By finiteness it keeps only old winners of $Q$. The refined target face $`S_*`$ maps to the entire $`C_k`$ by the selected forms. The same map on the refined negative face gives one point $q$. The positive face maps to $`C_k+q`$.

One may also choose this final price generic within the cone exposing $`S_*`$, close enough to retain all strict exclusions, in particular the exclusion of every negative vertex outside $`Q_w`$. As in (8), the positive face now has dimension $`\dim S_*\le f_k`$. Each binary label on $`S_*`$ is a polynomial of degree at most two in the $k$ inputs by the linear data equations. All displayed products have degree at most four, and one can multilinearize on binary words. The nonconstant monomials give the dimension bound.

At least $`(D-f_k)_+`$ positive inequalities are tight throughout the final lifted face. The unrestricted positive image has dimension $D$ because the zero, singleton and two-bit words affinely span and adding $Q$ preserves full dimension. A decrease of image dimension by $l$ requires a decrease of at least $l$ in the slack direction dimension. By the coordinate restriction in (3) each tight coordinate costs at most one dimension. Convert these tight inequalities to free equations. The remaining inequalities lift the translated $`C_k`$, proving (6) by [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3).

For the sprint certificate take one preimage of each $`p(1_B)+q`$ on that final lift, common across all rows. At a nonempty row $I$ use unit singles in $I$ and minus two on its internal pairs. The score on every binary word is $`2l-l^2`$ for intersection size $l$, with maximum one at a singleton hit. Simultaneous tightening contains all the chosen points and stays inside their convex hull because the projected body was exactly that hull. Thus $`\lambda_I=1`$, $`\delta_I=0`$, all subset columns work and there is just one row group. The stronger cost (6) uses the entire recovered polytope.

## 5. From physical groups to a width product

For a subset $J$ use the cut value $`\kappa(L,\{J,J^c\})`$. The branchwidth $w$ used in (1) minimizes the largest such value over trees with one leaf per inequality and all internal degrees three, using zero for at most one label. This convention has no added one.

If deleting tree edges partitions the leaves into components, (2) is at most the sum of the deleted cut values. Indeed, when a current set of leaves $I$ splits, the increment is precisely the cut value inside $`L_I`$. Apply (3) to the coordinate restriction to $I$. Thus the sum counts each tree edge used just once.

For a lift of size $N$ choose a minimizing tree. Root at a subdivided edge and detach a deepest remaining subtree with more than $`H/2`$ leaves whenever the whole remainder exceeds $H$. Its two children each have at most $`H/2`$ leaves. Thus each detached part has at most $H$ leaves, and at most $`2N/H`$ cuts suffice. The case $`N\le H`$ needs no cut. Under (4) for these partitions, (3) and (5) give

```math
 b\,w_R\ge Hd/2,\qquad
 a\,w_Q\ge H[d-ts(p_k-1)]/2\quad\text{if (6) fails}.                  \qquad (9)
```

For any given order, partition instead by cutting the interior prefix positions in a single residue class modulo $H$. Each part has at most $H$ labels. Use the class minimizing the sum of cut values. The argument with successive splits gives the same bounds as (9) for the **sum of all prefix cut values**, with the factors $`1/2`$ removed. One can choose the orders and trees before the common price.

For polynomial list length and costs one explicit scaling is to take $r$ the next multiple of eight above $`(\log n)^2`$ and $`g=\lfloor n/(9r)\rfloor`$. Then $`2m+2t\le n`$, $`H,d=\Theta(D)`$, and (4) holds eventually. With $`k=\lfloor\log_{3/2} b\rfloor+1`$, (6) fails, while $`ts(p_k-1)/d=(p_k-1)/g=o(1)`$. This proves (1). Taking $r$ a sufficiently large constant times $`\log n`$, rounded up to a multiple of eight for a fixed polynomial list budget, improves the error $`ts(p_k-1)`$ to $`O(n\log n\log^2(b+1))`$.

## 6. Adverse controls and interpretation

* If $Q$ is a point, its projected rank in (8) is zero. For a linear image of a product of segments group the two inequalities of each interval. The slack direction space is the direct sum of the within-interval spaces, so (2) is zero. This works with *arbitrary* pair readings, scales and a polynomial number of segments, including a different lift of $R$ after redesign. It suffices to test one product presentation of $Q$. The earlier [edge argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/image.md) at `37233857fb2b6042156a4a0c83043bba41fc68e9` already gives stronger rates for this product case.
* A box has a common corner with high singles and low pairs. In the [moving cube](../../../../../../CONTROL.md#why-this-cannot-settle-the-problem) the segment prices are $`(n+1)1_{i\in I}-|I|`$, all strict and giving different corner optima for all nonempty rows because the generating matrix is invertible. Its cost is still at most $2n$. Pin the last bit to one in the columns and move the unit coefficients to its pairs with $I$. With that bit absent the score is $`-l(l-1)\le0`$, so the true support stays one. There is no negative motion on pairs. In an explicitly separate added product on both sides, use the same extra lifted point for all columns. Tightening fixes every extra slack to its value there, hence fixes the extra output by boundedness even after arbitrary scaling. A coupled lift need not admit this deletion.
* The [reviewed triangular construction](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` sends $G$ physical signed binary maxima to two lifts each costing at most $`2(G+1)`$. For polynomial $G$ this gives $`(G+1)w_Q,(G+1)w_R=\Omega(D^2)`$ separately on those lifts. The width here measures the slack space of a lift. There is no general upper bound here on either width strong enough to improve the unrestricted scalar estimate.

The two-bank selection builds on the [reviewed simplex test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-cut-sum/review.md) at `10f5582a179c2b292fb90ee959cf2af95eaf2d3c`. A simplex alone can have constant negative term at low positive cost. Disjoint row supports make the extra left selections feasible, so missing mixed directions now yield a hard refinement. The product penalty also occurs in [visible chains, Section 4](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `afe712a79fcef49b23a46c522943143dcc62852c`. Compare the [coupling test on one edge](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/coupling.md) at `37233857fb2b6042156a4a0c83043bba41fc68e9` and [branchwidth on mixed residuals](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-common-kernel/cuts.md) at `49c543c44a8120a5da08536e1d889774b9c67c14`. Here the charge uses the actual affine slack spaces of the two lifts on a common face without an affine section assumption. This is a hand argument. Independent review and priority remain open.
