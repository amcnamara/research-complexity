# The cost of keeping the minimum over legal splits

**Author theorem.** Use [the original observations and (1)–(6)](splits.md). The rule that takes the minimum over legal splits can cost the full **ordinary** width. This holds even for the cheapest positive lift with those values alone. It need not show a split or contain any designated column. Two segments suffice for the adverse change to the input, one added on both sides of each local comparison.

## Quantifiers and cost

Let $m(t,p,q)$ be the minimum common nonnegative width of the ordinary one-selector table (2) on the full fractional box, with all $i,S,J$ and **zero addition**. Suppress the fixed contrast in the notation. Take even $p$, $a=p/2\ge4$, $q\ge8$. Put

```math
 m_0=m\big(\lceil t/2\rceil,a-2,\lfloor q/4\rfloor-1\big),
 \qquad m=m(t,p,q).                                                   \qquad (7)
```

Start with **any** two local witnesses on the full boxes, in particular ones of minimum width $`r_1,r_2`$. One can append two inequalities to each positive lift, preserving the local tests with the enlarged additions, so that both statements hold.

* No matter how the two pairs are then translated and positively rescaled separately, the unconstrained minimum for the additions is strictly below the legal minimum at some visible price. In particular the criterion for $G=E$ fails.
* Any one real polyhedron with affine output having support equal to the resulting legal minimum $`H_*`$ on the visible tests needs at least $`m_0`$ inequalities. This allows arbitrary changes to the lift, the addition, the readout and all values off the tests. Even a finite list of visible prices suffices.

Translation and rescaling mean applying $`z\mapsto\alpha_s z+v_s`$ to each of the two polytopes on side $s$, using $`\alpha_s\gt0`$. We test the heights for **every** such choice. When both scales are at least one, containment for the original centered words is automatic by convexity. Smaller scales need not preserve containment, and the lower bound on the heights alone still applies. A common further enlargement makes both scales at least one without changing lift size.

For balanced sizes the worst cost of these heights for supplied local widths at most $`r_s+2`$ with $`r_s`$ optimal is $\Theta(m)$, as proved below. This is an obstruction to a transfer preserving the minimum. Deleting the segments or choosing other local supports remains allowed in the original question.

## A cheap perturbation and a choice after all translations

Write $`d_j=j/q`$ with labels $1,\ldots,q$. In each half reserve a left label $`a_s^+`$ and mark its edge to right label $1$. Let $`U_s=X_{a_s^+,1}`$. Include in both local polytopes on side $s$ a Minkowski summand with support

```math
 M\left|K_0(U_s-\lambda)+\sum_{i,j} d_j R^s_{ij}\right|,
 \qquad K_0=16tpq/\delta .                                            \qquad (8)
```

This is a segment with two inequalities for any $M\gt0$. Its product lift with sum output gives all translated columns by one fixed decomposition per sum. The old local additions before (8) are denoted by $`Q_s^0`$. We will choose $M$ sufficiently large at fixed size, **before** the translations and scales.

For $\sigma=\pm1$ fix the two marked weights at $1-\sigma\delta/2$ and $1+\sigma\delta/2$ respectively. The signs in (8) are then $-\sigma,\sigma$ on every legal split, with slack even if the marked weights vary by less than $\delta/8$. Indeed the right term is at most $tpq(1+\delta)$. This is a mixed change of the original weights. No additional price is supplied.

Normalize the sum of the new local supports by $`M(\alpha_1+\alpha_2)`$. On either region it has the form

```math
 A_\sigma(w)+\sum_{i,j}\gamma_{ij}^\sigma R^2_{ij}+e(u),
 \qquad \gamma_{ij}^\sigma=c_{ij}+\sigma d_j,\qquad
 |e(u)|\le C_0/M .                                                    \qquad (9)
```

To see this substitute $`R^1=R-R^2`$. All linear terms except those involving $`R^2`$ go into a visible affine function $`A_\sigma`$. The matrix $c$ comes from the translations, independent of $\sigma$. Row constants can be absorbed using balance. The remainder is a convex combination of the two old supports divided by $M$. Compactness bounds them independently of all translations and scales. Enlarge $`C_0`$ to cover also the bounded algebraic perturbations below. The coefficient of $`\sigma d_j`$ is exactly one even for extremely unequal scales.

Let $l=\lfloor q/4\rfloor$. Take the top $l$ labels for sign $+$ and bottom $l$ for sign $-$. For each selector, in at least one sign **every** label of that sign's group costs at least $1/2$ above the row minimum of $`\gamma^\sigma`$. Indeed if $h$ is high and $b$ low then

