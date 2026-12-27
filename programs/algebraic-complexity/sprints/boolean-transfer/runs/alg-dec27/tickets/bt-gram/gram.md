# The strict factorization norm test

Use [the full cut and notation](transport.md). For any finite sets of unit real vectors $`u_x,u_y\in\mathbb R^D`$ consider the cross matrix $`C_{xy}=u_x^\top u_y`$. Assume the supplied nonnegative product is $`M-\epsilon J+\epsilon C`$. For the linear labels these vectors concatenate one indicator per letter in disjoint blocks and divide by $\sqrt L$. This section needs no linearity of the labels.

Write $`g=\gamma_2(C)`$, the minimum of $`\max_x\|a_x\|_2\max_y\|b_y\|_2`$ over all real factorizations $`C_{xy}=a_x^\top b_y`$. The given representation has cost one. Put

```math
 \mathcal X=\mathrm{conv}\{u_xu_x^\top:x\in X\},\qquad
 \mathcal Y=\mathrm{conv}\{u_yu_y^\top:y\in Y\},\qquad
 d=\tfrac12\min_{P\in\mathcal X,\ Q\in\mathcal Y}\|P-Q\|_* .
```

The star denotes the sum of singular values. The norm gap satisfies

```math
 \begin{aligned}
 g &= \max_{P\in\mathcal X,\ Q\in\mathcal Y}\|\sqrt P\sqrt Q\|_*,\\[0pt]
 \tfrac12 d^2 &\le 1-\sqrt{1-d^2}\le 1-g\le d.
 \end{aligned} \qquad (2)
```

In particular, $g\lt1$ **if and only if** the two hulls are disjoint. In that case one can append a nonnegative product of width

```math
 O\!\left(\mathrm{rank}(C)\log\frac{2}{1-g}\right)
 \quad\text{and keep shift}\quad
 \epsilon(1-g)/2. \qquad (3)
```

For the zero matrix use the full shift and append nothing. For the label model the logarithm in (3) is polynomial in $D$ whenever it is finite. [Rational precision](rational.md) gives a separate rational product, with an explicitly priced shift. Strictness for general real data alone places no polynomial bound on the logarithm.

## Equality and the size of the gap

