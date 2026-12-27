# The support obstruction tolerates small errors

For each fixed $`0\lt\alpha\lt1`$, at every sufficiently large **even** $N$ there is no law on

```math
t\le N+(1-\alpha)\log_2\log_2 N
\qquad (22)
```

balanced cut rows whose weighted coverage at **each sign of each pair** is within $`4N^{-4}`$ of $`b_N`$. Allow arbitrary positive real weights. This strengthens the asymptotic consequence of [the exact determinant bound](growth.md). A second argument is needed since an integer cross determinant could become arbitrarily small under perturbation if its rounded value vanished.

## Perturb the projection, keep its rank exact

Suppose such rows exist. Set $`\zeta=4N^{-4}`$ and use $`Y,c,C,r`$ as in [equation (15)](growth.md#a-low-dimensional-gram-matrix). Each column of $Y$ is balanced. Since the two same-color probabilities are within $`\zeta`$ of $`1-b_N`$, $`|\mathbb E y_i+\mathbb E y_k|\le4\zeta`$ for distinct coordinates and hence $`|\mathbb E y_i|\le6\zeta`$ by triangles. The pair correlation is within $`4\zeta`$ of $`-1/(N-1)`$.

Write $`P=I-J/N`$ with $J$ all ones, and $`W=YCY^\top`$. Then $`W\mathbf1=0`$ and $`\|W-NP\|\le4N^2\zeta`$ in operator norm by the absolute row sums. Thus $W$ has rank $`N-1`$. Let $L$ be $N$ times the inverse on the orthogonal complement of the constants, extended by zero on constants. Its eigenvalues there differ from one by at most $`8N\zeta`$, so $`\|L-P\|\le8N\zeta`$ and $`\|L\|\le2`$.

Use the modified Gram matrix

```math
R=NC^{-1}-Y^\top L Y,\qquad R_{ij}=u_i^\top u_j,\qquad
h_i=R_{ii},\qquad v=\frac1N\sum_i c_i u_i.
```

Indeed $`C^{1/2}Y^\top LYC^{1/2}/N`$ is a rank $`N-1`$ orthogonal projection by $`LWL=NL`$ and its trace. Thus $R$ is positive semidefinite of rank $`r=t-N+1`$. As before, $`RCR=NR`$ gives $`\sum_i c_i u_i u_i^\top=NI_r`$ in the spanning space, and $`\sum_i c_i h_i=Nr`$.

The following estimates are uniform even for tiny weights.

```math
\begin{aligned}
|R_{ij}+y_i^\top y_j|&\le 8N^2\zeta=:\epsilon &&(i\ne j),\\[0pt]
0\lt c_i&\le2,\qquad
|u_i^\top v-1|\le12N\zeta,\\[0pt]
1-2/N&\le\|v\|^2\le1-1/N .
\end{aligned}
\qquad (23)
```

The first bound uses $`Py_j=y_j`$ and $`\|y_j\|=\sqrt N`$. For the second, $`h_i\ge0`$ gives $`N/c_i\ge N(1-8N\zeta)`$. Also $`\|Yc\|\le6N^{3/2}\zeta`$ and $`u_i^\top v=1-y_i^\top LYc/N`$. Finally $`\|v\|^2=1-1/N-(Yc)^\top L(Yc)/N^2`$. In particular $`r\ge1`$.

## Recover almost integral diagonals at low norm

Let

```math
H=(64r)^{2^r}.
```

By (22), $`2^r\le2(\log_2 N)^{1-\alpha}`$ and $`r=O(\log\log N)`$. Thus $`r\log(rH)=o(\log N)`$ and $`(rH)^{O(r)}=N^{o(1)}`$.

Partition the box $`[-\sqrt H,\sqrt H]^r`$ into cells of side at most $`1/(16\sqrt{rH})`$, using at most $`(1+32\sqrt r H)^r=N^{o(1)}`$ cells. Consider vectors of squared norm at most $H$. In one cell their mutual inner products differ by at most $`1/8`$ by Cauchy–Schwarz. Thus all off-diagonal entries within that cell are within $`\epsilon`$ of the **same integer** by (23).

Call a diagonal bad if its distance to the nearest integer exceeds $`(r+1)\epsilon`$. No cell has $`r+2`$ bad indices among the vectors considered. On those indices subtract the common integer times the all-ones matrix from the Gram matrix. The result has rank at most $`r+1`$ but is strictly diagonally dominant, impossible. Indeed a nonzero null vector fails the row equation at an entry of maximum absolute value. Thus bad indices of squared norm at most $H$ together have $`c`$-mass at most $`2(r+1)(1+32\sqrt r H)^r=N^{o(1)}`$. Large norms will be controlled separately.

## Greedy extension with rounding

Maintain a basis of $s$ vectors with squared norms at most $H$ and good diagonals. Write $E$ for its span, $B$ for its Gram matrix and $D$ for its real determinant. Maintain

```math
D\ge1/16,\qquad 64rD\le(64r)^{2^s}.
\qquad (24)
```

Start empty with $`D=1`$. Let $b$ collect the basis vectors' inner products with $v$. The projection $`v_E`$ satisfies

```math
\rho=\|v_E\|^2=\frac{F}{D},\qquad
F=-\det\begin{pmatrix}B&b\\[0pt]b^\top&0\end{pmatrix}.
```

This is the Schur complement formula, also valid here with $`F=0`$ for the empty basis. Round $B$ to nearest integers and $b$ to ones, obtaining integer determinants $`D_0,F_0`$ with the same sign conventions. Each entry changes by at most $`(r+1)\epsilon`$ by (23) and the diagonal condition. For either matrix of order $`k\le r+1`$ the determinant error is at most

```math
k!\, k (H+2)^{k-1}(r+1)\epsilon=N^{-2+o(1)}
```

for positive $k$, by telescoping each determinant monomial. The empty determinant is unchanged. Write $e$ for the maximum error in the two determinants. By (24) and $`\rho\le1-1/N`$ we have $`D-F\ge D/N\gt2e`$ eventually. Thus $`D_0-F_0`$ is a strictly positive integer, giving $`D-F\ge1-2e`$. Since $`D\le H=N^{o(1)}`$, the residual $`z=v-v_E`$ has

```math
\delta=\|z\|^2=\|v\|^2-\rho
\ge\frac{1-2e}{D}-\frac2N
\ge\frac1{4D}.
\qquad (25)
```

At $`s=r`$ this already contradicts $`z=0`$.

Otherwise discard indices of squared norm above $`64rD\le H`$ and indices of bad diagonal below or at that bound. By the trace identity and the cell estimate their total $c$-mass is at most $`N/(64D)+N^{o(1)}\le N/(32D)\le N\delta/8`$. Use

```math
\sum_i c_i u_i^\top z=N\delta,\qquad
\sum_i c_i(u_i^\top z)^2=N\delta.
```

The first is by the definition of $v$ and orthogonality. The second is the frame identity above. The discarded contribution to the first sum has absolute value at most $`N\delta/\sqrt8`$ by Cauchy–Schwarz. Since $`\sum_i c_i=N-1`$, some retained index has $`u_i^\top z\ge\delta/2`$. Its squared distance from $E$ is at least $`\delta/4`$ by Cauchy–Schwarz, hence at least $`1/(16D)`$.

Adjoin this vector. The new Gram determinant is $D$ times that squared distance. It is at least $`1/16`$ and at most $`64rD^2`$. This preserves (24), so dimension $r$ is reached, a contradiction. This proves the support obstruction with the stated tolerance.

The lower bound in (24) preserves a positive difference before rounding. No probability is rounded. Distinct weights may be arbitrarily close. [Robust.lean](Robust.lean) checks the numerical deduction of (25), existence of a retained index from the two moment identities and discarded mass, and the determinant bounds for the next step. Its retention proof uses the equivalent elementary estimate $`a\le1+a^2/4`$ on each discarded projection $a$. The projection identities, clustering and determinant error estimates are hand arguments.

[perturb.py](perturb.py) shifts $`N^{-5}`$ mass between two orthogonal rows of (9) on powers of two from 4 through 128. It checks the perturbed Gram entries, the two residual identities and real versus rounded determinants with exact rational arithmetic. These **larger** supports violate (22). The two numerical separation premises need not last and $z$ can vanish before dimension $r$, for example at dimension 14 of 15 for $N=32$. The replay stops then. This is an adverse test of dropping the small-support condition, distinct from the proof that (25) persists under (22).