```math
 (\gamma^+_{ih}-\gamma^+_{ib})+(\gamma^-_{ib}-\gamma^-_{ih})
       =2(d_h-d_b)\ge 1.                                              \qquad (10)
```

A bad label in each group would make both differences less than $1/2$. Thus a common sign and group $F$ work on a set $I$ of $\lceil t/2\rceil$ selectors. Fix a minimizing label $`k_i`$ in **every** row for that sign, with ties allowed. For $i\in I$ we have $`k_i\notin F`$.

## The second half supplies a small transfer

On side two fix all weights at one except the marked weight as above. At each selector pay everything left except a total $0\lt\rho\lt(1-\delta)/4$ from one fixed left label, initially all sent to $`k_i`$. Write $`v^0`$ for these local data, with right totals $`R^{20}`$. At fixed left totals the possible right vectors of each row are exactly the simplex of mass $\rho$. Every such payment fits at the chosen label. Thus $`R^{20}`$ minimizes the linear term in (9) among these vectors.

Vary side one in its unit affine price space, writing $u$ for its coordinates, and test the visible price $`w(u)=\pi(u,v^0)`$. Even when $u$ itself is illegal we will only use **legal global** prices. Write

```math
 B(u)=A_\sigma(w(u))+\sum_{i,j}\gamma^\sigma_{ij}R^{20}_{ij},
 \qquad H(u)=\frac{H_*(w(u))}{M(\alpha_1+\alpha_2)}.
```

Whenever $u$ is legal in the marked region,

```math
 |H(u)-B(u)|\le C_0/M .                                               \qquad (11)
```

Indeed the initial split attains the minimum linear cost and (9) bounds the residual uniformly.

Now fix $i\in I$, a nonempty proper left subset $S$ of half one, and a right subset $J$ containing all of $`B_{\rm right}\setminus F`$ and omitting at least one member of $F$. Here $`B_{\rm right}`$ denotes the right label set. Put $`L=L^1_{i,S,J}`$ and

```math
 h\in\arg\min_{j\notin J}\gamma^\sigma_{ij},
 \qquad g_L=\gamma^\sigma_{ih}-\gamma^\sigma_{ik_i}\ge1/2 .
```

There is a relatively open ball in the **whole unit affine price space** of side one on which $-\rho\lt L(u)\lt0$, the combined price is legal, and

```math
 |H(u)-B(u)+g_L L(u)|\le C_0/M .                                     \qquad (12)
```

To construct it, use interior weights with the prescribed marked value. At selector $i$ give every edge crossing the cut $S\cup J$ to its outside end, and split every internal edge of either shore evenly. Use half payments at the other selectors. Both shores induce connected graphs since each meets both parts. A zero-loss set must be constant on each shore. The opposite shore receives all crossing weights. Thus among nonempty proper cuts only the designated cut is tight. Call this price $`u^0`$.

Increase the right total of $h$ by $\nu$ and decrease that of $`k_i`$ by the same amount in row $i$, with $0\lt\nu\lt\rho$. This gives the center $`u^-`$ with $L=-\nu$. At the center, transferring $\nu$ from $`k_i`$ to $h$ in **side two**, and subtracting this change on side one, restores $`u^0`$. Throughout a sufficiently small ball perform this correction with amount $-L(u)$. All other proper cuts on side one stay strict by continuity. The corrected cut is tight and side two stays in its simplex. This proves global legality and achieves extra linear cost $`-g_L L(u)`$. Conversely any legal correction must put at least $-L(u)$ of the second row's mass outside $J$ by the first cut. Every such unit costs at least $`g_L`$ extra, with all other changes nonnegative in total by the row minima. This proves (12). The combined word need not maximize at the corrected price for this calculation.

At $`u^-`$ the algebraic pair $`(u^-,v^0)`$ has normalized cost at most $`B(u^-)+C_0/M`$, since the sign in (8) is unchanged. This is strictly below (12) when $`2C_0/M\lt\nu/2`$. The same $\rho,\nu$ may be used across the finitely many choices. This proves failure of the unrestricted minimum, even allowing arbitrary local positive outers for the specified additions.

## Extracting columns from any positive lift

Take the smaller box from (7). Use the selector set $I$, delete two left labels $`a_1^+,a_1^-`$ and use as right labels $F$ minus one reserved label $`j_0`$. Inject each smaller cut into side one by putting $`a_1^+`$ and all right labels outside $F$ inside, and $`a_1^-,j_0`$ outside. This gives exactly the kind of $L$ in (12). Extend smaller prices to legal side-one prices with **all** these losses unchanged. Keep the smaller payments. On edges between a fixed and a variable label pay the variable label if the fixed one is inside, the fixed label otherwise. On edges between fixed labels pay outside if they differ. Set the new weights to one with the indicated marked exception. At unused selectors split evenly. Thus a new crossing edge never pays into the selected set. These extensions depend only on the smaller totals and weights. In particular (11) applies. Use the finite list of vertices of the smaller price polytope, which suffices for $`m_0`$ by affine interpolation of ordinary losses.

