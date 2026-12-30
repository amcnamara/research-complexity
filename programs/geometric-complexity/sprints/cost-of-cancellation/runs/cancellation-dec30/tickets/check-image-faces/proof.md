# Two counts for the faces of an affine image

This is the independent derivation for [the two verdicts](review.md). All dimensions and facets are relative to affine hulls. Write $`f_i`$ for the number of faces of dimension $i$ and $`N`$ for the number of nonempty faces including the polytope itself. For $`1\le t\lt s`$ and $`k\ge1`$ set

```math
V(s,t)=\binom{s-\lfloor(t+1)/2\rfloor}{s-t}
       +\binom{s-\lfloor(t+2)/2\rfloor}{s-t},
\qquad H_k=\sum_{j=1}^{k}\frac1j .
```

Infeasible lower indices give zero. All logarithms below are binary.

## Part (i)

Let $Z$ be a real polytope of dimension $d$ with exactly $s$ facets. Let $P$ be any affine image of dimension $`k\ge1`$. Put $`r=k-1`$ and $`h=s+r-d`$. Then $`k\le d\le s-1`$ and $`k\le h\le s-1`$. We prove

```math
 (N(P)-1)^2\le V(s,d)V(s,h)\binom{s+r}{r}\frac{2H_k}{k+1}. \qquad (1)
```

### Which faces survive an image?

For a bounded lift $W$ and an affine map $`\pi`$, fix a proper nonempty $j$-face $F$ of $`\pi(W)`$. Choose $y$ in its relative interior outside the images of every face of $W$ of dimension less than $j$. Finitely many lower-dimensional affine spaces cannot cover this open set in the hull of $F$. Take a vertex $x$ of the nonempty compact polytope $`W\cap\pi^{-1}(y)`$. Its minimal face $G$ in $W$ lies inside the full preimage face of $F$, since an exposing functional pulls back. The linear part of $`\pi`$ is injective on directions parallel to $G$. Otherwise a small two-sided displacement of $x$ within $G$ would contradict extremality in the fiber.

Thus $`\dim G=\dim\pi(G)\le j`$. The choice of $y$ gives the reverse inequality. Two different $j$-faces cannot use the same $G$, because their intersection has dimension below $j$ or is empty. This proves

```math
 f_j(\pi(W))\le f_j(W). \qquad (2)
```

Requiring $`\pi(G)=F`$ would fail. Take a simplex in four dimensions with vertices $`(x,y,0,xy)`$ for $`x,y\in\{-1,1\}`$ and $`(0,0,1,0)`$. The four base points are affinely independent by independence of the functions $`1,x,y,xy`$ on the square. Dropping the last coordinate gives a square pyramid. Every two-face of the lift is triangular, so none projects onto its square base.

### One extension and its polar section

Translate an interior point of $Z$ and its image to the origins of their affine hulls. The output is now a surjective linear map $`T:\mathbb R^d\to\mathbb R^k`$ and the image of an open ball contains a neighborhood of zero. Normalize the facet inequalities as $`A^\top x\le\mathbf1`$, with $s$ columns in $A$. Their convex hull contains zero in its interior. Otherwise separation gives a nonzero recession direction for $Z$. The bipolar identity therefore identifies this hull with $`Z^\circ`$.

Let $`\Delta`$ be the probability simplex on $s$ coordinates. Consider

```math
 Y=\{\lambda\in\Delta:A\lambda\in\mathop{\mathrm{im}}\nolimits T^\top\}.
```

For each point of $Y$ the unique $w$ satisfying $`T^\top w=A\lambda`$ is a linear function of the multipliers on this subspace. Its image is precisely $`P^\circ`$, since $`w\in P^\circ`$ iff $`T^\top w\in Z^\circ`$. This gives a bounded lift with at most $s$ facets.

The columns of $A$ affinely span $`\mathbb R^d`$. Hence $A$ maps the sum-zero subspace onto $`\mathbb R^d`$, and membership in $`\mathop{\mathrm{im}}\nolimits T^\top`$ imposes exactly $`d-k`$ independent conditions in the simplex hull. There is a strictly positive combination of mass one mapping to zero. Mix the uniform column average with a small point in the hull along the opposite ray, using the average alone if it is zero. Strict positivity leaves the dimension unchanged on intersecting with the orthant. Consequently

```math
 \dim Y=s-1-(d-k)=h,\qquad d+h=s+r. \qquad (3)
```

