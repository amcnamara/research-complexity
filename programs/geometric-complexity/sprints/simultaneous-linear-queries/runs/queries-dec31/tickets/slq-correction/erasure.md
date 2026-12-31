# A boundary for erasure by one ambient map

**DIMENSION · closing the ambient test.** [Forward operation and bounded rank pencil](residuals.md#how-much-of-one-common-space-can-always-be-removed)

Fix a subspace $H$ of real matrices with $n$ input rows and $u$ outputs, of dimension $p$. Suppose a **single linear map on matrices** $C$ restricts to minus the identity on $H$, with $`\dim C(E_a)\le r`$ for every $a$. Here $`E_a=\{az^\top:z\in\mathbb R^u\}`$ and $`0\le r\le u`$. The rank bound on the sprint grid suffices. All minors of size $`r+1`$ of $`C_a:z\mapsto C(az^\top)`$ vanish identically by grid interpolation since their degree is at most $`r+1`$, with no minors needed when $`r=u`$. Projecting $C$ linearly into $H$ preserves erasure and cannot raise a rank. In what follows $C$ denotes that projected map.

**Direct sum argument from the supervisor.** We have $`p\le nr`$, and at most $`r+nr-p`$ common output directions distinguish all of $H$. Indeed the sum map from the external direct sum of the images of $`C_{e_i}`$ onto $H$ has kernel dimension at most $`nr-p`$. The stacked map $`z\mapsto(C_{e_i}z)_i`$ followed by summation has rank at most $r$ by the all-ones query. Thus the stacked rank is at most $`r+nr-p`$. Choose columns of $Y$ spanning the orthogonal complement of its kernel. Then $`XY=0`$ implies $`C(X)=0`$ by summing over rows. For $`X\in H`$ this implies $`X=0`$.

**Further near-saturation range.** Already for

```math
 p\gt nr-(n-1)
```

at most $r$ directions suffice. Let $`t=\max_a\mathrm{rank}(C_a)`$, take $a$ attaining it, and put $`A=\mathrm{im}(C_a)`$ and $`K=\ker C_a`$. The bounded rank pencil argument from [residuals.md](residuals.md) applied to $`C_a+\lambda C_x`$ gives $`C_x K\subseteq A`$ for every $x$. Let $`s=\max_x\dim C_x K`$. Extend the nonzero maximizing $a$ to a row basis by $`n-1`$ vectors each attaining $s$. This is possible since nonvanishing of a maximal minor excludes only a proper algebraic set. The case $`t=0`$ is immediate. Modulo $A$ each further vector contributes at most $`t-s`$ dimensions, whence

```math
 p\le t+(n-1)(t-s)\le nr-(n-1)s .
```

For $`n\ge2`$ the displayed near-saturation hypothesis forces $`s=0`$. Thus $K$ is a common kernel and one may use the $t$ directions spanning $`K^\perp`$. For $`n=1`$ the same common kernel is automatic.

Conversely injectivity on $H$ of observation on $r$ directions suffices for such erasure by extending the inverse and negating it, as in [residuals.md](residuals.md). At $`p=nr`$ this gives the supervisor's exact criterion. All necessary tests apply also on any coordinate subset by restricting inputs and projecting into the intersection of $H$ with the matrices on those rows. For the three-dimensional space of alternating matrices of side three, $`p=3`$ saturates $`nr`$ at $`r=1`$, yet the image of evaluation on one vector is perpendicular to it. Thus no such ambient erasure exists there.

These statements require a well-defined map on the **measurements**. Label changes with nonzero sum on some linear relation need not have that property. The [one-policy test](policy.md) uses precisely this freedom.
