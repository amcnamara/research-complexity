# A hard section in every sufficiently large direction space

MIX · [Decision](../../../../SPRINT.md) · [Recourse](../../../../../../OBLIGATIONS.md) · Author proof, independent review and priority open.

One can keep a large shifted unique-disjointness table while fixing nearly all linear measurements of the target. The measurements may be chosen after both lifts. The level set is chosen after the measurements. The proof uses a small amount of variance in the selector and data readings to correct moments **exactly** by convex mixtures. This lets it handle a dense, real measurement matrix.

## Statement

Let $`C_n`$ be the convex hull of the singles and unordered products of binary words, $N=n+1$, $D=\binom N2$. There is an absolute constant $C$ with the following property. Let $k\ge 1$, $p=k+1$ and fix **any** linear subspace $V$ in the output space with

```math
                         d=\dim V\ge C N p^7.                         \qquad (1)
```

There is a point $`c_{\star}`$ of $`C_n`$, and there are points $`c_B`$ of $`C_n\cap(c_{\star}+V)`$ for **all** $B\subseteq[k]$. Each is a single convex mixture of word images. There are affine scores $`w_A`$ for every nonempty $A\subseteq[k]$, with maximum zero on the whole $`C_n`$ and a common positive scale $\lambda$, satisfying

```math
 -w_A(c_B)=\lambda\big((1-|A\cap B|)^2+\delta_A\big),
 \qquad -w_A(c_{\star})=\lambda\delta_A,\qquad
 \delta_A=\frac{1+|A|}{2p^2}\le \frac1{2p}.                          \qquad (2)
```

The constant part of a score cancels from support differences. There is also a single point $`c^0`$ attaining zero on every row, possibly outside the section.