[Lee, Shraibman and Špalek, CCC 2008, Theorem 9](https://www.ucw.cz/~robert/papers/discdpt.pdf#page=4) gives

```math
 g=\max_{p,q}\|\mathrm{diag}(\sqrt p)\,C\,\mathrm{diag}(\sqrt q)\|_*
```

for probability vectors $p,q$ on the two sides. In the theorem the two weighting vectors have Euclidean norm one. Their signs do not change singular values. See also [Matoušek, Nikolov and Talwar, v2, Theorem 2.4](https://arxiv.org/pdf/1408.1376v2#page=10). If $U,V$ have columns $`\sqrt{p_x}u_x,\sqrt{q_y}u_y`$, the weighted matrix is $U^\top V$, and $P=UU^\top$, $Q=VV^\top$ range independently over the two hulls. Its squared singular values are the nonzero eigenvalues of $U^\top Q U$ with zeros allowed. These coincide away from zero with those of $`\sqrt Q P\sqrt Q`$ by moving the two rectangular factors past one another. This proves the first line in (2).

Here are the finite matrix details of the [Fuchs–van de Graaf inequalities as in Watrous, Theorem 3.33](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=169), with unsquared fidelity $`F=\|\sqrt P\sqrt Q\|_*`$. Write $A=\sqrt P$, $B=\sqrt Q$. Both have Frobenius norm one since all the original vectors have norm one.

* Take the matrix sign of $Z=A-B$ by diagonalizing $Z$. Testing $P-Q=AZ+ZB$ against that contraction gives $`\|P-Q\|_*\ge\mathrm{tr}(|Z|(A+B))\ge\mathrm{tr}(Z^2)\ge2-2F`$. In the eigenbasis of $Z$, each diagonal entry of $A+B$ dominates the absolute difference of its two nonnegative summands.
* By singular value decomposition, replace $B$ by $B'=BO$ for an orthogonal matrix $O$ with $`\mathrm{tr}(A^\top B')=F`$. Then $P-Q$ is the symmetric part of $`(A-B')(A+B')^\top`$. Its nuclear norm is at most $`\|A-B'\|_F\|A+B'\|_F=2\sqrt{1-F^2}`$ by the triangle inequality and Cauchy–Schwarz on the outer products of corresponding columns.

Use a closest pair for the upper bound on $1-g$ and a maximizing pair for the lower bound. The extrema exist by compactness. In particular matching second moments under **any** two distributions give $g=1$. If the hulls are disjoint, strict separation gives a symmetric matrix $W$ with $`u_x^\top W u_x\gt0`$ and $`u_y^\top W u_y\lt0`$. The scalar threshold is absorbed by subtracting a multiple of the identity because all moments have trace one. Conversely such a quadratic excludes a common point.

For a quantitative version the largest separation in values between the two sides over $`\|W\|_{\rm op}\le1`$ is $2d$. Indeed pair $W$ with the convex set $`\mathcal X-\mathcal Y`$ by the trace. The upper bound follows by testing a minimum-norm difference. For $d\gt0$ separate this set from the open nuclear-norm ball of radius $2d$ around zero and normalize the separating functional. On symmetric matrices the dual norm is the maximum absolute eigenvalue, by testing a signed unit eigenprojection. For $d=0$ take $W=0$.

## Exact nonnegative products from an approximate cone

This is the supervisor's proposed use of [Ben-Tal and Nemirovski, 2001, Theorem 1.1 in the authors' manuscript](https://www2.isye.gatech.edu/~nemirovs/ApprLor_fin.pdf#page=3). For $`0\lt\rho\le1`$ there is a homogeneous linear system

```math
 \Pi(z,t,w)\ge0,\qquad z\in\mathbb R^k ,
```

with $`O(k\log(2/\rho))`$ inequalities and auxiliary coordinates, lifting every $`\|z\|_2\le t`$ and implying $`\|z\|_2\le(1+\rho)t`$. Count both signs of equalities. The role of the lift is to make a column functional nonnegative **everywhere on the lifted cone**.

Suppose $`C_{xy}=a_x^\top b_y`$ in dimension $k$, with $`\|a_x\|_2\le h`$ and $h\gt0$. Choose $0\lt\delta\lt1$ with

```math
 (1+\rho)h\|b_y\|_2\le1-\delta\qquad(y\in Y). \qquad (4)
```

Lift each row to $`(a_x,h,w_x)`$. On the cone, $t\ge0$ and the functional $`(1-\delta)t/h-b_y^\top z`$ is nonnegative by (4). By homogeneous Farkas it is a nonnegative combination of the rows of $\Pi$. Indeed if the functional lay outside their finitely generated closed cone, a separating direction would satisfy the system and give a negative value. Let $\lambda_y$ be the combination coefficients. Evaluation gives the **exact** identity

```math
 (1-\delta)-C_{xy}=\lambda_y^\top\Pi(a_x,h,w_x).
```

No constant term is omitted. Multiply by $\epsilon$ and append to obtain $`M-\epsilon\delta J`$. This is the homogeneous case of the slack formulation used in [Hrubeš, 2020, Lemma 3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=12).

For $0\lt g\lt1$ use a minimizing factorization in dimension $`k=\mathrm{rank}(C)`$. One can first project all row vectors onto the span of the column vectors, making their span have dimension exactly $k$ since pairing with the columns is injective there. Project the columns onto this new span. Neither projection increases norms. Rescaling balances the two maximum norms and compactness now gives attainment. Take $`h=\sqrt g`$, $`\rho=\delta=(1-g)/2`$. Since $g(1+\rho)\le1-\delta$, (4) holds, proving (3). When $g=1$ no representation can satisfy (4) at positive $\delta$. That failure concerns this construction alone.
