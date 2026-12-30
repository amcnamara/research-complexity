# Simultaneous menus of backward responses

**TENSOR · signed · author deduction.** The [selector test](anchor.md) implies a stronger bound if all changes of a physical gate may use a menu of low-dimensional spaces. No bound on the size or precision of coefficients is needed. The order of choices matters.

Use the same notation, balanced sizes and the common zero-payload price $u$. A panel includes one representative per original array and one genuine continuation per prefix vertex in that representative. A gate's joint response is the vector of its two adjoint differences across all $tq$ pairs in that panel, with coordinates indexed by selector, right label and slot. A menu of size $`K_g\ge1`$ and dimension $`d_g`$ covers this gate if **every** such vector in the panel belongs to the union of $`K_g`$ affine spaces of dimension at most $`d_g`$. These spaces can be chosen separately for every gate, after seeing the graph and the panel. A fixed offset plus an arbitrary scalar on one of $`K_g`$ lines is the case $`d_g=1`$.

**Result.** For every polynomial-size graph as in [the span proof](span.md) there is a single panel at $u$ such that every cover satisfies

```math
 \begin{aligned}
 \sum_g(d_g+\log_2 K_g)&=\Omega(n^3\log n),\\[0pt]
 \sum_g(d_g+(q+1)\ln K_g)&=\Omega(n^4).                                    \qquad (17)
 \end{aligned}
```

Moreover at $`G=O(D\log D)`$, average $`d_g=O(n^{2-\epsilon})`$ for **any fixed** $`\epsilon\gt0`$ forces average $`\ln K_g=\Omega(n)`$. Thus subexponentially many pieces of even this dimension per gate force $`G=\omega(D\log D)`$, as do polynomially many pieces with average dimension $`o(n^2/\log n)`$. In particular, polynomially many lines per gate force $`\Omega(n^3)`$ gates. A bounded number of lines forces $`\Omega(n^3\log n)`$ by the first inequality.

The same bounds hold for covers of all admissible responses at $u$. A cover of **just one favorably chosen** panel would be a weaker hypothesis and does not suffice for this argument. Below we also price any panel at strictly positive prices together with its change of continuations.

## Independent choices inside one panel

Reserve the last $r$ original selectors for distinguishing the tests, where

```math
  0\le r\lt t,\qquad 2^{pr}\ge G(q+1)^{t-r}.
```

For all sufficiently large balanced polynomial instances one may use $`r=O(\log n)`$ by taking the ceiling of $`(\log_2 G+t\log_2(q+1))/p`$. Write $`T=t-r`$ and use the first $T$ selectors for measurements. For $`g,i`$ let $`c_{gi}`$ be the zero-one indicator counted by $`c_g`$ in (8) of [the selector test](anchor.md). Let $`k_{gi}`$ be the number of right labels counted at $i$ in $`k_g`$. Put $`l_{gi}=\max(c_{gi},k_{gi})`$. The proof of (8) works separately at each $i$, hence

```math
       \sum_g\sum_{i=1}^Tc_{gi}\ge T s q\log_3(m+1),\qquad
       \sum_g\sum_{i=1}^Tl_{gi}\ge T q s m\log_3 2.                              \qquad (18)
```

Here and below the first index runs over all gates.

At fixed $`g,i`$ consider every local order and choice of actual continuations at $u$, keeping a single choice per vertex in that order. Project the response to this selector's $`2q`$ coordinates. Activity gives at least two points. Further, each first-right witness gives a nonzero difference supported on that right label alone. Indeed choose the two witnessing prefixes with different left subsets, comparing with a third allowed subset if necessary. After the witnessed right, finish the left labels and use the remaining right labels in the same fixed order in both tests. Their before and through vertices are now identical in both tests. If a prescribed through vertex is also the next before vertex, copy that continuation to the other test. Only one of the two subsets can be full. This gives $`k_{gi}`$ differences on disjoint pairs of coordinates.

Consequently the local set has affine dimension at least $`l_{gi}`$. Fix $`1+l_{gi}`$ affinely independent members with their order and continuation witnesses. For each gate take their Cartesian product across the $T$ selectors. Choices combine freely since the selector bit separates their vertices. There are at most $`G(q+1)^T`$ combinations including the choice of gate. Give each combination a different tag on the reserved selectors by placing all right labels together after an arbitrary subset of the left labels in each reserved selector. This makes every resulting original array distinct, even if local order witnesses agree as comparison arrays. Complete the other entries of the panel arbitrarily.

