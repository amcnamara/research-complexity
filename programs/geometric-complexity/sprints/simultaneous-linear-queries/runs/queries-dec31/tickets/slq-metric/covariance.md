# A price for overlapping corrections on the actual coefficient space

**RIGIDITY · author calculation.** Use the full real model in [the sprint](../../../../SPRINT.md). We seek an obstruction at $`s=o(u^{3/2})`$ after [CONSTRUCT](../slq-construct/evidence.md) ruled out the quadratic conjecture. The issue left by [the hierarchy argument](../slq-rigidity/hierarchy.md) at `fa5149578d1f18f94ada7b12e0df746e70ce41e9` is how to pay for the shared directions of two groups. Here is an alternative that allows arbitrary overlaps and never needs a frequency cap. Getting a cheap collection of corrections remains the difficult step.

## A criterion with no restriction on overlaps

Fix a full dictionary map $`F:\mathbb R^L\to\mathbb R^{u\times u}`$ with $`L\le u^3`$. Choose any exact decoders $`B_a:\mathbb R^u\to\mathbb R^L`$ with rows supported on the common list, so $`F B_a z=a z^\top`$. Work under **any** distribution obtained by conditioning the uniform full grid on an event of probability at least a fixed $`\eta\gt0`$. One may also retain a query-dependent subspace of test vectors with orthogonal projector $`J_a`$, as long as $`\mathbb E\,\mathrm{tr}(J_a)\ge u/2`$. For example, imposing zero coefficients on $`u/8`$ positions leaves at least $`7u/8`$ dimensions. Set

```math
 C_a=B_a J_a,\qquad M=\mathbb E C_a C_a^\top,\qquad H=\mathrm{im}(M).
```

For a fixed direction $`h\in\mathbb R^L`$ let $`f_h(a)=C_a^\top h`$, $`p_h=\Pr[f_h\ne0]`$, and $`\psi(p)=p\log(e/p)`$ with $`\psi(0)=0`$. Given any finite family $`h_j`$, form

```math
 D=\sum_j h_j h_j^\top,\qquad
 T=M^{1/2} D M^{1/2},\qquad
 \mathcal C=\sum_j\psi(p_{h_j})\, h_j^\top M h_j .                 \qquad (1)
```

The vectors may repeat, have arbitrary weights folded into them and touch all the labels. Activation is charged only when the **resulting coefficient function** is nonzero. The probability that any label in the support is selected also works as an upper estimate. In particular, the rows of overlapping correction maps are allowed. There is no cost just for naming a group.

**Claim.** For all sufficiently large $u$, if $T$ on $H$ has at most $r$ eigenvalues below $`b\gt0`$, then

```math
 \mathcal C\ \ge\ c_\eta b\left(u^2/20-r/\eta\right).                \qquad (2)
```

In particular a cost $`o(u^2)`$, a constant floor and $`o(u^2)`$ exceptional modes would contradict exact decoding. This is a sufficient objective for a lower bound, for which one can choose the law, the policy, the retained directions and the corrections. A universal construction of such corrections under $`s=o(u^{3/2})`$ would suffice. The statement alone gives no conversion from list length to this cost.

### Proof and a sharper form

Let $`\mathcal H`$ be the Euclidean space of vector functions with the chosen probability weights, modulo equality almost surely, and $`\mathcal B=\{f_h\}`$. The identification $`M^{1/2}h\mapsto f_h`$ is an isometry from $H$ onto $`\mathcal B`$ by definition. In this identification $T$ is the sum of the outer products of the functions. Common null directions cost nothing and add no dimension.

Write $`K=u^4`$, $`x=2a/(K-1)-\mathbf1`$ and let $Y$ be $x$ projected off the vector of ones. Define

```math
 S f=\mathbb E\left[Y(J_a f(a))^\top\right],\qquad
 S^*A(a)=J_a A^\top Y .
```

Every function $`S^*A`$ lies in $`\mathcal B`$. Indeed $Y$ is a fixed linear transform of $a$, and composing the corresponding matrix functional with $F$ gives the desired $h$. This is the only use of the whole dictionary in the lower estimate. Allowing a different $F$ for each list would lose the conclusion.

Under the unconditioned law the coordinates of $x$ are independent, symmetric and bounded by one. The variance is $`(K+1)/(3(K-1))`$. Thus $`\|S\|^2\le1/\eta`$ by the formula for the adjoint. Also $`\|Y\|^2\ge u/6`$ except on an event of probability tending to zero, by Chebyshev for $`\sum_i x_i^2`$ and Markov for $`(\sum_i x_i)^2/u`$. This remains true after conditioning. Summing on matrix units gives

```math
 \mathrm{tr}(S^*S)=\mathbb E\left[\|Y\|^2\mathrm{tr}(J_a)\right]\ge u^2/20.
```

For any unit vector $v$, the unconditioned tail of $`|v^\top Y|`$ at $t$ is at most $`2e^{-t^2/2}`$, by multiplying $`\cosh z\le e^{z^2/2}`$ on the projected coefficients. On an event of conditional probability $p$, integrate the minimum of $p$ and $`(2/\eta)e^{-t/2}`$ over $`t\ge0`$ to bound the restricted second moment by $`2p(1+\log(2/(\eta p)))`$. Apply this to the columns of a unit Frobenius matrix $A$, scaling by their squared lengths. Cauchy–Schwarz on the support of $f$ gives

