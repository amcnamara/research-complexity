# Evaluating both sides of the cone lift

The existence proof uses [homogeneous Farkas](gram.md#exact-nonnegative-products-from-an-approximate-cone). For the [rational lift](rational.md#rational-cone-lift-at-the-same-asymptotic-width), the nonnegative factors can also be written directly. This avoids finding a new representation by linear programming for each column. Here $D\ge2$ and the rational vectors, height $h$ and parameters $\rho,\delta$ are those in (4) and (5).

At a two-coordinate merge start with a row pair $(x,y)$ and a column pair $(p,q)$. Use a bar to denote the column variables. Start the two copies of the fold at

```math
 (r_0,s_0)=(|x|,|y|),\qquad
 (\bar r_0,\bar s_0)=(|p|,|q|).
```

For each angle take the exact updates

```math
 r_j=c_jr_{j-1}+b_js_{j-1},\qquad
 v_j=-b_j r_{j-1}+c_j s_{j-1},\qquad s_j=|v_j|
```

and the same for the barred variables. Here $v_j$ denotes the signed second component at a rotation. With $`\tau=b_\nu/c_\nu`$, pass the two numbers

```math
 R=r_\nu,\qquad P=\bar r_\nu+\tau\bar s_\nu
```

up their respective trees. The row number is at most the Euclidean length of the incoming pair. By Cauchy–Schwarz the column number is at most $`\sqrt{1+\tau^2}=1/c_\nu`$ times the corresponding length. Both are nonnegative. The row has $`\tau r_\nu-s_\nu\ge0`$ by the angle invariant.

For a real number $u$ write its positive and negative parts as $u_+,u_-$. Charge the two terms

```math
 G(u,w)=|u||w|-uw=2u_+ w_-+2u_- w_+ .
```

Every orthogonal rotation preserves the dot product. Taking absolute values of the second components then increases it by $`G(v_j,\bar v_j)`$. Accounting also for the two initial absolute values and the terminal angle bound gives exactly

```math
 RP-xp-yq =
 G(x,p)+G(y,q)+\sum_{j=1}^\nu G(v_j,\bar v_j)
 +(\tau r_\nu-s_\nu)\bar s_\nu . \qquad (8)
```

This uses $`2\nu+5`$ nonnegative products per merge, with independent evaluation on the two sides. It implements the dual weights on the absolute-value and angle constraints. Equality constraints are evaluated exactly. When summed over the tree, each internal product cancels with its appearance as an incoming product at its parent. Thus the total is $`R_*P_*-a_x^\top b_y`$ for root values $`R_*,P_*`$. At the root $`R_*\le h`$ and $`P_*\le(1+\rho)\|b_y\|_2`$. Append the two products

```math
 (h-R_*)P_*+1\cdot(1-\delta-hP_*).
```

The last factor is nonnegative by (4). The resulting sum is exactly $`1-\delta-C_{xy}`$. Width has the order in (5). Rational bit lengths stay polynomial directly as well. For each word take a common denominator for all its input coordinates, then multiply by the product of denominators of the rational coefficients of all rotations and terminal multipliers, one copy per occurrence. Each update is linear up to a sign, so this clears all those intermediate denominators. Absolute values stay bounded by the norm estimates, and the final two terms add only the height and shift costs. This is a per-word evaluation rule given a separating matrix.

[Exact replay](fold.py) evaluates row and column factors separately and checks every entry for four singleton-label cuts including a dictator and a genuine two-coordinate parity. The latter uses an off-diagonal separator. The smallest shift ratio tested is $`1/589824`$ using the general determinant bound in two bits. The [Lean calculations](Gram.lean) cover the dot-product update, terminal product, two-term split, rational rotation and precision inequalities. The angle invariant and tree induction are hand proofs.
