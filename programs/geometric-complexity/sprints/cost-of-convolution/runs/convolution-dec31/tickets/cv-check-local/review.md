# Independent review of the local marked subset bound

**Confirmed using the established ordinary extension complexity input stated in the pin.** For every fixed $`p\ge1`$ and all sufficiently large $n$, if $`b\le n^p`$ and $`(\mathrm{rank}\,M(z)-1)\log_2(n+1)\le n/2`$, exact membership on an open neighborhood of $z$ requires

```math
 k=|K|\ \ge\ c_p\,\frac{n^2}{\log_2\log_2 n}
```

for some $`c_p\gt0`$. Here $`z\in C_n`$, the hull of the binary singles and distinct pair products, and $`M(z)`$ is the augmented moment matrix in the statement. The bound holds separately for each allowed point, presentation, marked subset, function and neighborhood. The single real identity $`R=C_n+Q`$ holds for all objectives and ties. Both lifts count, equations are free, fibers may be unbounded and the negative row count $a$ has no upper bound. For $`I\subseteq K`$, require those negative rows to be tight on $`B_I`$ while keeping all other rows for feasibility. The function sees only the bits for the domains $`T_I=R+(-W(B_I))`$. It may be arbitrary but must be the same function throughout the chosen ambient neighborhood.

