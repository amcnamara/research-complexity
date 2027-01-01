# Prescribing the row weights alone can make exact repair expensive

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The [cut construction](cut.md) at `ec77a756a983bc41cdadded4829f2ad33a7406b2` identifies the price of a change with a shifted Hamming price. Here the physical body needs **no change at all**. The obstruction survives an arbitrary new body once the row weights are fixed. We only use one sign of the residual.

## Result

Use the [original comparison body and colors](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd`. Write $`k=3r`$, $`r=\lfloor n/12\rfloor\ge3`$, $`d=\binom{k}{2}`$, $`m=\binom{r}{2}`$. The genuine pair hull $X$ is in the plane of sum $m$. Let $F$ denote the number of maximal simplices in its barycentric subdivision, one for every maximal flag of faces. Fix an integer $`h\ge1`$ and any sufficiently small positive rational $`\delta`$. There are $`2^{hF}`$ different continuous maps $`\beta:X\to\mathbb R^d_+`$ of total weight one, each uniformly within $`\delta`$ of the original color vector in maximum norm. They have the following properties.

* On the **same** polynomial-lift body every map gives an exact contact payment with the optimal $d$ terms. The column generators are losses at genuine prices. On each closed price cell all weights are affine and the same weights pay every tie. The positive coordinates on every row are unchanged.
* Keep one of the maps. Allow **any** polytope $Q$, at unrestricted physical cost, and **any** new column coefficients giving $`H(w,x,v)=\beta(w)^\top g_{xv}`$ on the full table with exact agreement on all contacts. Put $`R=M-H`$. For at least a fraction $`1-2^{-hF/2}`$ of the maps, simultaneously for all those choices, all $`L\gt0`$ and either sign, the width on the vertices of all closed price cells satisfies

```math
 \mathrm{rank}_+(LT\pm R)\ \ge c\min\{(hF)^{1/3},\sqrt F\}.                                    \qquad (1)
```

Here $c$ is an absolute positive constant for all sufficiently large $d$, and a matrix with a negative entry has infinite cost. The bound holds using just the $d$ pair words at each vertex. In particular by [local absorption (1)](local.md#1-the-finite-test-and-its-exact-absorption-cost) at `7c8060d12869136778151bae7eda932f29499a4b` it applies to the sum of deficit terms and supported signed corrections. This allows any refit of the numerical deficit dictionary.

We have $`d!\le F\le d!(d-1)!`$. For every map the original body gives an upper bound $`2Fd(2g+2d)`$ on this last sum for **all** words and losers, where $g$ is the polynomial number of original graph maxima. Thus even $`h=1`$ gives worst cost $`2^{\Theta(d\log d)}`$ in this family, after optimizing over bodies and columns. By comparison, on that body the exact full table has width at most $`2g+4\cdot2^k`$, by paying the deficits and grouping by word. A polynomial-width contact payment with **different** rows admits supported repair for at most twice that width by [the replacement comparison](local.md#3-refitting-the-deficit-dictionary).

The maps use arbitrary independent labels on the flags, with no charge for a description of the row functions. These statements give no lower bound of this size when the designer can choose new row weights as well. In particular the cost for the unperturbed weights is open. See [their grid test](colors.md) at `9f308093bdb9ee861eb4e379b9c183ac9b8f4c38`.

## 1. The original comparisons see the smallest weight

On a maximal simplex $S$ let $Z$ have the corner means $`z_i`$ of its nested faces as columns in dimension order, starting with color zero. The color weights are $`\alpha=Z^{-1}w`$. Write $`m_i`$ for the number of vertices of the face of color $i$. Replacing $`z_i`$ by $`m_i z_i`$ gives an integer matrix $A$. Thus $`\alpha_i-\alpha_j`$ has the sign of the integer form obtained from the difference of rows $i,j$ of $`\mathrm{diag}(m_i)\mathrm{adj}(A)`$ times the sign of the determinant of $A$. Its one-norm is at most

```math
 2d\,2^k (d-1)^{(d-1)/2} 2^{k(d-1)}
       \le d!\,2^{k(d-1)}=H_0 .
```

The first bound is Hadamard on the minors. For the second, writing $`p=d-1\ge35`$, we have $`p!/p^{p/2}\ge(\sqrt p/\mathrm e)^p\ge 2^p\ge2^{k+1}`$. This is within the **original** comparison budget. For a vertex with nonempty winning region choose a simplex containing that region as in the original proof. Pick a minimum color at a relative interior point. Every relevant difference has a weak sign throughout. A difference zero at that point stays zero on the entire region by affinity and relative interior. Thus this index remains a minimum even on the boundary.

## 2. A separate label on every flag

For each $S$ choose $`a_S=\delta i_S/2^h`$ with $`0\le i_S\lt 2^h`$ an integer. Let $`e=e_0-e_1`$ in the color basis. On $S$ use

```math
   \beta(w)=\alpha(w)+a_S e\min_j\alpha_j(w).                      \qquad (2)
```

These definitions agree on intersections because the minimum vanishes there. Take $`\delta\lt 2^{-k-2}`$. This preserves total weight and exactly the positive coordinates. The centroid $`w_S`$ of each simplex has $`\alpha_j(w_S)=1/d`$ for all $j$, so $`d\beta_0(w_S)-1=a_S`$.

At vertex $v$ use its chosen simplex $S$ and minimum index $j$. A vertex with empty winning region may use any such pair. Formula (2) is affine on the entire cell, including ties between simplices and ties between minima. Set

```math
 Z'_v=Z(I+a_S e e_j^\top)^{-1}
   =Z-\frac{a_S}{1+a_S e_j^\top e}(z_0-z_1)e_j^\top .
```

The changed column at $`j=0`$ moves toward $`z_1`$. At any other $j$ the two vertices of the first edge both have mass at least $`2^{-k}`$ in $`z_j`$. The change transfers at most $`\delta/(2(1-\delta))`$ mass from one to the other since $`z_1`$ is their midpoint. Thus every column remains in $X$. At contacts $`Z'_v\beta(w)=w`$ exactly, including at an intersection with a different chosen simplex. Evaluating word losses on these new columns gives the desired nonnegative payment. The [universal triangle](../tp-escape/flags.md#1-a-triangular-contact-family-for-every-body) gives optimality.

## 3. One sign already determines the row map

This part works for **any** prescribed probability vector $`\beta(w)`$ of length $d$ giving exact contact payment on the whole continuum. Project a redesigned body to pair coefficient space as in [the local test](local.md#1-the-finite-test-and-its-exact-absorption-cost), so $`T_v=h_Q(w)-w^\top v`$. One can equally keep all original columns with the projected scores. Denote by $`G_v`$ the $`d\times d`$ matrix of the new coefficients on mode $00$ pair words. On the cell where $v$ wins,

```math
                         G_v\beta(w)=w .
```

For every cell of full relative dimension $`d-1`$ the prices there span $`\mathbb R^d`$ since they have fixed nonzero sum. Thus $`G_v`$ is invertible, the weights span as well, and

```math
           \mathbf1^\top G_v=m\mathbf1^\top                        \qquad (3)
```

by testing on those weights. Every price belongs to at least one such closed cell. Indeed the lower dimensional cells are a finite union with empty relative interior, and the full cells are closed. Thus at every price we may use a full cell winner even if many other vertices win there too.

Suppose one signed choice $`LT+\epsilon R`$, $`\epsilon\in\{-1,1\}`$, has nonnegative width $b$ on the prescribed finite rows. On a full cell, $`\beta(w)=G_v^{-1}w`$, so the **whole** matrix row is affine there, including all losing columns. Interpolate from the cell vertices with the same weights for all columns. The given nonnegative factors therefore extend to every price. Write $`D_v`$ for the $`d\times b`$ block of column coefficients at the pair words of $v$. For a fixed $`w\in X`$ consider the following linear system with variables $`z\in\mathbb R^d`$, $`t\in\mathbb R`$ and $`c\in\mathbb R^b`$.

```math
 \mathbf1^\top z=1,\qquad c\ge0,\qquad
 D_v c=L(t-w^\top v)\mathbf1+\epsilon(w-G_v z)
                   \quad\text{for all }v.                         \qquad (4)
```

At $`t=h_Q(w)`$, $`z=\beta(w)`$ the actual row gives feasibility. At any feasible point, sum the $d$ equations for **one** full cell winner. By (3) the result is $`dL(t-h_Q(w))\ge0`$. At the minimum of $t$ every entry of this nonnegative block must therefore be zero. Hence $`G_v z=w`$ and $`z=\beta(w)`$. This holds with either sign. No sign restriction on $z$ was needed.

In particular the equations recover the weights at all the rational probes $`w_S`$ without supplying a list of winning vertices, their scores or even the height of the physical body at those probes. Counting (4) will charge the residual width **alone**.

## 4. How many lists can (4) realize?

This uses [the common parameter count](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-common-rows.md) at `56e01f2d479891f298d765e8bae5ebde564714af`, here with an optimal output in place of membership. Put $`p=b+2d+2`$. Regard all equations of (4) first as linear forms in $`(1,w,z,t,c)`$. A basis of their span, padded to $p$ rows, gives at most $`p^2`$ real parameters. This compression is **simultaneous** over every probe and includes any choice of $Q$, coefficients, scale and sign. Pad smaller widths by unused positions.

For each probe there is an optimal vertex. Indeed the optimal face has fixed $`t,z`$ and the remaining coordinates are nonnegative, so the face has no lines. Equivalently move from an optimum along the nullspace of the active equations if necessary. Both short signs must preserve optimality and hence also $z$. One sign reaches another tight nonnegativity bound, increasing active rank. Repeat until the active rows span.

At each probe consider every candidate square basis in the variables $`(z,t,c)`$, from the compressed equations and the $b$ nonnegativity bounds. There are at most $`2^{2p}`$. Determinant signs, including zero, check nonsingularity. The signs of the Cramer numerators and the remaining constraints after clearing denominators check feasibility. Pairwise comparisons of feasible heights select a minimum. Finally compare $`d z_0-1`$ with the $`2^h-1`$ midpoints between adjacent labels. All decisions use signs of polynomials of degree $`O(p)`$ in the same parameters. For instance, two heights require the sign of the cross difference of their Cramer fractions and of both denominators. Tied optimal bases give the same output. The tests are fixed before any parameters are supplied. Their total number over all probes is at most $`F2^{O(p+h)}`$.

By the [Warren–Alon bound with zeros, Hrubeš and Talebanfard v1, Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7), padding by constants to at least $`p^2`$ tests, the log base two of the number of lists has upper bound

```math
                       O\big(p^2(p+h+\log F)\big).                 \qquad (5)
```

Let $`q=\min\{(hF)^{1/3},\sqrt F\}`$. Then $`q^3\le hF`$, $`q^2h\le hF`$ and $`\log F=o(q)`$. Also $`d=o(q)`$ by the flag count below. For $`b\le c q`$ with a sufficiently small absolute $c$, (5) is at most $`hF/2`$ for large $d$. Among the $`2^{hF}`$ maps, at most $`2^{hF/2}`$ have **any** such witness. This proves (1).

Thus one bit per flag already gives a cube-root bound, while $`h=\lceil\sqrt F\rceil`$ gives a square-root bound using rational choices. Compare [Fiorini, Rothvoß and Tiwary, v2, Theorem 3](https://arxiv.org/pdf/1107.0371v2#page=5) on generic polygons and [the positive lift count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/lift.md) at `6a97143d92065f502f62a5daffe5d6e04d14ba42`. The parameter principle and the two counting regimes are prior methods. What makes them apply here is recovery from a single signed correction by (3)–(4), with unrestricted physical redesign.

## 5. The scale of the obstruction

Every $`(d-1)`$-polytope has at least $`d!`$ maximal flags, by induction over its at least $d$ facets. For the upper bound forget one pair coordinate, a bijection on the affine hull since the sum is fixed. Triangulate the resulting zero-one polytope using its own vertices, for instance by pulling in a fixed order. This can be done recursively on each face by coning its first vertex to the triangulated facets missing that vertex, with the same induced order on all faces. Each full simplex has volume at least $`1/(d-1)!`$ by the integer determinant and all are in the unit cube. There are therefore at most $`(d-1)!`$ full simplices. Each original flag contains a nested choice of simplices of the corresponding dimensions. Start at its vertex and extend at each step inside the triangulation of the next face, which is pure. The original faces are recovered as the smallest original faces containing those simplices. Each full simplex has only $`d!`$ flags, proving $`F\le d!(d-1)!`$.

For the matching logarithmic order on the original body $P$, take each of the $Fd$ cones given by a simplex cone and a choice of least color. This costs at most $2d$ inequalities in the simplex basis. On the cone the homogeneous extension of (2) is linear. Add the original epigraph with height $t$ at cost $`2g`$. For every column the extended residual is linear in the price. It vanishes whenever $`t-w^\top v=0`$, since any nonzero price in this cone normalizes to a genuine mixture and the column then wins. The zero price has zero residual too.

At the finite generators of these polyhedral cones use one large $L$ to make $`L(t-w^\top v)\pm R`$ nonnegative everywhere, as in [the cone proof](local.md#3-refitting-the-deficit-dictionary). Homogeneous duality on each lifted cone gives width at most $`2g+2d`$ for both signs together on that piece. Use one piece per actual row and concatenate the factors. The converse of [local absorption](local.md#1-the-finite-test-and-its-exact-absorption-cost) recovers a single common deficit dictionary and supported corrections for at most twice the resulting width. This includes repeated deficit columns, overlaps of all pieces and all losing values at one common scale.

**Limit.** These are sharp orders in the exponent for this family of prescribed weights. Normalization, continuity, exact values at all ties, minimal contact width, genuine generators and proximity to the original formula do not guarantee a cheap repair. The argument cannot force a designer to choose those weights. The [fixed test for unrestricted redesign](grid.md) at `aacbdcb5295355dcec68e91ff18700c13400a3c3` is still open, as are polynomial cost for $`B(n)`$ and counting order. No upper bound for the virtual price follows. Author derivation, priority and independent review open.
