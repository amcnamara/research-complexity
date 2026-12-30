# The Hamming factorization restricts which masks can be random

**PRIOR · application of separator counting.** For $`t=p=q=m`$, the [report at the assigned revision](../../reports/2026-12-30-075327-hamming.md) uses independent fair masks of length $`a=256m^2`$ to meet (4). With probability tending to one they satisfy (4) and yet, **simultaneously for every width $a$ witness of (3)**, reaching its row supports requires deleting at least $`m^2/2-m^{3/2}`$ sampled positions per tuple on all but a $`1/m`$ fraction of the tuples. The same holds on the permutation sample and for actual row supports of a factorization of $`K_\rho`$ for any $`0\lt\rho\le 1/m`$. All witnesses here are for the full table, even when measuring edits on a sample.

The deduction uses [Hrubeš, CCC 2024, Theorem 13 and Appendix A](https://users.math.cas.cz/~hrubes/PDFs/HardSub.pdf#page=8). That theorem counts subsets separable by small extended formulations. The common systems, quantitative edit test and qualifications below are applications to the report at `ff6899888e36814958d2dd2fe5b50cc579904cb4`.

## One linear system for all positions

**Overlap.** The [joint completion argument](../hamming-width/completion.md#from-distance-to-one-forced-vector-of-bits) at `23f6e54445072be68fcdf78f60c0bae16dd5532b` already uses the distance fibers below, with box constraints and strict complementarity to complete both sides. For the count it suffices to enlarge one side and keep the actual column factors. This also allows interpolation directly on the sign table.

Put $`b=tp`$. For a Boolean tuple $B$ the affine function

```math
 h_B(x)=\sum_{i:B_i=0} x_i + \sum_{i:B_i=1}(1-x_i)
```

is distance at Boolean points, with tuple entries flattened to $b$ bits. Fix the column factors $`g_B`$ in (3). Define a fiber and its possible positive coordinates by

```math
 P(x)=\{z\in\mathbb R^a:z\ge0,\ z^\top g_B=h_B(x)\ \text{for every } B\},
 \qquad J_A=\{j:\exists z\in P(A),\ z_j\gt0\}.
```

Then $`\mathrm{supp}(f_A)\subseteq J_A`$. Also $`J_B\cap\mathrm{supp}(g_B)=\varnothing`$ since every feasible vector at $B$ gives zero there. At each tuple $B$, the image of $`V_B^\top`$ must contain the images of all the maps $`X\mapsto (A-B)X`$. Flipping one bit in any row gives all $q$ coordinates of that row. Thus $`|\mathrm{supp}(g_B)|\ge tq`$ and

```math
 |[a]\setminus J_B|\ge tq.                                         \qquad (8)
```

For an actual factorization $`F_{A,X}^\top G_{B,Y}=K_\rho`$, impose $`z^\top G_{B,Y}=h_B(x)`$ for **every** $`B,Y`$ instead. The sign mean of $`F_{A,X}`$ is feasible and its support is the union of the row supports over $X$. The diagonal again excludes all positive column coordinates. In fact at fixed $B$ the rows over $Y$ span at least $`1+tq`$ dimensions. With $A$ a single bit flip the rows are one plus a nonzero multiple of a signed sum on one row of $Y$. Averaging and differencing the signs produces the constant and each individual sign. This proves (8) throughout the positive parameter range.

Each set $`D_j=\{A:j\in J_A\}`$ has separation complexity at most $a$ on any finite Boolean sample. Replace $`z_j\ge0`$ by $`z_j\ge c_j`$ for some sufficiently small $`c_j\gt0`$. Finitely many accepted points require finitely many positive witnesses. If none are accepted, any positive threshold works. Project onto $x$. Equations are free and no box constraints are required for separation on the sample. The same argument works for any conjunction of the membership tests, by averaging positive witnesses in each fiber before fixing thresholds.

**Attainment.** Pick $`u_A\in P(A)`$ with support precisely $`J_A`$ by the same finite averaging. In (3) one can replace $`f_A`$ by $`u_A`$ with unchanged signed maps. In the signed table case, for $`0\lt\alpha\lt1`$ replace each row by

```math
 \alpha F_{A,X}+(1-\alpha)u_A .
```

Its support is exactly $`J_A`$ for every $X$. With unchanged columns the product is $`K_{\alpha\rho}`$. This gives the enlarged supports at the same width for arbitrarily small positive parameters. At a prescribed endpoint (8) and containment still hold.

## Counting the edits

Let $`\mathcal V`$ consist of the whole Boolean cube or the permutation matrices in the square, with $`M=|\mathcal V|`$ equal to $`2^{m^2}`$ or $`m!`$. Hrubeš's theorem for a finite subset of $`\mathbb R^b`$ bounds the number of possible $`D_j\cap\mathcal V`$ by $`2^{O(a(b+a)^2\log M)}`$. Even taking the $a$ choices separately gives at most $`2^{O(a^2(b+a)^2\log M)}`$ arrays. At polynomial width this is $`\exp(o(M))`$. It includes all slot reorderings, real coefficients and parameter choices.

First fix such an array satisfying (8). For each tuple $A$ let $`R_A`$ be the independent half-density random mask. The number of sampled positions outside $`J_A`$ dominates a binomial variable with $`m^2`$ trials and success probability one half. The probability of fewer than $`m^2/2-m^{3/2}`$ hits is at most $`e^{-2m}`$. Indeed the centered lower-tail exponential moment at $`\lambda=4/\sqrt m`$ is $`\cosh(\lambda/2)^{m^2}\le\exp(m^2\lambda^2/8)`$, followed by Markov's inequality. The trials for different tuples are independent. A union bound over subsets of $`\lceil M/m\rceil`$ tuples and then arrays gives failure probability at most

```math
 \exp(o(M))\,2^M \exp\!\left(-2m\lceil M/m\rceil\right)=\exp(-\Omega(M)).
```

Every hit outside $`J_A`$ has to be deleted even to get to **any subset** of the row support, including the nonzero rows of $`U_A`$. Both sample statements therefore hold together with high probability. For the report's length $`256m^2`$, each directed difference between distinct sampled full-cube tuples has mean $`64m^2`$. A half-mean lower tail has probability at most $`e^{-8m^2}`$, so the union over fewer than $`2^{2m^2}`$ pairs also meets (4) with high probability.

**Scope.** One cannot simply call each original row membership cheap. In the $`2tpq`$ oriented-slot example of (3), split one row bit class arbitrarily into two, restrict that slot's row factor and signed row map to the two parts, and duplicate the column factor and map. This adds one slot and preserves both products. A part can be hard to separate even on the half cube by [Hrubeš and Talebanfard, Theorem 2.1(ii)](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=3). Its opposite column class stays the same. The proof counts possible **supersets** and requires many exclusions in each tuple. It gives no analogous test for arbitrary fillings outside the row support, even if they still avoid the signed column map. It also gives no lower bound on the width of a deliberately chosen family from the count alone.

**Verification.** [Completions.lean](Completions.lean) checks the diagonal exclusion, interpolation value and support, the deterministic deletion step and a rectangle subtraction identity. Lean 4.19.0 with `--trust=0 -j2 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. The simultaneous completion, dimension, counting and probability arguments are on paper.
