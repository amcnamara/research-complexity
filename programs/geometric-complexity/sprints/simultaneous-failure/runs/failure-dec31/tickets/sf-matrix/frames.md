# A finite family of signed blocks for the price test

The [lower bound](directions.md) needs a family fixed **before** choosing the spaces it must avoid. It also needs many small changes around one common moment matrix to be legal. Here are the two estimates. Both use the signed blocks of [MIX, Sections 1–3](https://github.com/amcnamara/research-complexity/blob/36987b035852e630a809f816eae37828f314491d/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix/sections.md). The changes are a simultaneous angular estimate and a whole ball of perturbations at one center.

Let $`N=n+1`$, $`D=\binom N2`$ and take an integer $k$ and a number $`0\lt\mu\le1`$ with

```math
 k\ge2048\log_2 D,\qquad n\ge C k^9/\mu^2,\qquad
 p=k+1,\quad l=2\lfloor N/(2p)\rfloor,\quad d=\binom{pl}2,\quad
 M=\lfloor 2^{k/64}\rfloor .
```

Here $C$ is a sufficiently large absolute constant. Retain the first $`pl`$ labels. On them use the $d$-dimensional space $E$ of symmetric zero-diagonal matrices with Frobenius inner product. Write $`X^\circ`$ for zeroing the diagonal. A frame $A$ has columns $`a_0,\ldots,a_k`$ supported on a partition into $p$ blocks of size $l$, with entries $`\pm1/\sqrt l`$ there. Set

```math
 T_A=\{Z\in E:A^\top ZA=0\},\qquad
 T_A^\perp=\{(AHA^\top)^\circ:H=H^\top\}.
```

## 1. Avoiding a list chosen later

There exists a list of at most $`O(Md^2\log(2d/\mu))`$ frames such that for **every** list of at most $M$ subspaces $`P_j\subset E`$ of dimension at most $`(1-\mu)d`$, one frame satisfies

```math
 \mathrm{dist}(x,P_j)\ge \tfrac12\sqrt\mu\,\|x\|_F
 \qquad(x\in T_A^\perp,\ \text{all }j).                                      \qquad (5)
```

Fix one such subspace and write $\Pi$ for projection onto its orthogonal complement. Randomly permute the retained labels into blocks and independently choose uniform signs at all labels. On symmetric $p$ by $p$ matrices use the diagonal units and the symmetrized off-diagonal units divided by $`\sqrt2`$. Let $`B_a`$ be their images under $`H\mapsto(AHA^\top)^\circ`$. In orthonormal edge coordinates on $E$, the supports $`I_a`$ are disjoint, each of size at most $`l^2`$. On its support $`B_a`$ has entries $`\gamma_a\sigma_i\sigma_j`$ on edges $`\{i,j\}`$, with $`\gamma_a=\sqrt2/l`$ within a block and $`1/l`$ across two blocks. The squared norms are respectively $`1-1/l`$ and one.

Consider $`G_{ab}=\langle B_a,\Pi B_b\rangle`$. Conditional on the partition the sign mean vanishes off diagonal and is $`\gamma_a^2\sum_{e\in I_a}\Pi_{ee}`$ on the diagonal. Its unconditional diagonal mean is at least $`(1-1/l)\mu`$. A transposition changes a diagonal conditional mean by at most $`16/l`$ since only edges at the swapped labels can enter or leave and $`0\le\Pi_{ee}\le1`$. Exposing the permutation successively gives martingale increments bounded by $`16/l`$, by coupling two possible next labels by a transposition. The bounded differences inequality gives a tail at deviation $`t=\mu/(16p^2)`$ of at most

```math
 2\exp(-t^2 l^2/(512pl)).
```

For the sign fluctuation, the product of edge signs on $e,f$ is the character indexed by their symmetric difference. A nonempty difference of size four comes from at most six ordered pairs. One of size two specifies the two unshared endpoints, leaving at most $`8l`$ choices of order and a shared endpoint among the at most four blocks involved. Orthogonality and Cauchy–Schwarz give conditional variance at most

```math
 8l\,\gamma_a^2\gamma_b^2 \sum_{e\in I_a,f\in I_b}\Pi_{ef}^2\le 32/l
```

since each projector row has squared norm at most one. The centered sign polynomial has degree at most four. Its $`L^{2k}`$ norm is at most $`(2k-1)^2\sqrt{32/l}`$. Indeed for even $q$ the binomial expansion yields
$`\mathbb E_\epsilon |a+\epsilon b|^q\le (a^2+(q-1)b^2)^{q/2}`$
for a fair sign, by comparing successive even coefficients. Taking the $`L^{q/2}`$ triangle inequality in the remaining variables and inducting bounds the squared $`L^q`$ norm by the sum of squared character coefficients weighted by $`(q-1)^{\text{degree}}`$.

The norm bound is at most $`t/4`$ by $`n\ge C k^9/\mu^2`$, so the probability of sign deviation above $t$ is at most $`4^{-2k}`$. The permutation exponent has order at least $`\mu^2 n/p^6`$. A union bound over at most $`p^4`$ entries makes the total failure probability at most $`2^{-k}`$. On success the operator deviation from the unconditional mean is at most $`2p^2t`$. Thus $`G\succeq(\mu/2)I`$. As the unprojected map has norm at most one, this gives distance at least $`\sqrt{\mu/2}\|x\|_F`$.

Use a net of the allowed projectors with operator error $`\sqrt\mu/8`$. Partition their entries in $`[-1,1]`$ into intervals of length at most $`\sqrt\mu/(8d)`$ and keep one actual projector per occupied box. The number is at most $`(1+16d/\sqrt\mu)^{d^2}`$, by Frobenius control. For a fixed list of $M$ net points a random frame works on all of them with probability at least $`1-M2^{-k}\ge1/2`$. Sample independently more than the binary logarithm of the number of lists, rounding up and adding one. Some sample handles every list by a union bound. Repetition handles shorter lists and the net error leaves (5).

## 2. A ball and hard columns at the same center

An attainable moment matrix is $`\mathbb E ss^\top`$ for a law on the signs of the retained labels. Restore omitted labels by independent fair signs. Flip the physical signs according to the frame so block entries of $A$ are positive. This is an isometry and all claims transport back.

Let $`S_0`$ be the moment matrix of independent uniform balanced blocks, meaning zero sign sum in each. Put $`u=1/(8p^2)`$. The center $`S_*`$ uses weight $u$ per block $j$ on the law with sign sum two there and all other blocks balanced, again independently uniform given the sums. Give remaining weight $`1-pu`$ to the balanced law. Put $`R_* = u/(1000\sqrt l)`$. We claim

```math
 S_*+Z\ \text{is attainable whenever}\quad Z\in T_A,\quad\|Z\|_F\le 2R_* .       \qquad (6)
```

Use the two moment facts from [MIX, Section 2](https://github.com/amcnamara/research-complexity/blob/36987b035852e630a809f816eae37828f314491d/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix/sections.md#2-two-elementary-facts-about-sign-distributions). Sign means of Euclidean norm at most $`1/9`$ are attainable with second moment identity. Also $`S_0+Y`$ is attainable on balanced words for every $`Y\in E`$ with $`YA=0`$ and $`\|Y\|_F\le1/40`$. For clarity, the first follows by an odd correction of absolute value at most one to the uniform density. The possible mean vectors have support $`\mathbb E|h\cdot s|\ge\|h\|/9`$ using the fourth-moment bound above and interpolation. For the second, on independent random perfect matchings within the blocks put $`s=L\xi`$ where $L$ has the matched pair differences as columns and $\xi$ gives fair signs. For $`H\in E`$ with $`HA=0`$, put $`K=(L^\top HL)^\circ`$. The matched-pair estimate [MIX (4)](https://github.com/amcnamara/research-complexity/blob/36987b035852e630a809f816eae37828f314491d/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix/sections.md) gives $`\mathbb E\|K\|_F^2\ge\|H\|_F^2`$ and $`\|K\|_F\le2\|H\|_F`$. The centered quadratic $`\xi^\top K\xi`$ has second moment $`2\|K\|_F^2`$, so its maximum is at least $`\sqrt2\|K\|_F/18`$ by interpolation and centering. Averaging over matchings gives support at least $`\sqrt2\|H\|_F/36`$ after subtracting $`S_0`$, sufficient by separation.

For (6) adjust each single-surplus law to change its mean by

```math
 h_j=\frac{\sqrt l}{2u}Za_j,\qquad A^\top h_j=0,\qquad\|h_j\|\le1/1000.
```

Pin two uniformly chosen positions of block $j$ to plus one, denoting their indicator by $a$. Use independent uniform matchings on all remaining positions within blocks, with sign vector $`a+L\xi`$. Before adjustment this gives the specified uniform law by symmetry. On the orthogonal complement of block constants $`J=\mathbb E LL^\top`$ has eigenvalues $`(l-2)/(l-1)`$ on block $j$ and $`l/(l-1)`$ on the others, by permutation symmetry, the trace and vanishing on constants. Conditionally give $\xi$ mean $`L^\top J^{-1}h_j`$ and second moment identity. This is allowed since $`\|L\|=\sqrt2`$ and $`\|J^{-1}\|\le2`$ there. The unconditional mean change is $`h_j`$. The second moment change $`\Delta_j`$ is the expectation of $`ab^\top+ba^\top`$ with $`b=LL^\top J^{-1}h_j`$, so $`\|\Delta_j\|_F\le12\|h_j\|`$. The deterministic block sums imply $`\Delta_j A=(2/\sqrt l)h_j e_j^\top`$.

Hence $`Y=(Z-u\sum_j\Delta_j)/(1-pu)`$ has zero diagonal and $`YA=0`$. Its norm is at most $`(2R_*+12pu/1000)/(1-pu)\lt1/40`$. Change the balanced law to realize $`S_0+Y`$. This proves (6).

For each $`B\subseteq[k]`$ let $`L_B`$ denote the moment matrix of the law with surplus two on the blocks indicated by $`v_B=(1,\mathbf1_B)`$, all others balanced. Set $`S_B=S_*+(L_B-S_0)/4`$, which replaces a quarter of balanced mass. Within a block of total $t$ the off-diagonal entries are $`(t^2-l)/(l(l-1))`$ and across two blocks of totals $`t,t'`$ they are $`tt'/l^2`$. Thus $`\|S_B-S_*\|_F\le 2p/l`$. For every nonempty $`J\subseteq[k]`$, use the affine price with score $`-((1,-\mathbf1_J)^\top A^\top s)^2`$. Its maximum is zero on all words together, attained by balanced words. The slack on $`S_B`$ is

```math
 \frac{(1-\lvert J\cap B\rvert)^2+4u(1+\lvert J\rvert)}{l}.                 \qquad (7)
```

Indeed only single-surplus blocks in $`\{0\}\cup J`$ contribute at the center, and the replaced mass gives the square. The shift after multiplication by $l$ is at most $`1/(2p)`$.