Face polarity gives $`f_i(P)=f_{r-i}(P^\circ)`$. Indeed the dual face consists of the functionals attaining one throughout the primal face. Its normal cone on the primal side has dimension $`k-i`$ since the active normals span the orthogonal complement of the face directions. Every nonzero normal has positive support value because the origin is interior. Slicing that cone at support one drops one dimension. Applying the same construction twice returns the original face by exposure.

### A dimension-wise bound without invoking the upper bound theorem

For any $t$-polytope $W$ with $`m\le s`$ facets and $`0\le j\lt t`$ we need

```math
 (j+1)f_j(W)\le V(s,t)\binom tj . \qquad (4)
```

**Reduction to simple polytopes.** In full-dimensional coordinates write $`a_i\cdot x\le1`$ for the facets. Perturb the right sides to $`1+\epsilon b_i`$ with $`b_i\gt0`$. For each dependent set of rows $I$, choose the restriction $`b_I`$ outside the image of the map $`x\mapsto(a_i\cdot x)_{i\in I}`$. A simultaneous choice exists because there are finitely many proper subspaces to avoid. For each such $I$ its equalities can now be consistent for at most one value of $`\epsilon`$. Avoid these values. The recession cone stays zero, the origin remains interior and every tight set is independent, so the perturbed polytope is simple.

Fix an original $j$-face and a relative interior point $x$ in it. The active normals span a space $L$ of dimension $`t-j`$ because their common equalities cut out the face locally. Within $L$ take the polyhedron $`a_i\cdot z\le b_i`$ over just these active indices. It contains zero and has a vertex. Indeed, until the tight normals span $L$, move perpendicular to them in a direction with positive pairing against some remaining normal. Stop at the first newly tight inequality. Each step increases the rank.

At such a vertex $z$, the point $`x+\epsilon z`$ keeps the originally strict inequalities strict for all sufficiently small positive $`\epsilon`$ and has tight rank $`t-j`$. It lies in the relative interior of a perturbed $j$-face. Make one small choice of $`\epsilon`$ for the finitely many faces. If two original $j$-faces gave the same perturbed face, its tight rows would cut out an original face of dimension at most $j$ containing both. Thus the transport is injective. This perturbation is used only to estimate the face counts of $W$ after (2).

**Counting vertices by evaluations.** Now let the simple polytope have $m$ actual facets, renormalized to right sides one. Let $B$ have the normals as columns. For an objective $u$ separating all vertices, write $`Bz^v=u`$ in the basis of the $t$ incident normals at each vertex $v$, with all other coordinates zero. We may avoid zero coefficients in those bases by avoiding finitely many hyperplanes. Put

```math
 S_v=\{i:z_i^v\lt0\},\qquad p_v(z)=\prod_{i\in S_v}z_i .
```

Then $`p_v(z^v)\ne0`$. Whenever $`u\cdot w\gt u\cdot v`$ we have

```math
 0\gt u\cdot v-u\cdot w=\sum_i z_i^v(1-a_i\cdot w).
```

Some $`i\in S_v`$ has positive slack at $w$, so $`z_i^w=0`$ and $`p_v(z^w)=0`$. Evaluation in objective order is triangular with nonzero diagonal, also on any subset of vertices.

The affine space $`Bz=u`$ has dimension $`m-t`$. For $`\lvert S_v\rvert\le q`$, the restrictions of these polynomials are independent and have degree at most $q$ in that many variables. There are at most $`\binom{m-t+q}{q}`$ such vertices by counting monomials, padding with the constant one to degree $q$. This is the argument in [Interpolation.lean](Interpolation.lean).

Take $`q=\lfloor t/2\rfloor`$. For the remaining vertices use the reversed objective, which has at most $`\lfloor(t-1)/2\rfloor`$ negative coordinates there. The two counts sum to $`V(m,t)`$ by complementing the lower indices. Both are nondecreasing in $m$ with the degree as lower index. This also handles loss of facets in the perturbation. At a simple vertex the incident inequalities give local orthant coordinates, so exactly $`\binom tj`$ faces of dimension $j$ meet it. Each such face has at least $`j+1`$ vertices. Counting incidences gives (4), including $`t=1`$ with its two endpoints.

### Summing the bounds

Apply (2) and (4) to $Z$ and $Y$. For $`0\le i\le r`$, put $`j=r-i`$, $`F_i=f_i(P)`$. The two bounds give

```math
 F_i(i+1)\le V(s,d)\binom di,\qquad
 F_i(j+1)\le V(s,h)\binom hj .
```

Let $`w_i=1/((i+1)(j+1))`$. Multiply the bounds and apply weighted Cauchy–Schwarz to the proper faces.

