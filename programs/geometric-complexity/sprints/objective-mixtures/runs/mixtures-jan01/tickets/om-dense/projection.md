# A large invisible kernel can disappear on the first exposed face

DENSE · [fixed mixture model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. The [width test](directions.md) at `839bf9d0ffee6cdb042a145ee883d67cd28ac92b` leaves a natural response. Project a dense section with a large kernel, with high branchwidth even in the directions invisible to all the masks. Here is an obstruction to that response and a costed example. The obstruction applies to all real lifts with the stated rank property. The minimum over arbitrary projections is open.

## A necessary condition on the same row indices

Use $M,P,H$ as in (2) of the width test for the **negative** table, on $a$ coordinates. Let $b$ be the joint width and $`D=n(n+1)/2`$. The statement also allows the zero-word factors as the negative representation. Write $`H_{\bar I}`$ for the subspace supported off $I$, $`H|_I`$ for the coordinate projection, and put

```math
 \nu_I=|I|-\dim(H|_I),\qquad
 \rho_I=\dim H-\dim(H|_I)=\dim H_{\bar I}.
```

Choose any $`u=3\lfloor r/3\rfloor`$ independent positions as in [the tied cube](slices.md#putting-the-cube-inside-one-negative-face), one coming from a complementary pair, the others free. Add a pin, with all remaining labels zero. At a generic positive average of **all** masks tight on those words take $I$ to be the positive support of a negative row coefficient vector satisfying (2) and representing the row. The following bounds hold for every such support at that generic price.

* With $`t=\lfloor r/2\rfloor`$ and the error from [the cube proof](slices.md), one has $`\nu_I\ge \binom t2-e(t+1)`$.
* The finite negative bound (3) of [the width test](directions.md#finite-charge) holds again with layer size $`r'=u/3`$, the same $a$, joint allowance $`b'=b+u+\binom u2`$ and width allowance $`w'=w(H_{\bar I})+u+1`$. The tree can be optimized anew on the restricted kernel.

Consequently for polynomial $b$ and $`a=O(D\log D)`$, at that **same** support

```math
 \nu_I=\Omega(D),\qquad
 \rho_I\ \ge\ w(H_{\bar I})=
 \Omega\left(\frac{D}{\log D\,(\log\log D)^2}\right).
 \qquad (1)
```

Even when allowing larger negative budgets, if on every eligible support either $`\nu_I=O(n)`$ or $`w(H_{\bar I})=O(n)`$, polynomial $b$ requires $`a=\Omega(n^3/(\log^4 n\,\log\log n))`$. At $`a=O(D)`$ this same alternative forces $`b\ge 2^{\Omega(n/\log n)}`$. Indeed the first possibility forces $`e(t+1)=\Omega(n^2)`$, and the second uses the residual width bound. A full spark family of coordinate restrictions on $H$ has rank $`\min(|I|,\dim H)`$ on every set. Hence one of the two quantities $`\nu_I,\rho_I`$ vanishes there. Full spark is sufficient for exclusion even if the global hidden width is large. Equation (1) also requires substantial deficits from this ideal rank behavior.

### Proof

Choose the mixture generically inside the specified simplex. First avoid all proper tie hyperplanes of the finite negative vertex list. For each possible support set, consider the mixture vectors in this simplex admitting that support. Discard their linear span if it is proper in the coordinate space of the tight masks. This discards only finitely many proper subspaces, whatever the rule for choosing coefficients. Thus each support remaining at the chosen price occurs at mixtures spanning that coordinate space. No continuity of the coefficients is required.

Each such coefficient vector is supported on $I$ and annihilates $H$. The space of these linear functionals on the original coordinates has dimension at most $`\nu_I`$. Their restrictions to $M$ therefore have rank at most $`\nu_I`$. By (2) their restrictions span all evaluations at tight masks on $PM$.

Among the zero fillers choose $t$ positions. The pure pair monomials on those positions span a space of dimension $`\binom t2`$ even on the tight masks. Test just the pin with any two chosen positions, padding with other fillers. There is room since there are $`3r-u-2`$ fillers. The span of these monomials lies in $PM$ up to codimension $`e(t+1)`$. Indeed use a separate word cube with these $t$ positions free, one complementary pair and a pin. Four word differences there give every such pair monomial. Apply the cube lemma to this separate cube to bound the deficiency in $PM$. This proves the first claim without presuming full-dimensional negative motion.

For the second, put $`M_0=M\cap\mathbb R^{\bar I}`$. The spanning mixtures for $I$ above show $`PM_0\subseteq W`$, where $W$ consists of quadratic readings vanishing on the tight masks of the **original** cube. Every negative column winning at the chosen mixture has zeros on $I$ by nonnegativity. Thus differences of winning columns belong to $`M_0`$.

From this price move one sufficiently small common fraction $\epsilon$ toward each mask consisting of $`r'`$ independent positions padded by fixed original zero fillers to size $r$. For all mixtures of the new prices the only possible winners are among the original winners, by strict gaps and finiteness. On those original winning vertices, dividing deficits by $\epsilon$ gives precisely their deficits for the padded readings restricted to those vertices. The chosen words give the full $g$ table on the smaller layer after that division. The common zero word still supplies the negative deficits. If the remaining target words are included, their extra single and pair terms cost at most $`u+\binom u2`$ by the [model](../../../../MODEL.md#a-direct-realization-on-the-original-bits). Restricting to the convex hull of the padded reading vectors is legitimate. Each is represented by a point in the smaller moment space using the coefficients of its quadratic. Keep one original column for each vertex of this image.

The original negative coefficients at the new mixtures divided by $\epsilon$ satisfy the smaller (2) on $`M_0`$. Indeed the starting reading is zero there, and so the new map on $`M_0`$ is $P$ followed by the padded evaluations. The possible increase in kernel dimension beyond $`H_{\bar I}`$ is at most $u+1$. The cube lemma identifies $W$ injectively with all quadratics on the independent positions. Restricting them to the layer $`r'`$ keeps at least $`\binom u2`$ dimensions by independence of pairs on the layer, as proved in [the section example](segments.md#the-width-is-real-but-most-of-it-is-visible), for sufficiently large $u$. This leaves at most the constant and $u$ singles in the dimension loss. At each cut, enlarging a subspace by $j$ dimensions raises its charge by at most $j$ because neither supported subspace can shrink. Apply the width bound on the smaller layer with this allowance. This proves (1). A generic restriction to a sublist without the whole-space assertion about $W$ could lose many more directions.

## One projection with high hidden width

Modify the [segment example](segments.md) at `ba570853c34418fbcf763174913c108e2cc76a42`. Keep its notation, including $`d=\binom k2`$, $C$, the cap matrix, and $`\tau_e`$. Add $`z'\in[0,1]^d`$. For real $d$ by $d$ matrices $T,J$, replace the cap left side and pair term by

```math
 Cz+Jz',\qquad
 \sum_e \tau_e c_e\big(z_e+(Tz')_e\big).
 \qquad (2)
```

Choose $J$ strictly positive with all row sums below $1/100$ and $`\lVert C^{-1}J\rVert_\infty\lt1/100`$ in maximum absolute row sum. Choose $T,J$ so **any** $d$ rows of

```math
 \begin{pmatrix} -T\\[0pt] \mathrm{Id}\\[0pt] CT-J\end{pmatrix}
 \qquad (3)
```

are independent. Here the last block is the change of cap slack. These choices can be made even with the ties and strict preferences below. The visible coefficients still yield quadratic readings on the same masks.

**Nontrivial signs and ties.** Fix a mask $`A_*`$ and a pair $f$ outside it. Take all columns of $T$ sufficiently close to the unit vector at $f$. They can have all entries nonzero. Every added coordinate has both positive and negative bids at some pure masks, by taking a cut through $f$ or both endpoints of $f$. Require the first $`\lfloor d/4\rfloor`$ columns to be orthogonal to the bid vector $`(\tau_e c_e(A_*))_e`$. This vector has at least $`2r^2`$ nonzero entries from the cut alone. The hyperplane contains the prescribed center.

Here are details of existence. Every square minor of $T$ is a nonzero polynomial on the indicated product of column spaces. In a minor of order $h$, if all columns are constrained, $`h\le\lfloor d/4\rfloor`$, so projection of the hyperplane onto the selected rows is surjective. Otherwise the projected hyperplane has dimension at least $h-1$, enough for the constrained columns, and free columns can complete a basis. Avoid the finitely many polynomial zero sets in any open neighborhood within that product. Thus all minors are simultaneously nonzero, ensuring the property for the first two row blocks of (3). For each selection involving the last block, its chosen rows can complete the other independent rows since they vary freely with $J$. Avoid these finitely many additional determinant zeros inside the open set of small positive $J$. Both uses rely only on nonzero real polynomials having zero sets with empty interior, also immediate by induction on the variables.

**Cost and all columns.** The displayed lift has $`10k+5d`$ inequalities. On every segment the separate maxima are still attained together, since $`1.01(25r^2/8)/d+1/100\lt3/4`$ for $`r\ge8`$. This leaves room even for the whole new box at the previous sign choice of $z$. The $`\lfloor d/4\rfloor`$ tied new coordinates can therefore vary independently upstairs at $`A_*`$. The previous interpolation and nonnegative factors work unchanged with $`z'`$ fixed, adding just its upper and lower slacks with the positive and negative parts of $`T^\top(\tau_e c_e)_e`$. Thus joint width is at most $`4+26k+20d`$ on the entire union of segments. At the uniform mixture, with other variables fixed, all caps are tight at the unique optimal $z$ since subtracting $`C^{-1}Jz'`$ from the previous optimizer stays strictly inside the box. The dense coupling affects actual support.

**Hidden charge.** Use the full direction space of this lift's slacks. It contains the invisible graph $`(\Delta z,\Delta z')=(-Tx,x)`$ with the other variables fixed. Denote its slack image by $G$. Then $`G\subseteq H`$ and $`d\le\dim H\le d+6k`$, using the same rank lower bound $d-k$ for the original pair readings. In any tree, mark the lower bounds of $z,z'$. A balanced edge and the first two blocks of (3) give $`w(H)\ge2d/3-6k`$ by the same two-span calculation as in the section example. In particular the growth is linear in $D$ even on the kernel.

At any eligible support $I$ in the first theorem, each row in the support is tight above one common winning vertex. Both bounds of a single box coordinate cannot occur. Let $j$ count the members of $I$ among bounds of $z,z'$ and cap rows. By (3) they have rank at least $`\min(j,d)`$ on $G$, ignoring row signs. There are only $10k$ other rows. If $`j\le d`$, then $`\nu_I\le10k`$. Otherwise $`\rho_I\le6k`$. Thus the full table requires $`b\ge2^{\Omega(n/\log n)}`$ even allowing arbitrary new factors, kernel corrections and ties. An exact upper bound on the same body is $`10k+5d+\binom kr`$ by its lift slacks and one target coordinate per mask. All arguments test the mixture family with the known winner. No step assumes a particular correction across prices.

The obstruction concerns a projection admitting **one** such small presentation. A general redesigned body need not have it. To evade this argument a small projection must allow many dependencies among the used rows on the hidden space and still leave large hidden width on the unused coordinates after exposure. The two requirements are simultaneous. Their charges cannot be added over different exposures without controlling reuse.

## Comparisons and verification

[SWITCH](../om-switch/intersections.md) at `8a3ab0c9cbda7b7aab9a5485105c301ad301b9f8` uses hidden changes measured on indices common to two different tests. It gives a stronger direct-section estimate than the basic width bound when only total dimension is used. [SPLIT](../om-split/cuts.md) at `79c4132cc10d976fa0da8ae0cf31d9fb11b946eb` uses ordered pairs of exposed faces and marked payments. Its [interval control](../om-split/intervals.md) at `ecc6ead3f80c6b1e79a12d635f2053db8c27e0da` shares those cuts cheaply. Here one coefficient support must exhibit both many dependencies and high width of the invisible space shortened to the unused indices. Neither of those previous statements is used as a premise.

The terminology for full spark follows [Alexeev, Cahill and Mixon, v2, Section 1](https://arxiv.org/pdf/1110.3548v2#page=4). The determinant argument was given directly because some columns obey a tie equation and both boxes interact with the same caps. The academic snapshots described in [the width test](directions.md#reproduction-and-attribution) returned citing records for both arXiv and DOI lookups but no S2AG reference list for this paper. No priority claim follows.

With `python3 -B projection.py` in this directory, [exact checks](projection.py) verified 22,062 nonzero minors modulo a prime for small matrix fixtures with one tied column and 32,015 instances of the support size dichotomy. Those fixtures test algebra independently of the large label counts. The lift, genericity argument, full-dimensional estimates and restriction are by hand, with the supporting Lean coverage in [the section test](segments.md#checks) and [width test](directions.md#reproduction-and-attribution). Independent verification is open.
