# A common redesign attains ordinary rank on full optimizer regions

**Confirmed** for the two bounds in [GROUP, equation (33)](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/local.md) and their joint cost at `ba4565429874f80e54c594f736824f27498f147b`. This is an implication from the stipulated feasible pair of widths. It gives no cheap starting pair. The polytope may change, the real coefficients can be large, and the individual dictionaries can vary with the point.

## Statement and review scope

Use $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`D=n(n+1)/2`$ and binary words with their singles and distinct pair products $`p(x)`$. The simplex consists of all mixtures of the masks of size $r$ on $`[k]`$. Write

```math
\begin{aligned}
u_A(y)&=-y_t+y_{st}+\sum_{i\in A}(y_{t v_i}-y_{s v_i})
                    -\sum_{i\lt j,\ i,j\in A}y_{v_i v_j},\\[0pt]
u_w&=\sum_A w_A u_A,\qquad G_w(x)=-u_w(p(x)),\qquad d=\mathrm{rank}(G),\\[0pt]
T^Q_w(z)&=h_Q(u_w)-u_w(z),\qquad K^Q_z=\{w:T^Q_w(z)=0\}.
\end{aligned}
```

Here $`h_Q`$ is the support function. At a pure row the target is $`t-st+(s-t)i+\binom i2`$ for the two designated word bits and the hit count $i$. It is a nonnegative integer at most $`(n+1)^2`$. The all-zero word always has zero loss. Pure rows span the row space and $`1\le d\le D`$.

Assume a nonempty polytope $Q$ in this space has a real lift with at most $a$ inequalities and one nonnegative factorization of width at most $b$ for the whole joint table. Write $`m=a+b+D+3`$. There exists a single nonempty polytope $P$ in the original space satisfying

```math
\begin{aligned}
\mathrm{xc}(P)+\mathrm{rank}_+\big([G_w(x)+T^P_w(z)]_{w,(x,z)}\big)
   & = O(a+b m^2\log m),\\[0pt]
\max_{z\in P}\mathrm{rank}_+(G|_{K^P_z})&=d,\\[0pt]
\max_{z\in P}\mathrm{rank}_+\big([G_w(x)+T^P_w(z)]_{w,x}\big)&\le d+1.
\end{aligned}
```

The joint columns use all words and all vertices, with every losing entry and tie. They extend to arbitrary points by fixed convex decompositions. In the last two lines each point gets its own column functions, fixed over its rows. An empty restriction has rank zero. No sampling, rationality, continuity or precision assumption enters. Equations are free.

**Exposure and first test.** I previously reviewed mixed cuts, fixed prices, signed rank, bounded patterns, binary arrays and simultaneous kernel ranks. I knew the model and some support, order and tie arguments and had seen search snippets and directory listings. I froze my objection before receiving the revision. All 27 pinned file hashes matched. I checked the claimed implication and the steps it needs in [redesign](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/redesign.md), [ratio](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/ratio.md), [slice](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/slice.md) and [model](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/model.md). The other grouped statements are outside this verdict.

## Why small regions alone fail

The first test was whether narrowing a region around a pure boundary point could remove all incompatible zeros. Take $`n=36,r=3,k=9`$. The 36 pair indicators on triples are target columns by using $`s=t=0`$ and a two-element word. Singles and the constant belong to their span by summing incident pairs and then all pairs. The exact independence check below gives $`d=36`$.

Fix $`A_0=\{0,1,2\}`$ with labels numbered from zero. Its vertex in the hull of pure prices has a nonsimplicial tangent cone. In fact for any distinct triples $B,C$ the function $`|A\setminus B|\,|A\setminus C|`$ on triples is quadratic, hence a linear reading of the pair coordinates. It exposes exactly the edge between $B$ and $C$ by minimization. There are 83 incident edges in affine dimension 35.

For $`0\lt\epsilon\lt1`$ take a segment with endpoints zero and a point with reading $`\epsilon-|A\setminus A_0|`$. Set its $t$ coordinate to $`-\epsilon`$ and the $`s v_i`$ coordinates outside $`A_0`$ to one, with other entries zero. Every mixture in its winning region has mass at most $`\epsilon`$ away from $`A_0`$. Yet it contains the full-dimensional simplex of rows $`(1-\epsilon/3)e_{A_0}+(\epsilon/3)e_B`$ over all triples $B$. Mark the following entries, all with target loss zero at $`A_0`$ and one at their indicated pure row.

