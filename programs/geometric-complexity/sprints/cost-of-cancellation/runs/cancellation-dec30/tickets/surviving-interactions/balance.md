# Revealing only blocks with many new directions

The [price of all pivot words (7)](transfer.md) can be too large on long blocks. There is a tradeoff. Send the words in a few blocks with high rank and allow additional missing equations in [the sampling argument](sampling.md). At counting cost this forces order $`D`$ independent interactions even on blocks of size $`n^{1-\delta}`$ for any fixed $`\delta\gt0`$.

## The interaction rank tested here

Use the full uniform grid, the fixed graph and any conditional choices of (3)–(6). Set $`d=t(q-1)`$ and $`L=\lceil\log_2 n\rceil`$. Let $`T`$ be the record fixing the graph description on the part, including all supplied signs. After seeing each $`u`$, take **any** $`d`$ tied gap rows in (4) with independent images under $`J`$. Equation (4) guarantees existence. For each such label $`g`$ take the row $`z_g`$ in (6), before multiplying by $`Y_u`$. Write

```math
 \rho_u=\dim\mathop{\mathrm{span}}\nolimits\{z_g:g\text{ chosen}\},
 \qquad R=\mathbb E\rho_u.
```

One may minimize over the choice of tied rows separately at each order without charging any information. Always $`\rho_u\le\min\{r,d\}`$ for the interaction rank $`r`$ in (5). More explicitly in (5), since $`V`$ has full column rank, this is the rank on the chosen rows of

```math
 (I-HD_u)^{-1}(N'-H).                                                     \qquad (16)
```

This expresses the local substitutions before testing the surviving interaction. The local entries subtracted in $`H`$ can be arbitrary strictly lower triangular entries inside each block. The blocks, of size at most $`k`$, can be nonconsecutive and can vary with $`T`$. We use true center signs and the tie convention of (4). This statistic is different from the dimension of the unperturbed values at one weight.

**Claim.** If $`G`$ is polynomial then for $`L^3\le b_*\le q`$,

```math
 a\log_2\frac{q+1}{b_*+1}
 \le H(T)+O\left(a+RL+\sqrt{RGL}+\frac{kGL}{b_*}\right).
                                                                            \qquad (17)
```

## Proof

Fix an order and use the chosen tied rows. For a set $`S`$ of blocks let $`\rho(S)`$ be the dimension of the span of their chosen $`z`$ rows and $`w(S)`$ the total number of gate labels in the blocks. For $`\tau\gt0`$ choose a set maximizing $`\rho(S)-\tau w(S)`$. Comparing with the empty set and then with addition of each block gives

```math
 w(S)\le\rho_u/\tau,\qquad
 \rho(S\cup\{I\})-\rho(S)\le\tau |I|\quad(I\notin S).                      \qquad (18)
```

Take pivot labels in these blocks spanning the chosen $`z`$ rows there, forming a basis of their span $`Z`$. Supply the list of pivot labels and all local positive bits in the blocks containing them. Each such block need be sent only once. The other blocks in $`S`$ need not be specified. The mean description length is at most

```math
 (1+R)\lceil\log_2(G+1)\rceil+R/\tau .
```

As in (8), on the full available local space $`P_I`$ require $`z\in Z`$, cancel it with the supplied pivot pairs and retain the raw row. This gives a fixed space $`R_I`$ given the record, whether or not $`I`$ belongs to $`S`$. Write $`E_I`$ for the coefficient space of combinations of the chosen tied rows in $`I`$. On $`E_I`$ take two linear maps. The first returns the combination of $`z`$ rows modulo $`Z`$ and has rank $`\Delta_I=\rho(S\cup\{I\})-\rho(S)`$. The second gives the $`J`$ image of the actual combination of tied gap slopes in (6). Requiring the first map to vanish lowers the dimension of the second image by at most $`\Delta_I`$. This follows by rank-nullity or by extending a basis of the kernel.

On that kernel, correction changes the actual combination only by a combination of the actual pivot gap rows, because all rows use the same $`Y_u`$. The resulting raw rows belong to $`R_I`$ and vanish on $`W_u`$ by (4). Thus adjoining the $`J`$ images of the pivots to the corrected kernel images suffices to recover the restricted second images in every block. The original second images together span dimension $`d`$, so (9) holds with

```math
 e_u\le\rho(S)+\sum_I\Delta_I\le\rho_u+\tau G.                            \qquad (19)
```

The loss from the pivots is charged once across all blocks. We require no independence of different blocks after correction. [Balance.lean](Balance.lean) verifies (18) in `chooseBlocks` and the kernel dimension step in `kernelLoss`.

Apply (10) with the initial record and the additional description. The new terms on the right are $`O((1+R)L+R/\tau+\tau GL)`$. Choose $`\tau=\sqrt{R/(G L)}`$ for $`R\gt0`$ to obtain (17). For zero rank no pivot information or additional missing directions are needed.

## What this rules out

Take $`t,p,q`$ proportional to $`n`$. Let $`\delta\in(0,1)`$ be fixed. If

```math
 kG\le a\,n^{1-\delta},\qquad
 H(T)\le(\delta/2)a\log_2 n ,
```

then choosing $`b_*=\lceil n^{1-\delta} L^2\rceil`$ in (17) yields

```math
 G R=\Omega_\delta(D^2\log n).                                           \qquad (20)
```

Indeed the left side of (17) is $`(\delta-o(1))a\log_2 n`$ and $`kGL/b_*\le a/L`$. Either $`R=\Omega_\delta(a)`$ or $`\sqrt{RGL}=\Omega_\delta(aL)`$. In the first case use $`G=\Omega(aL)`$, since the full comparison record distinguishes all orders by (2) and its two-slot separation. Equivalently, if two orders had the same signs then the same continuation word from the second order would give the true scalar value at the first, including throughout its weight patch. The two endpoint gradients would have zero crossed difference there, contradicting (2) for different positions.

In particular at $`G=O(D\log D)`$, for any fixed $`\gamma\gt0`$ with $`\gamma\lt1`$ and $`k\le n^{1-\gamma}`$, use $`\delta=\gamma/2`$. Even after supplying $`(\gamma/4)a\log_2 n`$ bits in entropy, the **mean** rank on the tied rows must be $`\Omega_\gamma(D)`$. Since $`\rho_u\le d=O(D)`$, this is also a positive fraction of orders with rank of that size. The statement applies to every admissible description. Minimization over topological orders, pivots or redesigned graphs respects their indicated information budgets.

Another form, for $`H(T)=O(a)`$, is

```math
 G=\Omega\left(\min\left\{\frac{a q}{k L},\frac{a^2}{R L}\right\}\right),   \qquad (21)
```

with the second term omitted at $`R=0`$. If $`R G L\ge a^2`$ the second bound holds directly. Otherwise $`RL=O(a)`$ since $`G=\Omega(aL)`$, and the rounding argument for (15) applies to (17).

This adds a rank requirement on the interactions serving true tied equations. In (20) the product has an extra logarithm compared with the [earlier maximum cut product](../ordered-residuals/cuts.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`. The parameter is different and the size premise matters. A cut bound alone does not bound this simultaneous rank. The new price also handles long local blocks for which the word count in [the earlier arrangement test](../interval-entropy/boundary.md) can be vacuous. There is no general upper estimate on (16) small enough to give the unrestricted divergence.
