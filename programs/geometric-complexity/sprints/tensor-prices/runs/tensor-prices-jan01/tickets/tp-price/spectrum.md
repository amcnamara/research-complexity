# One multiplicative price for a chosen target and every noisy binary wire

**PRICE · author candidate · depends on BV below.** Fix a finite set of at least two sites, nonnegative cut weights of sum one and the [numerical and support prices](../../../../TRANSFER.md) at `4529bbda0f9b89ce95cd552baaf13095d3828b3b` $F$ and $`F^0`$. Write $`F_\infty(X)=\lim_p F(X^{\otimes p})^{1/p}`$. A spectral point is a nonnegative function normalized on the unit, monotone under sitewise nonnegative linear maps, additive on fully tagged sums and multiplicative on paired tensor products.

For each chosen $X$, the values at $X$ of the spectral points between $`F^0`$ and $F$ are **exactly**

```math
 [F^0(X),F_\infty(X)] .                                             \qquad (1)
```

At the upper endpoint **one** such point simultaneously prices all binary tensors and all two-site matrices of ordinary rank at most two at their full one-copy $F$. In particular the [changing-optimizer cube bound](power.md) holds for a genuine spectral point selected for that table. All subsequent restrictions, products and sums can use that same point. The [mixed example](mixed.md) rules out choosing a single upper-endpoint maximizer for every table.

Already on two sites there are continuum many distinct spectral points in this interval of functions. For each $`0\lt \lambda\le1`$ one can prescribe, simultaneously for every $`0\lt t\le1`$,

```math
 \phi_\lambda\begin{pmatrix}1&t\\[0pt]t&1\end{pmatrix}
      =\frac{2}{1+t^{2\lambda}}.                                   \qquad (2)
```

These pointwise prescriptions do not assert a continuous selection on the entire semiring. Real scalars, exact operations and no cost for bit precision are understood throughout.

## Multiplication with arbitrary numerical partners

Write $`h_C`$ for the minimum expected log loss at cut $C$ as in Section 2 of the brief. We first prove

```math
 F(X) F^0(Y)\le F(X\otimes Y)\le F(X) F(Y).                          \qquad (3)
```

The upper bound uses product convex mixtures of atoms for the two marginal laws of any joint law. For the lower bound take independent laws $P,Q$ on positive entries. At a fixed cut, let $R$ be any convex mixture of dominated atoms on the product. Project each atom's support rectangle onto the $Y$ coordinates. The projection is a rectangle inside the support of $Y$. Let $`u_f`$ be the mixture mass of rectangles covering $f$. Then $`u`$ belongs to the hull of support atoms. Also

```math
 R_{\cdot,f}=Y_f u_f R^{(f)},\qquad R^{(f)}\in K_C(X)
```

at positive $`Y_f`$, by conditioning the atoms on that projection and dividing their slices by $`Y_f`$. A zero $`u_f`$ gives a zero slice. The expected log loss therefore dominates $`h_C(X,P)+h_C(\mathbf1_{Y\gt 0},Q)`$. Sum over cuts, retaining the same laws, and optimize. In particular multiplying by a binary tensor is exact, and applying (3) to binary inputs gives support multiplicativity.

### The extra numerical generators

Attach the matrix $`T_t`$ of (2) to two sites, with other indices trivial. Let $a$ be the total cut weight separating its two ends. Then for every $X$,

```math
 F(X\otimes T_t)=F(X)\left(\frac{2}{1+t^2}\right)^a .                \qquad (4)
```

An unsplit cut has wire price one and can restrict to one fixed positive wire entry for the lower estimate, even conditionally on that entry. On a split cut, averaging the outer squares of $`(1,t)`$ and $`(t,1)`$ gives share at least $`(1+t^2)/2`$ throughout. This gives the upper bound. For the lower bound use the uniform diagonal law on the new wire, independent of the old law and common to every cut.

At a split cut, write a dominated atom in four blocks $`A=ac^\top,B=bd^\top,C=ad^\top,D=bc^\top`$ after grouping the old indices, with $`A,B\le X`$ and $`C,D\le tX`$. The following are both dominated atoms of $X$, with maxima taken entrywise.

```math
 E=\max(a,tb)\max(c,d/t)^\top,\qquad
 G=\max(b,ta)\max(d,c/t)^\top .
```

