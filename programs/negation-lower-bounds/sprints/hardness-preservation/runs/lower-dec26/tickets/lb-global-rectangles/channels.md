# An explicit rate for simultaneous densities

Under [the same price (1)](patterns.md#price-and-hardness-throughout-this-ticket), every positive $f$ with plant acceptance $a$ and negative rejection $b$ satisfies, for all sufficiently large $h$,

```math
\min(a,b)\le\theta,\qquad \theta=(\log_2 h)^{-1/24}. \qquad (14)
```

Here is a second proof of the key probability estimate in [the projection argument](projection.md). It gives enough control of the exceptional coordinates to take a shrinking density. It removes the Gaussian comparison input from this version of the argument. The operations are classical, in particular [replacement of independent variables with matching moments](https://annals.math.princeton.edu/2010/171-1/p05) and [reverse hypercontractivity](https://arxiv.org/abs/1108.1210). I give the four-letter bounds used here in full.

## A posterior mean under two observations

Let $X$ have independent uniform four-letter coordinates. For each letter compare two experiments, independently across coordinates.

* $E$ reveals the letter with probability $1/64$ and otherwise gives an erasure symbol.
* $R$ reports the letter with probability $1/8$ and otherwise reports a fresh uniform letter. It does not report the choice.

Use the same symbols for the maps sending a function to its conditional mean given the observation. Both preserve constants. For a centered one-letter function $z$, $Ez$ is zero on erasure and $z$ on revelation. By symmetry $Rz$ equals $1/8$ times $z$ at the reported letter. Both have mean zero and second moment $`\mathbb E z^2/64`$.

We want the posterior mean of $`0\le F\le1`$ to be bounded below on most observations. We prove a lower-tail bound first for $R$, then replace the observations one at a time.

### Full support

For nonnegative functions $f,g$ on any number of letters, with $Y$ the reported word via $R$,

```math
\mathbb E[f(X)g(Y)]\ge
(\mathbb E\sqrt f)^2(\mathbb E\sqrt g)^2. \qquad (15)
```

For one letter normalize the two means to one, discarding trivial zero cases. Put $`A=\mathrm{Var}(\sqrt f)`$ and $`B=\mathrm{Var}(\sqrt g)`$. Then $`\mathrm{Var}(f)\le8A`$. Indeed for two distinct letters the sum of their values of $f$ is at most four, so the square of the sum of their square roots is at most eight. Factor the difference of the values in the variance formula using two independent samples. The same holds for $g$. By Cauchy–Schwarz applied on the same letter, the left side of (15) is at least

```math
1-\sqrt{\mathrm{Var}(f)\mathrm{Var}(g)}/8
\ge 1-\sqrt{AB}\ge (1-A)(1-B).
```

The final comparison follows from $`AB\le(A+B)/2`$ and arithmetic-geometric mean. Iterate the one-letter inequality conditional on the other pairs, replacing each function by the square of the average of its square root over the eliminated letter. This gives (15).

Let $`\mathbb E F\ge p\gt0`$ and let $Z_R$ denote the posterior under the product of $R$. Using $`f=F`$ and the indicator of $`Z_R\lt 2\kappa`$ for $g$ gives

```math
\Pr[Z_R\lt 2\kappa]\le 2\kappa/p^2. \qquad (16)
```

Indeed the left side of (15) is at most twice $`\kappa`$ times that probability, and $`\sqrt F\ge F`$.

### Fourth moments for the replacement

Write $T$ for independent smoothing, keeping each letter with probability $3/4$ and otherwise averaging over it. Each one-letter operator $L$ from $`\{E,R\}`$ factors as $`L=U_L T`$, where $U_L$ preserves constants and acts by $`(4/3)L`$ on centered functions. These linear operators need not be positive. They satisfy

```math
\|U_L f\|_4\le\|f\|_2. \qquad (17)
```

In fact write $`f=m+z`$ with $z$ centered and $`s=\|z\|_2`$, so $`|z|\le2s`$. For $`W=U_L z`$ its second moment is $`s^2/36`$. Its absolute third and fourth moments are at most $`2s^3/27`$ and $`16s^4/81`$ respectively, by the extra factor $4/3$ and reveal probability $1/64$ for $E$, or direct scaling by $1/6$ for $R$. Thus

```math
\mathbb E(m+W)^4
\le m^4+6m^2s^2/36+8|m|s^3/27+16s^4/81
\le (m^2+s^2)^2.
```

The last step uses $`2|m|s^3\le m^2s^2+s^4`$. Inequality (17) tensorizes for arbitrary mixtures of coordinates. For two operators apply the first bound in its variable with the other output fixed. Move the resulting inner input norm of order two outside the other norm of order four by Minkowski, then apply the second bound. Explicitly the interchange is $`\|g\|_{L^4_y(L^2_x)}\le\|g\|_{L^2_x(L^4_y)}`$, by the triangle inequality for $`|g|^2`$. Iterate.

For coordinate $i$ let $F_i$ be $F$ minus its average over that letter alone and put $`I_i=\|T F_i\|_2^2`$. These are the influences of the smoothed function. Orthogonal expansion in products of constants and centered functions gives

```math
\sum_i I_i\le\sum_{j\ge1} j(9/16)^j=144/49\lt3. \qquad (18)
```

Each degree-$j$ squared coefficient has multiplier $`(9/16)^j`$ and is counted $j$ times. The sum of all original squared coefficients is at most one. Averaging out any set of coordinates only deletes coefficients.

Compare the expectations of $`\phi(Z)=(2\kappa-Z)_+^3`$ for the two posterior means, changing one observation at a time. At a replacement fix all other observations. The conditional means are of the form $m+W$ for a common $m$ with the two versions of $W$ centered and having equal second moments. This follows from the one-letter calculation applied to the function of the remaining letter. Expanding $`\phi`$ at $m$ through order two costs at most $`|W|^3`$ in remainder since its second derivative is 6-Lipschitz. Unconditionally each such $W$ is precisely the current product of observation operators applied to $F_i$. By (17) it has norm of order four at most $`\|T F_i\|_2`$. Thus the difference of the two expectations for the whole replacement is at most

```math
2\sum_i I_i^{3/2}\le 6\sqrt{\max_i I_i}. \qquad (19)
```

## Keeping enough contexts

Take $`p=\theta/2`$, $`\zeta=\theta/64`$, and put

```math
\kappa=p^2\zeta/32,\qquad \tau=(\kappa^3\zeta/12)^2.
```

Force erasure on the set of indices with $`I_i\gt\tau`$. There are at most $`3/\tau=O(\theta^{-20})`$ of them by (18). This condition has probability at least $`c_0=(63/64)^{3/\tau}`$. On the remaining letters average $F$ over the erased coordinates. The mean is unchanged and (19) is at most $`\kappa^3\zeta/2`$. By (16), the $R$ expectation of $`\phi`$ is at most $`8\kappa^3(2\kappa/p^2)=\kappa^3\zeta/2`$. Hence conditional on the forced erasures, the probability under $E$ of a posterior below $`\kappa`$ is at most $`\zeta`$. By Markov, with probability at least $`c_0/2`$ over the original subset of kept letters, at most $`2\zeta`$ of assignments on it have conditional mean below $`\kappa`$. This is [the property (10)](projection.md#retaining-a-random-part-of-a-product) with the stated factor two and a different retention probability.

For precision here are all losses in transferring to the [balanced core](projection.md#returning-from-independent-letters-to-balanced-rectangles). Suppose $`a,b\ge\theta`$.

1. A fraction at least $`\theta/2`$ of the original row and column partitions have density at least $p$. The core parameter $l$ is one plus the number of kept letters, now with keep probability $1/64$. The unconditional probability that $l$ lies outside $`[h/128,h/32]`$ is $`O(1/h)`$ by Chebyshev. Thus the good context fraction is at least $`\delta=\theta c_0/8=h^{-o(1)}`$, since $`\theta^{-20}=(\log_2 h)^{5/6}`$.
2. With $`\xi=\kappa\zeta\delta/4=h^{-o(1)}`$, the same outside averaging loses at most $`\delta/4`$ of contexts and increases the fraction of bad core choices to at most $`3\zeta`$. The transversal estimate [(8)](slices.md#one-from-each-pair) and Chebyshev cost $`O(h^{-1/4}/\zeta^2)=o(\delta)`$ to get at most $`4\zeta`$ bad choices on the full core. The adjoint estimate [(7)](slices.md#conditioning-a-bijection) costs $`O(1/(h\zeta^2))=o(\delta)`$ for the conditional density of $B$ to be at least $`b-\zeta`$. These are bounds on the original sampling law, so no independence from the forced erasures is required.
3. Use [free padding](tails.md#free-padding). On any good core plant the probability of no extension in $A$ along a random outside bijection is at most $`O(1/(h\xi^2))=o(\zeta)`$ by (7). This costs $`o(\zeta)`$ after averaging over the core plant. The mean drop is at least $`b-5\zeta-o(\zeta)\ge\theta/2`$.
4. Fix one outside bijection by averaging. Its padded test costs at most $`2^{\eta h}`$. Here the small core is **outside** the range asserted after (1). Apply [(2)](patterns.md#price-and-hardness-throughout-this-ticket) directly at drop $`\theta/2`$. Its polynomial amplification costs a total of $`2^{(\eta+o(1))h}\lt 2^{\gamma l}`$ since $`\eta=\gamma/1000`$ and $`l\ge h/128`$. This contradiction proves (14).

## Checks

Run `python3 -B channels.py` here. [Exact controls](channels.py) test 65,536 pairs of squared functions for (15), 4,802 fourth moment inequalities with matched first and second moments, and 1,048,576 two-coordinate tests for (15) against worst indicators at each cardinality. [Channels.lean](Channels.lean) checks the scalar reverse inequality from the variance and covariance bounds, the final fourth moment polynomial and the cubic remainder. From this directory, with the sibling pinned mathlib checkout, run

```sh
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Channels.lean")
```

All passed under Lean 4.19.0. Printed assumptions are contained in `propext`, `Classical.choice` and `Quot.sound`. The tensor products, posterior comparison, asymptotic estimates and transfer are hand arguments.
