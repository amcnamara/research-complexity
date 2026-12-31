# When can two cells use the same lifted movements?

**Unrestricted necessary condition and a restricted counterexample.** Keep the single list $S$, first exposure $u$, projection $P$ and pyramid $K$ of [the cone test](cones.md). The first two sections apply to **every pair** satisfying (1). The last test shows a precise failure of a stronger attempt to count incompatible supports. It works on the entire chosen list cone but fails a necessary condition coming from the other lists. None of the costs below sum across lists.

## 1. A direct charge at generic prices

Let $`D=1+d(d+1)/2`$ be the dimension of $K$. Write $`b_x=(1,c_d(x))`$ for its base vertices. They linearly span the output by taking the empty word, singletons and pairs. The closed normal cone of the apex is

```math
 N=\{z:z\cdot b_x\le0\text{ for all } x\}.
```

By (3) we have $`R_0=K+Q_0`$ on this projection. In the affine hull of the positive lift restricted to the first face, use inequalities $`G_i y\le g_i`$ for $`1\le i\le b`$ and output with linear part $M$. Take $`z\in\mathrm{int}\,N`$. For any optimal dual certificate with positive support $I$ we have

```math
 M^\top z=\sum_{i\in I}\lambda_iG_i^\top,\qquad \lambda_i\gt0 .
```

At a **generic** such price, at least $D$ distinct physical inequalities must pay positively somewhere on the translated columns, for every certificate and any preimages. Even the maximizing point $`q_x\in Q_0^z`$ may vary with $x$.

Indeed, avoid the finitely many proper subspaces $`\{w:M^\top w\in\mathrm{span}\{G_i^\top:i\in I\}\}`$ as $I$ varies. For the chosen $I$ the subspace must now be the whole space, so $`M=L G_I`$ for a matrix $L$. Subtract a lifted point over $`q_x`$ from one over $`q_x+b_x`$, calling the change $`t_x`$. Both exist by (3). The first point is optimal because the apex wins, so all the rows of $I$ are tight there. Thus $`G_I t_x`$ is the negative vector of column slacks on $I$. Wherever a row never pays it is zero in every one of these vectors. Since $`b_x=L G_I t_x`$ span dimension $D$, at least $D$ rows pay. These tests correspond to actual prices $`u+\epsilon P^\top z`$ exposing $S$. The dimension is polynomial. A near-total payment on one row along special rays in [the padding test](padding.md) does not imply a generic price can pay exclusively on one row.

## 2. A criterion for merging supports

For any set $J$ of physical rows let

```math
 C_J=\{z:M^\top z=G_J^\top\lambda,\ \lambda\ge0\}.
```

There is no right side or optimality requirement in this cone. Call a family of supports compatible if their union $J$ allows **one lifted direction per base vertex**, meaning

```math
 \forall x\quad\exists t_x:\quad M t_x=b_x,\quad G_J t_x\le0 .            \qquad (9)
```

The directions need not fit between actual translated preimages. This weaker demand permits arbitrary hidden shifts and scaling down. The exact test is $`C_J\subseteq N`$. One direction follows by multiplication. If (9) fails at $x$, homogeneous separation of the closed polyhedral cone $`M\{t:G_Jt\le0\}`$ from $`b_x`$ gives a price with positive value on $`b_x`$ and nonpositive value on that cone. Farkas gives precisely a representation in $`C_J`$.

At each price in $N$, choose any maximizing negative point $q$. Both $q$ and $`q+b_x`$ are in $`R_0`$, and $q$ is a maximizer. The difference proof from Section 1 therefore gives (9) for **any** optimal support there. This also works at projected boundary prices using (3). If supports covering $N$ are partitioned into classes with compatible unions $`J_1,\dots,J_l`$, then

```math
 \sum_{j=1}^l |J_j|\ \ge\ (3/2)^m .                                   \qquad (10)
```

