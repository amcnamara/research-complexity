# Only the normals of a positive lift need to stabilize

Use [the mesh theorem](mesh.md) and [the height inequalities (8)](balance.md) at one fixed size. Here one can work in the original coordinates, centering the target $C$ at its common winner. Thus $h$ is its support in that space. Assume $C$ is full dimensional, as in the allocation test. Affine equations, unbounded lift fibers and arbitrary real coefficients are allowed.

**Equivalent stability test.** The full family $W$ has paired width at most $r$ if and only if there are finite nets of mesh tending to zero admitting positive outer lifts with at most $r$ inequalities whose left sides, including the equations, come from a **finite list**. The right sides may vary without bound and each net can use a fresh addition. Each outer set must contain $C+Q$ and have support $`h_Q`$ on that net. The finite list is at fixed size. The test counts only one lift per net. It is enough for the associated multiplier spaces and maps defined below to come from a finite list, even if the displayed left sides change.

**Quantitative version.** On a semialgebraic family with a gap at width $r$, any rational description of the multiplier space and map in the reduced coordinates below must use $\Omega(\log(1/\eta))$ bits in some entry on nets of mesh $\eta$. The constants can depend on the fixed size, family and width. Right sides and the addition may be arbitrary real data. For this quantitative statement assume every finite menu admits width $r$, as in the application to (4).

## A description without menu-dependent right sides

Write $`L\subseteq\mathbb R^r`$ for a linear space, $`K=L\cap\mathbb R_+^r`$, and $\pi$ for a linear map from $L$ to price space. These may be the span and projection of the row factors. They can also be obtained directly from a positive lift. To see the latter, write the lift using the displayed point $s$ and auxiliary variables $v$ as

```math
 A s+Bv\le b,\qquad E s+Gv=c .
```

Here $b,c$ are the variable right sides. For exactness on the tested rows take optimal LP multipliers $`u_i\ge0,t_i`$ with

```math
 B^\top u_i+G^\top t_i=0,\qquad
 A^\top u_i+E^\top t_i=w_i,\qquad
 b\cdot u_i+c\cdot t_i=h_Q(w_i).
```

By full dimensionality, $`G^\top t=0`$ implies $`E^\top t=0`$ and $c\cdot t=0$ by validity of the equations on every translated generator.

Take $L$ to consist of the $u$ for which $`B^\top u+G^\top t=0`$ is soluble. Set $`\pi u=A^\top u+E^\top t`$ and $`B_0(u)=b\cdot u+c\cdot t`$. These are well-defined linear maps by the preceding observation. The former uses left sides only. Summing the inequalities and equations at every feasible lift of a generator sum gives

```math
 B_0(u)\ge h(\pi u)+z\cdot \pi u
       \quad(u\in K,\ z\in Q),\qquad
 B_0(u_i)=w_i\cdot z_i                                              \qquad (14)
```

where $`z_i`$ is any optimizer at $`w_i`$. This argument does not require that the selected multipliers span $L$.