* For each of the 27 other triples $B$ containing zero, use mode $`(0,1)`$ and the word on $B$. Within this group the off-diagonal entries vanish since distinct triples intersect in one or two labels.
* For each of the 20 pairs from the seven labels outside $`\{0,3\}`$, omitting $`\{1,2\}`$, use mode $`(0,0)`$ and that pair. Add label 3 to obtain the row triple. The pair columns again have zero off-diagonal entries within this group.
* Across groups, if the pair column is positive on the first triple, their intersection contains that pair. The first column therefore vanishes on the second triple.

On the diluted rows these 47 entries stay positive, with at least one cross zero per pair. Each nonnegative product covers at most one mark. Thus the region can be arbitrarily small with nonnegative rank at least 47. This is an adverse example for localization by size. The proof instead controls relative values including vanishing ones.

## Paying for small positive entries

I checked the common parameters in the redesign before using the multiplier argument. Take integer widths by rounding the input bounds down. Write $`U(y)=(u_A(y))_A`$. Use two affine sections of the unit simplices $`\{z\ge0:\sum z_i\le1\}`$ in dimensions $a,b$, with affine physical maps $`P_-,P_+`$. Here and below a section includes its boundary.

1. For the negative section take slacks of one lifted preimage per vertex. Rescale together into the simplex and take their affine hull intersected with the simplex. The physical output is affine on these slacks. Any change preserving all slacks and free equations is a line direction, whose image vanishes by boundedness of $Q$. Conversely an affine combination with nonnegative slacks gives a feasible lift. This also works with unbounded fibers.
2. For the positive section do the same with the joint factor columns. On their affine hull the readings $`U(p(x)+z)`$ are well defined affinely by the pure-row identities. They lift through any linear right inverse onto the image of $U$. At any mixture the affine reading is at most the negative support on the section, by nonnegativity of the factor coefficients and section coordinates.
3. Impose nonemptiness, and for each negative section vertex $z$ and word $x$ require some positive section point $y$ with $`U(P_+y)=U(P_-z)+U(p(x))`$. This holds by convex interpolation. For each positive section vertex require one negative section point dominating its readings coordinatewise. Indeed the negative reading image minus the nonnegative orthant is closed by compactness. Strict separation from this set would give a nonzero nonnegative separator, hence a violating mixture.

These conditions suffice after changing parameters. The zero word and domination make the two mixture supports equal. Each new negative image vertex has a section vertex above it. At the specified positive witnesses, the $`b+1`$ simplex slacks paired with nonnegative supporting multipliers therefore give the entire joint table. The new negative price is at most $`a+1`$. Dimension zero on that side is allowed.

There are $`O(m^2)`$ shared parameters for the two systems of equations and two output maps. For a section in dimension $j$, at most $j$ equations remain after eliminating redundancy. For signs, take all square bases and bordered residual determinants of the section systems. Also take them on the bounded two-section systems for each pinned vertex basis and word equality or domination condition. Fix the vertex using its basis equations. A feasible compact system has a vertex where tight and equality rows span, so testing these signs detects feasibility even with redundant constraints. Each slack is the bordered determinant divided by the basis determinant, including the final simplex slack. Use denominator one in dimension zero. The witnesses need no shared parameters.

The determinants have order at most $`a+b+1`$, degree $`O(m)`$ and integer coefficient bit size $`O(m\log m)`$ by expansion of affine entries with polynomially bounded integer coefficients. At most $`2^{\mathrm{poly}(m)}`$ polynomials occur because rows and words have at most exponential count in a polynomial of $m$ and a basis uses at most $`a+b`$ rows.

### Independent radius check

