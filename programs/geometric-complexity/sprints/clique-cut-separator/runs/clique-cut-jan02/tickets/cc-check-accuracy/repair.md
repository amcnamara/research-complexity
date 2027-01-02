# A whole untested block at square-root accuracy

Let $`D(x,y)=(a(x)-a(y))^2`$ for any real positions. Use one list of $u$ nonnegative products $P$ on finite row and column sets. Partition both sets by the same tags. Write

```math
h=u+3,\qquad E=P-D+\epsilon,\qquad
0\lt\epsilon,\qquad \eta=\epsilon/\sqrt{h+1}.
```

Assume $`|E|\le\eta`$ only between distinct tags. Within each tag $P$ must still be given by the list, but the error there can be arbitrary. The ordinary rank $k$ of the **whole** residual is at most $h$ because the added terms use the three row functions $`1,a,a^2`$. In particular there is no fourth rank charge for the shift.

## Independent diagonal test

Take one word per tag, the same $M$ words on both sides. Each diagonal residual is at least $`\epsilon`$. Scale each column by its own diagonal to obtain $C$ with diagonal one and off-diagonal magnitudes at most $`1/\sqrt{h+1}`$. Let $Q$ be the orthogonal projector onto its column space. Frobenius Cauchy–Schwarz applied to $`Q,C`$, with $`QC=C`$, gives

```math
M^2=(\mathop{\mathrm{tr}} QC)^2
\le k\sum_{i,j}C_{ij}^2
\le h\left(M+\frac{M(M-1)}{h+1}\right).
```

Thus $`M\le h^2`$, including the empty case. This argument covers asymmetric matrices and unbounded diagonal readings. Compare [Alon, Lemma 2.2](https://web.stanford.edu/class/cs114/readings/JL-Alon.pdf#page=2), stated there for the symmetric case. The common-set bound gives no such estimate for the disjoint required and forbidden sets.

[Diagonal.lean](Diagonal.lean) proves the full requested common-set inequality. `AccuracyReview.commonSet` takes real locations, $u$ pairs of real functions with nonnegative diagonal sums, a positive shift and the endpoint error inequality on distinct indices. It constructs the span with three extra generators. `AccuracyReview.diagonal` uses an orthonormal basis of that span. At coordinate $i$ the sum $`w_i`$ of the squared basis readings satisfies $`h+1\le(h+M)w_i`$ by Cauchy–Schwarz on column $i$ and the lower bound on its diagonal. Summing uses $`\sum_i w_i=k`$ if the column space itself is used, and at most $h$ for the constructed span.

## Check of the pinned extraction

I checked [the proof at (17)](https://github.com/amcnamara/research-complexity/blob/bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix/threshold.md#repair-via-a-short-list-of-rows). For positive rank take coordinates $x$ of residual rows in their span. Select $`n=h^2`$ such vectors $`x_i`$ maximizing the determinant of $`G=\sum_i x_ix_i^\top`$, with repeats allowed. A spanning multiset exists. With $`c_i=x_i^\top G^{-1}x`$, $`p_i=x_i^\top G^{-1}x_i`$, $`l=x^\top G^{-1}x`$, a replacement has determinant ratio $`(1-p_i)(1+l)+c_i^2`$. This follows by taking the two by two determinant for a subtraction and addition of rank one. It applies even if deletion alone makes the matrix singular.

The ratio is at most one. Summing uses $`\sum_i p_i=k`$ and $`\sum_i c_i^2=l`$, giving $`(n-k+1)l\le k`$. Thus $`x=\sum_i c_ix_i`$ with

```math
\left(\sum_i|c_i|\right)^2\le \frac{nk}{n-k+1}
\le\frac{h^3}{h^2-h+1}=h+1-\frac{1}{h^2-h+1}.
```

This checks the strict reserve at the actual width. The determinant step agrees with [Bhaskara, Mahabadi and Vakilian, NeurIPS 2023, Lemmas 3.3–3.4](https://proceedings.neurips.cc/paper_files/paper/2023/file/02a92b52670752daf17b53f04f1ab405-Paper-Conference.pdf#page=6) and [the preprint](https://arxiv.org/pdf/2310.00175#page=6). The published local optimum estimate has a strict approximate hypothesis. The direct sum above handles equality at an exact maximum.

With more than $n$ tags take the columns of a tag untouched by the sample. The selected residual rows $`v_i`$ are bounded in absolute value by $`\eta`$ there. For a common $`\rho\ge\eta\sum_i|c_i(x)|`$ on every row, add

```math
\begin{aligned}
&\left(\rho-\eta\sum_i|c_i(x)|\right)\cdot1\\[0pt]
&+\sum_i\left(\frac{|c_i(x)|+c_i(x)}2(\eta-v_i(y))
+\frac{|c_i(x)|-c_i(x)}2(\eta+v_i(y))\right)
=\rho-E(x,y).
\end{aligned}
```

All factors are nonnegative on the rectangle in use. Taking $`\rho=\eta\sqrt{h^3/(h^2-h+1)}\lt\epsilon`$ recovers $`D-(\epsilon-\rho)`$ exactly at cost at most $`u+2h^2+1`$. At rank zero just keep the original exact list. The new price has no further accuracy requirement because the new list is exact.

## Supplementary check with weighted rows

This variant gives another proof and modestly better constants. It uses the finite case of [Kiefer and Wolfowitz, Section 2, theorem and conditions (1)–(3)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B8B0626C11F52B0FD8C67C5D54BDDD43/S0008414X00010002a.pdf/div-class-title-the-equivalence-of-two-extremum-problems-div.pdf#page=2). Here is the argument including the support bound.

For $`k\gt0`$ maximize the determinant over the convex hull of the finite set of row outer products. A maximizer $`G=\sum_i w_i x_i x_i^\top`$ is positive definite because the rows span. Use positive weights of sum one with minimal support. For every candidate row $x$ the determinant ratio along $`(1-t)G+t xx^\top`$ is

```math
(1-t)^{k-1}(1-t+t x^\top G^{-1}x).
```

Its right derivative at zero is nonpositive. Hence $`x^\top G^{-1}x\le k`$. The support achieves equality since the weighted average is $k$ by the trace identity. Any linear dependence of the supporting outer products has coefficients of sum zero by tracing against $`G^{-1}`$. Moving the weights along it until the first vanishes contradicts minimality. Therefore the support size is at most $`k(k+1)/2`$ by the dimension of the space of symmetric matrices.

For $`t_i=x_i^\top G^{-1}x`$ take $`c_i=w_i t_i`$. Then

```math
x=\sum_i c_i x_i,\qquad
\left(\sum_i|c_i|\right)^2\le\sum_i w_i t_i^2=x^\top G^{-1}x\le h.
```

The same correction works on an unused tag whenever there are more than $`h(h+1)/2`$ tags. Take $`\rho=\epsilon-\epsilon/(2(h+1))`$, which dominates $`\eta\sqrt h`$ by squaring. This leaves shift $`\epsilon/(2(h+1))`$ at width at most $`u+h(h+1)+1`$. For zero rank one can reduce the shift by adding a constant product. As a separate corollary, applying this to singleton tags would force a negative diagonal on the unused tag, so even $`M\le h(h+1)/2`$ follows. These strengthened constants are deductions of this review, outside the pinned verdict.

[Correction.lean](Correction.lean) proves the weighted bound, explicit positive reserve, and existence of the shared nonnegative factors giving the exact corrected identity. It assumes the probability weights, second moment bound, bounded selected readings and reconstruction equation. The determinant choice, support reduction and extraction of a tag are by hand. These arguments require no algorithm for selecting rows or representing real coefficients.
