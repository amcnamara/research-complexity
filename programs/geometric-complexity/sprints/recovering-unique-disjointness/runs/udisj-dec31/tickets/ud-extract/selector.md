# An exact test independent of the supplied right sides

**EXTRACT · Reduction for all pairs.** The [geometric proof](existence.md) gives a table if the addition is missing enough dimensions. In the complementary case, for logarithmic $k$ one can discard only polylogarithmically many labels and use **any** $`k+1`$ others for the following test. There is one row family and a one-parameter family of columns. Existence for these choices is equivalent to a condition on the actual projected lift's inequality normals. It involves no translation, lift preimages, tightening parameters or right sides. A failure has a sparse witness for **each** choice of row multipliers. I do not exclude all such failures.

## 1. The common optimum

Use the original real pair $`R=C_n+Q`$ of [the assignment](../../../../SPRINT.md). Put $`r=D-\dim Q`$. In ordinary binary singles and product coordinates take a row basis annihilating the direction space of $Q$. Pick $r$ independent columns and exclude every label occurring in them, at most $`2r`$ labels. The projection of $Q$ onto the singles and products of the **remaining** labels is full-dimensional. A linear dependence there would be a row combination vanishing on every chosen column.

Take any remaining $k$ labels and one more remaining label $z$ as selector. On a binary word the price $`w_A`$ of each nonempty row $`A\subseteq[k]`$ reads

```math
 -\left(z-\sum_{i\in A}x_i\right)^2
 =-z-\sum_{i\in A}x_i+2\sum_{i\in A}zx_i
       -2\sum_{i\lt j,\ i,j\in A}x_ix_j.                           \qquad (12)
```

The support is zero on the whole target, including all assignments outside these coordinates. All rows are optimal at the origin. Project **all three** bodies orthogonally onto the linear span $W$ of these prices. Use $C,Q,R$ for the projected bodies below. This projection is free and $Q$ is full-dimensional in $W$. Define $`x_B\in C`$ to be the projected point with selector one and ordinary bits $`1_B`$ on the $k$ labels, for every $`B\subseteq[k]`$. For any **common** $`0\lt\epsilon\le1`$ use $`c_B=\epsilon x_B`$. These mixtures with the origin are in $C$ and have scale $`\lambda_A=\epsilon`$ and normalized slacks $`(1-|A\cap B|)^2`$ on every column. No extra group is needed.