Retain one feasible sign pattern. Impose zero equalities for zero determinants. For each signed positive determinant $f$ impose $`H f\ge1`$, $`H\ge f`$ and use one $`H\ge2`$. This closed system is feasible. The pinned [Basu and Roy, Theorem 4, arXiv v1, p. 4](https://arxiv.org/pdf/0911.1340v1#page=4) ends with the sign-condition conclusion. The [authors' later text, Theorem 4, p. 5](https://www.math.purdue.edu/`sbasu/jsc_final-06-05-10.pdf#page=5) explicitly includes weak signs.

I also checked the needed conclusion using only their [algebraic Theorem 2, p. 4](https://www.math.purdue.edu/`sbasu/jsc_final-06-05-10.pdf#page=4). Choose a feasible point with a maximal number of tight inequalities. Sum the squares of all equations and these tight polynomials. In the component of its zero set through this point the feasible subset is closed, and open there too since all the remaining inequalities are strict at every feasible point of the component. Thus the component stays feasible. A vacuous zero polynomial would need no bound.

This one integer polynomial has $`O(m^2)`$ variables, degree $`O(m)`$ and polynomial coefficient bit size, allowing the logarithm of the number of terms. For $v$ variables, degree $e$ and bit size $L$, the theorem gives a meeting radius with logarithm at most $`(L+1)(2+e)^{O(v)}`$ up to polynomial factors in $v$. Hence a realization exists with

```math
2\le H\le 2^{2^{O(m^2\log m)}}.
```

Choose each positive witness as a vertex of its pinned system. All its positive simplex slacks are at least $`H^{-2}`$ and at most one. Dividing a used coordinate by its sampled maximum only raises its positive entries. Thus after including a later cap slack we can take $`\eta=\min(1/2,H^{-2})`$. This bound concerns a new realization. The input coefficients can be arbitrarily ill conditioned.

## From a shared optimizer to separated scales

Denote the redesigned negative body so far by $`Q_0`$. Use the normalized joint columns just obtained, omitting unused coordinates. Take their affine hull in the nonnegative orthant, capping the sum by twice the number of coordinates. Normalize this cap to have right side one. The sample slacks of the cap belong to $`[1/2,1]`$. The sample average is strictly feasible. Parametrize the hull and discard constant rows. Write the result as $`Ay\le g`$ with $`1\le l\le b+2`$ rows and affine output $`Ly+p_0`$ giving the prescribed readings. This is a bounded full-dimensional section in its own coordinates. Its dimension is positive since target readings vary. Its support at every mixture equals that of $`Q_0`$ by the original affine identities and zero word.

Set $`K=d!(n+1)^{2d}`$. In an independent list of original target columns on pure masks, coefficients expressing another such column in their span have magnitude at most $K$. Use a nonsingular integer minor and Cramer's rule. For my check I spend a finer mesh than the pin and set

```math
\delta=\tau=\frac1{100dK},\qquad
\beta=(1+\delta)^{1/l},\qquad
J=\min\{j\ge1:\beta^{2j-1}\ge l/(\eta\tau)\}.
```

Here $J$ is integral. For every neighboring pair of positions add a separate point of the convex hull of the knots $`(\beta^{-j},\beta^j)`$ for integers $`0\le j\le J`$ to those two coordinates. Start with $`(3i\beta^J)_{i=1}^l`$. The vectors remain strictly increasing. Take the convex hull $B$ of all their permutations.

* For $N$ consecutive knots starting at zero, use the first $`\lceil N/2\rceil`$ and $`c=\beta^{N-1}`$. From a point $`(u,v)`$ there take $`(u-h/c,v+h)`$ for $`0\le h\le cu-v`$. The endpoints are the original and reversed copies. Convexity and these segments give exactly the desired hull. Thus two inequalities per halving suffice.
* Reverse a fixed sequence of adjacent comparisons that sorts by successive passes. At sorted outputs $`u\le v`$ preserve the sum and put the first input between them. Each step permits only convex combinations of the two permutations. Every genuine permutation sorts forward. This works for a variable sorted vector as well. The elementary $`O(l^2)`$ comparisons suffice here.

Therefore $`\mathrm{xc}(B)=O(l^2+l\log(2+J))`$. Since $`J=O(1+(l/\delta)\log(l/(\eta\tau)))`$ and $`\log K=O(d\log(n+2))`$, this is $`O(bm^2\log m)`$. Neither this estimate nor the proof requires a bound on the number of bits of the knots.

### Perturbation and ties

Use the additional polytope

```math
H_0=\{Ly+p_0:\exists v\in B,\ Ay\le g+t e-t^2v\}
```

with a generic fixed vector $e$ and sufficiently small $`t\gt0`$. At a prospective vertex basis the slack of every outside row is affine in the right side. If zero originally, its first derivative is nonzero for generic $e$ because the outside coordinate enters with coefficient one. Finitely many bases and bounded $B$ allow one $t$ that keeps strict feasibility and fixes every outside sign uniformly. Recession directions in each fiber are unchanged. Every surviving basis is simple, works throughout $B$ and was feasible at zero.

Fix a point of $`Q_1=Q_0+H_0`$ and a nonempty set of mixtures where it wins. In one fixed decomposition both components win on the entire set. A vertex $z$ of $`Q_0`$ in a fixed positive-weight decomposition of the first component thus wins throughout. For the second component fix one preimage and its $v$. The simultaneous maximizing face in that fiber contains a vertex. This holds for arbitrary sets of mixtures because the intersection contains the preimage and every vertex in a positive-weight decomposition of that preimage also works.

Use its common basis. At each mixture the objective gradient $`L^\top u_w`$ is $`A^\top\lambda`$ for nonnegative multipliers supported on that basis. The same basis works at every other $`v'\in B`$, with objective value

```math
u_w(p_0)+\lambda^\top(g+t e)-t^2\lambda^\top v'.
```

Thus $v$ minimizes all these multiplier lists, and the basis at zero optimizes every original objective. At the sampled column for each word and the one old vertex $z$, the old slacks $`f_x`$ give $`G_w(x)=\lambda^\top f_x`$. Every slack is zero or in $`[\eta,1]`$. This uses the fixed decomposition of the sum directly.

Choose any one permutation of knot choices with positive weight in a decomposition of $v$. It minimizes every list. Swapping inverted positions puts each multiplier list in nonincreasing order in this permutation. Comparing the selected knot $j$ with its neighbors gives

```math
\beta^{2j-1}\lambda_{i+1}\le\lambda_i,\qquad
\lambda_i\le\beta^{2j+1}\lambda_{i+1}\quad(j\lt J).
```

At zero use the sorted order for the first inequality. These are cross-multiplied bounds, valid at ties and zeros. Cut after each last knot $`j=J`$. Within a block multiply reference weights successively by $`\beta^{-2j}`$, starting at one. Chaining gives a factor at most $`1+\delta`$ in either direction relative to the reference weights times the first multiplier $`s_w`$ of that block.

Assign each word to the first block containing a positive slack. Its reference value $`r_x`$ is the dot product there against the reference weights. At the end $i$ of this block the leading contribution is at least $`\eta\lambda_i`$ while any tail is at most $`l\lambda_{i+1}\le\tau\eta\lambda_i`$ if a next block exists. Thus for any word $y$ in a later block, writing $`g_x(w)=G_w(x)`$,

```math
(1-\delta)s_w\le g_x(w)/r_x\le(1+3\delta)s_w,\qquad
0\le g_y(w)\le\tau g_x(w). \qquad (1)
```

All-zero words on the region may be removed and restored locally with zero columns. Each retained block has a row with $`s_w\gt0`$.

## Independent basis check

Work backwards through the retained blocks. Independence is always in the original space of functions on pure masks. Keep independent original columns $`y_\ell`$ spanning all later retained blocks and their nonnegative representations on the region. Within the current block fix one row $o$ with $`s_o\gt0`$ and put $`R_x=g_x(o)`$. These numbers are strictly positive by (1). In order of increasing $`R_x`$, extend the independent list by words $`x_0,\ldots,x_{j-1}`$, skipping dependent ones. Every skipped word uses only earlier choices. The first word must extend the list, since otherwise at $o$ the later terms alone have absolute sum at most $`dK\tau R_x\lt R_x`$.

For each current word we have

```math
g_x=R_x\sum_{i=0}^{j-1}c_i Z_i+\sum_\ell b_\ell g_{y_\ell},
\qquad Z_i=g_{x_i}/R_{x_i},
\qquad |c_i|,|b_\ell|\le K .
```

Indeed the current coefficients in the original basis are multiplied by $`R_{x_i}/R_x\le1`$ whenever used. At $o$ every $`Z_i`$ equals one. Thus $`S=\sum_i c_i\ge1-dK\tau\ge1/2`$ even with a signed tail.

On any row put $`s=s_w/s_o`$. By (1) the $`Z_i`$ lie between $`(1-4\delta)s`$ and $`(1+5\delta)s`$, by taking the two possible ratios of the endpoints in (1). The same bounds apply to $`g_x(w)/R_x`$. Put $`R_*=\min_x R_x`$ in this block. For $`i\gt0`$ let $`D_i=Z_i-Z_0`$. Use the following $j$ generators.

```math
\begin{aligned}
L_*&=\frac{2K}{R_*}\sum_\ell g_{y_\ell},\\[0pt]
V_0&=Z_0-2K\sum_{i\gt0}D_i-L_*,\\[0pt]
V_i&=V_0+4jK D_i\qquad(i\gt0).
\end{aligned}
```

Each $`|D_i|\le9\delta s`$. The word with reference $`R_*`$ has loss at most $`2R_*s`$, so by (1) the subtraction $`L_*`$ costs at most $`4Kd\tau s=s/25`$. Both types of generators are therefore at least $`(1-4\delta-54jK\delta-1/25)s\ge0`$. This includes $`s=0`$ and singleton blocks.

Set $`w_i=(c_i+2KS)/(4jK)`$ for $`i\gt0`$ and $`w_0=S-\sum_{i\gt0}w_i`$. For positive indices $`0\le w_i\le S/j`$ since $`|c_i|\le K\le 2KS`$. Thus $`w_0\ge0`$. Substitution now gives

```math
g_x=R_x\sum_i w_i V_i+
   \sum_\ell\left(b_\ell+2K\frac{R_x}{R_*}S\right)g_{y_\ell}.
```

All later coefficients are nonnegative. Substituting the previous nonnegative representations keeps all word coefficients fixed across the region. Each generator corresponds to an increase of one in the independent list, so the total is at most $d$.

**Check of the pinned basis.** The pin uses $`\delta=1/(100d)`$ and the same $`\tau`$. Its determinant maximization in the quotient bounds the normalized current coefficients by one. Lifting back and rescaling only current basis vectors leaves the original later coefficients unchanged, so the integer minor bound still applies to them. Evaluating at a positive row gives $`S\ge1-\delta-3d\delta-2dK\tau\ge1/2`$. Expanding the generators about the mean by $`4j`$ loses at most $`16j\delta s_w`$ in addition to the tail bound $`s_w/25`$. Its weights are nonnegative since $`(4j-1)S\ge j`$. I found no loss at zero rows or at tiny reference scores in (35)–(38).

## One dilation works for all points

The winning cells of vertices of $`Q_1`$ are closed polytopes covering the simplex. The union of the full-dimensional cells is closed and dense, since the finitely many lower-dimensional cells have union with empty interior relative to the simplex. Every nonempty cell is contained in a full one. At a relative interior point of the former choose a full cell containing that point. The latter vertex's deficit is affine and nonnegative on the former cell. Vanishing at the relative interior point forces vanishing throughout.

On any full cell the target rows span the global row space by affinity. Thus the ordinary rank there is $d$, and the preceding upper bound is exact. For each vertex $v$ fix a full cell containing $`K^{Q_1}_v`$, arbitrary if empty. Use its $d$ nonnegative word functions $`f_i`$. They must be a basis for the row space. Every target row therefore has unique signed coordinates $`c_i(w)`$ in that basis, affine on the entire simplex and nonnegative on $`K^{Q_1}_v`$.

Write $`T_w=T^{Q_1}_w`$. There is a finite $`C_v\ge0`$ such that

```math
c_i(w)\ge-C_v T_w(v)
```

for all rows and indices. If the winning cell is empty use compactness and its strictly positive minimum deficit. Otherwise apply the affine Farkas lemma on that cell. Besides the simplex constraints its inequalities are $`u_w(v)-u_w(j)\ge0`$ for vertices $j$. Thus each coordinate is a function nonnegative on the simplex plus a nonnegative combination of those differences. Each difference is bounded below by $`-T_w(v)`$. Take the largest sum of coefficients. The pin obtains the same estimate by interpolation over the finite cell vertices, valid since the deficit is affine on each closed cell. Neither proof bounds the constant independently of the body.

For this vertex choose $`H_v\gt0`$ bounding $`\sum_i f_i(x)`$ on the finite word list. If $N$ is the number of vertices, fix one $`\gamma\ge\max(1,N\max_v H_v C_v)`$. For any $`p\in Q_1`$ pick a vertex $v$ of weight at least $`1/N`$ in a fixed convex decomposition. Then $`N T_w(p)\ge T_w(v)`$ for every row. With $`q_w=\gamma T_w(p)/H_v`$ use

```math
G_w(x)+\gamma T_w(p)=
\sum_i(c_i(w)+q_w)f_i(x)
 +q_w\left(H_v-\sum_i f_i(x)\right).
```

Every term is nonnegative. The one additional word function and the choice of vertex are independent of the row. For nonvertices the winning set is contained in that of every positive-weight vertex, so the regional bound also holds there. The bounds also hold at exact ties. The body $`P=\gamma Q_1`$ has these actual deficits at $`\gamma p`$, with unchanged winning cells. This proves both maxima, including nonvertices.

## Joint cost

Let $`p_H=l+\mathrm{xc}(B)`$. The lift of $`H_0`$ needs at most this many inequalities. Use the product of lifts and project by addition for $`Q_1`$. For each new vertex fix one decomposition and one lifted preimage of the added component. Its nonnegative slacks, paired with supporting multipliers at each mixture, supply its actual deficit. The optimum is attained, so there is no residual constant. Concatenate these columns with the old joint columns at the first component, extending by convex interpolation if needed. Deficits add at all mixtures. Thus the negative price and joint width are at most $`a+1+p_H`$ and $`b+1+p_H`$ respectively.

For the final dilation keep the same row vectors. From the joint columns $`F(x,p)`$ on $`Q_1`$ take

```math
F'(x,\gamma p)=F(x,p)+(\gamma-1)F(0,p).
```

The zero word adds exactly the required multiple of the deficit. This preserves the joint width bound. Scaling the output map preserves the lift price. Their sum is $`O(a+b m^2\log m)`$. This common payment is separate from the local dictionaries. A cheap starting table and a common dictionary at the local ranks remain open.

## Tests and formal coverage

[Boundary checks](boundary.py) use exact arithmetic on all 84 triples and all 2,048 assignments of the displayed bits. The remaining bits do not enter the prices. The small-region test checks 47 marks and all 1,081 cross pairs at the pure level and the diagonal after dilution for three scales.

For the test with flat walls, take triples choosing one label from each pair in either of the two lists

```math
((0,1),(2,3),(4,5)),\qquad ((0,2),(1,3),(6,7)).
```

In each cube the alternating sum of the eight pair rows vanishes since a pair sees at most two choices. Keep every triple except the first of each cube. The check verifies that these 14 rows extend to a basis of 36 pair rows by integer elimination. This proves the ordinary rank assertion used above. Each omitted triple has three negative and four positive unit coefficients, with disjoint supports across the two lists.

Let $`h_i`$ be the mixture coordinates in this basis of pair rows. They sum to one. Use a body with zero and points $`q_i`$ reading $`-\rho_i h_i`$, realized by linear functions of the physical pair coordinates. Put $`\rho_i=\epsilon`$ on the three negative indices from the first cube, $`\epsilon^2`$ elsewhere. Start with the uniform mixture on the 30 basis rows outside the six negative indices. At this tie move with weights $`u,v`$ toward the two omitted triples. The support becomes $`\max(\epsilon u,\epsilon^2 v)`$. This tests different rates of loss across the two groups of walls.

The cell of zero uses the pure target rows on the basis as its $d$ word functions. With $M$ the maximum sum of these functions, use $`\gamma=2M/\epsilon^2`$ and the same complement at zero and at $`(q_i+q_j)/4`$ for one negative index from each group. The latter point has weight at least half at zero. At $`\epsilon=1/7`$ and $`\epsilon=10^{-45}`$ the check passed all 65,536 translated entries across 32 point-row pairs. Before dilation the chosen formula had negative coefficients on 28 pairs. That observation rules out using those very coefficients without scaling. It implies no rank lower bound for other choices.

[RegionCheck.lean](RegionCheck.lean) verifies the reference-row bound, nonnegative weights, pivot expansion, nonnegative generators and tail correction. Its last two lemmas verify the surcharge bound given an affine certificate and the fixed complement identity. I replayed the pin's [Local.lean](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/Local.lean), [Ratio.lean](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/Ratio.lean) and [Slice.lean](https://github.com/amcnamara/research-complexity/blob/ba4565429874f80e54c594f736824f27498f147b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/Slice.lean) for the original scalar, expansion and interpolation checks. The seven new and twelve pinned declarations used only subsets of `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The section equivalence, external radius input, perturbation, basis selection, induction, Farkas application and overall cost are hand arguments.

The pinned exact tests passed, including 4,896 direct word checks, 1,715 signed cases, 2,880 section entries, 144 signed residuals, 92,988 ordered comparisons and 32,384 anchored slices. The pin's small examples include a three-mask model. The separate boundary checks above use the required size-three layer. Only the stated two rank conclusions and joint price are reviewed.

Run from the repository root with the checkout's mathlib build.

```sh
set -eo pipefail
dir=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group
rev=ba4565429874f80e54c594f736824f27498f147b
for f in test_local.py test_redesign.py test_ratio.py test_slice.py; do
  git show "$rev:$dir/$f" | python3 -B -
done
for f in Local.lean Ratio.lean Slice.lean; do
  git show "$rev:$dir/$f" | (
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  )
done
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-regions
python3 -B "$d/boundary.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/RegionCheck.lean"
)
```

## Comparison and limits

[SF-PIN, Sections 1–2](https://github.com/amcnamara/research-complexity/blob/c196584f8e55e25da36f050f5be18122e70b62f2/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-pin/faces.md) uses perturbed right sides and ordering to obtain nested exposed faces given a lift of a full sum. Here the starting resource is a mixture dictionary. The adjacent ratios control positive magnitudes as well as zeros. The first adverse test uses the standard [fooling-set criterion discussed by Fiorini et al., p. 17](https://arxiv.org/pdf/1111.0444v2#page=17).

[Kaibel and Pashkovich, Proposition 2, p. 5](https://arxiv.org/pdf/1011.3597v1#page=5) gives the reflection principle. [Goemans, Theorem 3, p. 4](https://math.mit.edu/`goemans/PAPERS/permutahedron.pdf#page=4) treats sorting networks for the permutahedron. The explicit segment and variable-output arguments above check the uses here. [Gillis and Glineur, Theorem 1, p. 4](https://arxiv.org/pdf/1009.0880v1#page=4) relates restricted nonnegative rank to nested polytopes. That correspondence alone supplies neither the common redesign nor its price.

I searched programs and historical and semantic matches on optimizer regions, exposed faces, multiplier order, nonnegative rank and nested simplices. The local historical index warned of staleness. The academic snapshot included CS S2AG of 10 November 2026, arXiv 316 through 29 December, July 2026 Crossref links and selected updates. I sampled references and citations for `arXiv:0911.1340`, `arXiv:1009.0880` and `arXiv:1011.3597` and their [radius](https://doi.org/10.1016/j.jsc.2010.06.009), [rank](https://doi.org/10.1016/j.laa.2012.06.038) and [reflection](https://doi.org/10.1007/978-3-642-20807-2_23) publication identifiers. Coverage was incomplete, with no S2AG identifier returned for the rank paper. For the external radius input I checked the 6 November 2009 preprint and the authors' 5 June 2010 manuscript for the 2010 journal article. The version-specific formulas differ. Only their common growth bound is used. Priority remains open.

The resulting polynomial overhead can exceed a more restrictive starting budget. Any further inference about a cost shared across regions needs a separate argument. Neither a general lower bound for the joint table nor its polynomial affordability follows from these local ranks.
