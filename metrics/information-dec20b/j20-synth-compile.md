# Compiling a nonnegative train into a single rational Born train

SYNTH · `j20-synth-compile` · epoch 1 · 20 December 2026 · start `cb3312a06` · for [RANK](j20-rank-born-upper.md)

## Result

The input is an explicit list of rational nonnegative matrix slices $`A_t(x)`$, one per letter at each of $`N\ge1`$ times, with scalar ends, inner dimensions at most fixed $r$, alphabet sizes at most $q$, and strictly positive total weight. Normalize the word weights $`A_1(x_1)\cdots A_N(x_N)`$ to obtain $P$. Given rational $`0\lt\varepsilon\lt1`$, put

```math
\begin{aligned}
L&=\lceil\log_2(4rN/\varepsilon^2)\rceil,\qquad
K=\lceil\log_2(4\sqrt N/\varepsilon)\rceil,\\[0pt]
D&=r(L+1)^{r-1}\binom{K+r-1}{r-1}.
\end{aligned}
```

**Deterministic compilation.** In bit time polynomial for fixed $r$ in the expanded input length and $`\log(1/\varepsilon)`$, construct one real signed tensor train $f$ with rational entries, the same letter order, scalar ends and

```math
\max_t\mathrm{bond}_t(f)\le D,\qquad
\sum_x f(x)^2=1,\qquad
\mathrm{TV}(P,f^2)\le\varepsilon.
\qquad (1)
```

TV is half the whole-word absolute mass discrepancy. The bit budget includes all time-dependent slices, workspace and output. No conditional oracle, sampling, positive probability floor, hidden output or unfolding table is required. The precision argument permits inverse exponential tolerance in polynomial time when its logarithm is polynomial. The polynomial degree depends on $r$.

**Forward KL.** With the usual rational partition function for squared amplitudes, the same method gives $`D_{\rm KL}(P\Vert Q)\le\varepsilon`$ in nats in polynomial bit time, with width $`O_r((1+\log(Nq/\varepsilon))^{2r-2})`$. It adds one bond dimension to a TV run at tighter precision. This guarantee prices accuracy directly and does not certify optimality at prescribed width.

## External and local comparisons

