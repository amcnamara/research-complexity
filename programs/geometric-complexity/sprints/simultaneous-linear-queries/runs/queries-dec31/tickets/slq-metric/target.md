# Charging correction energy on the recovered target

The [coefficient frame bound](covariance.md) sees all the functions in the decoder. Here we charge only what the selected readings contribute to the answer. We get a lower bound on **many directions of the target itself**, allowing arbitrary overlapping groups and arbitrary alternative solutions. A [second construction](instability.md) tests whether a good enough upper bound on this energy follows from short lists.

## Price on the projection of the actual demand

Write $`D=u^2`$, $`K=u^4`$. Identify the target matrices with $`\mathbb R^D`$. Work on the full uniform grid. Let $T$ be projection off any fixed subspace of dimension at most $`D/100`$, and $`J_a`$ any orthogonal output projectors of mean rank at least $`u/2`$. Write $`x=2a/(K-1)-\mathbf1`$. Define

```math
           Y_a z=T\big((2a/(K-1))(J_a z)^\top\big).
```

Assume a representation $`Y_a=\sum_g Y_{g,a}`$ where each map has image in some fixed space $`U_g`$ of dimension $`d_g`$. A basic example is a group of labels applied to a block of rows of the actual decoder. The group may be chosen after seeing $a$, the labels may overlap, and the coefficients may be changed, split and cancelled arbitrarily. Group names specify the containing spaces across the family. Merge contributions with the same name. Let $`p_g=\Pr[Y_{g,a}\ne0]`$ and set

```math
        N=\mathbb E\sum_g Y_{g,a}Y_{g,a}^\top,\qquad
        P=\sum_g d_g p_g\log(e/p_g) .                              \qquad (19)
```

A zero probability contributes zero. $N$ measures the second moment if each group's entire term is multiplied by an independent mean-zero sign. This is a diagnostic on a proposed proof, not an assumption on the exact query model.

For all large enough $u$, $N$ has at least $`cD`$ eigenvalues at least $`cD/P`$, for an absolute $`c\gt0`$. More precisely, let $`\Pi`$ project off $`\ker T+\mathbf1\otimes\mathbb R^u`$ and set $`C=\mathbb E\Pi Y_aY_a^\top\Pi`$. Then

```math
 \mathrm{im}(C)\subseteq\mathrm{im}(\Pi N\Pi),\qquad
 \mathrm{tr}(C(\Pi N\Pi)^\dagger C)\le C_1 P,\qquad
 C\preceq I,\qquad \mathrm{tr}(C)\ge D/20 .                         \qquad (20)
```

Here the dagger denotes the inverse on the image and zero on the kernel. In particular, for full recovery with $T=I$, $C$ is a scalar at least $`1/3`$ times $`\Pi`$. At most $`9 C_1 P t`$ eigenvalues of $`\Pi N\Pi`$ **on** $`\mathrm{im}(\Pi)`$ are at most $t$. The uncentered mean costs only $u$ dimensions.

### Proof

Let $`A_a=\Pi Y_a=\Pi(x\otimes J_a)`$, in notation where the tensor acts on $z$. Independent centered entries of $x$ have variance at most one. Thus $`C\preceq I`$ by contraction of $`J_a`$. The expected squared Frobenius norm before applying $`\Pi`$ is at least $`(u/6)(u/2-o(u))`$ since $`\|x\|^2\ge u/6`$ with probability tending to one by Chebyshev. Projection costs at most $`D/100+u`$ in expectation by the same contraction argument. This proves the trace assertion.

Factor the positive semidefinite matrix $`\mathbb E\Pi Y_{g,a}Y_{g,a}^\top\Pi=L_g L_g^\top`$ with $`L_g`$ of full column rank $`r_g\le d_g`$. Empty factors may be omitted. Every $`\Pi Y_{g,a}`$ has image in that factor's image, since a null vector annihilates it almost surely and the grid is finite. Write $`\Pi Y_{g,a}=L_g R_{g,a}`$. Then $`\mathbb E R_{g,a}R_{g,a}^\top=I`$. Concatenate $`L_g`$ horizontally to obtain $L$, and stack the matrices $`B_g=\mathbb E R_{g,a}A_a^\top`$ vertically into $B$. We have

```math
                 C=L B,\qquad \Pi N\Pi=LL^\top .
```

Each row of $`R_{g,a}`$ has squared function norm one and is nonzero on a set of probability at most $`p_g`$. For any unit target vector $w$, $`\|A_a^\top w\|`$ is bounded by $`\|x^\top(\Pi w)\|`$, viewing $`\Pi w`$ as a matrix. The same tail integration and Cauchy–Schwarz as in [the direct metric proof](covariance.md#proof-and-a-sharper-form) bound the squared norm of each row of $`B_g`$ by $`C_1 p_g\log(e/p_g)`$. Therefore $`\|B\|_F^2\le C_1 P`$. The middle trace in (20) equals $`\|L^\dagger C\|_F^2`$, at most $`\|B\|_F^2`$ since $`L^\dagger L`$ is a projector.

At least $`D/40`$ eigenvalues of $C$ are at least $`1/40`$ by its trace and norm. Denote the corresponding projector by $Q$. For $`N'=\Pi N\Pi`$, (20) gives $`\mathrm{tr}(Q(N')^\dagger)\le 1600 C_1 P`$. Since $Q$ is supported on the image, if fewer than $`D/80`$ eigenvalues of $`N'`$ reach $`cD/P`$, projecting off those eigenvectors leaves at least $`D/80`$ of its trace at inverse eigenvalues above $`P/(cD)`$. Choose $c$ small enough for a contradiction. Compression cannot raise the ordered eigenvalues. This proves the claim for $N$.

## Which upper estimate would suffice?

Let the group names be subsets of at most $k$ labels of one dictionary with $`L\le u^3`$ labels, and $`U_g`$ the corresponding projected spans. Allow arbitrary query-dependent groups, including overlaps, with mean total number of label occurrences $S$, counting multiplicity across the active groups. For a single partition of each used list, $`S\le s`$. Since $`d_g\le|g|`$, the sum of $`d_g p_g`$ is at most $S$. By concavity or the log-sum inequality,

```math
        P\le S\log(e k (1+L)^k/S)=O(S k\log u)                      \qquad (21)
```

for $`1\le S\le k(1+L)^k`$. Use at most $`(1+L)^k`$ different nonempty subsets, padding if necessary. Thus $`\mathrm{tr}(N)=O(D)`$ and $`S=O(s)`$ would imply $`s=\Omega(D/(k\log u))`$. Bounded $k$ would suffice for the larger open bound and $`k=O(\sqrt u/\log u)`$ for the smaller one. With singletons and $`s=o(u^{3/2})`$ the typical eigenvalue in the above large subspace must be $`\omega(\sqrt u/\log u)`$. This uses no postulated frequency estimate. Bounds on $N$ are the missing premise.

The target-side [previous frame test by SPAN](../slq-redesign/frame.md) at `c99ee715162b69594683c2d0cfe9bd6df103aeee` estimates the cost of approximating selected-span projectors via directions in a library, allowing its own projection and width measures. Here the maps use the **actual recovery coefficients**. Neither a frame approximation of the full selected span nor orthogonality of its signals is imposed. The rank-one sign test of RECURSE and [RIGIDITY's coefficient scaling](../slq-rigidity/rank.md) motivated the subspace comparison. The proof above is a hand derivation. No novelty claim is made.