Conversely the height conditions (14) for the selected optimizers suffice for the paired table by [the column extension in (8)](balance.md). This direction needs no dimension assumption. For the forward implication from a full paired width to fixed left sides, the outer lift from [the face reduction](mesh.md#a-fixed-number-of-variables-despite-unbounded-menu-length) has just $r$ inequalities. Its equations, even if indexed by all prices, reduce to a finite basis of their augmented coefficient vectors. That lift works on every net.

## Freeze the contact on the whole coordinate face

For each distinct support $`I=\{j:(u_i)_j\gt0\}`$ take one maximizing point $`z_I`$ at one representative. The functional $`B_0(u)-z_I\cdot\pi u`$ is nonnegative on $K$ and vanishes on that representative. Therefore it vanishes identically on

```math
 K_I=\{u\in K:u_j=0\ \text{outside } I\}.
```

Indeed subtract a sufficiently small positive multiple of any such $u$ from the representative, keeping all coordinates nonnegative. Consequently the following system in $`B_0`$ and one $`z_I`$ for each **used** support is feasible,

```math
 B_0(v)-z_I\cdot\pi v\ge h(\pi v)\quad(v\in K),\qquad
 B_0(v)-z_I\cdot\pi v=0\quad(v\in K_I).                              \qquad (15)
```

It involves **no numerical entries of the menu**. A solution works for any row list in the same $K$ with these supports and with prices given by the same $\pi$. In particular we can use the hull of the chosen $`z_I`$, fix the column vectors once and use nonnegative dot products on the rows as in (8). The height is the support because the appropriate $`z_I`$ attains it.

With finitely many pairs $(L,\pi)$, only finitely many systems (15) occur. Fix one solution per feasible system. They give a common radius bound over the nets, so compactness in [the mesh proof](mesh.md) gives the claimed full witness. This part does not require semialgebraicity.

A further consequence concerns **exactly fixed rows**. Suppose there is one proposed nonnegative vector for each price in a dense subset and every finite sublist works with some addition and column vectors. Pick a basis of the full row span and one row per realized support, and test just their union. A price projection on the whole span exists, since any violation of linear dependence would appear on a finite sublist. The successful factorization on the chosen rows gives (15), hence works with the same columns on the dense list. It extends to the closure by compactness. For nested finite menus it would even suffice that the vectors at each fixed old price take only finitely many values along the sequence after any common per-menu diagonal factor rescaling. Take a diagonal subsequence stabilizing at each old price. In [the adverse example](example.md) the span and supports stay fixed but the images of two extreme rays change at every stage.

## Structural precision

Allow a rational subspace $L$ specified by a rational basis or independent equations in $r$ coordinates, and a rational matrix giving $\pi$ there, either on the basis or by restriction from the ambient space. Let $a\ge1$ bound numerator and denominator bit lengths of the entries. Test (15) on the extreme rays of $K$ with coordinate sum one. This suffices by sublinearity of the support and because $`K_I`$ is a face generated by the rays lying in it. Every ray is obtained by intersecting $L$ with coordinate hyperplanes and normalizing. The rays, their images and the coefficients of (15) thus have $`O_{n,r}(a)`$ bits by fixed-size linear algebra. The number of rays and supports is bounded solely in terms of $r$.

The right sides involving $h$ can be real. Their magnitudes are at most $`2^{O_{n,r}(a)}`$ by boundedness of $C$ at fixed size. To see the bound on a feasible solution, split free variables into nonnegative parts and introduce slacks. An equality system with nonnegative variables has a feasible point on independent columns whenever feasible, by support reduction. Solve on independent rows by Cramer's rule. Nonzero coefficient minors have magnitude at least $`2^{-O_{n,r}(a)}`$, while minors containing a right-hand side have magnitude at most $`2^{O_{n,r}(a)}`$. This bounds a simultaneous choice of all the $`z_I`$ and hence the radius by $`2^{O_{n,r}(a)}`$.

Combine this with [the mandatory power (2)](mesh.md). On any sequence of nets witnessing a finite-versus-continuous gap with these rational data, $`a=\Omega_{n,r}(\log(1/\eta))`$, even if the individual row entries have unlimited precision. The same conclusion applies to literal rational left sides of bounded dimensions by elimination. One must bound those dimensions for this last statement. Unboundedly many free equations can encode a large coefficient by successive doublings. For rational contrast and penalty, the prescribed rows of [the rectangular example](example.md) attain the linear order in grid depth for this coefficient cost. Indeed the row span there is fixed and rational and the virtual rays project to prices of bit length $`O(\log N)`$. The sharp diameter on those rows forces $`\Omega(\log N)`$ bits for any such data retaining them by the same determinant argument. This comparison holds for that row prescription only. The invariant assertion is about the reduced $r$-coordinate data, and it leaves irrational descriptions to the [angle test (10)](balance.md#a-necessary-collapse-of-angles-after-redesign).
