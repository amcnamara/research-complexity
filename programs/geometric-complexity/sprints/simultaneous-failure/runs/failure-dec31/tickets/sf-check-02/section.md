# Checking the section in an arbitrary direction space

**The claimed section exists.** Here is my check of [the pinned section argument](https://github.com/amcnamara/research-complexity/blob/32031b539b642659cafae8f62733140832c07f40/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix/sections.md), including explicit bounds for the choices of constants. I use $`C=2^{29}`$ throughout. This value is only a witness for the existential quantifier. The same value will work on a smaller set of labels in the probability test.

Write $`N=n+1`$, $`p=k+1\ge2`$, $`d=\dim V`$. Identify $`C_n`$ with second moments of sign vectors on $N$ labels. The diagonal is one, $`s_0s_i=1-2x_i`$ and $`s_i s_j=1-2x_i-2x_j+4x_ix_j`$ for distinct positive labels. This is invertible affine on the off-diagonal coordinates. The direction space is transported by the linear part. Work with symmetric matrices in the Frobenius inner product.

## 1. Recovering all block readings at once

Assume $`d\ge CNp^7`$. Since $`d\le\binom N2`$ we have $`N\ge2Cp^7+1`$. Take $`r=2\lfloor N/(2p)\rfloor`$, $`m=pr`$. Intersect the direction space with matrices supported on these $m$ labels. At most $`2pN`$ edge coordinates were removed, so the remaining dimension $`d_0`$ is at least $`d/2`$. With $`\Pi`$ the orthogonal projection onto this space, put $`\mu=d_0/\binom m2`$. In particular

```math
r\ge N/(2p),\qquad r\ge6,\qquad
\mu\ge d/N^2,\qquad g=\sqrt{\mu r}\ge 2^{14}p^3 .
```

For a uniform ordered partition into $p$ blocks, let $U$ have one unit column per block with independent fair signs on that block and absolute entries $`1/\sqrt r`$. Use the diagonal and symmetric off-diagonal orthonormal basis $`H_a`$ of the small symmetric matrices. On unordered edge coordinates of the **same orthonormal convention**, $`UH_aU^\top`$ has coefficients $`\alpha_a\sigma_i\sigma_j`$ on a set $`I_a`$. The sets are disjoint. Within a block $`\alpha_a=\sqrt2/r`$ and between blocks $`\alpha_a=1/r`$. The projection kills all diagonal entries.

Let $G$ be the Gram matrix of the projected images. The sign average is diagonal with entries $`\alpha_a^2\sum_{e\in I_a}\Pi_{ee}`$. Averaging over the partition gives either $`(1-1/r)\mu`$ or $`\mu`$. I bounded the variance entry by entry to check uniformity over dense as well as coordinate subspaces.

* **Signs.** For $`G_{ab}`$ the nonconstant monomials come from distinct edges. A given four-label monomial has at most six ordered decompositions. A two-label monomial has at most $`4r`$ since the shared label lies in the at most two blocks of the first edge and the unshared endpoints have two orders. By orthogonality, Cauchy–Schwarz within each monomial and $`\Pi^2=\Pi`$, the conditional variance is at most
```math
4r\alpha_a^2\alpha_b^2\sum_{e\in I_a,f\in I_b}\Pi_{ef}^2
\le \frac{16}{r^3}\sum_{e\in I_a}\Pi_{ee}.
```
Its expectation is at most $`16\mu/r`$.
* **Partition.** The diagonal conditional means are averages of $`\Pi_{ee}\in[0,1]`$ times factors at most one. Among two independent positions in a block edge set the overlap probability is at most $`4/r`$, including repeats. On overlaps the expected product is at most $`\mu`$. The disjoint positions sample a uniform ordered pair of disjoint edges. Independent ambient edges overlap with probability $`\beta\le4/m\le1/3`$, so conditioning on disjointness gives expected product at most $`\mu^2/(1-\beta)`$. The variance is therefore bounded by $`4\mu/r+6\mu^2/m\le7\mu/r`$.

There are at most $`p^4`$ entries. Consequently $`\mathbb E\|G-\mathbb E G\|_F^2\le23p^4\mu/r\le\mu^2/16`$. Choose a realization with deviation at most $`\mu/4`$. Since $`1-1/r-1/4\ge1/2`$, the compression $`M\mapsto U^\top M U`$ on the retained space has adjoint Gram matrix $`G\succeq(\mu/2)I`$. For any symmetric $H$, the adjoint applied to $`G^{-1}H`$ gives a preimage of squared norm $`\langle H,G^{-1}H\rangle\le2\|H\|_F^2/\mu`$. The partition and signs work simultaneously for all $H$. Absorb those signs into the physical coordinates and the space.

**Adverse subspaces.** For a test with $m=N$, take only edges across an equal bipartition. With half of each block on either side, the within-block contribution is $`(2/r^2)(r/2)^2=1/2`$, and the between-block contribution is $`2(r/2)^2/r^2=1/2`$. Off-diagonal Gram entries vanish. A change of projection of operator norm less than $`1/4`$ reduces the least eigenvalue by at most $`1/4`$, since $`H\mapsto UH U^\top`$ is isometric. This includes generic tilts containing no difference of distinct word images, since there are finitely many such nonzero differences and each containment is a proper closed condition with empty interior. The full argument uses mixtures throughout.

## 2. An independent check of the balanced moment radius

Write $`S_0`$ for the moment matrix of uniform independent blocks conditioned to have sum zero in each block. Take any symmetric zero-diagonal $H$ with $`HU=0`$. For each block choose an independent uniform matching, with column differences of unit vectors forming $L$. Independent fair orientations $`\xi`$ give $`s=L\xi`$, uniform by permutation symmetry. Set $`K=(L^\top H L)^\circ`$, with the diagonal removed.

I recomputed the energy in one diagonal block $J$ by subtracting the variance of the conditional mean. Let $`a_e=J_{ij}`$ for $`e=\{i,j\}`$ and $`A=\sum_e a_e^2=\|J\|_F^2/2`$. For ordered edge pairs the sums of $`a_ea_f`$ are $A$ on equal edges, $`-2A`$ on distinct intersecting edges by the zero row sums, and $A$ on disjoint edges since $`\sum_e a_e=0`$.

At two and four distinct labels the mean sign products are $`-1/(r-1)`$ and $`3/((r-1)(r-3))`$, respectively. Multiply the zero block sum by one or three distinct signs and average to get these values. Write $`Y=s^\top Js`$ in this block. Given its matching $L$, the conditional mean is $`-2\sum_{e\ {\rm matched}} a_e`$. A fixed edge is matched with probability $`1/(r-1)`$ and two disjoint edges with probability $`1/((r-1)(r-3))`$. Therefore

```math
\begin{aligned}
\mathbb E Y^2
 &=4A\left(1+\frac{2}{r-1}+\frac{3}{(r-1)(r-3)}\right),\\[0pt]
\mathbb E[(\mathbb E[Y\mid L])^2]
 &=4A\left(\frac1{r-1}+\frac1{(r-1)(r-3)}\right).
\end{aligned}
```

Their difference is $`2(r-2)\|J\|_F^2/(r-3)`$. Conditional variance over independent orientations is twice the squared norm of the corresponding block of $K$. This verifies the full multiplier $`(r-2)/(r-3)`$.

[Matching.lean](Matching.lean) checks the numerator a different way by summing $`(J_{ik}-J_{jk}-J_{il}+J_{jl})^2`$ over ordered distinct endpoints. The result is $`4(r-1)(r-2)\|J\|_F^2`$. Every ordered pair of matched edges has four orientations, and its inclusion probability supplies the divisor $`(r-1)(r-3)`$. This again gives the multiplier above.

For cross blocks, $`\mathbb E LL^\top`$ acts by $`r/(r-1)`$ off the constants in each block, so independence gives the squared multiplier $`(r/(r-1))^2`$ on the rectangular contribution. Hence $`\mathbb E\|K\|_F^2\ge\|H\|_F^2`$. Since $`L^\top L=2I`$, we also have $`\|K\|_F\le2\|H\|_F`$ and thus $`\mathbb E\|K\|_F\ge\|H\|_F/2`$, including the trivial zero case.

For degree at most two on fair signs, $`\|f\|_4^2\le9\|f\|_2^2`$. Indeed splitting off one sign in $`f=a+\xi_i b`$ gives a fourth moment of $`\mathbb E(a^4+6a^2b^2+b^4)`$. Cauchy–Schwarz bounds its square root by $`\|a\|_4^2+3\|b\|_4^2`$, giving $`\|f\|_4^2\le 3^d\|f\|_2^2`$ for degree at most $d$ by induction on the variables, since the degree bound for $b$ drops by one. Interpolation gives $`\|f\|_1\ge\|f\|_2/9`$. Apply this to the conditional centered quadratic $`\xi^\top K\xi`$, whose second moment is $`2\|K\|_F^2`$. Its maximum is at least half the mean absolute value. Adding back the conditional means and averaging gives

```math
\max_{s\ {\rm balanced}}\langle H,ss^\top-S_0\rangle
\ge \frac{\sqrt2}{36}\|H\|_F .
```

The centered matrices lie in the symmetric zero-diagonal space annihilating $U$. Separation **within that space** proves realizability of $`S_0+Z`$ for every $Z$ there of norm at most $`1/40`$. This step supplies a convex law on sign words, a stronger requirement than positive semidefiniteness.

## 3. Feasibility with one scale

In the flipped coordinates let $`u_j`$ be the now positive unit block indicators, $`0\le j\le k`$. Start from $`S_\star`$, assigning weight $`u=1/(8p^2)`$ to each of the $p$ laws with total two in block $j$ and zero elsewhere, and the remaining weight to $`S_0`$. Conditional on totals use independent uniform blocks. Thus $`U^\top S_\star U=4u I/r`$. Write $`v_B=(1,\mathbf1_B)^\top`$. Section 1 gives $`M_B`$ in the retained space compressing to $`v_B v_B^\top`$ with $`\|M_B\|_F\le 2p/\sqrt\mu`$. Check that $`S_B=S_\star+M_B/r`$ is a sign moment.

Move mass $`1/4`$ from the balanced law to the law with totals $`2v_B`$. Call this moment $`T_B`$. Its compression agrees exactly with the target. If $q$ blocks have changed totals, distinct pairs within each such block change by $`1/[r(r-1)]`$ and pairs between two changed blocks by $`1/r^2`$, including the weight. These follow by squaring the block total and multiplying means across blocks. Thus

```math
\|T_B-S_\star\|_F^2=\frac{q}{r(r-1)}+\frac{q(q-1)}{r^2}\le\frac{2p^2}{r^2}.
```

The residual $`E=S_B-T_B`$ has zero diagonal, $`U^\top E U=0`$ and $`\|E\|_F\le4p/(r\sqrt\mu)`$. To correct the block readings of each individual sign, the component of weight $u$ assigned to block $j$ needs mean change

```math
h_j=\frac{\sqrt r}{2u} E u_j,\qquad
U^\top h_j=0,\qquad
\|h_j\|_2\le 16p^3/g\le1/1024 .
```

Pin two uniformly chosen signs in block $j$ to one, with indicator $a$, and pair the other positions within blocks as before. Fair orientations give the initial component $`s=a+L\xi`$ by symmetry. On the complement of block constants, $`J=\mathbb E LL^\top`$ acts by $`(r-2)/(r-1)`$ on block $j$ and $`r/(r-1)`$ elsewhere by symmetry and trace. Given pins and pairs, the desired orientation mean $`\beta=L^\top J^{-1} h_j`$ has norm at most $`2\sqrt2/1024\lt 1/9`$.

To see feasibility with $`\mathbb E\xi\xi^\top=I`$, use densities one plus any odd function of absolute value at most one on fair orientations. The possible means form a compact convex set with support in direction $b$ given by $`\mathbb E|b^\top\xi|\ge\|b\|_2/9`$ by Section 2. This includes the desired ball, and all even moments remain unchanged.

The mean correction after averaging pins and pairs is $`\mathbb E L\beta=h_j`$. Only the cross terms of $a$ and $`L\beta`$ contribute to the second moment change $`\Delta_j`$, so its Frobenius norm is at most $`8\sqrt2\|h_j\|_2\le12/1024`$. Fixed totals imply $`\Delta_j U=2h_j e_j^\top/\sqrt r`$. Thus $`Z=E-u\sum_j\Delta_j`$ has zero diagonal and $`ZU=0`$. The balanced mass left is $`w=3/4-pu\ge1/2`$ and

```math
\|Z/w\|_F\le 2\left(4p/g+12pu/1024\right)\lt 1/40 .
```

Section 2 allows exactly $`S_0+Z/w`$ in that component. This proves feasibility for every $B$ with the same initial point. Undo the sign flips and take independent fair signs on omitted labels. Every pair involving an omitted label has unchanged mean zero, even if label zero is omitted. The inverse affine map therefore gives $`c_B-c_\star\in V`$.

For $`\varnothing\ne A\subseteq[k]`$ let $`a_A=(1,-\mathbf1_A)^\top`$. On words in flipped coordinates take $`w_A=-(a_A^\top U^\top s)^2`$. These scores are affine on moments, with a simultaneous global maximum of zero on any balanced word. Each loss is bounded by $`p^2 r`$ since every block reading is bounded by $`\sqrt r`$. Evaluating the compressions with $`\lambda=1/r`$ gives

```math
-w_A(c_\star)=\frac{4u(1+|A|)}r=\lambda\delta_A,\qquad
-w_A(c_B)=\lambda\left((1-|A\cap B|)^2+\delta_A\right),\qquad
\delta_A=\frac{1+|A|}{2p^2}\le\frac1{2p}.
```

## 4. Charging the inequalities of this section

Let $`h_A`$ be the maximum score in the section. The point $`c_\star`$ and the global bound give $`-\lambda\delta_A\le h_A\le0`$. The normalized **attained** slack at $`c_B`$ has the squared-intersection term above and shift $`\eta_A=\delta_A+h_A/\lambda\in[0,\delta_A]`$. No simultaneous zero in the section is required.

Here and for translated slacks I use ordinary real finite-dimensional LP strong duality. For an affine objective on a lift $`Fy\le g,\ Hy=z`$, omit its constant term. If the linear part is $l$ and the optimum is finite and attained, there are $`d\ge0`$ and unrestricted $v$ with $`l=F^\top d+H^\top v`$ and optimum $`g^\top d+z^\top v`$. The slack at **any** feasible $y$ is then $`d^\top(g-Fy)`$. An affine output causes no change to this identity after pulling the score back. An attained output optimum has a preimage, even with unbounded fibers. The same fixed preimage per column works for every row. Hence a lift with $a$ inequalities supplies at most $a$ nonnegative products for the normalized slacks, absorbing the common divisor in the row factors.

Append one product with column vector identically one and row weights $`1-\eta_A`$. Give the empty row weight two in this product and zero in every other product. This includes the empty column already present and yields a nonnegative matrix on **all** subsets with entries two at zero hits and one at one hit. [Braun and Pokutta, Theorem 4.4, revision 5, p. 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) gives nonnegative rank at least $`2^{k/(8\rho)}`$ for the two levels $`\rho,\rho-1`$ at $`\rho=2`$, with other entries unrestricted apart from nonnegativity. This published theorem is an external premise. Thus $`a+1\ge2^{k/16}`$ even if the section maximum is strictly negative. The conclusion concerns one translate of each eligible direction space.
