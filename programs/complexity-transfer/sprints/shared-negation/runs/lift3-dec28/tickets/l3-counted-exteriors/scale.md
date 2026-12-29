# Simultaneous counts through the square-root scale

Under the [same hypotheses as (17)](joint.md#statement), fix any $`0\lt\eta\lt1`$. There is a constant $`\delta_\eta\gt0`$ such that the conclusion holds with

```math
       q\le\delta_\eta\sqrt d,\qquad
       \Pr[\text{exception}]\le M^{-\Omega_\eta(d/q)}.          \qquad (22)
```

Thus one may use **all unions of the cells** simultaneously with arbitrary work at each tie. For instance there can be $`2^{\Omega(\sqrt g)}`$ different exteriors. Even without a common prescribed partition, up to $`\lfloor\log_2(\delta_\eta\sqrt d)\rfloor`$ arbitrary exteriors of size at least $`cM/2`$ fit by the membership partition, with all their cuts and a common linear set of additional raw bits. The statement concerns this comparison architecture. It gives no unconditional lower estimate at the NOT midpoint.

Here are the changes to the proof, including how to remove a dimension-dependent volume loss.

## Normalization and unconditional couplings

For the [uniform quantiles](joint.md#coupling-counts-on-uniform-slices), the cumulative density error $`O(q^2/M)`$ can be taken at most $`\eta d/(16N)`$ by decreasing $\delta_\eta$. All final rounding errors of two are $`o(d/q)`$. The small raw block and the remaining estimates there are unchanged.

Take $`b=\lfloor\beta d/q\rfloor`$, $`R=\lceil C_* b\rceil`$ with a large absolute $`C_*`$ depending only on $c$, then $\beta$ sufficiently small depending also on $\eta$. Now take $\delta_\eta$ so small that $b$ is at least any required fixed multiple of $q$, uniformly at large orders. The order of these choices makes $`4R\le(\eta/2)d r_j/N`$ available in every cell. The actual number of nonempty cells will be denoted by $`s\le q`$. With one cell its count after conditioning is deterministic on each side, so take $`s\ge2`$.

Use angle $`\arccos(2X_j/r_j-1)`$ and

```math
                 H_j=\lfloor c r_j/(32b)\rfloor .
```

Use the same kernel power $b$. Its total degree summed over coordinates is at most $`cM/16`$ and all $`H_j`$ diverge. The coefficient bound for the affine substitution is still three. Hence (19) is unchanged. Movement in coordinate $j$ before projection is bounded by $`r_j|V_j|/2`$. Thus after nearest-point projection (18) holds with

```math
             f(t)=\min\{1,16q(C b/t)^{2b-1}\}.
```

Choose $`C_*`$ such that $`2Cb/R\le 1/8`$. The constants can be enlarged independently of $q$. Local ratios, atypical probabilities and the threshold $`U_0=M^{1/8}`$ from the original proof remain valid. In particular the mass of moves beyond $`U_0/2`$ is $`M^{-\Omega(b)}`$.

## Paying by volume

We do not need (20) for single points. For a typical $y$ and $`R\le t\le 2U_0`$, write $`D_t(y)`$ for the lattice ball. For a fixed constant $C_3$ both $\lambda$ and $\sigma$ satisfy

```math
         \lambda(D_t(y)),\ \sigma(D_t(y))
                     \le (C_3 t)^s\sigma(y)+M^{-\Omega(b)} .   \qquad (23)
```

For $\lambda$ use (19) on the ball of radius $`t+R`$, which captures at least half the mass from $`D_t(y)`$. On the uniform side, within $`3t+2R`$ use the volume bound times twice the center probability. Beyond this, use successive shells of width $t$ up to distance $`10U_0`$, with at most $`(2(j+1)t+1)^s`$ points on shell $j$ and transition probability at most $`f((j-2)t)`$ for $`j\ge3`$. Local ratios hold unchanged at any fixed multiple of $`U_0`$. The sum fits (23) since $`b\gg s`$ with a sufficiently large fixed factor. Farther points cost $`M^{-\Omega(b)}`$. The same proof works when $y$ is within $`2U_0`$ of a typical point.

In [the ring proof](joint.md#charging-the-outer-ring) keep the same sets $B,F,C_0$, but now reserve **all** lattice points at distance between $`R/4`$ and $`3R/4`$ from $F$. Each has probability at most $`f(R/4)`$ of entering $`C_0`$. Increase $`C_*`$ if needed so this is at most $`1/2`$. Assign each typical starting point with relevant distance $`l\le U_0`$ to a center at distance $`\lfloor R/2\rfloor`$ from $F$ as before. Split its charge uniformly among **all** lattice points within $`u=\lfloor R/8\rfloor`$ of that center, which belong to the reserve. These points stay within $`l+u`$ of the starting point.

Such a ball has at least

```math
                    \frac{(2u+1)^s}{2su+1}
```

points. The center is far from the capacity boundaries by typicality, since $`\min_j r_j\gg M^{2/3}`$. The increments in $`[-u,u]^s`$ with sum zero have at least the average frequency of any sum. Indeed the sum distribution is symmetric unimodal by induction. Convolving with a uniform interval changes successive entries on the nonnegative side by the entering value minus the exiting value, which is nonpositive by symmetry and monotonicity in absolute distance.

For one reserve atom $y$, group contributing starts by $`jR\le l\lt(j+1)R`$, $`j\ge1`$. They lie in $`D_{(j+2)R}(y)`$ and their two transition probabilities of concern are at most $`f(jR/2)`$. The last occupied shell still has radius at most $`2U_0`$ for large orders. By (23) and splitting, apart from negligible errors the total assigned there is at most

```math
     2\sigma(y)\frac{2su+1}{(2u+1)^s}
           \sum_{j\ge1}(C_3(j+2)R)^s
                     16q(2Cb/(jR))^{2b-1}.                     \qquad (24)
```

The powers of $R$ cancel up to one polynomial factor. This is bounded by $`\sigma(y)\,O(sRq)\,C_4^s\,8^{-2b+1}`$ for a fixed $`C_4`$, using the convergent sum with $`b\ge2s`$. Choose the factor between $b$ and $q$ sufficiently large. As $`\log(Rq)=o(b)`$, the fraction is below $`1/2`$. For (23) the additive errors can be summed over all the at most $`(N+1)^q`$ centers and $`O(M)`$ shells. The constants in the exponent for moves past $`U_0/2`$ are absolute, so they too survive with a sufficiently large fixed ratio $`b/q`$. This proves (21) at the new scale. The same matching and gluing prove (22).