To see this, use $`v_A`$ from (5). For the class of a price, the direction $`t_x`$ gives the same nonnegative vector $`-G_{J_j}t_x`$ throughout the class. Pair with its multipliers extended by zeros in the class. The result is $`-v_A\cdot b_x`$, giving exactly (5) on words with bit $0$ off. One rectangle per row per class now suffices as in [the count](cones.md#4-what-an-individual-inequality-must-do). In fact it suffices that the union of the $`C_{J_j}`$ contain the tested prices. A finite cover of the open cone by these closed cones also covers the closure. One can start with the active sets on full inverse images of the maximizing vertices, without choosing bases.

Here is the full movement condition these classes must respect. For any vertex $q$ of $`R_0`$ winning somewhere inside $N$, the **whole** closed normal cone of that vertex lies in $N$. Indeed $q$ then belongs to $`Q_0`$ and $`q+K\subseteq R_0`$, which gives the inclusion directly. Its normal cone is $`C_J`$ for the rows tight on its whole preimage, by duality. These closed cones cover $N$ by generic perturbation. For an arbitrary polytope $H$, such containment of its vertex normal cones is equivalent to having, after one common positive scaling, every base translation at every vertex winning in the interior. For the converse, take any such vertex $q$. The polar of its normal cone is the closed polyhedral cone generated by $`H-q`$. It contains every $`b_x`$, hence $`q+\delta b_x\in H`$ for all sufficiently small positive $`\delta`$. Take a common step over finitely many vertices and words. This is the apex case of [the earlier local summand comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md#a-local-version-of-the-summand-comparison) at `bf5229212ec1f5fc239a07d4402b133619feb174`.

Consequently, a superpolynomial lower bound on the lift size of **any** polytope whose vertex cones tile $N$ this way would suffice, even ignoring the negative lift. A more specific sufficient step would be to show that on some list every putative polynomial pair admits at most $`2^{o(m)}`$ compatible classes after polynomial-cost redesign. This would contradict (10). The repeated use of $i$ in many unions costs just one physical row. Merely proving that even pairs of chosen supports are incompatible has the following flaw.

## 3. Exponential pairwise incompatibility at small cost

Here we deliberately test **only** the whole chosen list cone and the designated columns. Take $`m\ge2`$. In the projected coordinates of the pyramid set

```math
 p=y_0-h,\qquad r'=-h,\qquad Z=(y_i\ (i\ge1),\,y_{ij}\ (0\le i\lt j\le m)).
```

These are invertible coordinates. Thus $`v_A=p+a_A\cdot Z`$, where the singles of $`a_A`$ mark $A$, and pairs inside $`\{0\}\cup A`$ have price $-1$ with other pairs zero. Also $`e=r'`$. Here and below the cost of a polygon refers to a constant number of inequalities.

For each coordinate $j$ of $Z$ take two polygons as in [the interval calculation](padding.md#2-a-geometric-test-for-successive-exposed-faces) with scale one and grid bound two. Explicitly their vertices are $`(2i,-i^2)`$ on $`i=-2,-1,0,1,2`$ and $`i=-5/2,-3/2,-1/2,1/2,3/2,5/2`$. Use points $`(l_j,L_j),(t_j,T_j)`$ in these polygons. The auxiliary body $H$ is given by

```math
 Z=l+t,\quad p=\sum_j(L_j+T_j)-s,\quad r'=-\tau,\qquad
 0\le s\le (m+2)^2,\quad \|t-l\|_\infty\le\tau\le1 .                    \qquad (11)
```

At $`v_A+\eta e`$ for any $`\eta\gt0`$ the maximizing point $`h_A`$ has $`l=t=2a_A`$ and $`s=\tau=0`$. Indeed the polygon optima at $`v_A`$ are simultaneous, the first polygon uniquely chooses the integer and the second admits the edge midpoint. The last price requires zero difference. For each base word with ones $X$ including or excluding bit $0$, let $Y$ be its tail $Z$ and $`p_X=[0\in X]-1`$ its first coordinate **in (11)**. Change $t$ by $Y$ along the exposed edges, leaving $l$ fixed. Set $`\tau=1`$ and $`s=-a_A\cdot Y-p_X`$. This is exactly the nonnegative integer slack of the base word at $`v_A`$ and fits the interval bound. The output changes by $`(p_X,-1,Y)`$, as required. Thus $`h_A`$ plus every base vertex belongs to $H$.

For an actual fixed-list pair, choose a linear right inverse $J$ of $P$ into $`\ker u`$. Such an inverse exists since the differences from any member to base words lie in this kernel and their images span. Take the negative body to be the image of (11) under $J$ plus an auxiliary displacement $`z\in\ker u\cap\ker P`$ constrained by $`\|z\|_\infty\le C\tau`$ in the same lift. Fix $C$ large enough to include the residuals $`f(x)-f(s_0)-J P(f(x)-f(s_0))`$ of all base words $x$ from a fixed $`s_0\in S`$. There are finitely many. The positive body is this negative body plus the simplex on $S$, by a product lift. The cost is $`O(D_n)`$. Entire faces agree as required throughout $`\mathcal N_S`$, including hidden ties, and the indicated translated columns occur also before projection. At $u$ both bodies tie completely and both project to $H$. No other list is promised.

**Independence from the chosen dual basis.** Use direct polygon inequalities, substituting the affine outputs. At $`v_A`$ a feasible maximizer with $`l=t=2a_A`$, $`s=0`$, $`z=0`$ and $`\tau=1/2`$ makes the coupling, box and upper interval inequalities strict (choose $`C\gt0`$). Thus in any optimal dual certificate these rows have zero weight. The simplex factor and auxiliary displacement have zero projected readout. Comparing coefficients separately in each polygon block, the supported nonnegative combinations represent the linear forms

```math
 L_j+(a_A)_j l_j,\qquad T_j+(a_A)_j t_j .
```

The lower interval row represents $-s$. This argument uses only the supplied physical system. It permits arbitrary degeneracy of its certificates.

For two incomparable sets $A,A'$ take $`i\in A\setminus A'`$ and $`j\in A'\setminus A`$. Mix the two collections of supported combinations coordinate by coordinate. Use the larger coefficient in each coordinate, giving the price $`p+\max(a_A,a_{A'})\cdot Z`$. It belongs to the cone of the union of **any** two chosen supports. At the base word with just $i,j$ on, both singles are rewarded and the pair is unpenalized. Its score is $`-1+1+1=1`$. Thus (9) fails even on columns with bit $0$ off. The central layer gives $`\binom m{\lfloor m/2\rfloor}\ge 2^m/(m+1)`$ pairwise incompatible supports on the same small lift. They can all bill the same lower interval row.

The conclusion persists when each certificate is taken in a sufficiently small open neighborhood of its $`v_A`$, in particular at strict apex prices $`v_A+\eta e`$ and generic nearby prices. For a fixed support allowance the set of prices admitting an optimal certificate there is closed. Indeed the feasible pairs of price and bound described by nonnegative multipliers on those rows and free equation terms form a polyhedral cone, and the support value is continuous. There are finitely many allowances. Shrink the neighborhood so every allowance occurring there admits a certificate at the center. The mixed witness uses only these allowed rows. This argument neither keeps the same basis nor assumes bounded multipliers.

## 4. First failure, still approaching the same simplex

The missing global condition can be falsified at a further *strict* apex price. In (11) take $`z_*=p+y_1+y_2-y_{01}-y_{02}`$. Then $`z_*+2e`$ is strictly negative on the base. With bit $0$ off the score is at most $-1$, and with it on the score is $-2$. Yet the same point of $H$ wins at $`z_*+2e`$ and $`z_*`$, by the polygon calculation since all tail coefficients are still in the grid. The latter price scores one at the word with just bits $1,2$ on. Therefore that vertex cannot take this base translation at **any positive scale**. Its normal cone crosses the boundary of $N$. The actual prices with direction $`z_*+2e`$ still expose exactly $S$. Only by demanding the other eligible lists in Section 3 of [the cone argument](cones.md) did we obtain (3), which forbids this defect.

Thus counting incompatible supports fails even with actual cells, every dual choice, a full single-list cone and all the selected translated columns. This example does **not** meet the all-list hypothesis. The remaining test is to price the complete cones inside $N$, or to obtain a cheap cover of them by compatible unions from the joint restrictions on both lifts. The [genuine padding](padding.md) refutes a different step on admissible pairs, namely charging each different column profile on a mandatory row.

**Checks.** [mixing.py](mixing.py) verifies 48,256 translation identities, 3,264 pairs from central layers and seven strict crossings for $`2\le m\le8`$. [Mixing.lean](Mixing.lean) proves the shared-direction inequality under blockwise mixing and the two scalar contradictions. It uses only `propext`, `Classical.choice` and `Quot.sound` in the printed lists. Realization of the block hypotheses, closedness, rank and fan arguments are hand proofs. Neither independent review nor priority is claimed.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones
python3 -B "$d/mixing.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Mixing.lean"
)
```
