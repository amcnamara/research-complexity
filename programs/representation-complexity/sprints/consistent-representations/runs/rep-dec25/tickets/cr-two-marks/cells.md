# What the four parity masses decide

Use the [two-block setting](counts.md) and list cells in order $`++,+-,-+,--`$. All statements here concern the unrestricted competitors unless a smaller class is named. Write $`P=(9,3,3,1)/16`$ for its parity masses, with the conditional law uniform within cells.

## Broad bounds on unrestricted lists

At error $`\epsilon=1/100`$ the available one-block estimate gives

```math
 \frac{(1/2-2\epsilon)}{(9/4)b_n}\le K_\epsilon\le (40\sqrt n+1)^2. \qquad (5)
```

Indeed test with $X$, condition on the other block in the **reference**, use [ABFR and weighted clipping](../cr-reuse/reuse.md#how-to-compute-a-threshold-bound) and note $`P/A\le9/4`$. The upper bound uses [joint count levels](counts.md#one-list-of-linear-size). The same lower bound works for any $`\epsilon\lt1/4`$.

## Sharp obstruction to sharing via one parity

Each uniform law conditioned on one value of $`X,Y`$ or $`XY`$ corresponds to the midpoint of an edge of the simplex of four masses. All six edges occur. The convex hull consists precisely of vectors with maximum mass at most $`1/2`$. Indeed any point of that capped simplex with two entries strictly between zero and one half can be perturbed along their difference in both directions. A vertex must therefore have two entries of one half and two zero entries.

The minimum TV to this hull is $`1/16`$. The event $`++`$ gives the lower bound. For the upper bound let $B$ be the mixture of the three positive parity restrictions with respective weights $`3/7,3/7,1/7`$. It has cell masses $`(7,3,3,1)/14`$. It agrees with the cell proportions of $P$ outside $`++`$, and

```math
 P=(7/8)B+(1/8)A(\cdot\mid ++).
```

Uniformity within cells makes this a whole-word identity. For any $`0\le\epsilon\le1/16`$, replacing $`1/8`$ by $`1/8-2\epsilon`$ and increasing the first weight accordingly gives TV exactly $`\epsilon`$. This is the smallest possible weight on arbitrary extra laws in a mixture with the hull, by the mass of $`++`$. In particular at the assigned error it is $`21/200`$. A general quadratic can lie outside this hull. This geometric statement alone does not charge it a linear list price.

For every fixed $`1/16\lt\epsilon\lt1/4`$ the unrestricted price is therefore $`\Theta_\epsilon(\sqrt n)`$. Approximate each of the three terms of $B$ by the one-count construction on its marked sites, using the combined count for $`XY`$, with positive error below $`\epsilon-1/16`$. The component index includes the choice of term. Use (5) for the lower bound. This argument requires slack above $`1/16`$.

## Why common prefix bounds cannot simply be assumed

The [product comparison](rectangles.md) at `b978965310f3d4b8bc0d87c4259f49ec73f77d01` uses a majorant on each block that works for every section of the same threshold. Take the single dense threshold $`1/2-(i-j)^2\gt0`$. At each even second count the first section is a positive-parity slice. Any majorant $`(1+a(x))/2`$ with $`0\le a(x)\le1`$ that dominates the first parity indicator in sum on every such section must have $`a(x)=1`$ at every even first count. Its mean is at least one half, even though $`b_n\to0`$.

Nevertheless the joint signed excess on this threshold is

```math
 4^{-n}\sum_i(-1)^i\binom ni^2
 =4^{-n}[z^n](1-z^2)^n,
```

zero for odd $n$ and exponentially small otherwise. This is a failure of that proof premise. It gives no saving in the label price.
