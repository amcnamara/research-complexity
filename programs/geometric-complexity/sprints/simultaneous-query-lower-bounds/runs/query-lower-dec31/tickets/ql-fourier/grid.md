# Keeping the forced shortest lists inside a full grid store

For each sufficiently large $u$ one can serve the entire grid at the [checked upper rate](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) while preserving the [unique shortest-list obstruction](forced.md) on a specific bit subgrid. This uses **one anchored query** for each sign request. It does not claim uniqueness for every grid request, or any control over the decoder obtained by subtracting two arbitrary complementary bit answers.

## One bit request per sign direction

On column requests put $`(Bc)_1=c_1`$ and $`(Bc)_i=2c_i-c_1`$ for $`i\ge2`$. The map is invertible. For a sign word $x$ choose

```math
 c_1=1,\qquad c_i=(1+x_1x_i)/2,\qquad Bc=x_1 x.
```

Left-multiply each matrix in the dictionary of [the forced example](forced.md) by $`B^{-1}`$. The target subspace $`E_c=\{cz^\top:z\in\mathbb R^u\}`$ changes by exactly the same map from $`E_x`$. Thus the shortest list at $c$ is unique and costs

```math
                   t=4u\lceil u/\lfloor\log_2 u\rfloor\rceil .
```

Multiplying its decoder by $`x_1`$ gives precisely the original decoder by uniqueness. Hence this sign test has all $`u^2`$ dimensions at mean cost $t$, and (7) still applies if every shortest list on these bit requests survives the rest of the construction.

## Adding the grid measurements

Let $`D_1,\ldots,D_L`$ be the checked full-grid dictionary of worst cost $`t_0=O(u^2/\log u)`$ and length $`L=O(u^3/\log u)`$ at large sizes. The latter follows from the final label count of at most $u$ per path and $`O(u^2/\log u)`$ paths including tiles. Append $t$ zero matrices $`D_{L+1},\ldots,D_{L+t}`$. Fix $`L+t`$ real column vectors $`v_i`$ of length $t$ with any $t$ independent, for example vectors of powers zero through $`t-1`$ on distinct real numbers. For a single linear map $`A:\mathbb R^t\to\mathbb R^{u\times u}`$, add just the labels

```math
                       D_i+A v_i,\qquad 1\le i\le L+t .
```

For any grid request the last $t$ readings recover all the added contributions needed by the original policy. Subtract to obtain the desired original readings, paying at most $`t+t_0`$ physical labels in one common union. The total store including the forced dictionary is $`O(u^3/\log u)\le u^3`$ eventually.

Choose $A$ so that for every anchored request, every subset $I$ of the forced dictionary and every nonempty index set $J$ of added labels with $`|I|+|J|\le t`$, the images of $`D_i+A v_i`$, $`i\in J`$, are linearly independent modulo

```math
                     E_c+\mathrm{span}(I).
```

Indeed the quotient has dimension at least $`u^2-u-|I|\ge|J|`$ eventually. For each test separately, the values of $A$ on the indexed $`v_i`$ may be prescribed freely by independence. Thus a full minor in the quotient is a nonzero polynomial in $A$. Use the product over these finitely many tests to satisfy all simultaneously. The map is chosen before either request or data. No bit bound on its entries is needed.

Any recovery of any target vector in $`E_c`$ from those labels must therefore use zero coefficients on $J$. If $J$ were nonempty, $I$ alone would answer the entire request with fewer than $t$ labels, impossible. This proves preservation of the unique shortest list. The ten-reading alternative per block is also still available on the anchored subgrid.

## What this tests

The full store is exact on all real inputs and all integer grid requests. On the subgrid the unrestricted activations have been minimized separately for each request **in this store**. An optimal worst-case policy need not take pointwise shortest lists. Even a policy with the very same worst cost can accept extra reads on the subgrid if it has slack there. A proof of a lower bound on $`T(u)`$ may also change the entire store.

The address counts are from [the independent review](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) at `abd149c26812e2b05651285c69e6307c2260ebcd`. The construction adapts the [shared auxiliary directions](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/reuse.md) at `fe87c3306cf7cbe00b7e80dad2bae95fafe8bbf7`. The changed requirement is independence modulo each prescribed target **plus a short subset of another store**. This argument uses only finite real linear algebra. The [other grid test](proof.md#consequences-at-the-assigned-sizes) keeps the standard subtraction on complementary bit requests for a prescribed policy.
