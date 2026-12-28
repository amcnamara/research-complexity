# Testing the four-bit recovery proof on the three-bit table

The [public four-bit theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/Lifting/FourBit/Algebra/Lifting.lean#L82-L111) is especially close. Its algebraic tiling permits signs and repeated labels. The selector in Boolean notation is $`u_i\oplus b`$ up to output complementation. With $`x=u_0\oplus u_1`$, $`y_0=b`$ and $`y_1=b\oplus i`$, it is

```math
 u_0\oplus y_x .
```

This is exactly an extra independent **Alice** mask bit. In the assigned game that mask is missing. Fixing all masks deletes rows from the hard game. The following is a test of whether the local proof can instead be run directly.

## Scope of the test

Use the [local identity, marginal laws and gain inequality](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/Lifting/FourBit/Algebra/Algebra.lean#L31-L145) as the template. Over the reals it is impossible to meet even the following necessary conditions for that template for ordinary two-address Index, including simultaneous recovery of any positive finite number of its output bits.

* Take a finite nonempty collection of samples $s$ of positive masses $`p_s`$. Each specifies a row group $a$ with a designated basis index $i$ and a column group $b$ with index $j$. Within a group take any linearly independent list of real functions $`e_{a,i}`$ on rows or $`h_{b,j}`$ on columns. Write $`\mu_{a,i}`$ and $`\nu_{b,j}`$ for the total masses designating those group-index pairs. Zero-mass indices are allowed. Price a tensor by the product of its marginal masses. Group-dependent normalizations cancel.
* There are separate functions $`L_s(x),H_s(y)`$. For each output vector $z$ the function $`L_s(x)H_s(y)\mathbf 1[G(x,y)=z]`$ expands in the sample's two lists with coefficient one at $`e_i h_j`$ and every other nonzero coefficient on a tensor with **strictly higher** price than $`\mu_i\nu_j`$. Group subscripts are suppressed. The same masks and pivot apply at every $z$.

The published $`\mathrm{fourLines}`$ identity has a leading coefficient one and $`\mathrm{gain}`$ increases the price by at least $`\ell\gt1`$ for every other term, including the other constant term. Duality gives linear independence. The conditions above allow the other coefficients to depend arbitrarily on the output. A proof using a different kind of recovery, ties among auxiliary terms, or only a selected collection of aggregate parities is outside this test.

## Constant columns force a restriction

Sum the expansion over all $z$. The coefficient of $`e_i h_j`$ becomes the positive number of output vectors. Hence $`L_s,H_s`$ belong to the two spans, as follows by fixing a nonzero evaluation on the other side. The $i$ and $j$ coefficients are nonzero. Every other component of each factor has strictly higher marginal mass, by pairing with the opposite pivot. In particular only positive-mass indices occur.

Now sum instead against $`(-1)^{z_r}`$ for an output coordinate $r$. The pivot vanishes. The resulting expansion of $`L_s H_s(-1)^{G_r}`$ uses only strictly higher priced tensors.

Fix a column $y$ at which the output on coordinate $r$ is independent of the row. In a given column group suppose some positive-mass direction is nonzero at $y$. Choose one, $j$, of largest such mass, and a sample designating it. Then $`H_s(y)\ne0`$ by the first expansion. At this column the signed expansion must still have a nonzero coefficient at row direction $i$, since the sign is constant in the row. That requires a nonzero direction at $y$ of column mass strictly above $`\nu_j`$, a contradiction.

Thus every positive-mass column direction vanishes on every table word having even one constant table. On all remaining columns every coordinate is XOR with a column bit. In particular for any fixed $r$ the signed product on the whole matrix is

```math
 (D L_s)(x)(E H_s)(y),\qquad
 D(x)=(-1)^{x_r},\qquad E(y)=(-1)^{y_{r,0}} .
```

Here $D,E$ act by invertible diagonal sign changes. On discarded columns both sides are zero.

## XOR cannot supply the strict gain

Both transformed factors are nonzero and expand in the positive-mass lists, by the signed identity. Let $`u_s,v_s`$ be the **least** marginal masses used in these two expansions. Pairing the two terms of least mass gives

```math
 u_s v_s\gt \mu_i\nu_j . \qquad (1)
```

For each positive-mass row index in one group choose a sample designating it which maximizes $`u_s`$ there. Call the maximum $`U_i`$. The selected $`L_s`$ are independent by triangularity in order of marginal mass. Applying $D$ preserves independence. The resulting square coefficient matrix on positive indices has a nonzero determinant term. Hence some permutation $`\pi`$ of those indices has $`U_i\le\mu_{\pi(i)}`$ for all $i$. It follows that

```math
 \sum_{s\text{ in group}}p_s\log u_s
 \le\sum_i\mu_i\log U_i
 \le\sum_i\mu_i\log\mu_{\pi(i)}
 \le\sum_i\mu_i\log\mu_i .
```

The last step follows from $`\ln t\le t-1`$ on the ratios and invariance of the sum under permutation. The same argument for the columns uses the common invertible $E$. Add the two inequalities over all groups. This contradicts the strict mass-weighted sum of the logarithms in (1).

The obstruction applies to the local template even with new weights and lists. It does not bound the complexity of arbitrary algebraic tilings from above.

## Earlier active-test version

The [15 December draft, section 2.2, (2.1)–(2.2)](https://shmcg.github.io/papers/recovery-theorems.pdf#page=3) uses a different hypothesis. On each sampled submatrix the bit is a nonconstant basis function of one side alone. A label carrying an active test must also occur with positive probability as an inactive label. On two-address Index an active row label must contain both rows. In an inactive use of that label the columns must therefore all be constant tables, with variation between columns. Their label must itself have an inactive use, which would require a nonconstant function of the row on these same constant tables. This is impossible. Starting with all tests on the column side would already violate its required inactivity. This rules out applying that sufficient condition directly as well.
