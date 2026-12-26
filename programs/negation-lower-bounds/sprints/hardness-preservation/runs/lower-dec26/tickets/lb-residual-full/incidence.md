# Affine relabelling with tests on the same background

Use the prime field and $`k=\Theta(\sqrt m)`$ from [the seed](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md). Let $R$ be a product mask of fixed density $u$, and $`\phi`$ a uniform independent invertible affine map. Take a list $H$ of $`h_0=\Theta(k)`$ distinct positions. For $`x\in H`$ let $`J_x`$ be any Boolean test on a set $`D_x`$ of at most $D$ positions excluding $x$. Allow arbitrary overlap. First take $D$ fixed. Write

```math
p=h_0/m,\qquad
I_y(\phi)=[\phi(y)\in H]J_{\phi(y)}(\phi(R)),\qquad
P(\phi)=m^{-1}\sum_y I_y(\phi),
```

interpreting the product as zero outside the list. The test uses the **same** transformed background as the seed. The mean $`P(\phi)`$ can vary substantially from map to map.

**Claim.** With probability $`1-o(1)`$ over $R$, simultaneously for every real function $W$ on the maps,

```math
\frac1m\sum_y\left(\mathbb E_\phi W(I_y-P)\right)^2
 \le O(k^{-1/4})p^2\mathbb E_\phi W^2. \qquad (3)
```

The implicit constant is uniform in the tests. The estimate holds simultaneously for a fixed number of lists by a union bound.

## Control off the diagonal

For given $`y\ne z`$, let $`C_{yz}=\mathbb E_\phi I_y I_z`$ with $R$ fixed. For each ordered pair $`x\ne x'`$ in $H$ exactly one map sends $`(y,z)`$ to $`(x,x')`$. Consequently $`m(m-1)C_{yz}`$ is the sum of $`h_0(h_0-1)`$ Boolean products of tests on $R$. Its mean over $R$ is independent of $`y,z`$ because for any fixed map $`\phi(R)`$ has the same product law. Write $`\gamma`$ for this common mean **after** division by $`m(m-1)`$, so $`0\le\gamma=O(p^2)`$. We do not factor probabilities for two overlapping tests.

Discard the products with $`x'\in D_x`$ or $`x\in D_{x'}`$. There are at most $`2Dh_0`$ of them. In the remaining products the preimages of the tested positions avoid $`y,z`$. For a fixed $`w\ne y,z`$, write $`\lambda=(w-y)/(z-y)`$. Then $`\lambda\ne0,1`$ and

```math
\phi(w)=(1-\lambda)x+\lambda x'.
```

For each $x$ at most $D$ choices of $`x'`$ put $`\phi(w)`$ in $`D_x`$. The reversed count is also at most $D$ per $`x'`$. Thus at most $`2Dh_0`$ remaining products use $`R(w)`$. This is the reason for discarding the two exceptional types and excluding a test's own position from its arguments.

Connect products sharing any argument of $R$. The maximum degree is at most $`4D^2 h_0`$, since a product uses at most $`2D`$ arguments. Color greedily with $`q\le 1+4D^2 h_0`$ colors. Inside a color the products are mutually independent. For a color of size $`n_i\gt0`$ the deviation from its mean exceeds $`\sqrt{5n_i\ln m}`$ with probability at most $`2m^{-10}`$ by Hoeffding's inequality. Sum over colors and use Cauchy–Schwarz. After restoring discarded terms the absolute error of the unnormalized sum is at most

```math
2Dh_0+\sqrt{5q h_0^2\ln m}=O(k^{3/2}\sqrt{\ln m}).
```

This holds for every pair $`y\ne z`$ outside probability $`o(1)`$ by the union bound. Dividing gives

```math
|C_{yz}-\gamma|\le O(k^{-1/4})p^2\qquad (y\ne z). \qquad (4)
```

For the diagonal $`C_{yy}\le p`$ holds deterministically by transitivity, even when almost all tests share arguments.

## Subtract the actual mean

Put $`a_y=\mathbb E_\phi W(I_y-P)`$, so $`\sum_y a_y=0`$. For any real numbers $`b_y`$ summing to zero we have

```math
\begin{aligned}
\mathbb E_\phi\left(\sum_y b_y I_y\right)^2
 &=\sum_{y,z} b_y b_z (C_{yz}-\gamma)\\[0pt]
 &\le \left(O(p)+O(k^{-1/4})mp^2\right)\sum_y b_y^2.
\end{aligned}
```

Here $`(\sum_y |b_y|)^2\le m\sum_y b_y^2`$. Use $`b_y=a_y`$ and apply Cauchy–Schwarz to $`\mathbb E_\phi W\sum_y a_y I_y=\sum_y a_y^2`$. Divide by $m$, using $`p/m=p^2/h_0`$, to obtain (3).

It would be incorrect in general to center at a deterministic probability for a test. If all tests ask whether one common position is set, an entire list can turn off at once. Subtracting $P$ cancels the constant part of the matrix even then. This argument also works for $`D=O((\log m)^a)`$ for any fixed $a$, since the error before division remains $`O(k^{3/2}(\log m)^{a+1/2})`$ for $`a\ge0`$.
