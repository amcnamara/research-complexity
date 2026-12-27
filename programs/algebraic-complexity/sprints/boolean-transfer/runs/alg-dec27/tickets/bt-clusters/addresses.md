# Removing address independence with only linearly many outputs

In the [raw-tuple split](projection.md#how-much-address-independence-is-needed) each output is cheap but there are many outputs. The next test uses $`2n`$ outputs. Each is supported at just one vertex and uses only addressed signs for each fixed tuple, even on collisions. Allow its edge table on injections to depend on **which role was assigned which location**. No dependence on the choice of redundant raw representative is needed.

**Claim.** For both encodings, for every shift $`0\lt\epsilon\le1`$, there are such accessible decompositions for which the following implication holds. Given any one output $F$, a representation

```math
\mathrm{per}_k(W)=P_0(W)+\sum_{i=1}^q P_i(W)[F](L_{i,1}(W),\ldots,L_{i,2K}(W))
\qquad (10)
```

of total description by arithmetic circuits of size $s$ implies an ordinary arithmetic circuit of size $`\mathrm{poly}(s,K,k)`$ for the permanent. Here $P_i,L_{i,j}$ are given by a shared binary arithmetic DAG over the reals with variables $W$ and constants. Count its nodes, wires, output designations and the list of evaluations. All constants and choices may depend on the output. Only the dependence on evaluated copies of $`[F]`$ in (10) is linear. Affine projections and the interpolation test both have this form.

In particular, using the [external superpolynomial exact lower bound over the reals](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Computability/VPVNP/Separation.lean#L31-L38), (10) cannot have polynomial cost in $K$ for $`k=\Omega(\sqrt m)`$ on large members. Under that premise the extraction from one output fails. The choices below are nonuniform and can have very large representations. This leaves the total cost question open.

## Independent choices within each output

Take two copies per vertex. A cell of the input space fixes the **decoded tuple** of all roles and one sign pattern at the distinct addressed locations. Its count $C$ is well defined, because a satisfied collision or vertex test contributes once for each actual pair or vertex, regardless of the raw representation. If $`C=\epsilon`$, put zero in every output. Otherwise split $`C-\epsilon`$ into positive shares among the copies of all vertices with extended violation one on the cell, putting zero in the other outputs. As in [the orbit argument](affine.md#choosing-the-collision-values), there is at least one violated vertex and hence at least two beneficiaries. This time the free shares are used on injections too. These tables give an exact nonnegative decomposition. A common sum gate suffices above their separate expansions.

For a fixed copy the shares on its active cells range independently over open intervals, using its twin to vary each coordinate. Each cell indicator has a polynomial arithmetic circuit. Multiply the separate data literals and free pair sums by, for each role, the sum of its word monomials decoding to the required address. There are at most $`2^\ell`$ words per role, polynomial in $K$. In particular **all** basis columns of this output are cheap, including the injection part.

## Why repeated linear access does not suffice

For $`s\le2^K`$ and $`k\le2^K`$, fix a discrete circuit description for (10), leaving its at most $s$ constants as parameters. Apply its linear part to each active cell indicator. The resulting column polynomials in $W$ have coefficients polynomial in the parameters. This holds even with sharing and repeated multiplication. The degree for each fixed description is finite. The identity (10) is a finite linear system in the $L$ active shares with right side $`\mathrm{per}_k-P_0`$.

If the column rank exceeds $s$, a nonzero minor of order $`s+1`$ determines that many shares rationally in at most $`s+(L-s-1)=L-1`$ quantities. Thus a proper polynomial relation holds among the $L$ shares by the [minor argument](affine.md#a-rank-bound-for-any-successful-substitution). Choose joint shares avoiding all these relations. This is possible since the indicated bounds leave just finitely many circuit descriptions, minors, orders and copies at each input length. Each relation remains proper on the joint parameter space by the twin variation. Rational choices suffice for rational shifts.

Every successful representation now has column rank at most $s$. Express the right side as a real linear combination of at most $s$ original columns. Each column costs polynomial size in $`s,K,k`$ by substituting the specified preprocessing outputs into the cheap cell circuit and aggregating as in (10). Add $`P_0`$. This is an ordinary arithmetic circuit, with no access to $F$.

To remove the finite cutoffs from the implication, if $`s\gt 2^K`$ or $`k\gt 2^K`$, the full output table has a circuit of size $`O(K2^K)`$ by direct expansion. This is then polynomial in $`s,K,k`$, so substitution again suffices.

## Interpretation

The [fixed-image positive test](projection.md#how-much-address-independence-is-needed) still works if one only sees the unordered image, or images of a fixed bounded partition of the roles. The choices here can distinguish bijections **within** such images. The shore argument holds at each fixed injection, yet a coefficient found there need not have the same value on other bijections. The present argument concerns extraction from one designated output. It gives no impossibility for arbitrary nonlinear operations on its values, combinations across copies or lower bounds proved by other methods.