Indeed expand each product as the maximum of four products. Entrywise $`M=(E+G)/2`$ dominates both $A,B$, while $`2tM\ge C+D`$. Thus $`AB=CD\le t^2 M^2`$ entrywise. Expanding $`(M-A)(M-B)\ge0`$ gives $`A+B\le(1+t^2)M`$, also valid at $`M=0`$. This linear inequality survives mixing the atoms with the same weights. By convexity of negative log the mean of the losses at the diagonal blocks dominates the loss at their average. That average is bounded by $`(1+t^2)/2`$ times a member of $`K_C(X)`$, proving the lower bound in (4). At $`t=0`$ use the binary equality wire.

This covers **all** rank-two nonnegative matrices up to local equivalence. Normalize nonzero columns by their sums. They lie on a line, so its two extreme observed columns generate all columns with nonnegative coefficients. Keep those columns and perform the same operation on the rows. The resulting nonsingular two-by-two submatrix and the original matrix are obtained from each other by nonnegative maps. For a positive submatrix permute so the diagonal product is larger. Positive row and column scalings give $`T_t`$ with $`t^2`$ the ratio of off-diagonal to diagonal products (normalize the diagonal, then balance the two crosses). If a cell is zero, put a positive matching on the diagonal. The two diagonal demands require different rectangles. The two row atoms suffice for the numerical upper bound, and the uniform matching law witnesses the full support price on every splitting cut. Use (3) for this case. Rank one is equivalent to a scalar and zero is immediate.

## The spectral argument and its dependency

Work with finite nonnegative tensors up to mutual sitewise nonnegative restriction, ordered by restriction. Direct sums and products respect this equivalence, satisfy distributivity by sitewise reindexing and have zero and unit the zero tensor and scalar one. This is a commutative semiring with a Strassen preorder. On integers restriction of the diagonal tensors agrees with size order by flattening rank and truncation. Any nonzero tensor can supply one scalar by selection and scaling. Any finite tensor is a restriction of a sufficiently large diagonal by splitting into individual entries. This proves the required comparison with multiples of any nonzero element.

