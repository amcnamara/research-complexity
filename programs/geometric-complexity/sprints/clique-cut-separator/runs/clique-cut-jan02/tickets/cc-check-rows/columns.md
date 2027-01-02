# Factoring the omitted rows and restoring the others

This is a finite proof of the last step of [the signed criterion](../cc-adversary-canonical/criterion.md#proof-of-the-price-comparison). It keeps one designated set and the same observations for all columns. It avoids having to add back the chosen rows by a polyhedral convex hull.

## A finite separation lemma

Let $W$ be a nonempty finite row set. Suppose $`A_i\in\mathbb R^W`$ are finitely many nonnegative vectors, one of them identically one, and $`h\in\mathbb R^W`$ is nonnegative. Then $h$ is a nonnegative combination of the $`A_i`$ if and only if the following implication holds for every **signed** $q$.

```math
 \sum_{w\in W}q_w=1,\quad
 \langle q,A_i\rangle\ge0\ \text{for all }i
 \quad\Longrightarrow\quad
 \langle q,h\rangle\ge0 .
```

The forward implication is summation and works without the affine constraint. For the converse the zero target needs no payment. Otherwise write $`M(g)=\sum_w g_w`$ and normalize each nonzero vector $g$ by dividing by $M(g)$. Keep each zero vector zero. If the normalized target lies in the convex hull of the normalized generators, multiplying back by $M(h)$ gives the desired combination, with zero generators discarded.

If it is outside, strictly separate it from that compact hull. Write the separating functional as $`g\mapsto p^\top g`$, with value strictly below $r$ on the normalized target and strictly above $r$ on the normalized generators. Thus $`p-r\mathbf1`$ pairs negatively with $h$, positively with every nonzero generator and trivially with each zero generator. Its coordinate sum is positive because one generator is $`\mathbf1`$. Dividing by that sum produces a forbidden $q$. This proves the lemma, including targets with zero entries.

## Application to one test shared by all columns

Write $`W=X\setminus D`$ and assume $W$ is nonempty. Use the polyhedron of test (32) with the norm condition replaced by the [coefficient lift](ball.md). It has $B$ physical inequalities, built from one $f$ and one $D$. For each $`z\in W`$, fix a single feasible lift $`u_z`$ projecting to $z$. Let $`A_i(z)`$ be the slack of inequality $i$ at this lift and include an additional constant-one generator. Let $a$ be one admissible shift valid throughout the projection for every column.

Fix $`y\in Y`$ and put $`h_y(z)=H(z,y)-a`$. Any affine combination $`\sum_z q_z u_z`$ with nonnegative combined slacks satisfies every lift inequality and equation. Its projection is $`v=\sum_z q_z z`$ in the cube. The shift is valid throughout that projection. Since distance to a binary word is affine there, $`\sum_z q_z h_y(z)=H(v,y)-a\ge0`$. Thus the lemma gives coefficients $`c_i(y)\ge0`$ for this column. Choosing such coefficients separately on the right uses the identical $`B+1`$ left vectors throughout.

Extend each $`A_i`$ by zero on $D$. Add a singleton indicator for every member of $D$, with the original shifted row on the right. With $`\widetilde A_i`$ denoting the extensions, for every pair one gets

```math
 H(x,y)-a=
 \sum_{i=1}^{B+1}\widetilde A_i(x)c_i(y)
 +\sum_{d\in D}\mathbf1[x=d]\,(H(d,y)-a) .
```

Every summand is nonnegative. Even if *no* unit vector at a selected row passes the norm constraint, the extra $m$ products are still valid. If $W$ is empty just use the singleton part. The constant term costs one product total, independently of the number of columns.

[Columns.lean](Columns.lean) verifies the finite separation lemma and the product assembly. `signed_to_payment` uses strict separation of a point from the convex hull of a finite set, `payment_to_signed` checks the unrestricted signed direction and `full_table` treats the rows as the disjoint union of $W$ and the exceptional set. The common left vectors are explicit. The affine interpretation of the lift, Hamming formula and common shift are supplied by hand. The three axiom reports in Lean 4.19.0 at trust zero use only `propext`, `Classical.choice` and `Quot.sound`.

## Two columns with very different admissible margins

This test separates two assertions about a **given** $f$. It makes no claim that the optimum ranks must differ.

Take five bits, using decimal integers for words. Put $`Y=\{0,30\}`$ and $X$ its complement in the cube. Take $k=1$. Give the two coordinates of $f$ by

```math
 f_y(x)=H(x,y)-p_y,\qquad p_0=1/2,\qquad p_{30}=2^{-b},\quad b\ge2 .
```

They are affine on the cube and nonnegative on $X$. Use all 16 odd-weight words plus words 3 and 12 as $D$. The constant column and the five bit-sign columns on the odd words are mutually orthogonal with squared norm 16. This follows by flipping two bits, one in a nontrivial character of degree one or two and one outside it. Hence $t=6$ and $m=18$. On the odd words put $`\mu_x(z)=(6-2H(x,z))/16`$ and give the two additional words zero coefficients. Orthogonality gives every binary $z$ the correct affine representation of $`(1,z,f(z))`$, of squared coefficient norm $3/8$. This also works for $`z\in Y`$ with $f$ evaluated by its formula, though those combined readings are then negative in one coordinate.

All passing points have $`H(v,y)\ge p_y`$ for both columns. These bounds are attained. For either $y$ use the coefficients

```math
 (1-p_y)\mu(y)+p_y\mu(y\mathbin{\oplus}1),
```

where the second word flips the low bit. Their norm fits by convexity, the distance to $y$ is $`p_y`$, and the other column has ample slack since the two forbidden words are distance four apart. Thus the optimized test passes, as does the fixed test at $`a=2^{-b}`$. Every larger admissible fixed shift fails for this same $f$ and $D$. A common shift cannot be replaced by the larger margin. The example also shows why equality cannot be counted as failure.

[shifts.py](shifts.py) checks these facts exactly for $`b\in\{2,20,257,2048\}`$. On $W$ it uses the two features and the constant with coefficient $`p_y-\min p`$ to pay each column, then restores the selected rows. It checks 32 representations, eight boundary witnesses and 240 restored entries. This finite example tests the quantifiers. The proof handles arbitrary real observations.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-rows
python3 -B "$D/shifts.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Columns.lean")
```
