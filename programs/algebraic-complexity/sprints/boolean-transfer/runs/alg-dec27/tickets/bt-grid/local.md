# Pricing the smaller side of a grid cut

**Conditional quantitative refinement of [the threshold](threshold.md).** The threshold argument has a cut of size comparable with $k$, which can be much smaller than the grid. We adapt Huang's Green function placement to such cuts. Use the same square grid, $`d=r^2`$, $`Q=q+2`$, field $`\mathbb F_2`$, free affine inputs and exact one-hot promise. Write $`w=\log_2 q`$. This argument permits the wider range

```math
 w\ \ge\ C d\,(\ln(2d))^{3/2}
 \qquad (6)
```

for a sufficiently large absolute constant $C$. For output degree at most $`d+h`$, let $`u=d/h`$ when $`h>0`$. For growing $r$ and $`h=o(d)`$ the strengthened conditional estimate is

```math
 \log_q(s+1)\ \ge\space
 \Omega\!\left(\min\left\{\frac{r}{\sqrt{\ln(2r)}},
                      \frac{u}{\ln(2u)}\right\}\right).
 \qquad (7)
```

Drop the second term at $`h=0`$. In particular even arbitrarily slowly diverging $u$ suffices. At $h$ of order $r$, for example, this gives order at least $`r/\ln r`$ in the exponent. The strip upper bound in the first proof costs exponent $`O(\min\{r,u\})`$ by taking one strip or width $`\lceil u\rceil`$, whichever uses fewer rows. Thus the polynomial-size threshold also holds under (6). We do not claim matching exponents.

## What comes from the sources

