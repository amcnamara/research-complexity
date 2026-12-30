# Counting the support patterns that belong to each side

Let $`P=C_n`$, the hull of binary singles and unordered pair products. First choose **any** polytope $H$ in those coordinates and any positive system for $X=P+H$. Test a single table

```math
 h_X(w)-w\cdot x=\sum_{j\in J} a_j(w)z_j(x) +\sum_{i=1}^e c_i(w)t_i(x),\qquad a,z,c,t\ge0.                \qquad (6)
```

The columns can be the vertices of $X$. Each column has the same values for all prices, even at ties. The label group permutes $J$ with $`a_{gj}(gw)=a_j(w)`$. There is no action required on $c,t,z$. We count each equivariant slot once in $`|J|`$ and each unrestricted product once in $e$. All tests are exact and deterministic. Free equations and unbounded fibers are allowed. For a real lift, choose one preimage per vertex. Linear duality on the affine hull gives (6) with nonnegative multipliers of the original inequalities, since a tight price leaves no extra positive constant. Equivariance of the designated multipliers is an extra premise.

Fix the [ordered-prefix rows](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. Split the labels into $t$ selectors and $m=n-t$ payload bits. With $u$ selectors on, $s$ payload bits on and $`r_i(j)`$ the position of $j$ in the order for selector $i$, the price is

```math
 s^2-\sum_{i,j}(2r_i(j)-1)y_i x_j-(m^2+1)(u-1)^2+(m^2+1).
```

Here $`y_i,x_j`$ denote bits. The maximizing words have one selector and a prefix of its order, including the empty prefix. Indeed other selector counts lose at least one, and the first $s$ odd numbers sum to $`s^2`$, strictly less than any other choice of $s$ distinct positive odd numbers. Each of the $`(m!)^t`$ order profiles gives a different face. The first differing position witnesses the difference.

For each row record the support of $a(w)$ and the support of $c(w)$, separately. Matching both supports implies the same zero columns by (6), hence the same face of $X$. This determines the exposed face of $P$ because every maximizing sum decomposes into maximizing components and every pair of maximizing components can be combined. If $`N_J`$ distinct good supports occur among these rows, then

```math
 e\ \ge\ t\log_2(m!)-\log_2 N_J .                                    \qquad (7)
```

Indeed some good support class has at least $`(m!)^t/N_J`$ profiles, all needing different exceptional supports. Conversely, in one exceptional support class all exceptional products vanish across **all** columns optimal for any member of the class. The class can still have very many different good supports. In [the grid example](grid.md) it can contain every profile.

When $J$ is empty this proves $`e=\Omega(D\log D)`$ at $`t=\lfloor n/2\rfloor`$ and $D=n(n+1)/2$. The same conclusion holds even for large $`|J|`$ if $`\log_2 N_J`$ stays below a fixed fraction of $`t\log_2(m!)`$. A single orbit of prices has at most $n!$ rows and supplies at most $`\log_2(n!)`$ bits by this count. Equivariance alone permits a fresh support pattern on every orbit representative. [Equation (5)](grid.md#proof) realizes the required number of patterns simultaneously with nonnegative numerical values. For one balanced split and all its translates it has $`O(D\log D)`$ total slots, matching the lower bound from $`N_J\le2^{|J|}`$ and (7).

## Three controls

* With no good slots the total face charge is already a lower bound on exceptional width for **all** additions. This is the earlier counting argument restricted to the indicated rows.
* In the [tree example](../broken-symmetry/addition.md) at `99aafda93981300a3951a9304f5c920f38526d2a` the edge permutahedron contributes $`e=O(M\log M)`$ with $M$ edges and rank $M$. Its own slack appears on all prices. Its $M!$ vertices require at least $`\log_2(M!)`$ products there. One can choose each permutahedron vertex by a generic price avoiding ties in the added polygons, and distinct vertices have distinct zero sets on the row family. This counts column supports of the exceptional part alone. Extra polygon slots reduce the exceptional **fraction** while retaining this absolute cost.
* In the [parallelotope control](grid.md#a-fixed-full-rank-exceptional-table-with-linear-width) the prescribed exceptional table has full affine slack rank $D+1$ and at most $2D$ products even across all prices. On bounded menus the entire remaining cost can be taken equivariant and subcubic. On the full set of prices no such claim for the remaining cost follows.

Thus equation (7) identifies the missing information for a support-counting proof. One needs a large family with few **good** patterns, or a separate numerical restriction on the exceptional products. Rank near $D$ alone does not supply it.