* [Glasser et al., NeurIPS 2019, v2 section 5, equation (17) and following paragraph](https://arxiv.org/pdf/1907.03741v2#page=9) discuss compression of a given probability tensor by minimizing forward KL to a normalized network and ask about more efficient Born and locally purified factorizations. Here the input is a possibly exponentially long table specified by a **fixed-width nonnegative train**. The construction gives one Born output without a search over signs or evaluating the objective. The guarantee addresses that structured approximation problem. Arbitrary tables, exact rank comparisons and solving the fixed-width optimization remain separate.
* [Oseledets, Tensor-Train Decomposition, Theorem 2.2 and Algorithm 2](https://doi.org/10.1137/090752286) supply the unfolding-tail principle and rounding of a train already in hand. Here the input train gives the probability, while the train we must round represents its entrywise root. An entrywise square root of each slice would give a sum of square roots over hidden paths. Even splitting a unit weight into two equal paths would change the amplitude from one to $`\sqrt 2`$. The additional work is to construct an accessible root train and control bit complexity through both stages.
* [Independent spaces](../information-dec20/i20-synth-realization.md) at `5ff16c718` permit global tables and hidden flags. [Conditional training](../information-dec20/i20-rank-learnquantum.md) at `cc3c9c51a` uses fresh positive-prefix samples, polynomial work in inverse tolerance and a rational instrument output. It covers unknown laws with independent approximate fits. The present input supplies exact transitions. Forward generation from (1) is also possible by contracting the remaining squared train at each letter and drawing from rational conditionals, with polynomial expected bit work using fair coins. This last sampler may retain a classical prefix. No sample-only learning improvement follows.
* RANK supplied [the offline cut bound (2)](j20-rank-born-upper.md) at `e57e3ff81` and planned an existence proof with arbitrary real coefficients for separately fitted tables. I use its exact-fit case. The supervisor suggested dyadic interpolation and solving to excess precision before rounding. The prospective test recorded before work was whether stable signed suffix evaluation and compressed projections would keep bit complexity polynomial. A super-polynomial precision loss or inaccessible inner products would defeat that route. RANK confirmed uptake of (1) as a separate effective supplement.

## Building an intermediate train

Compute backward masses $`b_N=1`$ and $`b_{t-1}=\sum_x A_t(x)b_t`$. Use stochastic transitions

```math
T_t(x)_{ih}=A_t(x)_{ih}b_t(h)/b_{t-1}(i)
```

on positive rows and any deterministic transition on null rows. Products telescope, and a positive row cannot send mass to a null continuation. Clear denominators by layer. Path products have a common denominator dividing the product of layer denominators. The logarithm of the path count is at most $`N\log(qr)`$, so all these quantities have polynomial bit length. The same reasoning applies to the unnormalized input, adding the sum of the layer numerator bit bounds. Pad unused states with arbitrary continuations.

At cut $t$, let $`p_i`$ denote the normalized suffix law from state $i$ and write $`\psi_t(a)=\sqrt{\sum_i a_i p_i}`$ for any posterior vector $a$ on the states. These are conceptual unit vectors. For each next letter $x$, the corresponding block of $`\psi_t(a)`$ equals

```math
\sqrt{m_x}\,\psi_{t+1}(a_x),\qquad
m_x=aT_{t+1}(x)\mathbf 1,\qquad
a_x=aT_{t+1}(x)/m_x.
\qquad (2)
```

Skip a zero block. The aim is to replace the requested child by a linear combination of a fixed list of unit vectors at its cut. Only the coefficients will be computed.

### A stable rational grid

Use integer $`k\ge1`$. Choose a largest coordinate $j$ of the requested posterior, with deterministic ties. Set $`t_i=a_i/a_j`$ for the other coordinates and $`S(t)=1+\sum_{i\ne j}t_i`$. Drop ratios at most $`2^{-2k}`$. Put the others in cells $`u_i/2\lt t_i\le u_i`$ with $`u_i=2^{-\ell_i}`$ and $`0\le\ell_i\lt2k`$. Use the **closed** interval of each active coordinate for its grid. The dropped coordinates have value zero on that grid. For grid point $v$ use the synthetic posterior with pivot weight $`1/S(v)`$ and other weights $`v_i/S(v)`$. Grids may repeat a posterior. No realizability of its past is needed.

On each active axis affinely map $`[-1,1]`$ to the interval and take $`M=8(k+1)^3+1`$ equally spaced rational points including endpoints. Project grid data by ordinary least squares onto degree at most $k$ and evaluate at the requested point. This row has absolute sum at most $`2\sqrt M`$. Indeed a polynomial $g$ of degree $k$ has Chebyshev coefficients bounded by $`2\|g\|_\infty`$ by cosine orthogonality. Differentiating $`T_j(\cos\theta)=\cos(j\theta)`$ and using $`|\sin(j\theta)|\le j|\sin\theta|`$ bounds its basis derivatives by $`j^2`$, also at the endpoints by continuity. Thus $`\|g'\|_\infty\le2(k+1)^3\|g\|_\infty`$. The nearest grid point gives $`\|g\|_\infty\le2\max_{\rm grid}|g|`$. Least squares contracts Euclidean grid norm, proving the row bound on inputs of sup norm one.

Take products over the active axes, with a singleton for zero axes. The resulting weights $`\lambda_v(t)`$ reproduce polynomials of degree at most $k$ in each variable. They satisfy

```math
\sum_v|\lambda_v(t)|\le B=(2\sqrt M)^{r-1},\qquad
W=r(2k+1)^{r-1}M^{r-1}
\qquad (3)
```

where $W$ bounds the total list size at a cut. Compute each axis row by the rational monomial evaluation row times $`(V^\mathsf TV)^{-1}V^\mathsf T`$ for the grid Vandermonde matrix $V$. Distinct grid points give full column rank. Even if the basis is ill-conditioned, powers up to $k$ have polynomial bit length and cleared integer minors have polynomial bit length by determinant expansion. Exact elimination with reduced fractions or fraction-free elimination therefore suffices. Each requested posterior uses just one transition from a synthetic node or the initial state. Small letter masses do not cause a long chain of growing posterior denominators.

### Local residual and its propagation

Let $I$ be the active coordinates. Apply the polynomial from RANK's cut argument to the vector

```math
F(t)=\sqrt{p_j+\sum_{i\in I}t_i p_i},\qquad
H=p_j+\sum_{i\in I}u_i p_i.
```

Entrywise, expand $`\sqrt{1-s}`$ to degree $k$ for $`s=\sum_{i\in I}(u_i-t_i)p_i/H\in[0,1/2]`$ and multiply by $`\sqrt H`$. Take zero where $H$ vanishes. The absolute binomial coefficients of the nonconstant terms sum to one, by increasing the argument to one. Hence this polynomial approximates $F$ uniformly on the closed cell in Euclidean norm within $`\sqrt r\,2^{-k}`$, using $`\sum_w H(w)\le r`$. Compare against that polynomial at the requested point and all grid nodes. Dropping the small ratios first costs at most $`\sqrt r\,2^{-k}`$ since squared root distance is bounded by lost mass. Divide by $`\sqrt{S(t)}`$ using the **original** sum including the dropped ratios. With $`\psi(v)`$ denoting the unit vector of the synthetic posterior, this proves

```math
\left\|\psi_t(a)-\sum_v c_v\psi(v)\right\|_2\le\sqrt r(2+B)2^{-k},
\qquad c_v=\lambda_v(t)\sqrt{S(v)/S(t)},\qquad
\sum_v |c_v|\le\sqrt r B.
\qquad (4)
```

In (4), $t$ inside the weights and $S$ denotes the ratio tuple. The subscript on the left indexes the cut. The formula explains why interpolation uses the unnormalized root.

For each synthetic parent and letter, write transition entries $`\sqrt{m_x}\,c_v`$ for the selected child grid and zero elsewhere. Start at the unique initial state. At the last letter use $`\sqrt{m_x}`$ to a scalar end. Round each nonzero entry to a dyadic within $`2^{-k}/(qW)`$ by rational squared comparisons and its known sign. Computation is polynomial in the expanded input length and $k$ for fixed $r$. No actual vector of suffix values is formed.

Let $`e_t`$ be the maximum Euclidean error of any realized synthetic suffix at cut $t$, including the initial root and with $`e_N=0`$. The letter blocks are orthogonal and $`\sum_x m_x=1`$. The norm from maximum child error to the parent's Euclidean error for the unrounded coefficients is thus at most $`\sqrt r B`$. The sum of absolute rounding errors over all letters and children is at most $`2^{-k}`$. Apply these bounds first to the child errors and then (4) to the true unit children. With $`G=4r(1+2M)^r`$,

```math
 e_{t-1}\le(\sqrt r B+2^{-k})e_t+
 \big(\sqrt r(2+B)+1\big)2^{-k}
 \le G(e_t+2^{-k}),\qquad
 e_0\le NG^N2^{-k}.
 \qquad (5)
```

Put $`p=\lceil\log_2(1/\varepsilon)\rceil`$ and $`h=2^{-p}/(64N^2)`$. Double $k$ from one until $`NG^N2^{-k}\le h`$. Since $`\log G=O_r(1+\log k)`$, this needs $`k=O_r((N+p+1)^2)`$ at most. We now have an accessible signed train $z$ with $`\|z-\sqrt P\|_2\le h`$. Width $W$ can greatly exceed $D$.

## Returning to the original bond budget

Every cut of $P$ has nonnegative rank at most $r$ by expanding the shared state. By [RANK (2)](j20-rank-born-upper.md) the rank $D$ root residual at each cut is at most $`\sqrt{r2^{-L}}+2\cdot2^{-K}\le\varepsilon/\sqrt N`$. For $z$ add $h$ by the triangle inequality. Compute $`L,K`$ by exact comparisons with powers of two, squaring for $K$.

Write $`Z_t(x)`$ for the slices of $z$. Set $`R_N=1`$ and compute the right Grams $`R_{t-1}=\sum_x Z_t(x)R_t Z_t(x)^\mathsf T`$. Starting at $`C_0=1`$, at each proper cut form

```math
E_t=\mathrm{stack}_x(C_{t-1}Z_t(x)),\qquad
J_t=E_t R_t E_t^\mathsf T,\qquad
C_t=U_t^\mathsf T E_t.
\qquad (6)
```

Here $`U_t`$ has $`d_t=\min(D,\mathrm{rows}(E_t))`$ orthonormal columns selected below. Stack with the compressed index and letter in a consistent order. If the preceding expanded left isometry is $V$, the new one in compressed-index-first order is $`(V\otimes I)U_t`$. Thus $`J_t`$ is the row Gram of the original unfolding contracted on the left by the adjoint of the preceding enlarged isometry. Its trace is at most $`\|z\|_2^2\le4`$. Applying the same contraction to a rank $D$ approximant cannot raise rank or error.

Use [rational Jacobi](../information-dec20/i20-synth-pca.md) at `d014c20d4` to make the off-diagonal Frobenius norm at most $`\tau=h^2/(2D)`$. In dimension $m$ rotate a largest off-diagonal entry, of magnitude at least $`\tau/m`$ while needed. The signed new entry for rotation parameters $`((1-s^2)/(1+s^2),2s/(1+s^2))`$ at $`s=0,1`$ has opposite signs and bounded derivative on that interval since the Gram has operator norm at most four. Bisect with exact rational sign tests until its magnitude is at most half its old value, using $`O(\log(2m/\tau))`$ dyadic bits. Each rotation decreases squared off-diagonal norm by at least $`3/2`$ times the old squared selected entry. Thus $`O(m^2\log(2m/\tau))`$ rotations suffice. Take the columns for the largest $`d_t`$ diagonal entries after rotation, breaking ties by index. Any rank $`d_t`$ projection changes its captured trace by at most $`D\tau`$ upon deleting the off-diagonal remainder, and the chosen projection is optimal for the diagonal. Excess squared residual is at most $`2D\tau=h^2`$.

Use the first definition in (6) also at the final letter. The last stacked column $`y=E_N`$ together with the isometries defines the projected vector $w$. Errors of successive orthogonal projections add in squares by nesting. Consequently

```math
\|w-\sqrt P\|_2
 \le h+\sqrt{(N-1)((\varepsilon/\sqrt N+h)^2+h^2)}
 \le \varepsilon\sqrt{1-1/N}+(1+2\sqrt N)h.
 \qquad (7)
```

Each rational rotation contributes only its own denominator bit length to a common denominator of the product. A conjugated Gram uses the square of that product denominator times the starting denominator. Likewise (6) uses the product of preceding rotation and slice denominators in the left contraction and squared later slice denominators in the right Gram. No iterative squaring of previous Grams occurs. Entry bounds follow from products of polynomial-bit factors and sums over paths with polynomial log cardinality. Consequently all reduced fractions, comparisons and contractions have polynomial bit cost even with exact ties or very small singular values.

Since $`1-\sqrt{1-1/N}\ge1/(2N)`$, (7) is strictly below one, and $`\|y\|_2=\|w\|_2\ge1/(4N)`$. Replace $y$ by an exactly unit rational approximation to $`y/\|y\|_2`$ within $h$. Reflect its first entry to be nonnegative, approximate $`v=y_{\rm rest}/(\|y\|_2+y_1)`$ by a dyadic tuple within $`h/2`$ in Euclidean norm and apply

```math
 \sigma(v)=\left(\frac{1-\|v\|^2}{1+\|v\|^2},\frac{2v}{1+\|v\|^2}\right).
```

Undo the reflection. Squared distance between two such images is four times squared parameter distance divided by the product of their denominators. Dyadic comparisons use the single rational squared norm with signs checked, requiring $`O(\log(2Dq/h))`$ bits per parameter. The dimension-one case uses just the sign. The orthonormal columns in (6) preserve this error exactly. For unit nonnegative $`\psi=\sqrt P`$ and $`u=w/\|w\|_2`$, Cauchy–Schwarz on $`(\psi-u)(\psi+u)`$ gives

```math
 \mathrm{TV}(P,u^2)\le\sqrt{1-\langle\psi,u\rangle^2}
 \le\|\psi-w\|_2.
```

The middle quantity is the distance to the line through $w$. Changing $u$ to the rational output $f$ adds at most $h$ in TV. This fits the unused slack in (7) even at the exact $D$ in (1). Also $`\|f-\psi\|_2\le2\|w-\psi\|_2+h\le 2\varepsilon`$ by the same slack.

## A positive output at the primary source's metric

An extremely small absolute error on a rare word permits an infinite forward KL if the output vanishes there. A uniform amplitude offset alone can also cancel a negative value. Use the computed rational mesh.

Run (1) at $`\delta=2^{-b}`$ for $`b\ge1`$. Let $H$ now denote a common denominator for all values of $f$. Take the product of the common rotation denominators and the final rational sphere denominator. For each rotation the denominator has $`O(\log(2Dq/h^2))`$ bits, with $`D,h`$ evaluated at $`\delta`$. There are at most $`O(N(Dq)^2\log(2Dq/h^2))`$ rotations. The last denominator uses $`O(\log(2Dq/h))`$ bits by choosing one common dyadic grid for the tuple, whose norm is at most two. Thus $`\log(2H)`$ is polynomial in $`N,q,b`$ for fixed $r$, independently of the bit length of the original weights. In particular the intermediate train denominators are absent.

Set $`m=b+N\lceil\log_2(2q)\rceil`$ and add the constant $`c=1/(2H2^m)`$ to every amplitude by direct sum with a width-one train. Then $`g=f+c`$ has $`|g(x)|\ge c`$ everywhere, $`\|g-f\|_2\le\delta`$ and $`\|g-\sqrt P\|_2\le3\delta`$. Use $`Q=g^2/\|g\|_2^2`$ as in equation (17), with the rational partition function computed by a double contraction. This convention does not require rational entries for the scalar square root of the partition function.

On $`g\ge\sqrt P/2`$ with $P$ positive, $`2\log(\sqrt P/g)\le4|\sqrt P-g|/\sqrt P`$. Integrating there costs at most $`12\delta`$. The complement has mass under $P$ at most $`36\delta^2`$, with positive-mass log ratio to $`g^2`$ at most $`2\log(1/c)`$. The log partition costs at most $`2\delta`$. Hence

```math
D_{\rm KL}(P\Vert Q)\le 14\delta+72\delta^2\log(1/c).
\qquad (8)
```

Use the integer bit length of $`1/c`$ in place of the logarithm for stopping. Double $b$ until this bound is at most $`\varepsilon`$. Since that bit length is bounded by a fixed polynomial in $`N,q,b`$, stopping occurs at $`b=O_r(1+\log(Nq/\varepsilon))`$. This proves the asserted width including the extra dimension. The construction uses the computed mesh, so there is no choice among offsets that needs testing on all words. [RANK (6)–(7)](j20-rank-born-upper.md) separately give an existence argument with a continuous random offset on a product of marginals. The deterministic proof here uses explicit transitions and allows the alphabet size inside the logarithm.

## Evidence and limits

* [Python](j20-synth-compile.py), run with `python3.13 -B metrics/information-dec20b/j20-synth-compile.py`. Sixteen exact least-squares rows at the stated mesh sizes reproduce monomials and obey (3). Square interpolation at 33 equally spaced nodes instead has absolute row sum above 14 million at $`1/64`$ on the unit interval. A separate three-site test uses a deliberately reduced seven-point mesh per active interval, 58 nodes per cut, a $`2^{-180}`$ transition and impossible words. It expands eight words to cross-check the Gram contractions. It forces width one for two consecutive projections and verifies the squared losses exactly with 16 rational rotations. The reported root norm error is floating point. Another 147 signed controls check the rational floor and normalization. An exact tie needs no rotations. These are small controls, without a large-scale implementation.
* [Lean](j20-synth-compile.lean), run `lake env lean --trust=0 -DwarningAsError=true` on the absolute file in the project Mathlib environment. The four lemmas cover propagation in (5), the cleared sphere identity, the scalar line bound and the signed numerator gap for (8). Axioms reported are `propext`, `Classical.choice` and `Quot.sound`. The norm, interpolation, TT operations, complexity and KL arguments are by hand.
* The searches on Born compression, entrywise roots of tensor trains, rounding and earlier project results identify the comparisons above. The additional implication under test is bit-efficient realization at the offline width when exact classical transitions are supplied. RANK's acceptance concerns use of (1). Independent verification of this compiler and priority remain open. No conversion for unknown independent approximate fits at this precision cost is asserted. A route to those fits would have to replace the exact stochastic updates in (2) or supply a different accessible intermediate train.