Suppose a polyhedron with $b$ inequalities realizes the prescribed support on the tests. For each $L$ take a point optimizing at $`w(u^-)`$ and evaluate its output at $w(u)$, with the same normalization as for $H$. This gives an affine form $`a_L(u)`$ below $H$ on the tests and equal at $`u^-`$. By (12) the affine function

```math
 D_L(u)=a_L(u)-B(u)+g_L L(u)
```

has absolute value at most $`C_0/M`$ at the center and is bounded **above** by $`C_0/M`$ at the endpoints of small symmetric steps in a basis of the ball. Hence its change on each step has absolute value at most $`2C_0/M`$. Affine extrapolation gives $`D_L(u)=O_n(1/M)`$ on the finite extended vertex list. The constant can depend on the fixed old polytopes and probe geometry. It is uniform in translations, scales and lift choices. Indeed only finitely many discrete choices above enter the centers, bases and list. None depends on the numerical gaps after the minimizers have been chosen.

Use these optimizer points as columns and the extended vertices as rows. Optimal LP multipliers on the **same** lift factor the following matrix nonnegatively at width at most $b$, allowing arbitrary preimages and free equations. Column scaling by $`1/g_L`$ preserves the width. On the list, (11) now gives

```math
 \frac{H(u)-a_L(u)}{g_L}
   =L(u)+\frac{H(u)-B(u)-D_L(u)}{g_L}
   =L(u)+O_n(1/M).                                                    \qquad (13)
```

If $`b\lt m_0`$ were possible for arbitrarily large $M$, pass to a sequence, fixing the discrete choices on a subsequence. Finite matrices of nonnegative rank at most $`m_0-1`$ form a closed set. Normalize each nonzero rank-one term to have left maximum one. Its right entries are then bounded by the largest matrix entry. Pad with zero terms and take a convergent subsequence. Equation (13) would factor the full smaller ordinary table at width below $`m_0`$, a contradiction. This proves the asserted uniform threshold in $M$ without any bound on coefficient bits. It suffices to test the finite union of the listed vertices, centers and symmetric steps for every discrete choice. All choices of scales, translations and positive lift may see that list.

## Why the order is sharp

The ordinary width is monotone under taking smaller nonempty label sets. Extend prices with fixed outside labels kept outside, paying those labels on new crossing edges, and ignore extra selectors. Conversely partition selectors, left labels and right labels into blocks of the smaller sizes or less. At every global price choose any realizing payments once and use the induced local rows for each triple of blocks. Each column uses the corresponding cut restricted to each pair of payload blocks and is masked to its selector block. The local losses sum to the full loss. There is no translated term in this argument. Hence

```math
 m_0\le m\le
 \left\lceil\frac{t}{\lceil t/2\rceil}\right\rceil
 \left\lceil\frac{p}{a-2}\right\rceil
 \left\lceil\frac{q}{\lfloor q/4\rfloor-1}\right\rceil m_0.             \qquad (14)
```

For an upper bound on keeping $`H_*`$, use the local ordinary column factors $`v_{i,S,J}`$ and impose $`L^s_{i,S,J}(u_s)=v_{i,S,J}^\top f_s`$ with $`f_s\ge0`$. With balance and the scaled box these equations describe legal prices exactly, by (2) and homogeneity. At scale zero the singleton inequalities and balance give zero totals. This lifts the cone $K$ at cost at most $2m+2pq+1$. Apply (5) with that cone. Equivalently the same bound on the domain works in the epigraph linear program. For local positive widths $`b_1,b_2`$ the cost for the support alone is at most $`b_1+b_2+2+2m+2pq+1`$. Local optima are at most $m+O(D)$ each by the ordinary choice and the extra selector counts in (6). Finally $m\ge pq$ by ordinary rank, since four subset evaluations recover each independent edge weight by differencing. Thus $m=\Omega(D)$ for balanced sizes. Together with (13)–(14) this proves the sharp order.

In particular a uniform $`O(r_1+r_2+D)`$ theorem for this rule on **all** inputs within two inequalities of the local optima would already imply $`m=O(r_1+r_2+D)`$. The converse follows from the upper bound. The original enlargement permits choosing the best local witnesses and discarding the prescribed heights, so the necessity statement does not apply to it.
