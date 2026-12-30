# Quantitative restriction by repeating cut labels

## A simultaneous estimate

Write $`E_N=\mathbb R^{\binom N2}`$ with the Euclidean edge basis, $`D=\binom N2`$. Split $N$ labels into $t$ nonempty groups. Give each physical label $v$ a sign $`s_v`$. For $`x\in E_t`$, let $`(Ux)_{vw}=s_vs_w x_{ij}`$ for labels in distinct groups $i,j$, and zero within groups. A cut consistent with these signed identifications has its distances on the large graph equal to a translation of $U$ applied to the small cut. The sign convention inside each group can be reversed. This only right-multiplies $U$ by an orthogonal diagonal matrix.

**Claim.** Let $`2\le h\le\sqrt N`$ be integral, $`t=\lfloor N/h\rfloor`$. Given $J\ge1$ real symmetric operators $`0\preceq M_j\preceq I`$ on $`E_N`$, there is one signed grouping with $h$ or $h+1$ labels per group such that for every $j$,

```math
\left\|U^* M_j U - h^2 \frac{\mathrm{tr}(M_j)}{D} I_{E_t}\right\|
\le C h^{3/2} \log^{3/2}(2NJ).                                    \qquad (1)
```

Here $C$ is absolute, star denotes transpose and the norm is spectral. In particular if every trace is at least $`\alpha D`$ and $`h\ge 4C^2\alpha^{-2}\log^3(2NJ)`$, then

```math
\|M_j^{1/2} Ux\|_2 \ge h\sqrt{\alpha/2}\,\|x\|_2
\quad \text{for all } x\in E_t \text{ and all } j .                 \qquad (2)
```

For a projector this tests the distance from its kernel, even for displacements *near* the kernel. Compare the [exact avoidance argument](../shallow-image/blocks.md) at `d1590b31f0558a074dacc464f062b0b431822a9e`. That argument can retain more labels at zero tolerance and uses rank. The assertion here controls the smallest singular value in the original distance units and permits arbitrary coupling between the edges. It is an author argument. The estimate is existential and gives no algorithm for finding an optimal face of a supplied polytope.

## Random panels and estimates used

Partition $ht$ labels into $h$ fixed panels of $t$ labels. In each panel $a$ put a random bijection from groups to labels and independent fair signs on those labels. Write $`P_a`$ for the resulting independent uniform signed permutation matrices on $`V=\mathbb R^t`$. Assign the fewer than $h$ remaining labels to distinct groups in any fixed way. Put $`\lambda=\log(2NJ)`$.

For one such random matrix $P$ we use $`\mathbb E P=0`$ and

```math
\mathbb E[(I\otimes P)^* Z (I\otimes P)]
  = (\mathrm{Tr}_2 Z/t)\otimes I_V .
```

The partial trace sums diagonal blocks on the indicated tensor leg, leaving all other legs in order. The signs delete off-diagonal entries on that leg and the permutation averages the diagonal. For positive $Z$ the result has norm at most $`\mathrm{tr}(Z)/t`$. The same identity works on any one leg and with $P$ transposed.