For $`k=\lceil24\log_2 D\rceil`$ and sufficiently large $n$, either the [exact dimension hypothesis (9)](existence.md#1-finite-statement) holds or there are enough remaining labels. In fact when (9) fails we have $`r=O(k^8\log^2(2k))`$ by the same inversion as in [Section 6](existence.md#6-consequence-for-cheap-pairs), including $`r=0`$. The second case provides a test whose success remains open.

## 2. Which lift data matter

Project the given positive lift's output to $W$. Let $L$ be the direction space of the **affine hull** of its feasible set. In coordinates centered at a point of that hull let $`F:L\to\mathbb R^b`$ be the linear parts of the inequalities and $`P:L\to W`$ the linear part of the output. Thus $P$ is onto. Passing to the affine hull adds only equations true at every old feasible point, which remain true after tightening.

For any proposed bound $`\tau\ge0`$, the following statements are equivalent.

1. With the projected presentation fixed, some common $`\epsilon`$, translation $`q\in Q`$ and preimages of $`q+\epsilon x_B`$ give residual at most $`\tau`$ on all rows after simultaneous tightening and reoptimization.
2. There are $`v_B\in L`$ with $`Pv_B=x_B`$ such that for $`h_i=\max_B(Fv_B)_i`$,

```math
 \max_{v\in L,\ Fv\le h} w_A\cdot Pv\le\tau
 \quad\text{for every row }A.                                    \qquad (13)
```

3. The redistribution test of Section 3 holds.

**From 1 to 2.** Choose a feasible preimage $`y_0`$ of $q$ since $`0\in C`$. For the chosen preimages $`y_B`$ set $`v_B=(y_B-y_0)/\epsilon`$. Substitution of $`y=y_0+\epsilon v`$ identifies the tightened system exactly with $`Fv\le h`$ in $L$. Its output is $`q+\epsilon Pv`$. Because (12) has support zero, (13) follows.

**From 2 to 1.** Take any interior point $q$ of $Q$ in $W$. It is interior to $R$ since $`0\in C`$. It has a preimage $`y_0`$ in the relative interior of the lift. Indeed, take a relative interior point, extend the segment from its image past $q$ a little inside $R$, lift that extension and interpolate. If its image is $q$ already, use it directly. Every nonconstant inequality on the affine hull has strict slack at $`y_0`$. Thus for a common sufficiently small $`0\lt\epsilon\le1`$ all the points $`y_0+\epsilon v_B`$ are feasible. Constant inequalities do not move. The same substitution gives the required result, with residual exactly the support in (13). This argument does not charge or assume a lower bound on the scale. It uses the permission to take nonvertex columns and real lift data. All systems here have finite attained supports whenever feasible, since their recession directions satisfy $`Fd\le0`$ in $L$ and therefore $`Pd=0`$ by boundedness of the original output.

## 3. Redistribution of the actual inequality multipliers

Take transposes on $L$ and define

```math
 K=\{u\in\mathbb R_+^b:F^\top u\in P^\top W\},\qquad
 P^\top\phi(u)=F^\top u\quad(u\in K).
```

The map is unique by surjectivity of $P$. It extends linearly to the span of $K$. Choose **one** $`u_A\in K`$ with $`\phi(u_A)=w_A`$ for each row. Such choices exist by duality. We may restrict to extreme points of the individual multiplier polyhedra, which are pointed because of nonnegativity. In particular there are only finitely many choices to consider.

**Test 3.** There must exist such a tuple of row multipliers for which *every* nonnegative $`\alpha_A`$ and $`v_B^*\in K`$ satisfying

```math
 \sum_A\alpha_A=1,\qquad
 \sum_A\alpha_A u_A=\sum_B v_B^*                                      \qquad (14)
```

obey

```math
 \sum_B x_B\cdot\phi(v_B^*)\le\tau.                                   \qquad (15)
```

The equality in (14) holds on all $b$ physical inequality coordinates. Equality on prices alone would lose information. Zero coefficients and zero vectors are allowed. In a violation one can require at most $`b+1`$ nonzero terms in total across the two sides.

**Proof.** In (13), permit any common right side $h$ dominating $`Fv_B`$ for every $B$. Reducing it to the maxima preserves the columns and cannot increase the supports. For each row, (13) at that right side is equivalent to some $`u_A`$ as above with $`u_A^\top h\le\tau`$, by strong duality. A minimizing extreme point exists whenever these supports are finite, since the dual feasible set is a nonempty pointed polyhedron. The optimum can use fresh multipliers.

Fix the tuple and test the linear inequalities $`Fv_B\le h`$, $`Pv_B=x_B`$ and $`u_A^\top h\le\tau`$. Their Farkas alternative puts multipliers $`v_B^*\ge0`$ on the first inequalities, signed prices on the equations and $`\alpha_A\ge0`$ on the last inequalities. Cancellation on each free $`v_B\in L`$ requires $`F^\top v_B^*=P^\top\phi(v_B^*)`$, using the equation with sign $`x_B-Pv_B`$. Cancellation on $h$ requires equality of the two sums in (14). The contradiction is exactly that the left side of (15) exceeds $`\tau\sum_A\alpha_A`$. A zero total of the row weights forces all multipliers to vanish by nonnegativity and injectivity of $`P^\top`$, so we normalize to one. Conversely, summing the inequalities against any such multipliers gives (15).

For sparsity, in a violating combination fix each nonzero $`v_B^*`$ up to a nonnegative coefficient. Use these vectors with a minus sign and the $`u_A`$ with a plus sign, appending coordinate zero to column vectors and one to row vectors. If more than $`b+1`$ remain, choose a nonzero dependence. Its coefficients have both signs by the last coordinate and nonnegativity of all unsigned vectors. Adjust the combination along the dependence in the direction not decreasing (15)'s left side until a coefficient vanishes. Iterate. One may first split the column vectors into extreme rays of the pointed polyhedral cone $K$, applying the same reasoning before recombining.

## 4. What a violation costs the addition

Among the permitted tuple choices in Section 3 take multipliers optimal on the **original** projected lift at each $`w_A`$. In coordinates centered at any feasible lift point of output $p$, let the old right sides be $g$. For $`u\in K`$,

```math
 u\cdot g+\phi(u)\cdot p\ \ge\ h_R(\phi(u)),
```

with equality at the chosen rows. By (14) and $`h_C(w_A)=0`$, any violation forces

```math
 \sum_A\alpha_A h_Q(w_A)-\sum_B h_Q(\phi(v_B^*))
 \ \ge\ \sum_B h_C(\phi(v_B^*))
 \ \ge\ \sum_B x_B\cdot\phi(v_B^*)\gt\tau .                           \qquad (16)
```

In particular, for **any** lift of $Q$ it is impossible to redistribute a sum of optimal nonnegative inequality multipliers for the column prices $`\phi(v_B^*)`$ back into multipliers for the prices $`\alpha_Aw_A`$ with that same total on its own physical rows. Such an equality would imply the reverse weak support inequality by dual feasibility on the rows and optimality on the columns. This assertion concerns the reverse direction of redistribution only.

If $`a+b+1\lt D^{3/2}`$ at sufficiently large $n$ and the indicated logarithmic $k$, the [transfer](transfer.md#1-the-grouped-implication) forces a violation at $`\tau=1`$ for **every** tuple in every such choice of labels, including after changing the supplied positive presentation within budget. For tuples optimal before tightening one gets (16) as well. This is a necessary condition on a hypothetical cheap pair. The violation and its support can change with the labels and the tuple. We lack a charge for those changes across the two fixed lifts.

**Comparison.** [Earlier balanced decompositions](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/finite-diameter/balance.md) at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79` eliminate a radius and an unknown addition for prescribed factor rows by Farkas' lemma. Here (12) and contraction around one relative interior preimage eliminate the actual right sides in a supplied presentation. The new test uses its entire homogeneous multiplier cone, allows new row optima, and distinguishes the forward split on the positive lift from the forbidden reverse split on the negative lift. No new table or presentation is assumed free.