**BV · EXTERNAL-PUBLISHED.** [Bugár and Vrana, Annales Henri Poincaré 26 (2025), published online 14 September 2024, Proposition 3.15, Theorem 3.23 and Corollary 3.24](https://doi.org/10.1007/s00023-024-01486-3), also [v2, 9 February 2023, equations (52) and (73)–(74)](https://arxiv.org/pdf/2208.14438v2#page=17). In the specialization used here let $g$ be a normalized monotone subadditive submultiplicative upper functional, spectral on a subsemiring $S_0$. Let $f$ be a lower functional with $`g(AB)\ge f(A)g(B)`$. Then the maximum at $X$ over spectral $`f\le\phi\le g`$ agreeing with $g$ on $`S_0`$ exists and equals

```math
 \lim_{p\to\infty}\left(\inf_{0\ne Z\in S_0}
 \frac{g(Z\otimes X^{\otimes p})}{g(Z)}\right)^{1/p}.
```

We use this published theorem without re-auditing its proof. The envelope principle is prior work.

Here $`g_\lambda(X)=F(X^{[\lambda]})`$, where brackets mean entrywise power, zero remaining zero. Take support at exponent zero. The lower functional is always $`f=F^0`$. For clarity the required properties are as follows.

* Fully tagged sums are additive for each $`g_\lambda`$. At each cut a nonzero atom lives in one block. For law mass $p$ on the first block, allocating the same mass of atoms to that block is optimal and gives binary entropy plus the two conditional losses weighted by $`p,1-p`$. Optimize the common conditional laws, then $p$. Normalization follows from a scalar atom. Equation (3) gives the product inequalities since entrywise powers commute with products.
* For $`0\lt \lambda\le1`$ and $`Y=LX`$ under a product of local nonnegative maps, take any atom $R$ of $`X^{[\lambda]}`$ at a cut. Then $`(L R^{[1/\lambda]})^{[\lambda]}`$ is an atom of $`Y^{[\lambda]}`$. Rank at most one and domination are preserved in each step. At positive output $y$ its share is at least the average old share with probabilities $`L_{ye}X_e/Y_y`$ by concavity of the power. The inequality holds after mixing. Jensen for negative log now lifts the output law with these same probabilities at every cut. This proves monotonicity. At exponent zero one may take the limit below.
* Increasing the exponent increases the price weakly. For a smaller exponent, raise each atom to the ratio of exponents, enlarging its shares in the new table. At zero take its support. On a fixed nonempty support, if $`aX\le Y\le bX`$ for $`0\lt a\le b`$, scaling atoms by $a$ gives $`F(Y)\le(b/a)F(X)`$ and the reverse comparison holds too. The same estimate holds after regularization, using the powered ratios and taking roots. Hence $`g_\lambda`$ and its regularization are continuous in $`\lambda`$, including at zero for each fixed tensor.
* Let $`S_0`$ be generated by all binary tensors and all two-site matrices of rank at most two, with arbitrary placements. For $`T_t`$, entrywise power replaces $t$ by $`t^\lambda`$ for positive $t$. Mutual nonnegative restriction preserves $`g_\lambda`$ also after adjoining any partner. For the two-by-two case with a zero, the support demand and two-row upper bound still agree. Thus (3)–(4) give $`g_\lambda(ZX)=g_\lambda(Z)g_\lambda(X)`$ on every generator $Z$. Distributivity and additivity extend this identity to all of $`S_0`$.

Consequently the BV limit is just the ordinary power regularization of $`g_\lambda`$. At exponent one it is $`F_\infty`$, at zero it is $`F^0`$. Each intermediate value occurs by continuity and BV, with (2) or its support endpoint. No spectral point dominated by $F$ exceeds $`F_\infty`$, by powering. This proves (1). The different values for a single $`0\lt t\lt 1`$ give continuum many points. The [mixed obstruction](mixed.md) even forces infinitely many maximizers **with the same calibration** $`\lambda=1`$ as the target varies.

## Consistent sites and the cost of alternatives

Use the [Gaussian cut weights](../../../../TRANSFER.md#3-geometric-normalization-and-the-cost-of-alternatives) with total $`W(S)`$ before normalization on a finite set $S$ of distinct sites. Only consistency of the unnormalized weights under restriction is needed. For $`U\subseteq S`$ of positive width put $`\alpha=W(U)/W(S)`$. Padding with trivial sites raises each of the numerical, support and regularized prices on $U$ to the power $`\alpha`$, since unsplit cuts have loss zero. For a point $`\phi_S`$ as above define

```math
 \phi_U(X)=\phi_S(\mathrm{pad}\,X)^{1/\alpha}.
```

Monotonicity, calibration on binary tensors and wires, and multiplication follow immediately. For additivity put $`x=\phi_U(X)`$, $`y=\phi_U(Y)`$. Expand the power of the padded sum **tagged only on** $U$. Group copies by the number $j$ of first summands. At active sites reindex each group as the tensor product of the two powers and an equality label on $U$ of size $`\binom pj`$, priced at $`\binom pj^\alpha`$ by binary calibration. Each group is a restriction. Conversely embed the groups by zeros and add. Ordinary addition on the same sites costs at most the sum of the values, by forgetting full tags locally. Thus $`\phi_U(X\oplus Y)^{\alpha p}`$ lies between the largest and the sum of the $`p+1`$ numbers $`(\binom pj x^j y^{p-j})^\alpha`$. Roots and the binomial theorem give $`x+y`$ for the value on the active sum.

For one target and fixed $`\lambda`$ choose a maximizing point on any finite superset of its sites using the padded target. The restrictions just proved attain the same normalized target value. Even on an arbitrary set of sites a consistent family exists by compactness of the product of the closed intervals $`[F^0(X),g_\lambda(X)]`$ over all finite placements and finite shapes. The spectral, restriction-consistency, calibration and target equalities and inequalities are closed. Each finite subsystem is satisfied by working on its finite union with the target. This does not assert extension of every preassigned point.

At distinct endpoints a noisy wire therefore costs distance times $`\log_2(2/(1+t^{2\lambda}))`$ in units $`W(S)\log_2\phi_S`$. At coincident sites a nonzero one-site factor costs zero. A sum of $L$ nonnegative alternatives costs at most the maximum plus $`W(S)\log_2 L`$ at the common terminals. Comparison with [E379](../../../../SOURCES.md#euclidean-prices) concerns the normalization and these operations. No field-valued cancellation, auxiliary-site minimization or conversion from a general shared lift to arbitrary new sites is supplied.

## Check

[Wire.lean](Wire.lean) proves domination of both product envelopes and the scalar inequality that removes a split noisy wire, with Lean 4.19.0 at trust zero and only `propext`, `Classical.choice` and `Quot.sound`. Applying it entrywise, the entropy arguments, BV application and consistency proof are by hand. No independent review or priority claim for these extensions.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Wire.lean")
```