Use [Tropp, v7, Theorem 1.6](https://arxiv.org/pdf/1004.4389v7#page=5) for independent centered rectangular matrices $`X_i`$ with norms at most $R$ and both $`\sum_i\mathbb E X_i^*X_i`$ and $`\sum_i\mathbb E X_iX_i^*`$ of norm at most $v$. In every application dimensions are at most $`N^5`$. For any fixed $K$ the sum has norm at most

```math
C_K(\sqrt{v\lambda}+R\lambda)                                      \qquad (3)
```

except with probability $`(2NJ)^{-K}`$ or less, by direct substitution in the tail bound. This also applies conditionally with the same parameters. Below, high probability means that the failure probability can be made this small by enlarging the absolute constant for each fixed $K$. Polynomially many unions preserve that convention.

## Two rectangular estimates

All panel index sets below are disjoint unless explicitly shared. Each has at most $h$ elements. Tensor factors of $`V\otimes V`$ use their ordinary ordered-pair bases. The estimates apply to fixed matrices or conditionally to matrices independent of the permutations still used.

### One shared panel

Let $`B=(B_{bc})_{b\in B_0,c\in C_0}`$ be a block contraction with blocks on $`V\otimes V`$. We claim with high probability

```math
\left\|\sum_{b,c}(I\otimes P_b)^* B_{bc}(I\otimes P_c)\right\|
  \le C_K\sqrt h\,\lambda^{3/2}.                                    \qquad (4)
```

Expose the $`P_c`$ first. Put $`H_b=\sum_c B_{bc}(I\otimes P_c)`$. Then $`\sum_b H_b^* H_b\preceq hI`$, by applying the contraction to a stack of at most $h$ isometries. This controls one variance for the independent summands $`(I\otimes P_b)^*H_b`$, each of norm at most $`\sqrt h`$. The other conditional variance is $`T\otimes I`$ where

```math
T=t^{-1}\sum_b \mathrm{Tr}_2(H_b H_b^*) .
```

To bound it, define maps out of $V$ by stacking over $b$ and basis indices $r$,

```math
L_c x = \left(t^{-1/2} B_{bc}^*(x\otimes e_r)\right)_{b,r},
\qquad L=\sum_c (I\otimes P_c^*) L_c .
```

The displayed permutation acts on the last leg of each stack entry. Thus $`Lx=(t^{-1/2} H_b^*(x\otimes e_r))_{b,r}`$ and $`T=L^*L`$. The block rows of $B$ give $`\sum_c L_c^*L_c\preceq h I`$, by summing $`\sum_c B_{bc}B_{bc}^*\preceq I`$ over $b$ after normalized partial trace. Each summand of $L$ has norm at most $`\sqrt h`$. For its other variance use the block columns,

```math
\mathrm{tr}(L_c L_c^*) = t^{-1}\sum_b \|B_{bc}\|_F^2 \le t .
```

Averaging the last leg bounds each corresponding expected left square by $I$. By (3), $`\|L\|\le C_K\sqrt h\,\lambda`$ with high probability. Condition on these good $`P_c`$. Applying (3) to the sum over $b$ with $`v\le C'_K h\lambda^2`$ proves (4). This second variance is why simply using the norm of each of the two whole stacks would lose a power of $`\sqrt h`$.

### Four distinct panels

Suppose $`H_{ab}`$ act on $`V\otimes V`$, $`a\in A_0,b\in B_0`$, and $`\sum_{a,b} H_{ab}^*H_{ab}\preceq I`$. Then with high probability

```math
\left\|\sum_{a,b}(P_a\otimes P_b)^* H_{ab}\right\|
  \le C_K\sqrt h\,\lambda^{3/2}.                                    \qquad (5)
```

Expose the $`P_b`$ first. For $`G_a=\sum_b(I\otimes P_b)^*H_{ab}`$, Cauchy gives $`\sum_a G_a^*G_a\preceq hI`$. For the other variance of $`(P_a\otimes I)^* G_a`$ we need $`t^{-1}\sum_a\mathrm{Tr}_1(G_a G_a^*)=L^*L`$, this time with

```math
L_b x = \left(t^{-1/2} H_{ab}^*(e_r\otimes x)\right)_{a,r},
\qquad L=\sum_b L_b P_b .
```

Indeed $`Lx=(t^{-1/2} G_a^*(e_r\otimes x))_{a,r}`$. Averaging gives $`\sum_b\mathbb E P_b^* L_b^*L_b P_b\preceq I`$ since $`\sum_{a,b}\|H_{ab}\|_F^2\le t^2`$. For the other side, let $`w=(w_{ar})`$ be a stack with entries in $`V\otimes V`$. Taking $`e_r^*\otimes I`$ as coordinate projection and using Cauchy on at most $ht$ terms,

```math
\sum_b\|L_b^* w\|_2^2
\le h\sum_{a,r,b}\|H_{ab} w_{ar}\|_2^2
\le h\|w\|_2^2 .
```

Thus each $`L_b`$ has norm at most $`\sqrt h`$. As above, (3) gives $`\|L\|\le C_K\sqrt h\,\lambda`$ with high probability. Conditionally applying (3) to the remaining sum over $a$ gives (5).

## Assembly

Fix one $`M=M_j`$. Let $`S:E_t\longrightarrow V\otimes V`$ map the unit of edge $ij$ to $`(e_i\otimes e_j+e_j\otimes e_i)/\sqrt2`$. This is an isometry. On edges between panels $a,b$ the map $U$ is

```math
U_{ab}=\sqrt2(P_a\otimes P_b)S
```

in the order with $a$ first. Physical edge pairs are counted once, so in the stack $`U_0`$ we use $a\lt b$. Reversing their order in a calculation just permutes the corresponding coordinates of $M$. Zero-pad the stack on the other edges. Distinct logical edge units use disjoint supports. Each has $h(h-1)$ entries of absolute value one in $`U_0`$ and at most $`(h+1)^2`$ in $U$. Hence

```math
\|U_0\|\le h,\quad \|U-U_0\|\le\sqrt{3h+1},\quad
\|U^*MU-U_0^*MU_0\|=O(h^{3/2}).
```

Expand the latter compression $`U_0^*MU_0`$ by ordered pairs of panel pairs.

1. **Identical pairs.** By averaging both legs, the diagonal sum has expectation $`2t^{-2}\sum_{a\lt b}\mathrm{tr}(M_{ab,ab}) I_{E_t}`$. The number of omitted coordinates is at most $`ht^2/2+hN=O(ht^2)`$ since $`h\le t`$. Each diagonal entry is in $[0,1]$. Also $`2D/t^2=h^2+O(h)`$ using $`ht\le N\lt h(t+1)`$. Thus the expected scalar differs from $`h^2\mathrm{tr}(M)/D`$ by $O(h)$. Color the pairs into at most $2h$ matchings by greedy edge coloring. Within each matching the summands are independent, each of norm at most two. After centering, (3) with $`R=4,v=16h`$ and summation over matchings give total error $`O_K(h^{3/2}\lambda)`$ with high probability.

2. **One shared index.** Fix that panel $a$ and write the two blocks in orders $ab,ac$, with $`a,b,c`$ distinct. Independently color the other panels with two colors and take only $b$ of the first and $c$ of the second. For a fixed coloring the selected block matrix $`(M_{ab,ac})_{b,c}`$ is a contraction. Condition on $`P_a`$, or pull it out on the first tensor leg on both sides. Apply (4) between $`\sqrt2 S`$ and its transpose. The bound for this coloring is $`O_K(\sqrt h\,\lambda^{3/2})`$.

3. **Disjoint pairs.** Independently color panels with four colors and retain ordered panel pairs running from colors one to two on the left and three to four on the right. Orient them by those colors. Fix the coloring and expose permutations of the last two colors. Set

```math
H_{ab}=h^{-1}\sum_{c,d} M_{ab,cd}(P_c\otimes P_d) .
```

The stack before multiplication by the block contraction consists of at most $`h^2`$ isometries scaled by $1/h$. Thus (5) applies to the two remaining colors. Restoring $`2h`$ and compressing by $S$ gives $`O_K(h^{3/2}\lambda^{3/2})`$.

To remove the colors, each ordered term in step 2 has inclusion probability $1/4$. In step 3 this probability is $`4/4^4`$ since the pairs are internally unordered and either ordering is allowed. In either case the full matrix is the mean of the selected matrices over colors divided by this probability. For fixed permutations each selected matrix has norm at most $`2h^2`$ by the stack norms. For each fixed coloring we proved failure probability at most $`(2NJ)^{-K}`$. Thus except with probability $`(2NJ)^{-K/2}`$ over the permutations, the fraction of bad colorings is at most $`(2NJ)^{-K/2}`$ by Markov. Their contribution to the mean is negligible for large fixed $K$. This argument avoids a union over exponentially many colorings. Sum step 2 over the $h$ shared indices. A union over those indices, the matchings and the $J$ given operators leaves positive probability for (1).

**Limits.** Measuring a projection on an arbitrary high-rank subspace does not determine a large diameter in the projected face. Inequality (2) goes in the useful direction only after the actual displacements have been forced into the range of $U$. Independence of the panel matrices is used before the grouping is chosen. A measuring operator chosen after the grouping could project onto the orthogonal complement of its range and defeat (2).

## Finite check

Run `.research-cache/venv/bin/python -B -W error "$D/tensors.py"` with `D` the path to this ticket from the repository root, using NumPy 2.2.6. The script averages all signed permutations in the last step of (4) and (5) for 24 pairs of small random contractions, and checks all logical cuts for ten signed groupings. All passed. In the first draft of the check, extending the between-group translation formula by zeroing the within-group directions gave a spurious distance of one half there. The correct constant for **every** edge is $`(1-s_vs_w)/2`$, including within a group. The script checks that formula. These floating-point checks test indices and constants only. They do not certify a tail estimate.