```math
 \|S f\|_F^2 \le C_\eta\,\psi(\Pr[f\ne0])\|f\|_{\mathcal H}^2 .
```

Consequently $`C_\eta\mathcal C\ge \mathrm{tr}(S^*S T)`$ on $`\mathcal B`$. Diagonalize $T$ and pay at most $`1/\eta`$ lost trace per exceptional eigenvector. This proves (2) with $`c_\eta=1/C_\eta`$.

A useful refinement only asks that the low eigenspace $U$ have $`\mathrm{tr}(S^*S P_U)=o(u^2)`$. It may have arbitrarily many directions. Still more directly, lower bounding the trace against $T$ by a positive constant times $`u^2`$ suffices. Thus a bad conditioning example in a few outputs can invalidate the rank-only objective without invalidating a test concentrated on the target.

## What happens to the ridge

For clarity, use a fresh letter $Z_a$ for either $`C_a C_a^\top`$ or the matrix of [equation (18)](../slq-rigidity/hierarchy.md#simultaneous-choice-of-metrics), and let $`M_0=\mathbb E Z_a`$. Delete unused coordinates. On a list with indicators $`I_i`$ and marginal probabilities $`p_i\gt0`$, put $`A_a=\mathrm{diag}(I_i/p_i)`$. For **any** two maps $R,V$ on the labels,

```math
 R(M_0+\rho I)V^\top=\mathbb E R(Z_a+\rho A_a)V^\top .              \qquad (3)
```

In particular this keeps $`\rho R V^\top`$ on overlaps. Write $`r_i=Re_i`$, $`v_i=Ve_i`$ and $`p_{ij}=\mathbb E I_i I_j`$, including the diagonal. The full squared second moment on the right before averaging the matrix is

```math
 \begin{aligned}
 &\mathbb E\|RZ_aV^\top\|_F^2\\[0pt]
 &+2\rho\sum_i p_i^{-1}\mathbb E\!\left[I_i\langle RZ_aV^\top,r_i v_i^\top\rangle_F\right]\\[0pt]
 &+\rho^2\sum_{i,j}\frac{p_{ij}}{p_i p_j}
       \langle r_i,r_j\rangle\langle v_i,v_j\rangle .               \qquad (4)
 \end{aligned}
```

The cross term can have either sign for distinct maps. For $`R=V`$ every summand in the last line and the mixed term are nonnegative. In the stacked metric of (18), where $`R^\top R=G`$ and $`R Z_a R^\top`$ is an orthogonal projector, the additional diagonal contribution alone is $`\rho^2\sum_i G_{ii}^2/p_i`$.

For a concrete failure take three copies of each coordinate measurement. Fix one coordinate and on a nonempty event where it is needed use the first two copies with half its coefficient each. Elsewhere use the third copy. Let $h$ be the unit difference of the first two. Then $`h^\top Z_a=0`$ for both choices of $Z_a$ and $`R=V=\rho^{-1/2}h^\top`$ gives mean one and second moment $`1/p`$, where $p$ is the event probability. The model permits $`p=K^{-u}`$ by choosing a single query. There are at most $`3u^2`$ readings for $`u\ge3`$. More generally split any cell into two copies on its use event, with the same calculation. If desired make all readings dense by adding one common dense offset to every matrix, storing the offset and subtracting its contribution once. The two copies have identical coefficients as before. This example tests dropping the ridge or calling its moment uniformly small. Deleting a copy defeats it. It says nothing about the best choice of maps.

### Eliminating common nulls

For (1) use the exact covariance on the quotient, or the active ridge $`Z_a+\rho Z_a`$ with $`Z_a=C_a C_a^\top`$. The normalized row vectors and their squared lengths then change only by the common scale. The exact normalizations $`M^{\dagger/2}`$ may be huge. No norm bound on them entered (2).

Even for $`W=M+\rho I`$ the passage in the direction needed for (2) is one-sided. If $`W^{1/2} D W^{1/2}`$ has the floor $b$ off $r$ modes, pull back the good space on $H$ by $`W^{-1/2}M^{1/2}`$. Its codimension there is at most $r$, and the squared least stretch on $H$ is $`\lambda/(\lambda+\rho)`$ with $`\lambda`$ the least **positive** eigenvalue of $M$. Hence the floor transfers with that factor, by the variational principle. At fixed $u$ one can take $`\rho\le\lambda`$ even if $D$ depends on $`\rho`$. This argument requires a fixed $M$. The moving covariance in (18) does not come with such a uniform least eigenvalue.

There is also a structural issue with applying the old count of low eigenvalues. If the maps use the same direction twice, the stacked Gram matrix has an extra zero eigenvector for the difference. On the original space the repeated contributions add. The two Gram matrices share nonzero eigenvalues only. Testing (1) directly avoids counting zeros arising solely from the number of copies.

## Numerical budget still missing

For coordinates scaled to $`h_i=e_i/\sqrt{M_{ii}}`$ on used rows, the cost is at most $`s\log(eL/s)`$ by concavity, when $`1\le s\le L`$. At the proposed threshold this is $`o(u^2)`$. The missing floor is real. The decoder covariance can be arbitrarily close to singular without a single unused or duplicate column. Enlarging the family to every linear direction removes the support partition restriction but no argument here guarantees both cheap cost and a useful floor. The next test is to force expensive corrections in an actual exact scheme while leaving the access exponent unchanged.
