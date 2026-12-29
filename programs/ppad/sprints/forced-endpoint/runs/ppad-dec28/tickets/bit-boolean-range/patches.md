# Certificates and local extensions

Keep the same real degree $d$ and the [mixed rows](axes.md). Both tests below allow the answer to change with the labels. They apply to any polynomial satisfying the original assumptions, without requiring the polynomial itself to be Boolean away from actual graphs.

## Certificates can vary point by point

Let $`D=(2r+1)d`$ and suppose $`n\ge4D+2`$. Fix either direction from [the projection test](reservoirs.md). There exist a central fixed list $A$ and a target assignment $b$ of the opposite indicators such that **for every choice of at most $r$ inspected coordinates**, both answers occur on legal rows with list $A$ agreeing with $b$ there. The target need not itself have the legal weight. This also rules out depth $r$ deterministic decision trees for every central fixed list, even allowing a different tree for each list.

Suppose instead each $`A,b`$ has a certificate of at most $r$ coordinates. Write $J$ for such a set. Every completion of $`b|_J`$ to weight $t$ yields the same bit $c$. Such completions exist since both margins are at least $D$. The opposite pool has size $M$. On the $`M-|J|`$ other coordinates, the residual weight is $`t-|b\cap J|`$ in the set notation for bits. Both residual margins are at least $`D-r\ge d`$. Subtract $c$ from the restricted polynomial. It vanishes on this residual layer and is divisible by its layer form with quotient degree at most $`d-1`$.

For each of the $`2r+1`$ sets $R$ of size $d$ disjoint from the other sets, compute the same formal average as before. If $R$ avoids $J$, fixing $`b|_J`$ commutes with that average. Hence the average at $`A,b`$ is exactly $c$ by the division calculation. At most $r$ of the sets fail to avoid $J$. The majority polynomial therefore produces a Boolean value at every such target and the right value on the slice. The continuation and contradiction from the projection test apply unchanged.

For a tree correct at legal weights, follow its path using $b$. Its inspected positions form the forbidden certificate because every such path has legal completions. No assignment outside the legal weight needs to be queried in the original model.

## An overlap test without certificates

For Boolean functions of real degree at most $e$ on an ordinary cube, agreement on a layer with both margins at least $`2e+1`$ implies equality everywhere. Take $`g=u-v`$ for the two functions. If a function $h$ is supported where $u$ and $v$ differ, it vanishes on the layer. Divide it by the layer form using [the cube facts](axes.md). The quotient times $`1-u-v`$ is supported on the layer. Starting with $g$ and repeating, the product has degree at most $`2e-1`$. The factor $`1-u-v`$ is nonzero exactly where the functions agree. The same descent now proves $`u=v`$.

Consequently a small-degree completion requires local failures of Boolean extension on many different restrictions. Here is one concrete form. Suppose $`n\ge4e+3`$, $`e\ge d`$. Choose **any** $`2e+1`$ of the red sink labels. Among them there is a label such that fixing its indicator to one leaves a function on (1) that has no Boolean cube extension of degree at most $e$.

Indeed, suppose each resulting face has an extension. On pairwise intersections their restrictions agree on a whole middle layer after complementing the sources. The margins are $`n-2`$ and $`n-1`$. Thus the extensions agree there as cube functions by the overlap test. They glue to a polynomial of degree at most $e$. Write the chosen coordinates in complemented form, so the fixed values become zero. For a monomial of size at most $e$, take its coefficient from any face whose fixed coordinate is outside the monomial. Overlap agreement makes this well-defined and the result restricts to each extension. Its Boolean defect has degree at most $`2e`$ and vanishes whenever one of the $`2e+1`$ chosen complemented indicators is zero. Any nonzero such function has degree at least $`2e+1`$ by fixing all other variables at a witness.

The glued polynomial must agree with the original slice everywhere. Their difference already vanishes except possibly where all chosen sink indicators are zero in their original convention. If there were a witness there, in middle-layer coordinates (sources complemented, sinks unchanged) pair the chosen coordinates with distinct one coordinates of that witness and independently swap each pair. This is a cube of dimension $`2e+1`$ in the slice. The difference restricted to it is a nonzero point mass of degree at most $e$, impossible. The [two face bound](axes.md) now contradicts this global extension.

This argument can be iterated. At every step with at least $`2e+1`$ available chosen sink coordinates and both slice margins at least $`2e+3`$, at most $`2e`$ sink choices can yield extendible restrictions. Thus one can keep prescribing **present** red sinks while retaining failure of extension, even though a blue-only promise has become impossible.

## An explicit way to check a face

Suppose a Boolean degree $d$ function on an ordinary slice of weight $k$ in $M$ bits is invariant under permutations within a set of $`2d+1`$ positions, with $`2d+1`$ at most each slice margin. Average over those positions with formal sample size $k$ minus the outside weight. This yields a polynomial of degree at most $d$ independent of the chosen positions, matching the given function at every legal point. Every outside weight from $`k-2d-1`$ through $k$ is feasible. On this band the polynomial has Boolean values by the permutation invariance. Its Boolean defect has degree at most $`2d`$ and therefore vanishes everywhere by the consecutive-layer argument in [the projection test](reservoirs.md).

In particular, at each step above where the remaining margins are at least $`2e+3`$, all but at most $`2e`$ choices of a further present sink leave **no** set of $`2d+1`$ symmetric positions in the ordinary coordinates. This conclusion includes positions from both lists, with the stated complementation. It does not supply an upper bound on the number of asymmetries at growing degree.

The certificate bound and overlap test detect necessary conditions on sublinear-degree counterexamples. Neither establishes that one of the local extensions must exist for an arbitrary Boolean function on the slice.
