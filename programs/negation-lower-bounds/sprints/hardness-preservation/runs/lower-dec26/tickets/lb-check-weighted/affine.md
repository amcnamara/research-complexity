# Prefix errors after choosing the witness

I checked [the two estimates (1)–(8)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/prefixes.md) used in [the comparison](review.md). Fix an order with first point $p$ and prefixes $`A_d`$. Use $`\alpha=u/8`$, $`\beta=u/2`$, $`\gamma=u/32`$ and $`D=\lceil C\ln m\rceil`$ with $`C\gt32/u`$. Sparse from $T$ means at most $`\alpha d`$ points in each prefix of length $`d\ge T`$. Dense means at least $`\beta d`$ throughout the same range. Use $`M=O(m)`$ fixed orders, possibly repeated. Primes denote images under a single uniform invertible affine permutation drawn last.

Take $`0\lt u\lt1`$ fixed. The product background $R$ has density $u$. The original row $Y$ is independent of $R$. The witness $W$ can depend on both, and on other rows. Both $Y$ and $W$ have size at most $k$.

## Large counts

Condition on the sets before drawing the map. If $`W'`$ violates sparsity from $T$, the offending length is below $`k/\alpha`$. Rounding it up to a power of two $b$ produces more than $`\alpha b/2`$ points in $`A_b`$, with $`T\le b\lt 2k/\alpha\lt m`$ eventually.

Write $l$ for the number of inverse maps giving this many hits. These maps are distinct lines on $`A_b\times W`$. For $T$ above a fixed minimum, counting ordered pairs of distinct hits gives $`l=O_u(k^2)`$. Put $`a=\min(b,|W|)`$, $`B=\max(b,|W|)`$ and suppose $`l\gt0`$.

* If $`l^3\lt a B^2`$, then $`l=O_u((bk^2)^{1/3})=O_u(k^2/b)`$ since $`b=O_u(k)`$.
* Otherwise $`aB^2\le l^3`$ and $`al=O_u(k^3)=o(m^2)`$. These are the grid and characteristic hypotheses of [Stevens and de Zeeuw v4, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3). I take this [published incidence theorem](https://doi.org/10.1112/blms.12077) as an external premise. Interchange axes if necessary. The incidence upper bound is a constant times $`a^{3/4}B^{1/2}l^{3/4}+l`$. Its first term is at most $`b^{3/4}k^{1/2}l^{3/4}`$. Absorb the linear term into $`\alpha b l/2`$ for $T$ sufficiently large. Taking fourth powers gives $`l=O_u(k^2/b)`$ again.

Sum over dyadic $b$, divide by $`m(m-1)`$, and sum over orders. This gives $`O_u(M/(mT))`$, even for the selected $W$. The product bound for failure of density of $`R'`$ from $D$ costs at most $`Mm e^{-uD/8}=o(1)`$.

## Deficits on prefixes reaching the deletion

In a single prefix of length $`d\ge8`$ fix $`x\ne p`$ in that prefix. We need a bound when $`p\in W'`$, $`x\in Y'`$ and there are fewer than $`ud/2`$ background hits. The first event can depend on the last. I obtained a separate second moment proof that allows selection of the worst $W$ for each background.

Condition only on $Y$. For each possible preimage $z$ of $p$ and $`y\in Y\setminus\{z\}`$ the ordered pair fixes the inverse map. Count a deficit on the shortened prefix with $p$ removed. Set

```math
B_{zy}=\left\{z+\frac{v-p}{x-p}(y-z):v\in A_d\setminus\{p\}\right\},\quad
Z_z=\sum_{y\in Y\setminus\{z\}}[|R\cap B_{zy}|\lt ud/2].
```

Each summand has mean at most

```math
\rho=\exp\!\left(-\frac{u(d-2)^2}{8(d-1)}\right)
\le e^{3u/8}e^{-ud/8}
```

by the lower tail for $`d-1`$ independent bits. Fix $`z,y`$. Each pair of remaining prefix positions determines at most one $`y'`$ giving a shared coordinate, since neither position is $p$. Hence at most $`(d-1)^2`$ summands including the original one can overlap it. Disjoint supports give zero covariance. All other covariances are at most $`\rho`$ by the bound on one indicator. Thus

```math
\mu_z=\mathbb E Z_z\le k\rho,\qquad
\mathbb E(Z_z-\mu_z)^2\le k(d-1)^2\rho .
```

For any $`r\gt0`$, apply $`2r e\le r^2+e^2`$ to the selected centered counts, then enlarge the sum of squares to all $m$ columns. This works pointwise before taking the expectation, even when the selection uses all the counts. Take $`r=k(d-1)\sqrt{\rho}`$. The result is

```math
\begin{aligned}
2r\,\mathbb E\sum_{z\in W}Z_z
&\le k(2rk\rho+r^2)+mk(d-1)^2\rho,\\[0pt]
\mathbb E\sum_{z\in W}Z_z
&\le k^2\rho+\frac{k^2+m}{2}(d-1)\sqrt{\rho}.
\end{aligned}
```

A full-prefix deficit forces the shortened one. Each counted pair of preimages specifies one of $`m(m-1)`$ maps. Summing over $`x,d`$ and the orders gives a probability at most

```math
C'_u\frac{M}{m}\sum_{d\ge T}d^2 e^{-ud/16}
\le C_u\frac{M}{m}\sum_{d\ge T}d e^{-\gamma d}
```

since $`\sup_{d\ge1} d e^{-ud/32}\lt\infty`$. This recovers the tail needed in (4).

I also checked (6)–(7) directly. For fixed $z$, each bit occurs in at most $`d-1`$ summands, and at most $`k(d-1)`$ bits occur at all. For $`d\le D`$ the sum of squared differences is at most $`kD^3`$. The bounded differences inequality at excess $`k^{3/4}`$ costs $`\exp(-2\sqrt k/D^3)`$, enough for the union over $`MmD^2`$ choices. Only then sum over the selected $z$. The residual term $`D^2 k^{-1/4}`$ vanishes.

## Reserved slots

Suppose that on sparse sets the slot requires $p$, and on dense sets $p$ suffices, at cutoff $T$. Delete $`x\in W'\cap Y'`$ other than $p$ and add $`R'`$. If the slot falls despite sparsity of $`W'`$, the top point was present and remains present. For rank below $T$ the resulting word must fail density on some prefix of length at least $T$, which includes $x$. For rank at least $T$, the fall forces a prefix with strictly more witness hits than resulting hits. That prefix includes $x$, so sparsity of the witness implies a background deficit there as well. Either way the deficit reaches both $T$ and the deletion. On the density event from $D$ the deficit occurs below $D$. This proves (8) by combining the two bounds. The union includes **every** candidate deletion in the row. It does not require a random deletion independent of the background.
