# Two boundaries constrain a clipped readout

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## The prescribed table

Use [the parent test](../cr-one-scalar/sign.md#a-smaller-unresolved-test) at `df3d8cad01933a853e6ec470a04a2b2ced04c849`. Put $`\ell=\log\log N`$ and

```math
 \begin{aligned}
 s_N&=\log N/(1+\log(1/r_N))=\ell\sqrt{\log\ell},\qquad T=2\cdot 10^7,\\[0pt]
 b&=\left\lfloor s_N/(200(T+2)81)\right\rfloor,\qquad
 h=2^{-100000\lfloor b/(2\cdot10^6)\rfloor}.
 \end{aligned}
```

Thus $`\log(1/h)=\Theta(b)`$, and $`\ell=o(b)`$. Take independent Haar rotations $`g_0,\ldots,g_T\in SO(5)`$ conditioned on $`g_T\cdots g_0 e=v`$, with $e$ the first basis vector. Use either $`v=x`$ or $`v=y`$, unit vectors at spherical distance $h$. The input consists of the original [finite gate words](../cr-one-scalar/windows.md#programs-for-the-tangent-test) for the rotations at $b$ binary places, including saturation. The probe and exterior are fixed. All results below hold for every such endpoint pair. Write $`\mathbb E_v`$ for the conditioned expectations. One real table $A$ on those labels is chosen in advance, and $`H(a)=\min(1,a^2)`$. Its score gap is

```math
                       \Delta(A)=\mathbb E_y H(A)-\mathbb E_x H(A).
```

The question allows width $`\exp(O(\ell))`$ at **every** chronological cut of this table, full-table sup norm at most $`\exp(O(\ell))`$ and conditional second moments at most ten and ten plus a vanishing error as specified there. No common bound on the two exponents is assumed. The results here require no moment premise.

## Consequences for two cuts

Partition the slots in their given order at **any** two different interior cuts into three nonempty consecutive blocks $L,M,R$. Use $M$ versus $`(L,R)`$ as a matrix split. For a real or complex function $B$ write $`\gamma_2(B)`$ for the infimum of $`\sup\|u(M)\|\sup\|v(L,R)\|`$ over representations $`B=\langle u(M),v(L,R)\rangle`$ in a finite Hilbert space.

For absolute positive constants $c,C$, if $`|\Delta(A)|\gt0.30`$, then for every sufficiently large horizon the following hold.

1. **The clipped table has large rank in every such split.** Even if a real matrix $F$ approximates $`H(A)`$ to mean absolute error at most $`0.10`$ under each law, its trace norm with row and column weights from independent slots is at least $`c/h`$. In particular an approximant bounded by one has rank at least $`c^2/h^2`$.
2. **The two ranks of the scalar itself must be jointly large.** For the ordinary prefix ranks $`r_1,r_2`$ of $A$ at the two boundaries,

```math
                 (r_1+r_2)\log(2+\|A\|_\infty)\ge c b .
                 \qquad (1)
```

Thus all but at most one cut have rank $`\Omega(b/\log(2+\|A\|_\infty))`$. There is no rank charge on any other cut in (1).

3. **This obstruction tolerates a high-rank remainder.** Suppose $`A=P+B+E`$, where $P$ has the two ranks $`p_1,p_2`$, and $`\mathbb E_x|E|+\mathbb E_y|E|\le 1/40`$. Then

```math
 (p_1+p_2)\log(2+\|P\|_\infty)+\gamma_2(B)\ge c b .
 \qquad (2)
```

In particular $`\gamma_2(A)\ge c b`$ on every middle versus ends split. Both the large values and the ranks can be at different locations in a decomposition. The estimate concerns the sum in the original order, even if different decompositions are used to test different pairs of cuts.

4. **The test localizes to triples.** Fix any three slot indices in order. Under independent Haar pins of all other rotations, on a fraction at least $`0.20-o(1)`$ the restricted three-slot function has absolute conditional gap above $`0.10`$. There (1)–(2) hold with adjusted constants and an error budget $`1/100`$ for (2). The other rotations are pinned in the actual function, with their rounded labels. There is no assertion of conditional moment bounds at every pin.

A width polynomial in $`\log N`$ can still exceed (1), and a factorization at such width need not satisfy the small-cost side of (2). These consequences rule out specific methods of concentrating the work on a few cuts or on a weakly coupled remainder.

## Conditioning and harmonic estimate

For continuous functions the endpoint law is the continuous disintegration obtained by sampling all but one rotation independently, then drawing the missing one uniformly among rotations taking its required input direction to its required output direction. One can see this by lifting the target vector to a rotation and averaging over its stabilizer. Choices of the missing slot agree first almost everywhere by Haar invariance and then everywhere by continuity, using local continuous frames. This identifies the measures for bounded Borel functions too. Every proper subset has the original product Haar marginal at each endpoint.

Write $`\|F\|_{*,0}`$ for the nuclear norm of the matrix with entries multiplied by square roots of its row and column probabilities under independent rotations. We obtain

```math
       |(\mathbb E_y-\mathbb E_x)F|\le C h\|F\|_{*,0}
                                  \le C h\gamma_2(F).
       \qquad (3)
```

The next argument only uses three rotations. For three blocks, choose all but one slot in each block freely and independently of the block products, reconstructing the chosen slot from its block product. Before endpoint conditioning these products are independent Haar, and the auxiliary rotations remain independent with their same law after conditioning. For rank-one $F$ with factors of unit $`L^2`$ norm on middle and ends, averaging auxiliary rotations leaves two factors on the three rotations with norms at most one. The auxiliary averages factor because they use disjoint blocks.

Denote the three block products by $`a,g,c`$ in time order. For a product $`U(g)V(a,c)`$ consider the degree-$`j`$ spherical harmonics of $`S^4`$, dimension $`d_j\asymp(j+1)^3`$, with real orthonormal basis collected in a column $`Y_j`$ for probability surface measure. Write $`D_j`$ for its rotation matrices. The [harmonic representation facts](../cr-one-scalar/response.md#smoothing-conditional-moments) give orthonormality of the entries of $`\sqrt{d_j}D_j(g)`$ across degrees and entry indices. The conditional expectation as a function of endpoint has coefficient vector

```math
                  \int U(g)V(a,c)D_j(c)D_j(g)Y_j(ae)\,da\,dg\,dc .
```

Integrate the middle and ends factors independently into their tensors using the normalized matrix entries, with norms $`u_j,v_j`$. Bessel gives $`\sum u_j^2\le\|U\|_2^2`$ and $`\sum v_j^2\le\|V\|_2^2`$. In the second estimate use also orthonormality of $`Y_j(ae)`$. The two contracted indices both join different tensors. Thus the coefficient vector above has norm at most $`u_j v_j/d_j`$. This is the interleaved contraction, compare [Derksen and Viola, pp. 1–2](https://arxiv.org/pdf/2206.10603v2#page=2) on finite groups. Here the endpoint lies on a sphere and we need variation as it moves. Keeping both Bessel sums avoids the loss from bounding each tensor separately at every degree.

We have $`\|Y_j(v)\|=\sqrt{d_j}`$ by rotation invariance. Along a great circle this column is an orbit of an orthogonal one-parameter group with frequencies of absolute value at most $j$ because the coordinates are restrictions of degree-$`j`$ polynomials. Diagonalize that group over the complex numbers. Its derivative has norm at most $`j\sqrt{d_j}`$. Consequently the change of conditional expectation is bounded by

```math
 h\sum_{j\ge1} \frac{j}{\sqrt{d_j}}u_jv_j
 \le C h\|U\|_2\|V\|_2 .
```

The series and its circle derivatives converge uniformly by the same bounds. For continuous factors this computes the specified version everywhere. For $`L^2`$ factors use continuous approximation, with uniform conditional error by Cauchy–Schwarz since each side has unchanged marginal. Summing over the weighted singular value decomposition proves (3). Its last inequality follows by factoring the weighted matrix through the two vector families and applying the product bound for Frobenius norms. In particular $`\|F\|_{*,0}\le\sqrt{\mathrm{rank}(F)}\|F\|_{L^2(\mathrm{independent})}`$. Applying (3) to the proposed approximant proves the first conclusion.

## Removing large entries before the Hilbert-space estimate

Here is an explicit quantitative form of (2). Choose $`0\lt\epsilon\lt1`$. Put $`S=\|P\|_\infty`$. Cover the actual left row functions of $P$ on all remaining arguments in the sup norm by representatives from these rows, to accuracy $`\epsilon`$. A maximal separated set has at most $`(1+2S/\epsilon)^{p_1}`$ elements by comparing the volumes of disjoint radius-$`\epsilon/2`$ balls in the row span with their containing ball. Do the same for right column functions at the other cut. Replacing both arguments by their representatives costs at most $`2\epsilon`$ pointwise by two substitutions on the same table. The new table $`P'`$ has at most

```math
                        K=(1+2S/\epsilon)^{p_1+p_2}
```

different columns versus the middle, so $`\gamma_2(e^{itP'})\le\sqrt K`$ for real $t$. Use coordinate unit vectors for columns and a row of phases for each middle input. The exponentials are entrywise.

For the remainder use $`\gamma_2(e^{itB})\le\exp(|t|\gamma_2(B))`$. Tensoring factors bounds the norm of an entrywise product by the product of the norms. Taking a direct sum after balancing the factors gives the triangle inequality. Apply both to the exponential series, whose tails converge also in the factorization norm on any fixed finite matrix. By (3),

```math
 \left|(\mathbb E_y-\mathbb E_x)e^{it(P'+B)}\right|
 \le C h\sqrt K\exp(|t|\gamma_2(B)).
```

Write $`D(a)=(1-a^2)_+`$. Its Fourier transform in the $`e^{-ita}`$ convention is $`4(\sin t-t\cos t)/t^3`$ with continuous value at zero. This follows by direct integration. The absolute value is bounded by $`4/3`$ and by $`8/t^2`$ for $`|t|\ge1`$. Fourier inversion truncated to $`|t|\le U`$, $`U\ge1`$, has uniform error at most $`8/(\pi U)`$. Since $`H=1-D`$ is 2-Lipschitz, we conclude

```math
 |\Delta(A)|\le
 2(\mathbb E_x|E|+\mathbb E_y|E|)+8\epsilon+\frac{16}{\pi U}
 +C' h\sqrt K\exp(U\gamma_2(B)).
 \qquad (4)
```

Take $`\epsilon=1/1000`$ and $`U=200`$. Taking logarithms of the last term when the gap exceeds $`0.30`$ proves (2), and $`B=E=0`$ gives (1). In particular the result can allow both very large values in $P$ and an arbitrary rank in $B$. No polynomial approximation on the full range of $A$ is used.

For the localization assertion the pinned rotations have the same marginal in both laws. Given the pins the remaining product is a three-rotation test with fixed interposed rotations. Absorb those by Haar invariance, leaving the original label maps as measurable functions of their respective free rotations. A common final rotation preserves $h$. The absolute conditional gap is at most one. Since its expectation is greater than $`0.30`$, the fraction above $`0.10`$ is at least $`(0.30-0.10)/(1-0.10)`$. The same choices in (4) work at this tolerance with the reduced error budget.

## Control at one cut

At any designated cut form the exact product directions $`a=L e`$ and $`b'=R^{-1}x`$ from the prefix and suffix rotations, respectively, writing $L,R$ for their products. At endpoint $x$ these coincide. At endpoint $y$ their distance is $`2\sin(h/2)`$. Compute approximate directions **only from the encoded slots** by using the decoded matrices, transposed in reverse order on the suffix. Both errors are at most $`\eta=(1+5\cdot 2^{-b})^{T+1}-1=o(h)`$ by telescoping.

Use a shifted cubic grid in $`\mathbb R^5`$ of side $`h/10`$ and put an independent fair color bit on each relevant cell. Take $A$ equal to one if the approximate directions have different colors and zero otherwise. At $y$ the cells differ for every shift for large $N$. At $x$ a uniform shift puts them in different cells with probability $`O(\eta/h)`$ by summing over the coordinates. Thus some fixed grid and coloring give gap at least $`1/2-o(1)`$. The full-table sup norm and conditional second moments are at most one. The two unequal-color products give real rank at most two at the chosen cut. The colors are part of the table design before observation.

This is a chronological scalar with no small-width guarantee inside either half. An explicit upper there is $`\exp(O_T(b))`$ by storing the rotation labels or summing word indicators. In fact its clipped table equals itself. For any two interior cuts of ranks $`r_1,r_2`$, the middle versus ends rank is at most $`r_1r_2`$ by expanding the two boundary indices. Thus the first conclusion forces **every other cut** of this example to have rank $`\Omega(h^{-2})`$ by pairing it with the designated cut. This shows the significance of testing more than one boundary of the same function.

## Checks

Run `python3.13 -B cuts.py` with NumPy. [The finite test](cuts.py) compares 64 three-block contractions on tetrahedral rotations with direct conditional tables and their nuclear norms. It also tests a random shifted grid at two cuts on 3,000 triples per endpoint, using 34-bit labels and angle $`2^{-8}`$ for this scaled check. Both empirical gaps exceeded 0.49. These are small examples. [Cuts.lean](Cuts.lean) checks the two row replacements, the finite Bessel contraction after rescaling and the error budget. Under Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` the printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The disintegration, harmonic and factorization arguments and their asymptotic application are hand proofs.