In particular **one translate of every such direction space** cuts out a polytope of extension complexity at least $`2^{k/16}-1`$. Indeed its support on each row is between $`-\lambda\delta_A`$ and zero, using a single-hit column. Its attained slacks divided by $\lambda$ have shifts in $`[0,\delta_A]`$. Apply [the one-group implication](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at `b68593cc3391d01059190648b0045c729fdae37e` with $\rho=2$. Equivalently, one additional nonnegative term fills out each row shift to one and supplies the missing empty row. [Braun and Pokutta, Theorem 4.4, revision 5, 23 June 2016](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) then applies. This is the only non-elementary lower bound used here.

For $d$ a fixed positive fraction of $D$, take $k$ of order $`n^{1/7}`$. For the cubic decision take $`k=\lceil24\log_2 D\rceil`$. Even after fixing a linear map with kernel of dimension only $`C N p^7`$, the section then costs at least $`D^{3/2}-1`$. [What this forces on both terms](recourse.md) uses the very same columns. The section bound alone does not price a virtual formulation.

## 1. Measuring a subspace by block sums

Use free signs $`s_0,\ldots,s_n`$ and their matrix $`ss^\top`$. The correspondence $`x_i=(1-s_0s_i)/2`$ gives $`s_i s_j=1-2x_i-2x_j+4x_ix_j`$ for distinct nonzero labels. This is an affine isomorphism on moments, with diagonal fixed at one. Transport $V$ by its linear part to the symmetric zero-diagonal matrices. Use Frobenius norms and inner products throughout.

Set $r=2\lfloor N/(2p)\rfloor$, retaining $pr$ labels. Restrict the directions to those supported entirely on them. At most $2pN$ coordinates are lost. Call the new space $`V_0`$, its orthogonal projection $\Pi$, and put

```math
              \mu=\frac{\dim V_0}{\binom{pr}{2}}.
```

By increasing $C$ in (1) we can require $r\ge 6$ and $`\mu r\ge C' p^6`$ for any fixed absolute $C'$ used below. Indeed $`\dim V_0\ge d/2`$ and $r\ge N/(2p)$.

**Compression claim.** There are $p$ disjoint signed blocks, with corresponding $pr$ by $p$ matrix $U$ having one column per block, supported on its $r$ labels with entries $\pm1/\sqrt r$. For every symmetric $p$ by $p$ matrix $H$ there is $`M\in V_0`$ such that

```math
              U^\top M U=H,\qquad \|M\|_F\le 2\|H\|_F/\sqrt\mu.        \qquad (3)
```

For a proof use a uniformly random ordered partition and independent fair signs. On symmetric matrices use diagonal units and symmetrized off-diagonal units divided by $\sqrt 2$ as orthonormal basis. For a basis member $`H_a`$ of the small space, the off-diagonal coordinates of $`UH_aU^\top`$ on unordered edges are
$`\alpha_a \sigma_i\sigma_j`$ on a set $`I_a`$. Here $`\sigma_i`$ are the assigned signs. For a within-block set $`\alpha_a=\sqrt 2/r`$, for a cross-block set $`\alpha_a=1/r`$. These sets are disjoint and $`\alpha_a^2|I_a|`$ is respectively $1-1/r$ or one. Diagonals are killed by $\Pi$.

Write $G$ for the Gram matrix of $`\Pi(UH_aU^\top)`$. Conditional on the partition its mean is diagonal, with entries $`\alpha_a^2\sum_{e\in I_a}\Pi_{ee}`$. The unconditional means lie between $(1-1/r)\mu$ and $\mu$. We show that each entry has variance $O(\mu/r)$ with absolute constants.

* For fixed blocks, a nonconstant term in $`G_{ab}`$ comes from distinct edges $e,f$ and has coefficient $`\alpha_a\alpha_b\Pi_{ef}`$ times a product of signs indexed by the symmetric difference of the edges. Distinct sign products are orthogonal. For four indices there are at most six ordered pairs. For two indices there is one extra shared endpoint, with at most $2r$ choices in the blocks of $`I_a`$ and two orders. By Cauchy–Schwarz, the conditional variance is at most
```math
 O(r)\alpha_a^2\alpha_b^2\sum_{e\in I_a,f\in I_b}\Pi_{ef}^2
 \ \le\ O(r^{-3})\sum_{e\in I_a}\Pi_{ee}.
```
The expectation of this bound is $O(\mu/r)$, since $`\Pi^2=\Pi`$ and each edge position has uniform image.
* For the conditional mean consider a within-block or cross-block average of the values $`\Pi_{ee}\in[0,1]`$. An $O(1/r)$ fraction of ordered pairs of positions overlap in at least one endpoint. Their expected product is at most $\mu$. For disjoint positions the expected product is at most $`\mu^2/(1-O(1/(pr)))`$, by conditioning two independent uniform edges on being disjoint and using nonnegativity. Subtracting the squared mean gives the required variance bound.

Thus $`\mathbb E\|G-\mathbb EG\|_F^2=O(p^4\mu/r)`$. For sufficiently large $C'$ some choice has deviation at most $\mu/4$, hence $G\succeq(\mu/2)I$. This is the Gram matrix of the adjoint of $`M\mapsto U^\top M U`$ on $`V_0`$. Applying that adjoint to $`G^{-1}H`$ in basis coordinates proves (3). Fix the choice. Flip the physical signs by the assigned signs for the rest of the proof, transporting $`V_0`$ as well. Each column $`u_j`$ of $U$ now has all positive entries on its block. The omitted labels will be independent fair signs.

## 2. Two elementary facts about sign distributions

Write $`M^\circ`$ for $M$ with diagonal set to zero. We need perturbations that are genuine probability distributions.

For independent fair signs $\xi$ and a multilinear polynomial $`f=\sum_S a_S\xi_S`$ of degree at most two,
$`\|f\|_4^2\le \sum_S 3^{|S|}a_S^2\le9\|f\|_2^2`$.
Indeed write $`f=g+\xi_i h`$. Averaging the fourth power over that sign gives $`g^4+6g^2h^2+h^4`$. Cauchy–Schwarz gives $`\|f\|_4^2\le\|g\|_4^2+3\|h\|_4^2`$, so induction proves the first inequality. Interpolation gives $`\mathbb E|f|\ge\|f\|_2/9`$.

**Biased means without changing pair moments.** For any vector $\beta$ of Euclidean norm at most $1/9$ there is a law of $\xi$ with mean $\beta$ and second moment $I$. In fact the vectors $\mathbb E[g(\xi)\xi]$ under the fair law, with $g$ odd and $`|g|\le1`$, form a compact convex set with support $`\mathbb E|a^\top \xi|\ge\|a\|_2/9`$ at $a$. It contains that ball by separation. Use density $1+g$ under the fair law. All even moments are unchanged.

**Balanced second moments.** Let $`S_0`$ be the second moment of independent uniform sign blocks, each with sum zero. For every symmetric $Z$ with zero diagonal, $ZU=0$ and $`\|Z\|_F\le1/40`$, the matrix $`S_0+Z`$ is the second moment of a distribution on exactly balanced words.

To see this, generate the uniform balanced law by independent uniform perfect matchings within blocks, then independent orientations of the pairs. Conditional on a matching write $s=L\xi$, with columns of $L$ the differences of the two unit vectors in the matched pairs. Use any fixed order within each pair. For each symmetric $H$ with zero diagonal and $HU=0$,

```math
     \mathbb E_L \|(L^\top H L)^\circ\|_F^2\ge\|H\|_F^2,
     \qquad \|(L^\top H L)^\circ\|_F\le 2\|H\|_F.                     \qquad (4)
```

The upper estimate uses $`L^\top L=2I`$. For different blocks the expected squared norm of the transformed rectangle is $`(r/(r-1))^2`$ times its initial squared norm. Indeed $`\mathbb E LL^\top`$ in each block is $r/(r-1)$ times projection off constants, and the matchings are independent.

Within one block write $J$ for the diagonal block of $H$. For a matched pair $i,j$ put $`v=J(e_i-e_j)`$. Its entries on the other $r-2$ positions sum to zero, since $J$ kills constants and $`v_i=-J_{ij}`$, $`v_j=J_{ij}`$. Conditional on this pair, the expected sum of squared differences on the other pairs is at least $`\|v\|_2^2-2J_{ij}^2`$, by the same matching average on $r-2$ positions. Summing over the initial pair and averaging gives at least
$`\frac{r}{r-1}\|J\|_F^2-\frac{1}{r-1}\|J\|_F^2=\|J\|_F^2`$,
since each unordered pair occurs with probability $1/(r-1)$. This proves (4).

Let $`K=(L^\top H L)^\circ`$. The conditional centered quadratic $`\xi^\top K\xi`$ has mean zero and second moment $`2\|K\|_F^2`$. Its maximum is at least half its mean absolute value by centering, hence at least $`\sqrt 2\|K\|_F/18`$. By (4) the mean of $`\|K\|_F`$ is at least $`\|H\|_F/2`$. Averaging the conditional maxima, the uncentered constant term averages to $`\langle H,S_0\rangle`$, so
```math
   \max_{s\ {\rm balanced}}\langle H, ss^\top-S_0\rangle
       \ge \frac{\sqrt 2}{36}\|H\|_F .
```
All these differences lie in the space of symmetric zero-diagonal matrices annihilating $U$. Separation in this space proves the claim with radius $1/40$.

## 3. Realizing all the requested moments

Use $j=0,\ldots,k$ for the blocks. A block of **surplus two** has total sign sum two. Use the uniform law at each specified sum, independently between blocks for now. Put
```math
         u=\frac{1}{8p^2},\qquad \lambda=\frac1r,\qquad
         v_B=(1,\mathbf1_B)^\top.
```
Define $`c_{\star}`$ by giving weight $u$ to each law with just block $j$ of surplus two and all other blocks balanced, and the remaining weight to the balanced law. Denote its moment matrix on the retained labels by $`S_{\star}`$. Thus $`U^\top S_{\star}U=4uI/r`$. Let $`c^0`$ come from $`S_0`$.

By (3) take $`M_B\in V_0`$ compressing to $`v_Bv_B^\top`$ with norm at most $2p/\sqrt\mu$. The desired matrix is

```math
                         S_B=S_{\star}+\lambda M_B.                        \qquad (5)
```

First replace weight $1/4$ of the balanced component by the law with surplus two on the support of $`v_B`$ and all other blocks balanced. Call the resulting matrix $`T_B`$. Its compression is exactly that of (5). The difference from $`S_{\star}`$ has norm $O(p/r)$. In fact within a block of total $t$, each distinct pair has expectation $`(t^2-r)/(r(r-1))`$, and between blocks of totals $t,t'$ each entry is $`tt'/r^2`$. Thus
```math
 E=S_B-T_B,\qquad U^\top E U=0,\qquad
 \mathop{\mathrm{diag}} E=0,\qquad \|E\|_F=O\left(\frac{p}{r\sqrt\mu}\right).
```

**Adjust moments between block sums and individual signs.** In the component of weight $u$ with only block $j$ of surplus two we want to change the mean by
```math
 h_j=\frac{\sqrt r}{2u} E u_j,\qquad
 U^\top h_j=0,\qquad
 \|h_j\|_2=O\left(\frac{p^3}{\sqrt{\mu r}}\right).                   \qquad (6)
```

Choose two uniform positions of block $j$ to pin to $+1$, with indicator $a$. Pair all other positions within blocks as in Section 2. The starting uniform law is $s=a+L\xi$ by permutation invariance. On the space perpendicular to the block constants, $`J=\mathbb E LL^\top`$ acts as $(r-2)/(r-1)$ on block $j$ and $r/(r-1)$ on the others, by symmetry and trace. Invert it there. At each choice of pins and pairs, give $\xi$ mean $`L^\top J^{-1}h_j`$ and second moment $I$. This is allowed by Section 2 as $`\|L\|\le\sqrt2`$, $`\|J^{-1}\|\le2`$ there and $C'$ is sufficiently large in (6). The unconditional mean change is exactly $`h_j`$. The second moment change $`\Delta_j`$ is the average of
```math
                 a(LL^\top J^{-1}h_j)^\top+(LL^\top J^{-1}h_j)a^\top.
```
Hence $`\|\Delta_j\|_F=O(\|h_j\|_2)`$. The totals are deterministic in this component, so $`\Delta_j U=(2/\sqrt r)h_j e_j^\top`$. Consequently $`Z=E-u\sum_j\Delta_j`$ annihilates $U$. It has zero diagonal, and
```math
       \|Z\|_F=O\left(\frac{p}{r\sqrt\mu}
                      +pu\,\frac{p^3}{\sqrt{\mu r}}\right).
```
The remaining balanced component has weight $w=3/4-pu\ge1/2$. Taking $C'$ sufficiently large makes $`\|Z/w\|_F\le1/40`$. Section 2 now permits the exact change $Z/w$ in this component. This proves (5) with a genuine distribution for each $B$. The distribution is fixed for all prices. Extending by independent omitted signs and undoing the sign flips gives (5) in the original coordinates with changes in $V$.

For $`a_A=(1,-\mathbf1_A)^\top`$ the score on signs is $`w_A=-(a_A^\top U^\top s)^2`$, an affine score on the moment matrix. It is everywhere nonpositive and all balanced words tie at zero. Evaluating (5) gives (2). In particular the signal is exact despite arbitrary corrections outside the block sums. This completes the proof.