This is **one panel for the entire graph**. After forgetting the reserved coordinates, each gate's vectors contain the full product of its chosen simplex vertex sets. The tests impose no common perturbation across different endpoint vertices. Each continuation individually occurs in the original graph. For covers over all possible responses one may dispense with the tags and take $`T=t`$.

## How much of a product can one piece cover?

Projecting to the first $T$ blocks cannot increase affine dimension. In each component projection to a space of dimension $x$ captures at most $`1+x`$ of the simplex vertices by affine independence. Iterating on the direction kernel of that projection bounds the number of product vertices covered by a $`d_g`$-dimensional piece by

```math
 \max \prod_{i=1}^T(1+x_{gi}),\qquad
       0\le x_{gi}\le l_{gi},\quad x_{gi}\text{ integral},\quad
                      \sum_i x_{gi}\le d_g .
```

Indeed the fibers over different first coordinates are parallel, and one may cap each projection dimension by the local simplex dimension. The bound for one piece is attained by taking products of faces with the maximizing dimensions. This is the [product estimate](span.md#joint-changes-of-the-maps) before averaging. In the binary case it amounts to the independent-coordinate argument in [Odlyzko, proof on PDF page 6](https://www-users.cse.umn.edu/~odlyzko/doc/arch/random.vectors.pdf#page=6).

Choose maximizing $`x_{gi}`$. Even if the pieces overlap,

```math
     \ln K_g\ \ge\ \sum_i \ln\frac{1+l_{gi}}{1+x_{gi}} .                    \qquad (19)
```

The first line of (17) follows since $`\log_2(1+l_{gi})\ge c_{gi}`$ and $`\log_2(1+x_{gi})\le x_{gi}`$. For the second use $`\ln(a/b)\ge(a-b)/a`$ at $`a=1+l_{gi}\le q+1`$ and $`b=1+x_{gi}`$. Apply (18).

There is also a useful interpolation. Let $`S=\sum_{g,i}(1+l_{gi})`$. Weight each nonnegative term of (19) by $`1+l_{gi}\le q+1`$, then use the log-sum inequality, equivalently Jensen on minus the logarithm with weights $`(1+l_{gi})/S`$. This gives

```math
        (q+1)\sum_g\ln K_g
            \ \ge\ S\ln\frac{S}{TG+\sum_g d_g}.                             \qquad (20)
```

By (18), $`S=\Omega(n^4)`$. If $`G=O(n^2\log n)`$ and the average dimension is $`O(n^{2-\epsilon})`$, the denominator is $`O(n^{4-\min(1,\epsilon)}\log n)`$. Hence the logarithm is $`\Omega_\epsilon(\log n)`$, proving the asserted average menu cost. Applying the same argument on any subsequence of counting-scale sizes gives the little-omega consequence.

## What has to be charged in a positive-price graph?

Use the representative orders in the panel just constructed. Take any true continuations at the positive prices for the same endpoints. For each gate cover the resulting joint vectors by a menu $`(K_g^+,d_g^+)`$ and cover the changes from these vectors to the constructed ones at $u$ by $`(K_g^0,d_g^0)`$. Sums of affine spaces have dimension at most the sum. Thus use

```math
                   K_g=K_g^+ K_g^0,\qquad d_g=d_g^++d_g^0
```

in (17) and (20). The changes have the raw-kernel restriction of [equation (10)](anchor.md#a-single-simultaneous-choice-and-the-price-of-changing-continuations). When all continuations of a vertex give the same responses one may use $`K_g^0=1,d_g^0=0`$. The [square example](controls.md#a-change-of-continuation-with-identical-winning-vertices) precludes assuming this outright. Even if a change of basis cancels in the observed map, it must be pulled back to the physical slot coordinates before applying these bounds.

Likewise two separate menus on the two slots give a joint cover by taking their Cartesian product, adding their dimensions. If only the $`\Delta\delta`$ row of each label has a known menu $`(K_h',d_h')`$, one valid joint charge at $g$ is the product of $`K_h'`$ and sum of $`d_h'`$ over $`h=g`$ and the $h$ with $`N_{hg}\ne0`$. This follows by applying the fixed linear map $`(N^\top Q-Q,Q)`$ to these rows. In the sum of this upper price, each row is counted once plus the number of earlier hinges read by its normalized gap. No such multiplicity is assumed small. All inequalities on physical size count a gate once.

This is a response bound after arbitrary redesign. A signed designer could have a large menu of genuine continuations even when one convenient set looks cheap. Neither menu size in the raw kernel nor total menu cost is bounded above here by the number of physical gates alone in a way that yields an unconditional gain.
