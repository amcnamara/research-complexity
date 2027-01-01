# A small smooth example dominates the usual fan counts

**Candidate obstruction to a cost argument.** Let $`D\ge2`$ and let $P$ be **any** full-dimensional polytope with vertices in $`\{0,1\}^D`$. There is one smooth lattice polytope $`T_D`$, independent of $P$ and of the same dimension, with a bounded lift using $`O(D\log D)`$ inequalities. Each entry of each of these arrays for $P$ is at most the corresponding entry for $`T_D`$.

* The full $cd$-index and the flag $h$- and flag $f$-vectors, in either face order or its reverse.
* The toric $h$-vector of the **normal fan** and all its first differences through the middle, the toric $g$-vector.

Consequently, let $J$ obey just the affine image estimate of [section 5](../../../../LITERATURE.md#5-decision-tests) with absolute constant $K$. Suppose its values on full-dimensional lattice polytopes are nondecreasing under simultaneous entrywise increase of these arrays in a fixed dimension. The rule may depend on that dimension and compare any subset of the arrays. Then

```math
J(I_P)\le J(I_{T_D})\le K(2k+3+2(D-2))=O(D\log D),
\quad k=\left\lceil\log_2(8^D D!(D+1)!)\right\rceil.
```

This covers the correlation hull $`C_n`$ for every $`n\ge2`$. Its words of weights zero, one and two witness full dimension $`D=n(n+1)/2`$. The test applies even before imposing subadditivity or symmetry under inversion. It excludes no polynomial presentation. It says nothing about a charge sensitive to the placement of cones, the actual incidence maps, nonmonotone interactions or the lift required to realize specified labels. The control uses nonbinary coordinates. The row estimate being tested must apply to **all** real affine images.

## One bounded lift and its normal fan

Put $`M=2^k`$. Take the polygon $B$ on the points

```math
(i,\tbinom i2)\quad(1\le i\le M),\qquad (M,M^2),\quad(1,M^2).
```

The consecutive lower edges have primitive directions $`(1,i)`$ for $`1\le i\lt M`$. Close the chain with directions $`(0,1),(-1,0),(0,-1)`$. The strictly increasing slopes and the high endpoints give a convex polygon with all $`M+2`$ listed vertices. Each successive pair of primitive directions, including the cyclic pair, has determinant one. Thus $`T_D=B\times[0,1]^{D-2}`$ is simple and its normal fan is smooth over the standard lattice.

The lower chain's hull is affinely equivalent to the consecutive parabola polygon. [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1, v2, 20 February 2015](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal edition](https://doi.org/10.1007/s00454-015-9682-1)) gives at most $`2\lfloor\log_2(M-1)\rfloor+2=2k`$ inequalities. Their successive bounded reflection extensions suffice. For the two extra vertices take three nonnegative weights summing to one. Scale the old bounded lift's right sides and the constant of its affine output by the first weight, and add the two points with the other weights. At positive first weight division recovers the original feasible set. At zero only the zero recession vector is possible. Thus this is exactly the convex hull and remains bounded. The three weights cost three more rows and the cube costs $`2(D-2)`$. Only the inequality count is at issue here.

## Flag counts and the prism operation

Use the [binary flag estimate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c`. Write $`\phi(P)`$ for the number of complete flags, one face per proper rank. A pulling triangulation using original vertices has at most $`D!`$ top simplices by integral volume in the unit cube. Successively extend a simplex inside each larger face's triangulation to one of that face's dimension. Purity permits each extension. The minimal original faces containing the simplices recover the flag. Hence

```math
\phi(P)\le D!(D+1)!=F_D .
```

Use the standard noncommutative variables $`c=a+b`$ and $`d=ab+ba`$. The $ab$-index has the flag $h$-numbers as coefficients, indexed by positions of $b$. Summing them over subsets gives the flag $f$-numbers. The polynomial in $c,d$ representing this index has nonnegative integral coefficients for polytopes, by [Karu, Theorem 1.3, v2](https://arxiv.org/pdf/math/0410513v2#page=2) ([published as *The cd-index of fans and posets*](https://doi.org/10.1112/S0010437X06001928)). At $`a=b=1`$ it gives $`\phi(P)`$, so each coefficient is bounded by $`F_D`$. The coefficient of $`c^D`$ is one by the empty flag.

The polygon starts at $`c^2+Md`$. [Ehrenborg and Readdy, Theorem 4.4](https://link.springer.com/content/pdf/10.1023/A%3A1008614816374.pdf#page=12) sends the index $w$ under a prism to

```math
wc+\delta(w),\qquad
\delta(c)=2d,\qquad\delta(d)=cd+dc,
```

where $`\delta`$ is a derivation. Every word of degree $D$ containing a $d$ has coefficient at least $M$ after $`D-2`$ prisms. Indeed, above degree two, a mixed word contains $cd$ or $dc$. Contract the pair to $d$. A pure power of $d$ has at least two letters, so replace one by $c$. Either predecessor has degree one less, retains a $d$ and produces the original word in its derivative with multiplicity at least one. Induct from the polygon. This gives the coefficientwise comparison. The substitution into $a,b$ has nonnegative coefficients, subset sums preserve order, and duality reverses words and ranks.

## The toric comparison needs a separate argument

Use Stanley's recursion as stated by [Lee, section 4.1, pp. 17–18](https://arxiv.org/pdf/1011.2264#page=17) ([journal edition](https://doi.org/10.37236/553)). For normal fans take the boundary of a combinatorial dual, realized by polarity about an interior point. In dimension $r$ write

```math
H_X(t)=\sum_{i=0}^r h_i t^{r-i}
=\sum_{Y\subsetneq X}G_Y(t)(t-1)^{r-1-\dim Y},\qquad
G_X(t)=\sum_{i=0}^{\lfloor r/2\rfloor}(h_i-h_{i-1})t^i,
```

where the sum runs over proper faces including the empty face of dimension $`-1`$, $`G_{\varnothing}=1`$ and $`h_{-1}=0`$. The endpoint values of $H$ are one. For a nonempty $X$,

```math
\lVert H_X\rVert_1\le 4^r\phi(X).
```

For a point both sides are one. At each dimension $`0\le j\lt r`$, the sum of $`\phi(Y)`$ over the $j$-faces is at most $`\phi(X)`$ by flag extension. The coefficient norm of $`G_Y`$ is at most twice that of $`H_Y`$. Induction bounds the empty-face contribution by $`2^r`$ and the other contributions together by

```math
\phi(X)\sum_{j=0}^{r-1}2^{r-j}4^j
=\phi(X)(4^r-2^r).
```

Duality preserves the number of complete flags. Thus every single $h$-entry and every single $g$-entry for the normal fan of $P$ has absolute value at most $`4^D F_D`$.

For the control the dual is simplicial. Each proper face is a simplex with $`G=1`$, so the recursion sums $`(t-1)^{\dim Y}`$ over the nonempty **primal** faces $Y$, including the whole polytope. The face sum factors over products. It gives

```math
H_{T_D^*}(t)=(1+Mt+t^2)(1+t)^{D-2}.
```

Every interior coefficient is at least $M$. Write $`b_j=\binom{D-2}{j}`$ inside the binomial range and zero elsewhere. For $`1\le i\le\lfloor D/2\rfloor`$ the difference is

```math
g_i=M(b_{i-1}-b_{i-2})+(b_i-b_{i-1})+(b_{i-2}-b_{i-3})
\ge M-2^{D-2}\ge4^D F_D .
```

The first difference in parentheses is a positive integer through that range, the last is nonnegative, and the middle is bounded below by the negative sum of the binomial row. This includes $`D=2`$. Also $`g_0=1`$. This proves simultaneous domination without treating the toric recursion as a positive change of basis.

## Checks, comparisons and limits

* [Prism.lean](Prism.lean) encodes the exact prism recurrence by lists with multiplicities. It proves the predecessor, multiplicity and uniform lower bound on every word containing a $d$. The three axiom reports use only `propext`, `Quot.sound` and, for `lower`, `Classical.choice`. The geometric identification, upper bounds, toric inequalities and application remain hand arguments.
* [checks.py](checks.py) checks four capped polygons at $`M=4,8,16,32`$. At $`2\le D\le11`$ it compares the prism expansion with counts from Boolean upper intervals of a simple polytope and the toric polynomial with the face sum at $`M=4,8`$ and the specified large value. All 12,276 flag comparisons and 30 polynomial comparisons passed. No target optimization or computation of a minimum is involved.
* [Dewez, Gillis and Glineur, section 6, Lemma 6.6](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=15) and the [earlier numerical test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shadow-prior/limits.md) at `5d313b66ba42c775a63ff987a7f2cf7cba1e977e` compare flag inequalities with dual cyclic bounds. Here one actual small lift in the target dimension of the **image** dominates all the listed arrays. The [counting review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54` already rules out improving the order by the logarithm of the face count. The smooth simultaneous comparison is an author deduction using published results. Priority and independent review remain open.

Replay from the repository root with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-cost
python3 -B "$d/checks.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Prism.lean")
```
