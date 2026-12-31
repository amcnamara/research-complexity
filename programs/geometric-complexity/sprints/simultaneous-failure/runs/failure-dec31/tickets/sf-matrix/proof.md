# The full slack matrix and the common offset test

**Author proof for the four opening claims.** The test gives a necessary condition on every hypothetical subcubic pair. Whether such a pair exists stays open. The [sprint statement](https://github.com/amcnamara/research-complexity/blob/6236040b161b57c0d1a8bdc133dc07b932056b88/programs/geometric-complexity/sprints/simultaneous-failure/SPRINT.md) supplies the claims. The calculation below concerns the `slack` obligation.

## 1. Fixed bodies and arbitrary extra prices

For $`n\ge1`$ let $`D=n(n+1)/2`$, let $`p(x)`$ list the bits of $`x\in\{0,1\}^n`$ and their distinct unordered pair products, and put $`C=C_n=\mathrm{conv}\{p(x)\}`$. Fix a nonempty finite list in $`\mathbb R^D`$ with hull $`Q=\mathrm{conv}\{q_j\}`$. Set $`R=C+Q`$, $`a=\mathrm{xc}(Q)`$ and $`b=\mathrm{xc}(R)`$. Each cost counts physical inequalities in one real lift with equations free, arbitrary affine output, sharing, unbounded fibers and full freedom to choose the lift. Write $`h_X(w)=\max_{y\in X}w\cdot y`$.

Choose a finite price set $W$ containing one outward normal for every relative facet of each body, and any additional challenges. Interpret facet inequalities within the respective affine hulls. On these rows set

```math
S_j(w)=h_Q(w)-w\cdot q_j,\quad H(y)(w)=h_C(w)-w\cdot y,\quad
T_{xj}=S_j+H(p(x)),\quad M=[\,S\mid T\,].
```

The complete second list generates $R$ by convexity and the product of convex coefficients. Since $`h_R=h_C+h_Q`$, its support slacks are exactly $T$. This holds on ties and at zero. Then

```math
\mathrm{rank}_+(M)\ \le\ a+b\ \le\ 2\,\mathrm{rank}_+(M). \qquad (1)
```

Indeed the two individual block ranks equal $a,b$ by the slack factorization theorem. Here are the details for the conventions in this question. For either body $X$ write a lift as $`Fv\le g,\ Lv=e`$ with output $`Pv+p_0`$. Choose one feasible $`v_i`$ for each generating point $`y_i`$, once for all prices. At each $w$ the optimum is finite and attained because an output maximizer has a preimage. LP duality gives $`u_w\ge0`$ and unrestricted $`\lambda_w`$ with

```math
F^\top u_w+L^\top\lambda_w=P^\top w,\qquad
g^\top u_w+e^\top\lambda_w+w\cdot p_0=h_X(w).
```

The support slack is $`u_w^\top(g-Fv_i)`$. There is no extra constant factor. Conversely for a block factorization with nonnegative left factor $U$ of width $s$, the equations
$`Uz=(h_X(w)-w\cdot y)_{w\in W}`$ and $`y\in\mathrm{aff}(X)`$ with $`z\ge0`$ describe exactly $X$ upon projection. All list points satisfy them with their column factors, hence so does their hull. Nonnegativity implies every relative facet inequality, which suffices inside that affine hull. For a segment in a higher dimensional space the two endpoint inequalities bound its line. For a singleton the affine hull fixes the point and the all-zero block has rank zero. Repetitions require no distinct choices. This proves the block equalities. Restricting a joint factorization bounds each block rank by the joint rank. Concatenating independent block factorizations with zeros on the other columns bounds joint rank by their sum.

**Challenge after the bodies are fixed.** Even the rows at facets of $R$ alone generate every joint row by nonnegative combinations. Indeed $C$ spans the ambient space affinely by the images of zero, singletons and pairs, so $R$ is full dimensional. For any $w$ take a maximizing $`c+q\in C+Q`$. By LP duality on the facet description of $R$, $w$ is a nonnegative sum of normals tight there. For every summand normal, $c$ and $q$ must separately maximize, since a strict improvement on either side would improve their sum. Thus the *same* combination produces both support values, hence every entry of the joint row. This includes a choice of any tied maximizing decomposition. Extra rows therefore cannot raise joint rank above its value on the facets of $R$. This argument concerns ranks. An arbitrary given factorization need not respect the row combinations.

## 2. A sufficient panel for the lower bound

Use $`k=\lceil24\log_2 D\rceil`$ and $`m=4k`$. For sufficiently large $n$ there are $m$ data labels and a separate selector $z$. Include in $W$ the prices with scores $`-(z-\sum_{i\in A}x_i)^2`$ for all nonempty data subsets $A$. Squared bits equal themselves, so these are linear prices $`w_A`$ on the image. They are distinct by the data singleton coefficients. All have support zero on $C$ by the zero word. Let $`\pi`$ be uniform on these $`N=2^m-1`$ rows and zero elsewhere. Index $`c_B`$ by data subsets of size at most $k$, including the empty set, with selector one and all remaining bits zero. Add a distinct index $`\star`$ for the origin. Then

```math
H(c_B)(w_A)=(1-\lvert A\cap B\rvert)^2\quad(B\ne\star),\qquad
H(c_\star)(w_A)=0 .
```

Fix **any** nonnegative factorization $`M=U[s_j\mid t_{xj}]`$ of width $r$. Include $`\star`$ in every constraint and sum over column indices below. Define

```math
E=\min_{d\in\mathbb R^r,\ z_B\ge0}\ \pi^\top Ud
\quad\text{subject to}\quad U(z_B-d)=H(c_B)\quad\text{for every }B . \qquad (2)
```

For one fixed $j$, $`d=s_j`$ and $`z_B=t_{xj}`$ for the word giving $`c_B`$ prove feasibility. On the panel, the origin gives $`Ud=Uz_\star\ge0`$ entrywise. Thus the objective is bounded below, so this finite LP attains its minimum. If $Q$ is a point then $`Us_j=0`$ and $`E=0`$.

Suppose $`E\le 1-1/D`$ and use one minimizer. The auxiliary set $`X=\{y:\exists z\ge0,\ Uz=H(y)+Ud\}`$ contains all the selected points and uses at most $r$ inequalities. It is a polyhedron by projection. Its recession directions obey $`w\cdot v\le0`$ at every facet normal of $C$, hence vanish since $C$ is bounded and full dimensional. In particular $`0\le h_X(w_A)\le(Ud)(w_A)`$. We can also work directly with $`Uz_B`$.

At least $`N/D`$ rows have $`\delta_A=(Ud)(w_A)\le1`$ by the mean bound and nonnegativity. These rows shatter some $k$ data labels. Indeed a family shatters at least as many sets as its size. To see this, split on the last coordinate and delete that coordinate in both sections. Sets shattered by the union are shattered without that coordinate, and sets shattered by the intersection can be extended by that coordinate. Induct from zero coordinates using inclusion-exclusion. If no $k$ labels were shattered the family would have size at most

```math
\sum_{i=0}^{k-1}\binom mi\ \le\ 3^k(1+1/3)^m
= 2^m(16/27)^k\ \lt\ N/D
```

eventually, since $`16/27\lt2^{-1/2}`$ and $`k\ge24\log_2D`$.

Choose one such row per nonempty trace on the shattered labels. Restrict to the columns indexed by *all* subsets of those labels, with selector one. Their intersections with the chosen rows depend only on the traces. The common factors give entries $`1+\delta_A`$ on disjoint pairs and $`\delta_A`$ on single hits. Add one product with column value one and row value $`1-\delta_A`$, and insert the empty trace row with weight two on that product alone. All entries are nonnegative, with disjoint value two and single-hit value one. The shifted unique disjointness bound with shift parameter $`\rho=2`$ gives

```math
r+1\ \ge\ 2^{k/16}\ \ge\ D^{3/2}.
```

The extra slot handles both the shift and the empty row. The origin enforced nonnegativity before restriction. It cannot replace the selector-one empty column.

## 3. Exact dual

All $`f_B`$ below are signed vectors on $W$. Then

```math
 E=\max\left\{-\sum_B f_B^\top H(c_B):
 U^\top f_B\ge0\ \text{for every }B,\quad \sum_B f_B=\pi\right\}. \qquad (3)
```

Add $`\sum_B f_B^\top(Uz_B-Ud-H(c_B))`$ to the objective. A finite infimum on the variable domains requires nonnegative coefficients on each $`z_B`$ and zero coefficient on the free $d$. This gives the indicated inequalities and initially only $`U^\top(\pi-\sum_B f_B)=0`$. Strong LP duality gives equality and attainment for this latter dual. Set $`g=\pi-\sum_B f_B`$. Each $`H(c_B)=U(t_{xj}-s_j)`$ lies in the range of $U$. Hence $`g^\top H(c_B)=0`$. Adding $g$ to the origin multiplier preserves all inequalities and the objective, and enforces the exact sum. Conversely the exact sum implies the weaker one. No injectivity or nonnegativity of the signed row vectors is needed.

## 4. Both support inequalities

For a maximizer in (3), write $`p_B=\sum_w f_B(w)w`$. Then

```math
\sum_w\pi(w)h_Q(w)-\sum_B h_Q(p_B)
=\sum_B\min_j f_B^\top S_j
\ \ge\ \sum_B h_C(p_B)\ \ge\ E . \qquad (4)
```

Indeed $`U^\top f_B\ge0`$ implies a nonnegative pairing with every column of $M$. In particular, for **all** $x,j$ one has $`f_B^\top S_j\ge -f_B^\top H(p(x))`$. Taking the minimum on the left and maximum on the right gives

```math
f_B^\top h_Q-h_Q(p_B)\ \ge\ h_C(p_B)-f_B^\top h_C
\ \ge\ p_B\cdot c_B-f_B^\top h_C .
```

Here the unparenthesized supports are vectors on $W$. Sum and use $`\sum_B f_B=\pi`$ and $`\pi^\top h_C=0`$. The last total is the dual objective, equal to $E$ at every maximizer. This proof never applies convexity to a signed combination.

## Scope and dependency pins

On any sequence with $`a+b=o(D^{3/2})`$, put every panel of interest into the same finite $W$ before factoring. By (1) there is a factorization of width at most $`a+b`$. For **every** factorization with $`r+1\lt D^{3/2}`$, **every** panel in it must have $`E\gt1-1/D`$. The multipliers may change completely with the panel. Nothing here charges these failures to distinct factors. Even padding the bodies to $`Q+R,2R`$ keeps the relation and costs at most $`a+2b`$ by the product and scaling rules. Independent factors on the two blocks are always allowed. The missing step is to exclude simultaneous failure for arbitrary low-cost bodies and redesigns.

* Established background consists of finite-dimensional LP duality with attainment, polyhedral projection and the relative facet description. Section 1 spells out the [Yannakakis factorization argument](https://doi.org/10.1016/0022-0000(91)90024-Y). Section 2 includes the shattering argument.
* The only specialized numerical input is [Braun and Pokutta, ECCC TR13-056, revision 5, 23 June 2016, Theorem 4.4, page 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14), EXTERNAL-PUBLISHED, [journal record](https://doi.org/10.1007/s00453-016-0132-0). For all subsets of a $k$-set on both sides, entries $`\rho,\rho-1`$ at zero and one hit and arbitrary nonnegative entries elsewhere give nonnegative rank at least $`2^{k/(8\rho)}`$ for $`\rho\ge1`$. The statement was checked in that revision.
* The equivalent one-group application has an [independent local review, Section 1](https://github.com/amcnamara/research-complexity/blob/b68593cc3391d01059190648b0045c729fdae37e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) and [alternative proof](https://github.com/amcnamara/research-complexity/blob/b68593cc3391d01059190648b0045c729fdae37e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md) at `b68593cc3391d01059190648b0045c729fdae37e`. Their formal coverage concerns that earlier implication. The present four claims are hand derivations awaiting their own review. No priority claim.
