# What inversion costs in the displayed charts

**Decision on the [construction obligation](../../../../../../OBLIGATIONS.md), limited to the source audit.** The two classifications give existence. Neither bounds the minimum total inequality count by a polynomial in $n$. In the other direction, a large expansion cannot exclude a polynomial minimum. There are two separate failures.

* The [successive endpoint subdivisions](contact.md) already need exponentially many active simplex occurrences on cubes with linear row cost. On the sprint target they need $`2^{\Omega(D\log D)}`$ occurrences by the published count of exposed faces.
* Even the cheapest lifts of the **particular two grouped bodies** from some legitimate chart choices can cost arbitrarily much for one fixed square. The argument below counts actual edges after grouping.

Throughout, $`V(P)`$ minimizes the sum of the two real lift sizes in $`R=P+Q`$. A single pair must work for every signed real objective, including zero and all ties. Images are nonempty polytopes, affine equations are free and lift fibers can be unbounded. Both bodies, variables and projections can be replaced. No approximation, randomness or per-objective choice is involved.

## 1. What the primary editions establish

**Pukhlikov and Khovanskii.** [Russian original, 1992](https://www.mathnet.ru/eng/aa315), [English translation, 1993, pp. 341–344](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=5), external published result. Use Section 2, Theorem 2 and its Corollary 2, with real ambient space, integer coefficients on indicators and translations retained. Their interior is relative (p. 339). Degree is compactly supported Euler integral. Convolution of closed polytope indicators gives Minkowski addition since nonempty sections are compact convex. With $`I_P`$ denoting the closed indicator,

```math
I_A^{\star-1}=(-1)^{\dim A} I_{-\mathrm{relint}(A)},\qquad
\deg (I_R\star I_Q^{\star-1})=1 .
```

The sign uses the dimension of $A$ in its own affine hull. A point gives its reflected point with positive sign. Corollary 2 applies to degree-one units. Any integral unit has degree $`\pm1`$ by multiplicativity, so only an overall sign must first be fixed. For $`I_P`$, multiplying a normalized factorization by $`I_Q`$ gives exactly $`P+Q=R`$. In particular the full exposed faces satisfy $`F_R(u)=F_P(u)+F_Q(u)`$ because the two summand deficits are nonnegative.

The classical proof already uses endpoint information. The support map of a chain $`\sum_i c_i I_{P_i}`$ at $u$ is $`\sum_i c_i[h_{P_i}(u)]`$ in the group ring of the real additive group. A degree-one unit there is a single monomial. For a closed indicator its exponent is exactly $`h_P(u)`$. The corollary invokes decomposition of a positively homogeneous piecewise linear function as a difference of supports, with no lift estimate. [Pages 350–352](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=14) already discuss Radon injectivity and a separate cone expansion using a decomposition on which the given support is linear. That expansion indexes cones of every dimension and can involve unbounded cones. It supplies no inequality estimate for the two compact bodies.

**Benchoufi.** [v3](https://arxiv.org/abs/2604.23872v3), submitted 21 November 2026, PDF dated 24 November, external preprint. [Theorem 5.14](https://arxiv.org/pdf/2604.23872v3#page=23) characterizes invertible compactly supported integer-valued PL constructible functions on a finite-dimensional real vector space by a closed and a relatively open nonempty bounded convex polyhedral factor, up to sign. For open factor $O$ the corresponding negative body is $`Q=-\overline O`$. Unit degree one forces the sign $`(-1)^{\dim Q}`$. Corollary 5.15 concerns sheaves and adds a shift. The introduction takes real or complex coefficients there. Section 2 specifies characteristic zero. Neither the sheaf coefficient field nor the integrality of Euler values restricts the geometry to rational coordinates.

There is a ring issue in comparing the two statements. Compact support and local finiteness leave finitely many nonzero covering pieces. Cutting by their bounding hyperplanes inside a compact box and using inclusion–exclusion writes the function as an integral convex chain. Invertibility in a larger ring alone need not give an inverse in a subring. Here [Theorem 4.10](https://arxiv.org/pdf/2604.23872v3#page=14) gives the inverse by reflection and Euler duality. By linearity and [the classical star formula, pp. 343 and 353](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=17), each reflected closed indicator becomes a signed relative interior, again a chain. This explains the overlap in function-level content. The comparison invokes the preprint for this general passage only. Closed indicators need no such premise. Converting a stratification to a sum can itself expand it, as the classical alternating sum over all faces illustrates with $`3^D`$ nonempty cube faces.

## 2. Where support data enter

For a nonempty closed polytope $P$, write $`h_P`$ for its support function. Every nonempty section by $`u(x)=t`$ is compact convex, including supporting sections. Thus [Lemma 5.4 and Section 5.4.1](https://arxiv.org/pdf/2604.23872v3#page=17) specialize, after convolution with the chosen polyhedral ball $L$, to

```math
u_!(I_P\star I_L)= I_{[a(u),b(u)]},\qquad
a(u)=-h_P(-u)-h_L(-u),\quad b(u)=h_P(u)+h_L(u).
```

This holds at every nonzero real covector. Opposite scalings reverse the endpoints. The zero objective exposes the entire body. The ball must be undone at the end, contributing a negative factor $L$. For a closed indicator already containing zero it can be omitted. An addition $L$ cannot erase a failure of affinity of $`h_P`$ on a segment because the convexity deficits add.

The cover by compact patches itself need not be large. In $D$ coordinate charts $`u_i=1`$, the interiors of the boxes $`[-2,2]^{D-1}`$ cover projective directions by normalizing a coordinate of largest magnitude. These patches cost $`2D(D-1)`$ displayed side tests as chart data. The proof allows other finite covers. In each chart it requires a triangulation adapted to **both current endpoints**, then the heights at vertices of simplices meeting the patch. The [hat interpolation identity](https://bigwww.epfl.ch/publications/goujon2302.pdf#page=6) is applied with those heights already given.

On a simplex, retaining only selected nonnegative hats subtracts at most the current magnitude and subtracts it all on the patch. Thus a zero survives later subtractions. A change of chart rescales the level by the change of representative and exchanges sides for a negative scale. Each residual differs from the original by preceding cuts. Neither this identity nor the continuity lemmas supply an adapted subdivision or the initial heights from the family parameter. In the first chart these data already encode the target supports on the patch after removal of the known ball term. This dependence does not lower-bound the cost of obtaining any individual height.

## 3. Cost per cone in the printed expansion

The line case is separate in [Proposition 3.5](https://arxiv.org/pdf/2604.23872v3#page=8). For the chart argument write $`d=D-1\ge1`$. Fix a selected nonzero hat at vertex $v$ with positive height $H$ on one side. Use its actual triangulation in [Lemma 5.12](https://arxiv.org/pdf/2604.23872v3#page=22). This need not be the first triangulation if a compact sum has been subdivided again.

* A full star with $r$ maximal simplices has $Dr$ vertex references in a simplex list before sharing. The proof chooses an extra $d$-polytope $`Q_v`$ inside the star's visibility kernel with $v$ interior to $`Q_v`$. Write $q$ for its number of vertices. These are free geometric choices, with no encoded size specified.
* The displayed bases $`B_i=\mathrm{conv}(Q_v\cup\sigma_i)`$ have at most $`q+d`$ vertices each since $`v\in Q_v`$. For every nonempty $J$ the intersection $`B_J=\bigcap_{i\in J}B_i`$ contains $`Q_v`$. No subset vanishes through emptiness. With $`m_J`$ the sum of the facet counts of the constituent $`B_i`$ and $`k_J`$ the number of vertices of $`B_J`$,

```math
m_J\le \lvert J\rvert\binom{q+d}{d},\qquad
D\le k_J\le \binom{m_J}{d}.
```

A facet contains $d$ affinely independent vertices. A vertex of a full-dimensional intersection has $d$ independent active normals. These elementary counts price the displayed base lists only.

To check the cone identity, at height $`0\lt t\le H`$ the superlevel set of the tent on $`B_J`$ is $`v+(1-t/H)(B_J-v)`$. At $`t=H`$ all such sets are the apex. Below that level the same homothety commutes with intersections and unions. Visibility gives $`\bigcup_i B_i`$ equal to the star, and its scaled copy is exactly the corresponding hat superlevel set by barycentric coordinates. Inclusion–exclusion at each positive level and integration in the height give the signed tent identity, including its boundary values.

There are $`2^{r-1}`$ positive and $`2^{r-1}-1`$ negative occurrences. Listing every member of every subset writes $`r2^{r-1}`$ indices. Coincident bases can cancel, and the printed display does not require a minimal expansion. The special planar triangle needs only one positive term.

### Dual factors, sign and rows

For one upper tent use coordinates $`u_s(y)=y_0+\langle s,y'\rangle`$. In [Lemma 5.10](https://arxiv.org/pdf/2604.23872v3#page=20), the closed dual base $F$ and pyramid $K$ of this term have the following row counts. The hyperplane dual to the tent apex has equation $`u_v(y)=H`$. Avoiding all level-zero base incidences there means $`u_w(y)\gt0`$ for all $`w\in B_J`$, since at $v$ the value is positive. Taking closure gives

```math
F=\{y:u_v(y)=H,\ u_w(y)\ge0\ \text{for each vertex }w\text{ of }B_J\},\qquad
K=\mathrm{conv}(\{0\}\cup F).
```

Eliminating the equality for this count gives $`\langle v-w,y'\rangle\le H`$. Thus $F$ is affinely the scaled polar of $`v-B_J`$, full dimensional in its $d$-plane since $v$ is interior. Each of the $`k_J`$ vertices gives a facet by polarity. The pyramid has those $`k_J`$ side facets and one base facet. Its display replaces the equality by $`u_v(y)\le H`$. Nonnegativity at $v$ follows by convexity, and equality to zero there forces all coordinates to vanish since $v$ is interior.

With the classical inverse, the normalized upper term in Proposition 5.13 is

```math
(-1)^d I_{-K}\star I_{\mathrm{relint}(F)}
=I_{-K}\star I_{-F}^{\star-1}.
```

As a sign check, $`-F`$ is a face of $`-K`$. The upper support difference in chart direction $`u_s`$ is the positive part of the least $`u_s`$ value on $F$. Indeed, for $`0\lt t\le H`$, the condition $`u_s(y)\ge t`$ for every $`y\in F`$ is exactly $`s-v\in(1-t/H)(B_J-v)`$ by polarity. These are the tent superlevel sets. The lower difference is zero because $`(H,0)\in F`$. On directions with zero first coordinate the base alone has both extreme values of the pyramid. For a lower tent reflect both factors. A negative inclusion–exclusion exponent swaps the two bodies.

Keep track of the global sign in [the regrouping on p. 23](https://arxiv.org/pdf/2604.23872v3#page=23). The identity for the dual Radon transform subtracts $`\chi(\mathbb{RP}^{D-2})`$ times the constant function, leaving $`(-1)^d g`$. The degree-one $g$ grouped with negative body $Q$ carries the sign $`(-1)^{\dim Q}`$ in front of the open indicator convolution. A literal unsigned regrouping for that pair would have the wrong degree whenever the dimension is odd, already for one triangular hat and a segment. The $`\pm`$ in Theorem 5.14 accommodates this.

### Ledger for both supplied products

Index literal occurrences by $i$, with $`k_i`$ base vertices. Let $`a_+,a_-`$ count positive and negative exponents and $`a=a_++a_-`$. The regularizer has $`m_L`$ displayed facet inequalities in its affine hull. The following prices are for keeping every constituent separately and summing by projection, without cancellation. They are direct counts of one expanded description. No such lift budget is asserted in the preprint.

| Quantity | Positive body $R$ | Negative body $Q$ |
|---|---|---|
| Displayed inequalities | $`\sum_i k_i+a_+`$ | $`\sum_i k_i+a_-+m_L`$ |
| Intrinsic dimension of product | $`da+a_+`$ | $`da+a_-+\dim L`$ |
| Coordinates in ambient blocks, excluding outputs | $`Da`$ | $`Da+D`$ if $L$ retained, otherwise $`Da`$ |

Each term thus costs $`2k_i+1\ge 2D+1`$ actual displayed rows across the two sides and $`2D-1`$ intrinsic dimensions. Each $F$ has one free affine equality. If output coordinates are kept explicitly, they use $D$ variables and $D$ free equations per side. These totals need not survive collecting repeated powers or removing common summands. The sign of the final inverse uses the **image** dimension, which need not be the dimension of the product lift.

**Coefficients.** The fields to price in an explicit record include patch frames and bounds, simplex coordinates and incidences, both residual heights, visibility polytopes, intersection data, scale of the ball and both affine output maps. For example the two direct blocks for one occurrence contain $`2k_i+2`$ rows including the equality, with $D$ scalar coefficients and a right side apiece in dense local notation. If each *already supplied* entry occupies at most $b$ bits, these fields alone take at most $`(D+1)(2k_i+2)b`$ bits plus indexing and delimiters. This conditional accounting says nothing about producing the entries. The endpoint, chart and polar coordinates are real, even though the inclusion–exclusion signs are integral. Refinement can insert arbitrary real vertices, including rationals of arbitrarily large bit length in a fixed interval. No input-dependent precision or time bound follows.

## 4. Why minimizing both supplied lifts still misses redesign

**Fixed square control.** Set $`P=L=[-1,1]^2`$. For any integer $`M\ge2`$, take the first patch $`[-1,M+1]`$ in $`u_s=(1,s)`$, a unit grid, and the second patch $`[-2,2]`$ in $`u_s=(s,1)`$. The interiors cover projective directions. The first magnitudes $`2(1+|s|)`$ are affine on each grid interval. In the direct planar triangle description the upper hats at $`v=1,\ldots,M`$ all occur with positive exponent. Their heights are $`H_v=2(1+v)`$ and their bases are $`[v-1,v+1]`$. The displayed dual segments have endpoints

```math
H_v(1-v,1),\qquad H_v(1+v,-1).
```

Their difference vectors are $`2H_v(v,-1)`$, pairwise nonparallel. Keep the prescribed positive and negative bodies grouped by Minkowski addition without removing common summands. All these reflected segments occur in $Q$. At each of the two normals perpendicular to any one segment that whole segment is exposed. Adding any other summands leaves a nondegenerate exposed segment there, since the sum face contains a translate and lies on a supporting line. The same holds on $`R=P+Q`$.

Both polygons are full dimensional and each has at least $`2M`$ edges, $`2M`$ vertices and the whole polygon as nonempty faces. For a lift with $b$ inequalities, pulling back the faces gives distinct nonempty faces of the lift. Each is determined by the subset of rows tight throughout it, including in an unbounded polyhedron with free equations, as proved in the [published counting review, section 2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). Hence

```math
\mathrm{xc}(Q)+\mathrm{xc}(R)\ge 2\lceil\log_2(4M+1)\rceil,\qquad V(P)\le 4 .
```

The four inequalities are the square's own sides, with a point as negative body. These exact pairs agree on all objectives and ties in the required Minkowski sense. The example refutes a size bound depending only on the original input for **every** unreduced chart output. It gives no such growth for the best chart choice or for $`V(P)`$.

## 5. Decision, checks and attribution

**Missing implication.** The proofs give no polynomial bound in $n$ on the sum of the two lift sizes for some choice of factors, no polynomial bit or preparation bound, and no converse theorem requiring every inexpensive pair to have a small chart expansion. A bound depending only on ambient dimension for all PL units is impossible even on closed polygons of increasing vertex count. In the plane, every addition preserves each exposed edge normal and the logarithmic face bound grows.

More quantitatively, let $`T_*(P)`$ minimize the [active signed simplex count](contact.md) over the stated chart choices. For the centered $D$-cube the published face argument gives $`V(P)\ge D\log_2 3`$ and the direct pair gives $`V(P)\le 2D`$. Thus $`\log_2 T_*(P)\ge D\ge V(P)/2`$. Even a universal comparison $`\log T_*=o(V)`$ fails. A hypothetical $`\log T_*=O(V)`$ combined with only our $`\Omega(D\log D)`$ lower estimate on $`\log T_*(C_n)`$ would recover just the existing order.

For the specific family $`C_n`$, the verified $`\Omega(D\log D)`$ row bound is unchanged. The audit neither exceeds that order on all large sizes nor excludes every polynomial. It provides no separately reviewed transfer with a new unrestricted consequence.

**Verification.** The source comparison, local row and dimension counts and planar obstruction are hand arguments. [Contact.lean](Contact.lean) has the [limited coverage specified here](contact.md#verification). For finite controls run

```sh
s=programs/geometric-complexity/sprints/cost-of-convolution
python3 -B "$s/runs/convolution-dec31/tickets/cv-invert/checks.py"
python3 -B "$s/controls.py"
```

[The local tests](checks.py) checked 1,022 membership patterns for the signed subset identity through valence nine, cube face counts in dimensions two through eight and all 8,128 pairs of segment directions at 128 integer grid vertices. The [sprint controls](../../../../controls.py) passed 2,166 planar and 1,125 interval comparisons and the binary direction counts through seven labels. None of these checks verifies the full external proofs or an asymptotic minimum.

**Provenance.** The [brief](../../../../SPRINT.md), [literature](../../../../LITERATURE.md), [search record](../../../../SEARCH.md), [program comparisons](../../../../../../LITERATURE.md) and controls match revision `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. The English translation and the v3 PDF were checked at the page locators above. Their respective SHA-256 digests were `034359f014b8d24f20745deaa4691503ed659c4d93483948c0be9facd2826dee` and `9a77567c946ef00c864eb0710131d5af61cd08540f0dfa6ce6c48cd825bf5189`.

[Monin and Smirnov, Theorems 3.1 and 3.3](https://arxiv.org/pdf/2606.07142#page=9) also point back to the classical result. [Brandenburg, Grillo and Hertrich, Problem 1.1 and Theorem 4.12](https://arxiv.org/pdf/2410.04907v2#page=16) compare piece counts, a different resource. As a separate control, [Black, Hertrich, Kober and Loho, v1 Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) report exponential ordinary size and $`O(n^8)`$ virtual size for the odd-component hull for even $`n\ge4`$. That preprint comparison is unnecessary for the square or chart bounds.

The 1 January 2027 UTC check used program and historical semantic searches for convolution invertibility, virtual polytopes, support functions and convex chains. The historical index reported staleness. The scholar views covered arXiv through 29 December 2026, S2AG CS on 10 November 2026 with citing years from 2020, and Crossref links from July 2026. Searches included both English title variants for the 1992 work, both Benchoufi titles, the arXiv ID and its DOI. The local citation views had no S2AG mapping or Crossref citation match for Benchoufi. Live checks included arXiv history, MathNet citation leads, source bibliographies and searches for revisions and corrections. No later correction affecting this comparison surfaced. Citation coverage is partial. No priority or independent review is claimed for the first-contact count, row accounting or square example.