```math
\begin{aligned}
 (N(P)-1)^2
 &=\left(\sum_{i=0}^r F_i\right)^2\\[0pt]
 &\le\left(\sum_{i=0}^r F_i^2/w_i\right)\left(\sum_{i=0}^r w_i\right)\\[0pt]
 &\le V(s,d)V(s,h)\binom{d+h}r\frac{2H_{r+1}}{r+2}.
\end{aligned}
```

The last step uses Vandermonde and $`(r+2)w_i=1/(i+1)+1/(j+1)`$. Substitution from (3) proves (1). The harmonic factor is at most one since each denominator $`(i+1)(j+1)=k+ij`$ is at least $k$. For $`k=1`$ there is one summand of weight one, and the identity on a segment gives equality in (1).

## Part (ii)

Let the given nonempty real polyhedron have $a$ inequalities and any number of equations. Its bounded affine image $P$ is a polytope. In the graph of the affine map, eliminate lift coordinates successively by comparing every lower bound with every upper bound and retaining constraints independent of that coordinate. This leaves a bounded polyhedron. It is the convex hull of its finitely many vertices, since any point in a positive-dimensional minimal face splits along a line into two points in smaller faces. Suppose $`\dim P=k\le D`$, with integer $`D\ge1`$. We prove the uniform estimate

```math
 \log_2 N(P)\le \frac{a}{4}\log_2(27/4)
              +\frac D2\log_2(1+a/D)+2D. \qquad (5)
```

**Unbounded fibers.** Translate a feasible point and its output to zero, and work on the vector space of solutions to the homogeneous equations. Write the slacks as $`b+Sx`$ with $`b\ge0`$, and the output as $`Tx`$. Whenever $`Sv\ge0`$, every nonnegative multiple of $v$ is feasible, so bounded output forces $`Tv=0`$. In particular $`T`$ factors through $S$ as $`T=LS`$, by defining $`L(Sx)=Tx`$ on the range and extending linearly.

Choose one feasible $`x_v`$ for each vertex $v$ of $P$. Take $M$ larger than all their total slacks. The following set in $`\mathbb R^a`$ is a bounded lift under $L$.

```math
 \left\{u\in\mathop{\mathrm{im}}\nolimits S:
 b+u\ge0,\quad \sum_{\ell=1}^a(b_\ell+u_\ell)\le M\right\}.
```

Every slack is in $`[0,M]`$, and the image is contained in $P$ and contains all its vertices. The range constraint costs only equations. The cap costs one row. In the affine hull each relative facet needs a tight defining row that is nonconstant there, and one such row cannot support distinct facets. This proves $`s\le a+1`$ for the actual number of relative facets, including with dependent or constantly tight rows. [Slack.lean](Slack.lean) uses the sum of the witness costs for $M$, which suffices with weak inequalities.

If $`k=0`$, then $`N(P)=1`$. This includes $`a=0`$ since an affine subspace has bounded image only at dimension zero. If $`D=1`$ then $`N(P)\le3`$. These cases satisfy (5) directly.

**Balancing the two dimensions.** Otherwise use (1) with $`k\ge1`$, $`D\ge2`$ on the capped lift. For each upper index $p$ in $`V(s,t)`$ we have $`2p\le2s-t`$. Take the term of degree $`s-t`$ in the binomial expansion at two, keeping the original lower index.

```math
 2^{s-t}\binom p{s-t}\le 3^p,\qquad
 V(s,t)^2\le 4\,3^{2s-t}/4^{s-t}.
```

Multiply these estimates for $`t=d,h`$. Since $`d+h=s+r`$,

```math
 (V(s,d)V(s,h))^2\le 16\,3^{3s-r}/4^{s-r}
                      =16(27/4)^s(4/3)^r . \qquad (6)
```

For $`x=D/(a+D)`$ we have $`0\lt x\le1`$, $`r\lt D`$ and $`s+r\le a+D`$. Thus

```math
 \binom{s+r}r\le (1+x)^{s+r}x^{-r}
 \le e^D(1+a/D)^D\le 3^D(1+a/D)^D.
```

Put $`N=N(P)`$. Positive dimension gives $`N\ge3`$, so $`N\le(3/2)(N-1)`$. Squaring (1), dropping its harmonic factor and using (6) gives

```math
 N^4\le (27/4)^a(1+a/D)^{2D}
         \left[81(27/4)(4/3)^{D-1}9^D\right].
```

The bracket is at most $`256^D`$ for $`D\ge2`$. It starts at $`59049\le65536`$ and grows by a factor of twelve per step. Taking the logarithm and dividing by four gives (5). Neither the lift dimension nor a bound on coefficients or fiber sizes enters the constant.
