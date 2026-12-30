# A positive-side face bound without exact ties

Use the [ordered matching arrays](diagonals.md) with side $p$ and put $`d=p^2`$, $`D=d+1`$. Let $`\pi`$ retain just the $d$ actual row edges in the array. For each tuple of orders $`\rho`$ write $`a_\rho`$ for the one integer exposing direction there. These directions differ only in $`\pi`$ coordinates, by the negatives of the rank changes.

Consider fixed polytopes $R,Q$ in the displayed space, with arbitrary real coordinates and unrestricted common additions. Write $`g=h_R-h_Q`$. The target hull is $K$ with the one aggregate. Suppose for each $`\rho`$

```math
\begin{aligned}
g(a_\rho)&\le h_K(a_\rho)+\epsilon,\\[0pt]
g(a_\rho+\pi^{\mathsf T}z)&\ge h_K(a_\rho+\pi^{\mathsf T}z)-\epsilon
\qquad\text{for }\|z\|_\infty=1/4 .
\end{aligned}
```

If $`0\le\epsilon\lt1/(8D)`$ then $R$ has at least $`B_p`$ nonempty exposed faces. In particular the positive formulation needs $`\log_2 B_p`$ inequalities by itself. The two estimates require only values on the centers and boundaries in the same slice of prices. No tie or label preservation by the pair is assumed. Uniform approximation on all the boxes is sufficient. All negative-side dimensions and coefficient sizes are unrestricted.

## A different tilt for each order

Take $`b_\rho`$ to be the projection of the uniform average of the $D$ tied configurations, counting each configuration once. If edge $e$ belongs to a diagonal of length $`l_e`$ and has rank $`r^\rho_e`$, then

```math
 b_{\rho,e}=(l_e+1-r^\rho_e)/D .
```

This is the fraction of the prefixes that use the edge. The empty matching contributes zero. For any $z$ the range of the $D$ perturbation prices on the prefixes is at least $`\|z\|_\infty`$. Indeed the successive increments along each diagonal are its edge prices. The maximum minus the average is at least the range divided by $D$. Evaluating the true support just on the old ties proves

```math
h_K(a_\rho+\pi^{\mathsf T}z)
 \ge h_K(a_\rho)+b_\rho\cdot z+\|z\|_\infty/D .
```

The bound remains valid if more labels become competitive. Therefore the continuous function

```math
z\longmapsto g(a_\rho+\pi^{\mathsf T}z)-b_\rho\cdot z
```

attains its minimum on the closed box at an **interior** point $`z_\rho`$. All boundary values exceed the value at zero. This is an existence proof, with no convexity requirement on the displayed difference.