I reviewed only [the local assertion](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/local.md#L60-L113) in the [complete cv-translate pin](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/results/cv-translate.json) at `00eb0698031175440f45d71683aa99e186926eb5`. The freeze records the earlier transfer, rank and fan reviews. I knew the domain notation and some related counting methods but had not seen this local proof or its verdict.

## First adverse test and the facet requirement

Take $`C=Q=[0,1]^2`$, $`R=[0,2]^2`$ and $B$ equal to $Q$ times a free line, projecting away the line. Leave the square constraints unmarked. Mark just the redundant inequalities $`q_2-q_1\le1`$ and $`q_1-q_2\le1`$. The two singleton tight sets project to $`(0,1)`$ and $`(1,0)`$. In the open box $`(-1/2,1/2)^2`$ about the origin, their domain bits test $`x_1\ge0`$ and $`x_2\ge0`$ respectively. The empty sublist gives one throughout and the doubleton gives zero throughout.

Thus either adjacent exit changes one bit and a negative diagonal step changes both. Yet no feasible sublist has its entire image in the maximizing face of $`(-1,-1)`$, which consists only of the origin. A proof charging every supporting direction at a corner would fail this test.

The [exit argument](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/exits.md#L29-L41) needs only actual facets through $z$. The empty word, singletons and doubletons witness full dimension of $`C_n`$. For each such facet choose a relative interior point $c$ in the given neighborhood, moving a short distance within the facet from $z$ if needed. Let $v$ be an outward normal. For any feasible $I$, $`P_I=W(B_I)`$ is a polyhedral image inside bounded $Q$, hence compact. The domain $`T_I`$ contains $`C_n`$ and its support excess is

```math
 h_{T_I}(v)-h_{C_n}(v)=h_Q(v)-\min_{q\in P_I}v\cdot q .
```

If positive, $c$ is interior to $`T_I`$. A supporting normal there would have to support $`C_n`$ at $c$ and hence be a positive multiple of $v$. If zero, every point of $`P_I`$ maximizes $v$ on $Q$, and any positive step along $v$ leaves $`T_I`$.

A sufficiently short step stays in the neighborhood and respects this dichotomy simultaneously for the finitely many sublists. All feasible bits were one at $c$, and infeasible bits are constant zero. Even an arbitrary function must see some bit disappear. Consequently **one fixed point per feasible sublist** covers all the tested facets, in the sense that every facet normal has a maximizer among these at most $`2^k`$ points. This uses containment of the entire image, with no assumption that it is a face of $Q$.

## Why the chosen point lies on enough tests

Put $`m=\mathrm{rank}\,M(z)-1`$. In any positive convex representation of $z$ by binary columns, the moment matrix is a positive weighted sum of outer products of the augmented words $`(1,x)`$. Its kernel is their common orthogonal complement, so the words have affine dimension $m$. For example, the uniform mixture over a binary subcube on $m$ free coordinates has $`2^m`$ supporting words and moment rank $`m+1`$. This tests the use of dimension in place of a bound on the number of terms.

Complement the coordinates needed to send one supporting word to zero. This is an affine automorphism on the singles and pair products by expansion. Applying the affine map to $`C_n,R`$ and its linear part to $Q$ transports every domain and the neighborhood without changing row counts. Continue in those coordinates. The supporting words now span a linear space of dimension $m$.

Read the bit positions as $n$ binary columns on $m$ basis words. Let $J$ be inclusion-maximal with distinct subset sums and write $`d=|J|`$. Since each sum has entries from zero through $d$,

```math
 2^d\le(d+1)^m,\qquad d\le m\log_2(n+1)\le n/2.
```

Adjoining any omitted bit causes a collision in which that bit occurs on exactly one side. Subtraction expresses its column using coefficients in $`\{-1,0,1\}`$ on $J$, also for zero or repeated columns. Thus the residuals $`L_i(x)=x_i-\sum_{j\in J}a_{ij}x_j`$ with these coefficients vanish on the entire supporting span.

On binary inputs the sum $`\sum_{i\notin J}L_i(L_i-1)`$ is nonnegative and vanishes exactly when every residual is binary. Reducing squares of bits makes this sum affine on displayed columns. Its zero face $E$ contains $z$. The residual singles and their **linearized** pair products define an affine map $`\pi:E\to C_s`$, $`s=n-d\ge n/2`$. Zero padding on $J$ gives an affine section $`\sigma`$, so $`\pi\sigma`$ is the identity. All transformed supporting words map to the empty word, hence $`\pi(z)=0`$ even when $z$ lies outside the section. For $`m=0`$, $J$ is empty and the argument allows $`E=C_n`$.

## Ordinary extension complexity and the finite table

For a simple graph on $r$ vertices let $P$ be the ordinary independent-set polytope. The [finite estimate](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/anchors.md#L16-L43) uses all independent-set columns, including zero. Retain only facets missing zero, with right side normalized to one. Let $`\rho`$ be the nonnegative rank of this table. I checked three points about this reduction.

* Zero and the unit vectors give full dimension. A supporting inequality through zero has nonpositive normal. Two negative entries would force two vanishing coordinates, precluding a facet. The omitted rows are precisely the $r$ nonnegativities. Restoring them costs at most $r$ rank-one terms.
* The slack bound is needed in the direction $`\rho\ge\mathrm{xc}(P)-r`$. The ordinary real model suffices. The full slack factorization expresses feasible slacks as nonnegative combinations of left factor columns. Equating the facet slacks to such a combination costs one nonnegativity per coefficient, with free equations. Even a bounded-extension convention causes no loss here. Delete zero columns of the nonnegative left factor. Every remaining coefficient is bounded by one bounded facet slack divided by a positive entry. No restriction to binary objectives or extra simultaneous reading premise enters.
* Each retained facet is determined by $r$ affinely independent binary columns, so there are at most $`2^{r^2}`$ such rows. With $`e=r^2`$, let $`\nu(U)`$ denote nonnegative rank on rows $U$ and all columns. The finite maximum of $`\nu(U)^e/|U|`$ over nonempty row subsets is attained at some $`\mathcal H`$ of rank $`h\ge\rho/2`$ by comparison with the whole table. For $`\mathcal A\subseteq\mathcal H`$ of rank at most $b$, set $`y=\nu(\mathcal H\setminus\mathcal A)/h`$. Comparison with the complement, then subadditivity of rank under row union, gives

```math
 \frac{|\mathcal A|}{|\mathcal H|}
 \le 1-y^e\le e(1-y)\le eb/h\le 2eb/\rho .
```

The empty complement gives $`y=0`$ directly. This is a bound for every qualifying row set.

## Both passages to actual facets

Use the [two-anchor face and slack (14)](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/anchors.md#L45-L83) inside $`C_s`$, with $`gr+t+2\le s`$. Write $F$ for this face and $`\alpha,\beta`$ for its two anchor bits. Each of $g$ blocks $`x_i`$ holds the incidence vector of an independent set on $r$ vertices. At most one block is nonempty and at most one of the $t$ selectors $`y_j`$ is on. The anchors can coexist with each other and any selector but exclude payload bits. The sum of the forbidden pair coordinates and unused singles vanishes exactly on this exposed face. The constant, used singles and allowed pair products there are independent by evaluation on the empty word, singletons and allowed doubletons.

For an array of normalized rows $`w_{ij}\in\mathcal H`$, the proposed slack is

```math
 f_w=\alpha\beta+\sum_j y_j
 \left(1-\alpha-\beta-\sum_i w_{ij}\cdot x_i\right).
```

With no selector it is $`\alpha\beta`$. With one selector and no payload it is $`(1-\alpha)(1-\beta)`$. With a selector and nonempty payload only one independent set in one block can be active and neither anchor can occur, giving that slot's graph slack. Thus it is valid, tight at the empty word and positive at a selector alone.

For a form vanishing on all ties, the no-selector tests leave only the anchor product with coefficient $A$ and terms containing a selector. At selector $j$ the three nonzero anchor states force the selector coefficient to equal $A$ and the two selector-anchor coefficients to equal $-A$. The tight independent-set columns of each slot span $`\mathbb R^r`$ linearly since they affinely span a facet missing zero. Thus the selector-payload coefficient vector is $`-A w_{ij}`$. This leaves one dimension of vanishing forms. The zero set is a facet of $F$, and its unit anchor-product coefficient distinguishes the arrays.

1. **From $F$ to $`C_s`$.** The facet of $F$ is the intersection of the ambient facets containing it, inside $`C_s`$. Some such facet $G$ must miss part of $F$. Its restriction cuts exactly that facet of $F$ by maximality and its slack is a positive multiple of $`f_w`$ there. In particular $G$ contains zero.
2. **From $`C_s`$ to $`C_n`$.** The [pullback](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/local.md#L101-L107) $`E\cap\pi^{-1}(G)`$ is a face of $`C_n`$ containing $z$. It meets the section exactly in $`\sigma(G)`$. Some ambient facet containing the pullback must miss part of the section, or their intersection would contain the whole section. Restrict its slack along $`\sigma`$. This gives a proper supporting face of $`C_s`$ containing $G$, hence $G$ itself and a positive multiple of its slack.

The two positive scales multiply. Distinct arrays require distinct final facets because restricting one such facet back through both steps recovers its normalized row. This requires neither a codimension-one pullback nor any projection of the supplied lifts through $`\pi`$.

## Cost of covering the facets

Fix one negative point $q$ and consider the arrays whose final outward normals $`v_w`$ it maximizes. For a fixed slot $`(i,j)`$ use one such array for each distinct row appearing there. Let $`p_S`$ be the section column for independent set $S$ in block $i$, selector $j$ alone and no anchors. Include the empty independent set. For each retained array,

```math
 h_R(v_w)-v_w\cdot(p_S+q)
 =h_{C_n}(v_w)-v_w\cdot p_S
 =\lambda_w(1-w_{ij}\cdot\mathbf1_S),\qquad \lambda_w\gt0 .
```

Choose one preimage in the positive lift for each $`p_S+q`$, shared across all selected rows for this slot. By affine Farkas each support slack is a nonnegative combination of the $b$ original inequality slacks modulo the equations. The supporting face has a preimage where the slack is zero, so no positive constant remainder is possible. Unbounded fibers cause no loss. Dividing out the row scale gives the [width bound in (15)](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/anchors.md#L85-L98) of $b$ on the slot table.

The row fraction bound thus applies in every slot. All $`|\mathcal H|^{gt}`$ arrays were allowed originally. The array family for $q$ lies in the product of its slot projections regardless of dependencies. At most a fraction $`(2r^2b/\rho)^{gt}`$ of the arrays can use this point. The facet exits supply a cover by at most $`2^k`$ points. Consequently

```math
 k\ge gt\log_2\!\left(\frac{\rho}{2r^2 b}\right).
```

## External premise and all sufficiently large sizes

I use the [Göös–Jain–Watson input as stated in the pin](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/anchors.md#L100-L103), arXiv 1604.07062v1, Theorems 1 and 3 and Sections 4.3–4.4. The required form is that for every sufficiently large integer $L$ there is a simple graph of order $`r\le C L\log_2(2L)`$ with ordinary real $`\mathrm{xc}(P)\ge2^{\delta L}`$ for absolute $`C,\delta\gt0`$. This is the external lower-bound premise. I did not verify external papers or use the additional preprint.

The size qualification matters. The next power of two at least $`2L+1`$ is less than $`2(2L+1)`$. Thus the rounding in the cited terminal construction preserves the stated order bound with the quoted bounded degree, constant alphabet and linear size transfer. A logarithmic subtraction from a linear exponent is absorbed by reducing $`\delta`$. No exact graph order is prescribed. A lower bound only on an arbitrarily sparse subsequence would not by itself justify this substitution.

Take $`L=\lceil A_p\log_2 n\rceil`$ with $`\delta A_p\gt2(p+1)`$. Using the original $n$ avoids any change in the exponent of the positive budget after restricting to $s$ bits. For every sufficiently large $n$,

```math
 r=O_p(\log n\log\log n),\quad
 \rho\ge2^{\delta L}-r\ge2^{\delta L-1},\quad
 \log_2(2r^2b)\le p\log_2 n+O_p(\log\log n).
```

The logarithm in the coverage inequality is therefore $`\Omega_p(L)`$. With $`t=\lfloor(s-2)/2\rfloor`$ and $`g=\lfloor(s-2-t)/r\rfloor`$, we have $`r=o(s)`$ and $`gt=\Omega(s^2/r)`$ uniformly for $`n/2\le s\le n`$. This gives $`k=\Omega_p(n^2 L/r)`$. Since $`L/r\ge1/(C\log_2(2L))`$, it implies $`k=\Omega_p(n^2/\log_2\log_2 n)`$. No radius, number of negative constraints or choice of support words enters the constants.

## Verification coverage

All 18 pin hashes matched. I replayed [Local.lean](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/Local.lean) and [Anchors.lean](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/Anchors.lean) from the pinned blobs with Lean 4.19.0, `--stdin --trust=0 -DwarningAsError=true`. All eight axiom reports listed only `propext`, `Classical.choice` and `Quot.sound`. These checks cover the subset-sum count given injectivity, the integer residual identities, coefficient constraints under the stated ties and span hypotheses, and positive rescaling of a supplied factorization.

The pinned [integer checks](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/anchors.py) found codimension one for all 16 arrays in the first two-anchor example and all 8 in the second. The seven-bit check gave augmented ranks 29, 25 and 22 for the whole polytope, residual face and pullback respectively. The pullback has codimension three in that face, illustrating the need for the second ambient facet step. The general moment-rank argument, both facet transfers, exit geometry, rank comparison, coverage and rates are hand checks. This verdict concerns only the marked subset at one point.
