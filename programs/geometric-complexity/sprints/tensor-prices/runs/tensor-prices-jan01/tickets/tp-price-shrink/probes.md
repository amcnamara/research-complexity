# A ceiling even after exact linear measurements of the change

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author proof.** Allow an observer to know all limiting factors, then insist on exact row, column and scalar measurements on **each** perturbation before taking a convex hull of the possible changes. This test accepts the marked shrink at polynomial cost on one polynomial body for every polynomial measurement budget. The hull is the relaxation. A single set of factors realizing its mean could be much more expensive.

## Test and conclusion

Fix any [admissible body](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#definitions) $P$, with $`p=\mathrm{xc}(P)`$, facet slack $S$ at all open winners and target decrease $`K=m\mathbf1^\top`$. In particular $S$ is positive wherever $K$ is positive. Fix a width at most $p$ nonnegative factorization

```math
 S=\sum_i u_i v_i^\top
```

using fixed lift preimages and supporting multipliers. Discard zero terms. Write $`I_i`$ for the **marked** positive coordinates of $`u_i`$ and $`J_i`$ for the positive coordinates of $`v_i`$. Only these coordinates may move in group $i$ in the construction. The group sum keeps every unmarked entry fixed. All factors remain nonnegative with their original supports.

Given nonnegative integers $h,b$, put

```math
 q_b=\max\{q\in\mathbb Z_{\ge0}:q(q+1)/2\le b+1\},\qquad
 N=1+h+q_b .
```

Replace each old term by $N$ equal copies **before the tests are chosen**. Charge at most $pN$ physical factors. At this common limit consider all trajectories giving output $`S-eD`$ for all sufficiently small $`e\gt0`$, with $D$ signed on marked entries and zero elsewhere. In particular both unmarked zeros and positive unmarked entries stay fixed. The target is $D=K$. Allow

* $u$ left vectors and $v$ right vectors with $`u+v\le h`$, observing their products with $D$ on **every** column or row respectively,
* $b$ arbitrary real linear functionals of $D$.

Retain only trajectories giving exactly the answers for $K$ on each measurement. **The convex hull of their decreases contains $K$.** One finite mixture works over a common interval, so the entire affine target path lies in the pointwise mean with the same coefficients for every small $e$. The interval can even be fixed independently of the chosen tests. Adaptive choices based on previous answers give the same result by following the transcript of the target.

This bounds every convex acceptance test on the remaining directions which accepts all realizable directions giving that transcript. Equivalently a convex score bounded above on those realizations satisfies the same bound at the target. For instance one can prescribe all row and column sums exactly, and then try an arbitrary separating hyperplane. It also applies to the more detailed observations below. It does not provide a trajectory factoring $`S-eK`$ at that cost.

## A stronger observation model

Fix $`0\lt\alpha\lt1`$. For each group use real paired displacements $`(x_{ij},y_{ij})`$ on $`I_i\sqcup J_i`$, $`1\le j\le N`$, with both sums over $j$ zero. Extend by zero off these coordinates. The terms in that group are

```math
 \frac1N(u_i+e^\alpha x_{ij})(v_i-e^{1-\alpha}y_{ij})^\top .
```

They are nonnegative for small positive $e$ since movement is confined to positive coordinates. The two linear variations cancel separately. The actual decrease is the sum over $i$ of the extended upper right blocks of

```math
 C_i=\frac1N\sum_j
 \binom{x_{ij}}{y_{ij}}\binom{x_{ij}}{y_{ij}}^\top .
```

Denote this linear map by $`\mathcal D(C)`$. This includes ordinary square-root rotations and unequal scales. No expansion or differentiability hypothesis is imposed on proposed exact witnesses.

Here is a precise strengthening. Choose **any** positive semidefinite blocks $`C_i^*`$ of the indicated sizes with $`\mathcal D(C^*)=K`$. They exist. Assign every marked cell to an old rectangle containing it and add in that block the outer square of the concatenated two unit vectors of the cell. Such a choice uses total trace twice the number of marked cells. These are reference data, possibly of large rank. The observer can see the blocks, query each block on its own list of at most $h$ arbitrary vectors, and take $b$ arbitrary scalar linear measurements jointly on the blocks. Then

```math
 C^*\in\mathrm{conv}\left\{
 C:\ C\text{ is realized by the indicated copies and matches every answer}
 \right\}.                                                        \qquad (1)
```

Every constituent can have exactly the reference total trace. This proves the output version by testing vectors extended by zero to the other side of the block, restricting global vectors to each group and summing the cross readings. It also allows probing the same-side second moments of factor changes. The result concerns convexification of $C$ or its linear images. Enforcing every output entry inside each realization or charging the number of members of the mixture changes the test.

## Proof of (1)

Write $`C_i^*=L_i L_i^\top`$. Let $`\Pi_i`$ be orthogonal projection onto the span of $`L_i^\top w`$ for the vectors $w$ queried at that block. Fix

```math
 B_i=L_i\Pi_i L_i^\top,\qquad H_i^*=C_i^*-B_i .
```

Both parts are positive semidefinite, $`\mathrm{rank}(B_i)\le h`$ and $`H_i^*`$ annihilates every queried vector. Vary $`H_i`$ over positive semidefinite matrices on the orthogonal complement of that block's queries. Impose just the $b$ scalar answers on $B+H$ and its total trace. The resulting set is compact, convex and contains $`H^*`$.

At an extreme point the ranks $`t_i=\mathrm{rank}(H_i)`$ satisfy

```math
 \sum_i t_i(t_i+1)/2\le b+1 .                                    \qquad (2)
```

This is [Pataki, 1998, Theorem 2.2, equation (2.7)](https://gaborpataki.web.unc.edu/wp-content/uploads/sites/14119/2018/07/rankmultpublished.pdf#page=5). Indeed if the left side is larger, a nonzero tuple of symmetric matrices on the respective images solves all homogeneous scalar equations, including trace. Small changes in both signs preserve positive semidefiniteness. Moving to both ends of this bounded segment reduces at least one rank at each end and increases none. Repeating gives a finite convex combination satisfying (2) even without invoking an extreme point theorem.

Each resulting block $`C_i=B_i+H_i`$ has rank at most $`h+q_b=N-1`$. Factor it as $`G_iG_i^\top`$ padding to $N-1$ columns. Take an $`(N-1)\times N`$ matrix $W$ with orthonormal rows perpendicular to the all-ones vector. The columns of $`\sqrt N G_i W`$ give exactly the required zero-sum displacements and second moments. Their absolute entries are bounded by $`\sqrt{N\sum_i\mathrm{tr}(C_i^*)}`$. Thus the original positive factor coordinates alone, this bound and the exponents suffice to select a uniform interval. The zero trace case is constant. This proves (1).

For a test seeing only the output and permitting different limiting splits, pad each block separately to just $`1+h+t_i`$ copies. Cauchy–Schwarz and (2) give width at most $`p(1+h)+\sqrt{2p(b+1)}`$. At zero measurements even the common-base construction costs just $2p$.

## If every marked entry must decrease

There is a second ceiling for the output test using $b$ arbitrary scalar measurements alone. It permits the extra requirement that **every** path strictly decrease **every** marked cell and keep unmarked rows unchanged. At zero measurements even this version costs $2p$ at a common base. Here is a proof for all $b$.

Assume there are marked cells. Reserve $`\eta S`$ on marked rows, with $`\eta\gt0`$ so small that this is at most $K/2$ there. On these rows put $`R=K-\eta S`$. Take the polytope of all nonnegative arrays there with the scalar answers of $R$ and the same total sum. It contains $R$ and each vertex has at most $b+1$ positive entries by linear dependence. Write $R$ as a finite convex combination of its vertices. Assign each positive entry of each vertex to any one old rectangle containing it.

Multiply the marked coordinates of $`u_i`$ inside the trajectory formula by $`1-e\eta`$ **before** adding the centred variation. The zero-sum calculation is unchanged, and this supplies exactly the reserve. For each group the remaining assigned cells have a decomposition into paired vectors of length at most $b+1$, one pair per cell with the appropriate coefficient. Taking the outer squares of their concatenations and using the same centred construction gives width $`p(b+2)`$ with a common base, or $`p+b+1`$ with variable copy counts. Both bounds include the original terms. The empty marked set requires no motion. This argument does not impose the vector queries above.

## Consequence

The [flags opponent](opponent.md) is admissible at polynomial $p$. Thus even choosing exact polynomially many of the indicated probes after seeing the limit, then applying unrestricted convex separation, cannot exclude polynomial cost. All charges concern the same facet table. The convex mean is a test witness only. A physical lift would have to pay to combine its members. This is a polynomial ceiling, leaving the counting-order question open.