Put $`u_\rho=a_\rho+\pi^{\mathsf T}z_\rho`$. Every one-sided directional derivative at that minimum is nonnegative. On a finite polytope the derivative of support in direction $w$ at $u$ is the support in direction $w$ of the exposed face $`F(u)`$. Only the currently maximizing vertex forms can win for all sufficiently short steps in a fixed direction. See [the direction test](../face-transfer/directions.md#applying-the-same-direction-on-both-sides) at `be060ebd61fe5310eb9156d82b0eb2715928a859`. Applying the derivative to both terms and using support separation gives

```math
 b_\rho+\pi F_Q(u_\rho)\ \subseteq\ \pi F_R(u_\rho).
```

The negative face here is taken at the **perturbed** direction too. Freezing it at the original center could give an error depending on the size of $Q$.

## Why these faces cannot coincide

For two different order tuples set

```math
 k=\pi(a_\rho-a_\sigma)=D(b_\rho-b_\sigma),\qquad
 v=k+z_\rho-z_\sigma .
```

The vector $k$ is integral and nonzero. Each coordinate of the perturbation difference is at most one half in absolute value. Thus

```math
 v\cdot(b_\rho-b_\sigma)\ge \|k\|_2^2/(2D)\gt0 .
```

Pick $`q_\rho\in F_Q(u_\rho)`$ and $`q_\sigma\in F_Q(u_\sigma)`$. Comparing their two maximizing inequalities and adding yields $`v\cdot\pi(q_\rho-q_\sigma)\ge0`$, because all prices outside the array agree. By containment there are points in the respective positive faces with projections $`b_\rho+\pi q_\rho`$ and $`b_\sigma+\pi q_\sigma`$. If those faces were equal the difference of the two points would be orthogonal to both exposing directions. Its projected difference would pair to zero with $v$, contradicting the two estimates.

This proves the count even if the original simplex faces disappear under the change of support. In particular replacing a large common summand by an independently represented one does not affect the argument.


## A finite rational test

It suffices to sample the centers and a regular grid on each boundary facet with step $`1/L`$, $L$ a power of two at least four. Suppose $W$ bounds the $`\ell_1`$ diameter of $`\pi R`$. Translate both sides by the same vector using any point of $R$ to make the positive support $W$-Lipschitz in the varying coordinates for the sup norm. For an arbitrary point $z$ of a grid cell, express it as a convex combination of its corners $`z_j`$ with weights $`\lambda_j`$. Suppress the fixed center and the transpose in the notation for this calculation. Convexity of the negative support and the target support imply

```math
\begin{aligned}
g(z)&\ge \sum_j\lambda_j g(z_j)-W/L\\[0pt]
    &\ge \sum_j\lambda_j h_K(z_j)-\epsilon-W/L\\[0pt]
    &\ge h_K(z)-\epsilon-W/L .
\end{aligned}
```

Consequently $`2\epsilon+W/L\lt1/(4D)`$ suffices. For example take $`\epsilon=1/(16D)`$ and $`L\gt8D W`$. All boundary and center test prices become integers after multiplying by $L$, with error allowance multiplied by $L$ by homogeneity. Each entry then needs $`O(\log m+\log(2+W))`$ bits for the least such mesh. The number of samples is large, at most $`B_p(1+2d(L+1)^{d-1})`$. This quantifier is a simultaneous lower-bound test, not a small list of queries for computing a face.

For a conventional explicit rational positive formulation of binary cost $b$, including the output map, one may take $`W\le 2^{O(b)}`$. Here each nonzero coefficient and each index is written out. To check this, add the output equations, split unrestricted variables and add slacks. The duplicated entries cost only a constant factor in total coefficient length. The system is now equality form with nonnegative variables, so a finite attained extremum of an output coordinate has a basic feasible representative, even for an unbounded lift. Alternatively restrict to a representative of least support among the optimizers. A linear dependence on its positive columns permits small steps of either sign, preserving the optimum by linearity, and a step to a smaller support. Thus a nonsingular minor suffices. Clear denominators separately on its rows including the right hand side. Each cleared row norm is bounded by two to a constant times that row's original total bit length, by the denominator product and the number of entries. Hadamard and Cramer's rule give the claimed bound, allowing the factor for summing over output coordinates. Compressed or implicit coefficient descriptions would need a separate size calculation.

In particular one can first fix a putative upper budget $b$ and test every candidate within it at the same precision. For polynomial positive width the integer weights need only logarithmically many bits each. For polynomial total written cost they need polynomially many. For the continuous test the input centers themselves have polynomial magnitude, so after restricting to unit directions an inverse-polynomial tolerance suffices by homogeneity. A bound on absolute error solely at the unscaled integer centers would miss the boundary condition.

**Limit of interpolation.** Without a width restriction, the two supports $`A|2t-1|`$ and $`A\max(1,|2t-1|)`$ in a fixed affine slice agree at every integer $t$ but their difference is $-A$ at one half. They are supports of the segment with endpoints $`\pm(2,-1)`$ and its convex hull with $`(0,1)`$, evaluated at $`(t,1)`$ and scaled by $A$. This defeats the interpolation estimate without a size term. It does not disprove a different finite test.

[Robust.lean](Robust.lean) checks the range contribution, strict boundary comparison and the strict scalar product in the presence of an arbitrary monotone negative term. [noise.py](noise.py) checks $6912$ boundary perturbations and all $31104$ directed neighboring order changes for side four with a segment of scale $`10^{40}`$. It also tests the unsampled dip. Existence of the minimum, the directional argument, projection, interpolation and bit bounds remain hand proofs.
