# Allowing free directions inside every term

**RIGIDITY · extension of [the arbitrary metric obstruction](distortion.md).** We can allow a small space of uncharged directions on each query, even inside every individual new reading. This is the extra permission in SPAN's [formulation of (2)](../slq-redesign/obstruction.md#general-formulation) at `b46df4ee0da53fe7b8cdae180bb7cb3a48c289c5`. We continue to use no frequency restriction and allow arbitrary reselection of $`D/8`$ physical labels per query. The cost in this extension is that the dimension of the free space counts toward our **choice of mask width**.

Use the notation of (41)–(46) with $`2\le k\le q/65536`$. Set $`k_0=\lfloor k/2\rfloor`$. Allow terms on up to $`k_0`$ labels, or the dense rational menu with $`k_0`$ local parameters per direction and up to $`k_0D`$ shared. Now on every query choose an arbitrary subspace $`G_a`$ in the codomain of $T$, subject only to

```math
                         \mathbb E\dim G_a\le k/64 .                  \qquad (47)
```

For each chosen test, every term is a sum $`T F_\epsilon x_i+g_i`$ with $`g_i\in G_a`$, including terms made entirely of free directions. Use any fixed finite cap per test as in the dense version. This allows one term per support or any other prescribed finite count, and any dependence on the test. Charge just the norm of the **sum within each term**, allowing unbounded cancellation. Then (41) remains impossible for sufficiently small $`\epsilon`$. It also remains impossible with uncapped finite sums and the corresponding bound on the sum of norms. Convex reduction preserves free membership and the permitted scalar multipliers.

## Remove the free parts with shared pivots

Suppose otherwise along a sequence. Normalize $T$ and define $Q$ as in [the proof of (41)](distortion.md#normalize-on-a-small-singular-space). Scale free terms accordingly. At least one fifth of the grid has test dimension at least $`3u/8`$. At most $`1/32`$ has $`\dim G_a\gt k/2`$, by (47). Thus choose $u$ independent queries with both the dimension guarantee and $`\ell_a=\dim G_a\le k_0`$, as a proper query subspace has mass at most $`1/u^4`$. Fix the choices on a subsequence. On each of these queries impose $`Q(az^\top)=0`$ and choose an orthonormal basis of surviving tests. There are at least $`5u/16`$ tests per query. All terms on these tests are individually bounded in the normalized image at fixed size by (41).

On **one query at a time** choose a maximum-volume basis from the free parts of the terms on all these tests. Its index set $J$ has size at most $`\ell_a`$. The empty case is allowed. Write $`g_i=\sum_{j\in J}c_{ij}g_j`$. Replacing one basis vector shows $`|c_{ij}|\le1`$. Write $`y_i=T F_\epsilon x_i+g_i`$. Then every cleaned term

```math
            y_i-\sum_{j\in J}c_{ij}y_j
               =T F_\epsilon\left(x_i-\sum_{j\in J}c_{ij}x_j\right)   \qquad (48)
```

is bounded, even when the free and physical parts of each initial term diverge separately.

Summing (48) for one basis test gives its answer minus a linear combination of the same $`|J|`$ images $`y_j`$. Extend these identities linearly from the chosen tests, irrespective of the original selections on other vectors. Restrict to the kernel of the map sending a test to the $`|J|`$ correction coefficients. This loses at most $`\ell_a`$ dimensions. Choose a new orthonormal basis of the remaining space of dimension at least $`u/4`$. Each new answer is an exact sum of bounded physical terms. Indeed keep each old cleaned term separately multiplied by the appropriate basis entry of absolute value at most one. Its preimage is supported on the same physical list because that list served **all** tests on this query.

## Parameters after cleaning

In coefficient space each original $`x_i`$ is a scalar multiple of an allowed formula, including the case of sparse vectors specified by their entries and positions. For a zero coefficient vector use the zero formula with unit multiplier. The pivot formulas, without their outside scalar multipliers, now count as shared over just the chosen $u$ queries. Thus the total shared parameter count is at most

```math
                       k_0D+k_0^2 u\le kD .                          \qquad (49)
```

Each difference in (48) uses at most $`k_0`$ own parameters and $`|J|`$ fresh coefficients of pivot formulas, after factoring out the nonzero scalar of its own term. Ratios involving the old pivot multipliers can be absorbed into those fresh coefficients. This takes at most $k$ local reals, and the final scalar is free as in (33). Finite discrete choices, including the stored pivot formulas and the reselected lists, can be fixed on a subsequence. No free subspace or singular vector description enters (49).

Now apply the proof of (42)–(45) just on these $u$ queries. The inputs needed there are bounded $`T F_\epsilon C`$ in the normalization by the $q$-th singular value, the parameter bounds, the physical list cap, exact summation after applying $T$, and at least $`D/5`$ independent limiting demands. All hold, the last by taking convergent orthonormal bases for the retained tests and using the independent queries. We need no bound on the relative norms after the last basis change. The contradiction (45) proves the extension.

## Consequence and limits

Under (47), spanning answers of mean test dimension at least $`3u/4`$ still forces expected ordered overlap exceeding $`u/16`$ for sufficiently small $`\epsilon`$, now for the shifted lines. Indeed the [same singular truncation](distortion.md#ordered-overlap-costs-and-limits) gives (41) with at most $D$ terms and bound two when retaining individual independent lines. For a subspace contained in the sum of $`G_a`$ and a span of at most $`k_0`$ physical images, take orthonormal representatives. Cross-subspace projector overlap equals the sum of their squared inner products. Each representative has the required description.

The construction costs exactly the resources bounded in (46). The same quantifiers on growth of $k$ apply. The small mean in (47) can grow with $k$. This does not treat arbitrary free spaces of dimension $`o(u)`$ for every fixed $k$. Unrestricted changes of dictionary, larger substitutions and exact unstable decoding remain available.
