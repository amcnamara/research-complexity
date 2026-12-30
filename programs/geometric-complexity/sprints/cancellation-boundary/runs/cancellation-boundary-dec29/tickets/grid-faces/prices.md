# Which grids survive a change of coordinates

RED · Transfers of the [finite theorem](grid.md) · [Matching tests](calls.md)

Use $R$ for the integer radius in the theorem and $`D_n=n(n+1)/2`$. The lower bound uses only integer **inputs** in the given box. Intermediate values, biases and the observations in a lift may have arbitrary precision.

## Recoding

Let a common affine price substitution $`w=w_0+Jv`$ map the tested integer inputs to integer inputs of the graph being charged. If the targets there equal the required supports up to affine terms, substitute and subtract those affine terms. The required radius is at most

```math
\lVert w_0\rVert_\infty+R\lVert J\rVert_{\infty\to\infty},
```

where the matrix norm is maximum absolute row sum. It also suffices to obtain a positive scaling of the supports by a factor at least one, since division by that factor does not increase the error. A convex addition stays convex under the substitution. One fixed chart on the tested box is required. The proof pays for the radius in this chart. The substituted affine wiring adds no maxima.

For example let the feasible body be recoded as $TX+c$ with $T$ invertible rational. Choose an integer $`L\ge1`$ clearing $`T^{-\top}`$. Set $`J=L T^{-\top}`$. Then $`h_{TX+c}(Jv)=Lh_X(v)+c\cdot Jv`$. This gives the bound on the new integer radius after multiplying by $`\lVert J\rVert_{\infty\to\infty}`$. Dense substitution costs one term per matrix entry with binary length determined by the cleared entries and indices. When the price changes are integral and bounded in row norm by a polynomial, logarithmic magnitude bits still suffice. No such statement follows from invertibility alone.

**Failure at fixed radius.** On a box of radius $`B\ge1`$ in $`D_n`$ coordinates, scaling the body by $`1/(2D_n B)`$ puts its whole support in absolute value at most $1/2$. Zero then meets the unit-error test. This is an invertible rational change of units when $B$ is integral. The same issue occurs for one four-cycle using scale $1/(2B+1)$. In contrast the [finite matching checks](controls.py) also test an integral shear whose inverse transpose costs only a factor four in radius and keeps all ties. Thus the finite guarantee must follow the score units. The unscaled prefix prices alone are also insufficient because their values all coincide.

## One mixed target

Use [the reviewed face and selector](../check-transfer/review.md#a-face-with-every-displayed-coordinate-determined) at `5b4c4a34c3cb5082261f5b9682efb0351b181f14`, checking [the path construction](../face-transfer/paths.md) at `ba12fc3c5e637c344a42e707c530ef53d5877021`. For $`n\ge4`$ the stated rounded host has $`M=4\lceil n(n-3)/4\rceil`$ labels and at least $n(n-3)$ active thirds. Its mixed hull $`P_*`$ has an integral exposing price $u$ of maximum norm at most three and a coordinate selector $`\pi`$ onto $`C_n`$ on the face. Take the zero-maximum convention for $u$ in that review. Off-face configurations lose at least one.

At $b=1$ the single fixed substitution

```math
w=(1+D_nR)u+\pi^\top v,\qquad \lVert v\rVert_\infty\le R
```

has integer radius at most $`3(1+D_nR)+R`$. Indeed the selected coordinates are binary on every configuration, so the secondary range is at most $`D_nR`$. On the full hull the resulting support is exactly $`h_{C_n}(v)`$, with every tie on the face preserved. This is an affine chart even at zero prices because the priority does not depend on $v$. It needs $`O(M^2)`$ entries for the dense display with $`O(\log M)`$-bit coefficients and indices. The finite theorem therefore forces $`\Omega(n^2\log n)`$ physical binary maxima for such an approximation of the mixed support, even plus a convex term. On the full dense host, dimension alone can be a larger obstruction. The reviewed result concerns the projection, and gives no independent review of this finite transfer.

## Many exposed supports on one input

There is a stronger application conditional on COMMON's [dense placement](../shared-readers/dense.md) at `2425445c862e38b737189f6fae31433444b8931c`. It concerns separate already exposed targets on **one price input**, with the entire tuple required together. It uses only the placement and affine score identities there. It does not need the later rank bound.

Write $M$ for the number of host labels, $s=9M/2$ for its rows and $`D_*=\binom s2+sM`$ for the count of matching and exit prices before equations. For $`n\ge7`$ take $`4\mid M`$ and at least $2(n+1)(n-1)+n(n+1)$ restored products as in that construction. Let $b$ be its number of layouts. Then

```math
D_*-3s-n^2\lt bD_n\le D_*-3s.
```

For $b$ independent correlation prices of magnitude at most $R$, the [linear substitution](../shared-readers/dense.md#remove-the-interference-by-a-linear-substitution) gives all $b$ desired scores up to fixed affine terms. An explicit sufficient common integer radius on the already exposed price dictionary is

```math
R_*=(2D_*+1)R .
```

The marked matching prices are at most $R$. Each nonroot marked exit is one matching price minus the desired coefficient, of magnitude at most $2R$. In one layout a marked coordinate has single coefficients of magnitude at most one by the literal, external pair and exit formulas. Thus every accumulated single coefficient before the final root corrections has magnitude at most $`2D_*R`$. A root exit, reading one minus a single only in its own layout, needs at most one additional desired coefficient of magnitude $R$. This proves the radius. COMMON's placement charges $O(bM)$ signed affine wires using reuse. The price and offset bit lengths are $`O(\log(2bMn))`$ in this test.

At $`n=\Theta(\sqrt M)`$ in the allowed regime one has $`b=\Theta(M)`$ and $`btm=\Theta(M^2)`$ with the balanced selector split. Therefore one shared graph for these exposed supports needs $`\Omega(M^2\log M)`$ binary maxima at unit error on an integer box of polynomial radius in $M$. The same argument covers their scalar sum or convex additions. It does not sum charges from separate runs of a single evaluator. Nor does it assume that finite-error approximations of an unrestricted support can be differentiated to obtain approximations of all the exposed supports.

**Numerical check of the transfer.** Replaying [the pinned placement check](../shared-readers/dense.py) at the same revision gave 11,982 layouts on $M=152$ labels for $n=7$, 18,039 shared pair marks and 12,236 score checks. With $t=3$, $m=4$ this gives $d=143784$ and $`D_*=337554`$. The bit lengths of $R$ and $`R_*`$ are 112 and 132. This is a finite check of the price substitution and arithmetic only.
