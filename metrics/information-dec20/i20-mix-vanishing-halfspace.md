# Response of a halfspace to disjoint parity tilts

MIX · i20-mix-vanishing · Lemma for the two-component test. Handwritten proof, no priority claim. Let $U$ be uniform on $n$ triples of signs and $`R_z/U=\prod_i(1+z\chi_i)`$ where $`\chi_i`$ is the parity sign on triple $i$. One may reverse any parity signs. Throughout $`|z|\le1/2`$ and $`nz^2\le B`$. Constants may depend on $B$.

For any affine halfspace indicator $f$, $`p=\mathbb E_U f`$,

```math
 \left|\frac{d}{dz}\mathbb E_{R_z}f\right|\le C_B p^{4/5}. \qquad (1)
```

Consequently for any nonnegative nondecreasing function $h$ of an affine form,

```math
 |\mathbb E_{R_b} h-\mathbb E_U h|\le C_B |b|\,\|h\|_{4/3,U}. \qquad (2)
```

Indeed integrate (1) over the level sets. The integral of $`\min(1,\|h\|_{4/3}^{4/3}/s^{4/3})^{4/5}`$ over $`s>0`$ is a constant times the norm.

This uses the matching of the tested triples. [Diakonikolas et al., Bounded Independence Fools Halfspaces](https://www.cs.columbia.edu/~rocco/Public/bifh-final.pdf) treat increasing orders of independence for small testing error. Our tilted input is in general only pairwise independent. We prove the needed relative estimate directly.

## Three coordinate lists

Absorb signs of the affine coefficients into the bits. Write the three positions as separate lists called legs, one bit per triple in each leg. The halfspace now has nonnegative weights and the tested $`\chi_i`$ may carry signs $`\sigma_i`$. Sort each leg separately by descending weight, remembering the original matching. Write $`D_i f=(f_{i=+}-f_{i=-})/2`$ for the discrete derivative in one bit. In this proof indices used for individual bits identify the leg as well. Let $`d_i=\mathbb E_U D_i f`$.

On each leg $`d_i`$ decreases with rank. In fact for larger weight at $i$ than at $j$ write

```math
 f=A+x_i P+x_j Q+x_i x_j H ,
```

where the four coefficients depend on the remaining bits only. Then $`P-Q=(f_{+,-}-f_{-,+})/2`$ lies in $`[0,1]`$ and has uniform mean $`d_i-d_j`$. Also $`|H|\le\min(P,Q)`$ by monotonicity. The argument includes equal weights.

At rank $r$,

```math
 d_r\le C p^{49/50}/\sqrt r .
```

Sum the first $r$ coefficients and test $f$ against the sum of the first $r$ signs using Hölder with exponent 50 on the sum. We use the analogous bound

```math
 \sum_i\mathbb E_{R_z}D_i f\le C_B\sqrt n\,p^{49/50}. \qquad (3)
```

Indeed the adjoint sign for $`D_i`$ under $`R_z`$ is $`x_i/(1+z\chi_{t(i)})`$, with $`t(i)`$ the triple of bit $i$. The sum of these multipliers has uniform 100th norm at most $`C\sqrt n`$ by bounded independent centered triple contributions. The density $`R_z/U`$ has bounded uniform norm of any fixed finite order by the product formula and $`nz^2\le B`$. Apply Hölder. More generally, for indices $`i,j,k`$ on separate legs, the adjoint for $`D_iD_jD_k`$ applied to the constant one is

```math
 x_i x_j x_k\prod_{t\in\{t(i),t(j),t(k)\}} (1+z\chi_t)^{-1}. \qquad (4)
```

Each **distinct** hit triple contributes only once, by uniform summation in the differentiated bits. In particular the desired derivative is the sum of $`\sigma_t\mathbb E_{R_z}D_iD_jD_k f`$ over original matching triples.

## Smoothing one leg at a time

At rank $r$ use the uniform average over the preceding $`K_r`$ ranks including $r$ itself, with $`K_r=\max(1,\lfloor r^\alpha/2\rfloor)`$. Use $`\alpha=2/5`$ for the first leg and $`11/20`$ for each other leg. Denote these row-stochastic matrices by $`S_1,S_2,S_3`$. They have bounded column sums because a contributing row is at comparable rank and there are $`O(K_r)`$ contributing rows there. In particular their Euclidean operator norms are bounded by Cauchy–Schwarz. Replace a derivative at each matching position by the corresponding average of derivatives, keeping $`\sigma_t`$ attached to the original matching row.

We bound the error in one replacement from bit $j$ to a preceding bit $i$ in the same leg. Use

```math
 D_i f-D_j f=P-Q+(x_j-x_i)H .
```

The other two derivatives, at bits on the other legs, act on $`P-Q`$ and $H$. In the last term, averaging $`x_i`$ or $`x_j`$ conditionally on all bits except that bit costs a factor $`|z|`$ because its conditional mean has modulus $`|z|`$. The expected absolute mixed derivative of $H$ is at most $`C\mathbb E_{R_z}|H|`$, by conditioning on the two differentiated bits, whose conditional atom floors are absolute. Since $`P\ge|H|`$ and $`D_i f=P+x_jH\ge0`$, conditional averaging gives $`\mathbb E_{R_z}|H|\le 2\mathbb E_{R_z}D_i f`$. Thus even after arbitrary averaging in the other two legs the total error from these last terms is bounded by $`C_B p^{49/50}`$, by the column sums, (3) and $`|z|\sqrt n\le\sqrt B`$.

For $`P-Q`$ the absolute error after the two other derivatives is at most $`C_B(d_i-d_j)^{49/50}`$ by the adjoint formula with two bits and Hölder. For the second and third legs we gain a further factor $`1/\sqrt{K_s}`$, where $s$ is the original first-leg rank in that matching row. To verify it, fix the derivative on the other remaining leg and average the first-leg derivative over $`K_s`$ positions. In the two-bit analogue of (4), apart from a common bounded multiplier, the varying terms are $`x_l/(1+z\chi_{t(l)})`$ on distinct triples, with at most one bounded exceptional term if both derivatives hit the same triple. These centered terms are independent under uniform and their average has 100th norm $`O(K_s^{-1/2})`$. Multiply by the density in 100th norm and use Hölder on $`P-Q`$.

Here are the sums explicitly. On a dyadic range $`N\le r\lt2N`$, put $`D_r=d_{r-K_r+1}-d_r`$ and $`A=Cp^{49/50}N^{-1/2}`$. Then $`0\le D_r\le A`$ and $`\sum_r D_r\le C N^\alpha A`$ by telescoping decreasing differences. For any distinct positive integer ranks $`s(r)`$ and $`\gamma=0`$ or $`1/5`$,

```math
 \sum_r s(r)^{-\gamma}D_r^{49/50}
 \le C A^{49/50}
 \begin{cases}
 N^{(2/5)(49/50)+1/50},&\gamma=0,\ \alpha=2/5,\\[0pt]
 N^{(11/20)(1-1/5)},&\gamma=1/5,\ \alpha=11/20 .
 \end{cases}
```

Use concavity for the first line. For the second, ranks at most $`N^\alpha`$ contribute at most $`C A^{49/50}N^{\alpha(1-\gamma)}`$. On the larger ranks Hölder gives the same bound from $`(\sum D_r)^{49/50}(\sum_{s\gt N^\alpha}s^{-50\gamma})^{1/50}`$. Both exponents are below $`49/100`$, so summing over dyadic ranges costs at most $`C_B p^{4/5}`$. This proves the replacement bounds.

## The final tensor

Apply the three averaging matrices to the signed diagonal tensor, in the sense of replacing each original unit vector by its row distribution. The resulting tensor has bounded Euclidean norm. Indeed first omit smoothing in the first leg, so the squared norm is exactly

```math
 \sum_{\text{matching rows}}\frac{1}{K_{r_2}K_{r_3}}\le C
```

by Cauchy–Schwarz and summability of $`r^{-11/10}`$. The first matrix has bounded operator norm.

For the adjoint of this tensor, multiply out the inverses in (4) as $`(1-z\chi_t)/(1-z^2)`$. The resulting sum has bounded degree under uniform, and terms have nonconstant local support except when all three bits hit a single original triple. To avoid accumulation of constants, use the following direct comparison. The uniform second norm of the nonconstant part is bounded by the coefficient tensor norm times a constant by bounded overlap of the expanded monomials. For two or three hit triples each local subset is nonempty and proper so multiplication by $`\chi_t`$ leaves it nonempty. The total constant term from the single-hit terms is bounded by $`C |z|\sqrt n`$ by Cauchy–Schwarz. Fixed-degree moment comparison thus bounds the uniform 100th norm, and Hölder with the density and $f$ proves (1).