[Haozun Huang, v2.1.0, 22 December 2026](https://zenodo.org/records/25536683), Theorem A and Section 2.1, uses a Green function placement for balanced cuts and proves a formal bound of order at least $`r/\sqrt{\ln r}`$ in the exponent to base $q$ under a width condition implied by (6). We treat this as a preprint. Combined with [Goldman, 2 December draft](https://zenodo.org/records/24754647), Theorem 4.2, Theorem 5.1 and Lemma 6.1, this already covers excess up to a sufficiently small multiple of $`r/\sqrt{\ln r}`$ here. Indeed the cost factor in the arithmetic circuit comparison is at most $`8\cdot 3^d(16N)^h`$ times $`s+h+1`$ on the retained variables, with $`N\le dQ^4`$. The dummy substitution from the first proof converts the exact promise first. This is prior coverage and was flagged by SYNTH. The earlier [varying-cut proof](threshold.md) used a weaker geometric estimate and needs no result of Huang.

**EXT-PRICE · EXTERNAL-PREPRINT.** For (7) the external premise is the [Euclidean pricing theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/cuts.tex#L26-L66), as stated in OpenAI's grid paper, from [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex), both dated 24 November 2026, revision `25d68c071b4859f800ddbe07a3d51f37830104d2`. Use its following rules over the algebraic closure for one system of prices on every finite placement in any fixed finite Euclidean dimension.

* Tensor products add prices. Local linear maps do not increase price, and adding unused sites has no cost. A label of size $a$ shared across a segment costs its length times $`\log_2 a`$.
* At common output sites $S$, adding $J$ tensors costs at most the maximum price plus $`\delta(S)\log_2 J`$, where $`\delta(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle g,x\rangle`$ for a standard Gaussian $g$. For $`O(d)`$ unit sites this is $`O(\sqrt{\ln(2d)})`$ times $`\log_2 J`$ in extra cost, by the Gaussian tail bound and a union bound.

Only actual tensor sums are used. We do not assume (7) from formal border complexity or from an external Lean statement. The placement derivation follows, including the estimate on the Green function.

## A common placement at one prescribed scale

Fix $`1\le k\le d/4`$. The goal is one placement for **all** cuts with $`k/2\le |A|\le 2k`$. Put $`\ell=\lceil2\sqrt k\rceil\le r`$. Cover the grid by squares of side $`\ell`$. In each coordinate take consecutive disjoint intervals of length $`\ell`$ and, if a remainder exists, add the interval of that length ending at $r$. Use all products of intervals. Every vertex belongs to one to four squares. Every edge belongs to at most four squares and need not belong to any.

Orient each grid edge once. In a square $B$, let $D$ be the signed incidence matrix of its internal edges, with column $`b_e`$ positive at the tail. Let $`L=DD^\top`$ and $`f_e=L^\dagger b_e`$, using the inverse on the mean-zero subspace and zero on the constants. For the following two facts see Huang, Section 2.1, and the earlier [Le Blanc, Proposition B.3](https://hexagonmath.org/pdf/2612.02579v1#page=42), which uses the same inverse in a crossing-tree problem.

```math
 \sum_{e\in E(B)}\langle\mathbf1_{A\cap B},b_e\rangle f_e
 =\mathbf1_{A\cap B}-\frac{|A\cap B|}{|B|}\mathbf1_B,
 \qquad \|f_e\|^2\le C_0\ln(2\ell).
 \qquad (8)
```

The first follows from $`L^\dagger L`$. For the second, the path Laplacian has the constant normalized mode and modes $`\sqrt{2/\ell}\cos(\pi j(x-1/2)/\ell)`$ for $`1\le j<\ell`$, $`1\le x\le\ell`$. The cosine addition formula gives eigenvalues $`4\sin^2(\pi j/(2\ell))`$ including the endpoints by reflection, and the cosine product formula gives orthonormality. Tensor products give square modes. On the shell $`\max(i,j)=a\ge1`$, the eigenvalue is at least $`c a^2/\ell^2`$ and the mode difference on an edge is at most $`C_1 a/\ell^2`$. The squared contribution to the inverse norm is therefore $`O(1/a^2)`$ per mode and there are $`2a+1`$ modes. This proves (8).

Take a separate orthogonal copy of the vertex space for every square. For edge $e$ concatenate its $`f_e`$ vectors there, with zeros for squares omitting it. Divide by $`\sqrt{8C_0\ln(2\ell)}`$. The squared norm is at most $`1/2`$. Pad to a unit vector $`v_e`$ with one private orthogonal coordinate. Put the output indices of the edge at $`v_e,-v_e`$, in tail and head order. For the sum $`a_A`$ of all terminal vectors belonging to slots of $A$, orthogonality and (8) give

```math
 \|a_A\|^2 \ge
 \frac{\sum_B |A\cap B|(1-|A\cap B|/\ell^2)}{8C_0\ln(2\ell)}
 \ \ge\ c_2\,\frac{k}{\ln(2k)}.
 \qquad (9)
```

Indeed $`|A\cap B|\le2k\le\ell^2/2`$, and the squares cover $A$. This localization replaces the ambient $`\ln r`$ by $`\ln(2k)`$ when the cut is small. There is no choice of terminal placement after seeing the summand.

## Rank cost and degree

Use the first proof's decomposition through (5), which is algebraic and independent of (2). Its grouped tensors have at most $`2^d`$ summands, each of rank at most $`R=(4d)^{2d+1}(3s+1)^4 q^{64kh/d}`$ on its own cut in the prescribed size range. The target price is $2mw$ for $`m=2r(r-1)`$ equality edges of length two. Flattening and factorization into a rank label are performed on the whole slots before routing the individual output indices to the terminals.

For one summand place the supplier for the complement at zero and that for $A$ at $`z=\lambda a_A/\|a_A\|`$. A shared rank label costs at most $`\lambda\log_2 R`$. Each supplier creates its array locally from this label and sends its individual indices down equality wires. For a unit vector $v$, the delivery distance from $z$ is at most $`1-\langle z,v\rangle+\|z\|^2/2`$. At most $8k$ terminals move their supplier. With $`D_*=\sqrt{c_2 k/\ln(2k)}`$, (9) bounds the resulting price by

```math
 2mw-w\left(\lambda(D_*-\log_q R)-4k\lambda^2\right).
```

If $`\log_q R\le D_*/2`$, choose $`\lambda=D_*/(16k)`$. Every summand then saves at least $`w D_*^2/(64k)`$. This exceeds the sum penalty $`O(d\sqrt{\ln(2d)})`$ under (6) for sufficiently large $C$. The target attains the original price, a contradiction. We have shown

```math
 4\log_q(3s+1)+64kh/d+O(d\ln(2d)/w)
 \ \ge\ c_3 \sqrt{k/\ln(2k)} .
 \qquad (10)
```

All constants are independent of the cut and the three growing parameters. The shape contribution in (10) tends to zero under (6). Take a sufficiently small absolute $`\eta>0`$ and choose

```math
 k=\left\lfloor\eta^2\min\{r^2,u^2/\ln(2u)\}\right\rfloor .
```

For $`h=0`$ keep just $`r^2`$ inside the minimum. Otherwise $`u\to\infty`$, $`k\to\infty`$, and $`\sqrt{k\ln(2k)}/u\le\sqrt 2\,\eta`$ eventually. Thus the excess term is at most half the right side of (10) by choosing $`\eta`$ small enough. This gives (7) by considering the two branches of the minimum. In particular, $k$ grows even in a regime where no balanced cut with all repetitions charged at once could give a useful estimate by this calculation.
