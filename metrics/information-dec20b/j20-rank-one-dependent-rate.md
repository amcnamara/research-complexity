# Sharp noisy record complexity for one-dependent binary laws

RANK · `j20-rank-one-dependent-rate` · 21 December 2026 UTC · start `a3a5abe4c`. Hand proof with finite and partial formal controls. Independent verification and priority open.

## Decision

Fix $`r\ge3`$. Let $P$ be a stationary binary law on sequences, of real Hankel rank at most $r$ on **all** words, including the empty word. Assume that any two blocks separated by one or more omitted symbols are independent. Observe independent restarts of length $n$, with each sign independently replaced by a fresh fair sign with known probability $`1/100`$. The target is the clean length-$`n`$ law in total variation, with success probability at least $`2/3`$.

For every sufficiently small fixed $`\varepsilon\gt0`$ depending on $r$, the minimax number of full noisy records is
```math
 \Theta_{r,\varepsilon}(n^{4r-5}).
 \qquad (1)
```
This includes the subclass of rank exactly $r$. The lower bound is [the cone example](j20-rank-mixing-records.md) `a3a5abe4c`. The laws may vary with $n$. The upper bound is $`O_r(n^{4r-5}/\varepsilon^2)`$ for $`0\lt\varepsilon\lt1`$, with polynomial bit work at fixed rank and a reusable classical sampler with $`O_r((n/\varepsilon)^{(r-1)/2})`$ persistent labels. An external position is free, or multiply the label count by $`n+1`$ to store it. No model, basis, conditional query or singular value bound is supplied.

The key upper estimate for two such laws is
```math
 \|P_n-Q_n\|_1
 \le C_r n^{2r-2}\max_{0\le j\le 2r-1}\|P_j-Q_j\|_1 .
 \qquad (2)
```
It saves one factor $n$ over [the unrestricted extrapolation theorem](j20-rank-noisy-learning.md) `d3867940b`. Pooling independent windows inside a record saves a further factor $n$ in the number of records. We prove (2) with a certificate that also admits signed competitors, since searching over globally valid laws need not be effective.

## Predictive coordinates and an energy bound

Take the two-sided stationary extension and let the past end at time zero. Form the real Hilbert space spanned in $`L^2(P)`$ by conditional probabilities of all finite future words given the past. Its dimension is at most $r$. Indeed integration against every past cylinder gives the corresponding column of the Hankel matrix, and vanishing against every such cylinder implies vanishing in $`L^2`$ by density. Include the constant 1 as first orthonormal basis vector. Write the remaining basis functions as a column $Z$ of length $`m=r-1`$, with mean zero and identity covariance when the rank is full. Use zeros for missing coordinates.

Write $Y$ for the next sign, and shift $Z$ forward one time to $`Z'`$. Conditioning on the past preserves the space when one shifts a function and multiplies by a next-symbol indicator. This follows by appending the future test after that letter. With no multiplier the shift followed by conditioning is the mean projection by one-dependence. With multiplier $Y$ define $D$ by
```math
 \mathbb E\left[\binom{1}{Z'}\mid\mathrm{past}\right]
   = C\binom{1}{Z},\qquad
 \mathbb E\left[Y\binom{1}{Z'}\mid\mathrm{past}\right]
   =D\binom{1}{Z}=\binom{b}{d},\qquad
 C=e_1e_1^{\mathsf T},\quad
 D=\begin{pmatrix}u&h^{\mathsf T}\\[0pt] c&A\end{pmatrix}.
 \qquad (3)
```
Take zero rows and columns in $D$ in padded coordinates. The Euclidean operator norm of $D$ is at most one by conditional Jensen and stationarity applied to any linear combination. For $`T_y=(C+yD)/2`$, word probabilities are
$`P(y_1\cdots y_j)=e_1^{\mathsf T}T_{y_j}\cdots T_{y_1}e_1`$,
by iterating the conditional identity on prefixes. For nonempty words every product entry is the expectation of the corresponding ending and starting coordinate product times the word indicator, including zero entries from padding. Cauchy–Schwarz gives the following estimate, also immediate for the empty product by the identity matrix.
```math
 \sum_{|w|=j}|(T_w)_{ab}|\le1
 \quad\text{for every }j,a,b .
 \qquad (4)
```

Define $`\theta=1-\det(A)^2\in[0,1]`$. **When all centered modes persist, the next sign is nearly fair in mean square.** Specifically
```math
 \mathbb E b^2\le H\theta,\qquad H=96+2m .
 \qquad (5)
```
For $`\theta\ge1/2`$ this is immediate, including padded rank. Otherwise put $`e=m-\|A\|_F^2\le m\theta`$, since every squared singular value is at least their product. Also $`\|h\|^2\le e`$ from the lower-right block of $`D^{\mathsf T}D\le I`$.

Conditional on the past and next sign $y$, the new coordinate equals $`yd/(1+yb)`$ on positive branches, by (3) and measurability of $`Z'`$ there. If $`|b|=1`$ then $`d=0`$ and $`Z'=0`$ almost surely on that past. Thus
```math
 \mathbb E[\|Z'\|^2\mid\mathrm{past}]\ge (1+b^2)\|d\|^2,\qquad
 \|Z'\|\ge\|d\|/2 .
```
The first follows from $`1/(1-b^2)`$ on the two-branch case. Taking expectations gives $`\mathbb E[b^2\|d\|^2]+\|c\|^2\le e`$ since $`\mathbb E\|d\|^2=\|c\|^2+\|A\|_F^2`$. Using $`AZ=d-c`$ yields
```math
 \mathbb E[b^2\|Z\|^2]
 \le 2\mathbb E[b^2\|d\|^2]+2\|c\|^2+
       \mathbb E[\|Z\|^2-\|AZ\|^2]\le3e .
```
On the other hand $`b'=u+h^{\mathsf T} Z'`$ has conditional mean $u$. By stationarity and the second bound on $`\|Z'\|`$, the left side is at least $`u^2\mathbb E\|d\|^2/4\ge u^2(m-e)/4`$. Hence $`u^2\le24\theta`$ and $`\mathbb E b^2=u^2+\|h\|^2`$ implies (5). No bound on the size of a coordinate on an individual rare past was used.

## Cancellation at the two ends

Use the fair product measure $U$ for norms of densities. Write $`F_i=2^i P_i`$ for the density on the first $i$ signs, $`X_i=\prod_{j=1}^i Y_j`$, with both equal to 1 at zero. For $`0\le t\le n`$ and deterministic complex weights $`|a_i|\le1`$,
```math
 \left\|\sum_{i=0}^t a_i X_i F_i\right\|_{L^1(U)}
 \le B\sqrt{n+n^2\theta},\qquad B=10(H+1).
 \qquad (6)
```

Test by any complex function $g$ of the first $t$ signs with modulus at most one. Set $`g_i=\mathbb E_U[g\mid Y_1,\ldots,Y_i]`$. The integral against the $`i`$th summand without $`a_i`$ is $`\mathbb E_P[X_i g_i]`$. Binary fair increments have the form $`g_i-g_{i-1}=z_iY_i`$ for predictable complex $`z_i`$. Let $`b_i`$ be the true conditional mean given the first $`i-1`$ signs. Then $`J=\sum_{i=1}^t\mathbb E_P b_i^2\le nH\theta`$ by (5) and Jensen. Telescoping squared moduli **under the true law** gives
```math
 S=\sum_{i=1}^t\mathbb E_P |z_i|^2
 \le 1+2\sqrt{SJ}\le1+S/2+2J .
```
Indeed the cross term is $`2\mathrm{Re}(\overline{g_{i-1}} z_i)b_i`$ after conditioning. Since $`X_i=X_{i-1}Y_i`$, the full test is bounded by $`1+\sum_{i=1}^t\mathbb E_P(|b_i|+|z_i|)\le1+\sqrt{nJ}+\sqrt{nS}`$. This proves (6).

Every such law is reversible. The mean of a product on any set of sites factors over consecutive runs, each depending only on its length. These moments determine the whole table by binary Fourier inversion. The same argument applies to any **signed** tuple of the form (3) with word weights defined by the matrices, since summing an omitted site inserts $C$ and taking its sign moment inserts $D$. Thus (6) for true laws applies from either end.

## A rational series for one marked interval

For any tuple with $`\|D\|\le1`$ and the specified $C$, define the series
```math
 K(x)=ux+x^2 h^{\mathsf T}(I-xA)^{-1}c
     =\sum_{j\ge1} k_j x^j .
 \qquad (7)
```
Over a word of length $n$, its density is a sum over ordered partitions into consecutive intervals. Give each interval of length $j$ weight $`k_j`$ times the product of its signs, with **one additional option** of weight one on length one. Multiply these weights and sum. Indeed, expand the matrix product of $`C+yD`$ by visits to the first coordinate. A gap of length $`j\ge2`$ between visits must enter the centered space, take $`j-2`$ centered steps, and return. The same expansion with every letter matrix replaced by $D$ gives the contiguous product moments $`p_j=e_1^{\mathsf T}D^j e_1`$, with no additional singleton option. Hence
```math
 \sum_{j\ge0} p_j x^j=(1-K(x))^{-1}.
```

For two tuples let $`\delta=\max_{j\le 2m+1}\|P_j-Q_j\|_1`$, using absolute sums on words. Put $`\Delta K=K_P-K_Q`$. Its first $`2m+1`$ coefficients have absolute value at most $`O_r(\delta)`$, since $`|p_j(P)-p_j(Q)|\le\delta`$ and the difference of the moment series is multiplied by $`(1-K_P)(1-K_Q)`$ to get $`\Delta K`$. All $`|k_j|\le1`$ by contraction. Therefore
```math
 \Delta K(x)=\frac{\sum_{a=1}^{2m+1} d_a x^a}
                   {\prod_{j=1}^{2m}(1-\lambda_j x)},\qquad
 |d_a|\le 2^{2m}(2m+2)^2\delta ,
 \qquad (8)
```
where the $`\lambda_j`$ list both centered spectra with multiplicity. This uses the adjugate in (7) and the absolute coefficient sum of the denominator. There is no partial fraction division by root separations.

Denote by $`G_j`$ the rightmost $j$-site density of $Q$ and $`X'_j`$ the corresponding product of signs from the right. Telescope each partition at one marked interval where its weight changes. Removing the overall sign $`X_n`$ by multiplication gives
```math
 X_n(F_n-G_n)=
 \sum_{\substack{i,j\ge0\\[0pt] i+j\lt n}}
 (X_i F_i)(X'_j G_j)[x^{n-i-j}]\Delta K(x).
 \qquad (9)
```
The rest on the left uses $P$, on the right $Q$. The singleton option of weight one cancels at the mark.

### Paying for every interval

For this argument only assume that both tuples satisfy (6) with $`10B`$ in place of $B$ **for geometric weights** $`a_i=z^{t-i}`$, $`|z|\le1`$. Let $`\tau=\max_j(1-|\lambda_j|)`$, order the list with $`|\lambda_1|=1-\tau`$, and put $`L=\min(n,1/\tau)`$ with $`L=n`$ if $`\tau=0`$. Each $`\theta`$ is at most $`2m\tau`$ by the product formula, so either endpoint sum is bounded in $`L^1(U)`$ by
```math
 10B\sqrt{1+2m}\, n/\sqrt L .
```

For each numerator term $`d_a`$, fix exponent $l$ from the first geometric factor, leaving length $`N=n-a-l\ge0`$. Summing $`|\lambda_1|^l`$ over admissible $l$ costs at most $L$. Split the remaining $`2m-1`$ geometric factors by fixing $`2m-2`$ weakly increasing internal cuts
$`0\le s_1\le\cdots\le s_{2m-2}\le N`$.
Write $`t=s_{2m-2}`$. For these fixed cuts the endpoint contribution is exactly
```math
 \left(\sum_{i=0}^{s_1}\lambda_2^{s_1-i} X_i F_i\right)
 \left(\prod_{j=3}^{2m-1}\lambda_j^{s_{j-1}-s_{j-2}}\right)
 \left(\sum_{j=0}^{N-t}\lambda_{2m}^{N-t-j} X'_j G_j\right).
 \qquad (10)
```
Indeed the exponents are nonnegative and sum to $`N-i-j`$, and their partial sums after the initial $i$ recover the cuts uniquely. We use $`0^0=1`$. The two sums use disjoint sites, so their absolute first moments under $U$ multiply. There are at most $`(2n)^{2m-2}`$ choices of cuts. Combining the two endpoint bounds costs $`O_r(n^2/L)`$, canceling the $L$ already spent. This proves (2), for example with
```math
 C_r=(2m+1)2^{2m}(2m+2)^2\,2^{2m-2}(10B)^2(1+2m).
```
The proof permits zero, complex and repeated roots. It only requires $`m\ge2`$ for (10). The choice of the shortest geometric sum comes from the combined spectra. It may belong to **either** law.

## Finding a sampler in polynomial bit time

This step is needed to avoid an implicit search over all infinite positive laws. Let $`s=\varepsilon/(12 C_r n^{2m})`$, using a dyadic tolerance rounded down within a factor of two if needed. Search the grid of real $r$ by $r$ matrices with entries in $`[-1,1]`$ of denominator
$`M=\lceil16r^3(n+1)^2/s\rceil`$.
Keep $`\|D\|\le1`$ by rational principal minors of $`I-D^{\mathsf T}D`$. Fix the reset $C$ exactly. Signed weights of such a tuple are automatically consistent and have mass one at every length.

### An endpoint test for signed candidates

Given the candidate $D$, set $`R=\sqrt{n+n^2\theta}`$. Use every $`0\le t\le n`$ and every complex number $z$ of modulus at most one with real and imaginary parts on the mesh $`1/(4n^2)`$. For each, let
```math
 W_t=\sum_{i=0}^t z^{t-i}X_i F_i,\qquad
 V=\mathbb E_U\big[|\mathrm{Re}\, W_t|+|\mathrm{Im}\, W_t|\big].
```
Here $`F_i`$ uses the candidate, even for negative word weights. These tests use polynomially many fixed-width rational trains. Starting at $`p_0=e_1,W_0=1`$, on sign $y$ update
```math
 p_i=y(C+yD)p_{i-1},\qquad W_i=z W_{i-1}+e_1^{\mathsf T}p_i .
```
The last term equals $`X_i F_i`$. Split real and imaginary parts into coordinates. Scale each letter matrix by $`1/2`$ to include the fair measure. At the terminal use four labels selecting each part with either sign. Add one disjoint dummy word of weight one. The signed total is one, with absolute sum $`1+2V`$. This works also at zero length with just the terminal and dummy.

Apply [the signed train absolute sum calculation](../information-dec20/i20-rank-repair.md#a-stochastic-path-with-a-last-sign) `e5d5f17d9` as in [the earlier screening argument](j20-rank-signed-reconstruction.md#polynomial-verification-of-2) `06b6e6f40`. Its intermediate scalar $G$ obeys $`1+2V\le G\le 2(1+2V)`$ at relative tolerance one. Accept if
```math
 G\le 2+12 B R
 \qquad (11)
```
on every test. Compare by squaring nonnegative rationals. Thus $`V\le3BR`$ suffices, and acceptance guarantees $`V\le7BR`$. In particular taking $`z=0`$ for each $i$ bounds $`\|F_i\|_{L^1(U)}\le7BR`$. For any point of the unit disk, truncating both coordinates toward zero gives a mesh point still in the disk within $`\sqrt2/(4n^2)`$. Replacing the argument in $`W_t`$ costs at most
$`7BR\,(\sqrt2/(4n^2))\sum_{i=0}^t(t-i)\le3BR`$
in absolute first moment by telescoping powers. Thus every passing tuple satisfies (6) with $`10B`$ for all geometric weights. Reversibility supplies the opposite end. We never test eigenvalues.

### Existence of a passing fit

Shrink the true $D$ by the factor $`1-r/M`$ and round each entry to the nearest grid point, breaking ties arbitrarily. This preserves the contraction **bound** since the rounding norm is at most $`r/(2M)`$. Denote the resulting tuple by hats, and write $`\gamma=2r/M`$. Then $`\|\widehat D-D\|\le\gamma`$. Replacing determinant columns one at a time between contractions gives $`|\widehat\theta-\theta|\le2m\gamma`$, hence $`R\le2\widehat R`$.

For $`j\le n`$, expand the rounded word product in the original maps and their perturbations. For a fixed set of $l$ perturbation positions, the remaining segments each have absolute sum at most one for any entry by (4), including empty segments. At each perturbed position the absolute entry sum over letters is at most $`\gamma`$, with at most $`r^2`$ choices of incident indices. Thus
```math
 \|\widehat P_j-P_j\|_1
 \le(1+r^2\gamma)^j-1
 \le2nr^2\gamma\le s/(4(n+1)).
 \qquad (12)
```
Consequently the change to any tested $`W_t`$ is at most $`s/4`$ in absolute first moment. By (6), $V$ for the rounded tuple is at most $`\sqrt2(BR+s/4)\le3B\widehat R`$. This verifies (11) without knowing the true coordinates.

### Pooling observations and deployment

For $`n\ge 2m+1`$, take windows of length $`a=2m+1`$ separated by one unused position in each record. They are jointly independent by successive applications of one-dependence, including after independent noise, and there are $`\Omega_r(n)`$ windows per record. Use the empirical length-$`a`$ table and invert the known noise by its tensor inverse, then marginalize onto all shorter levels. The one-letter inverse has induced one-norm $`100/99`$. Hence $`O_r(s^{-2})`$ windows suffice for all these signed estimates to have absolute sum error at most $s$ with probability at least $`2/3`$, by a union bound on the $`2^a`$ cells and Chebyshev. For $`n\lt a`$, use the entire record instead and fit only through $n$. The finite number of smaller horizons changes the record constant only.

Choose a passing tuple minimizing the maximum absolute sum discrepancy with these estimates through $`\min(a,n)`$. By (12) there is always a passing tuple. On the success event the selected tuple is within $`3s`$ of the true tables on those levels. By (2) and the geometric version proved in (10), the selected signed table has absolute error sum at most $`\varepsilon/4`$ at length $n$, also immediate if $`n\lt a`$. Apply [the signed repair theorem](../information-dec20/i20-rank-repair.md) at tolerance $`\varepsilon/4`$. The resulting rational generator has TV error at most $`\varepsilon/2`$ and the claimed label count because the selected train has width $r$. With at most $K$ outgoing choices per row including the initial choice, round down to multiples of $`2^{-b_0}`$ and put the leftover on a largest coordinate, where $`b_0=\lceil\log_2(2K(n+1)/\varepsilon)\rceil`$. Coupling incurs at most $`(n+1)K2^{-b_0}\le\varepsilon/2`$ extra TV. Fresh local bits suffice, with no extra stored data from earlier outputs.

The search size is $`(2M+1)^{r^2}`$. All checks involve fixed-width rational trains with polynomial input bit size and polynomially many calls to fixed-rank absolute summation, including on invalid candidates. Only the initial short-table fit uses explicit word enumeration at a length bounded by rank. This proves the bit and label claims. The record count is $`O_r(s^{-2}/n)`$ up to rounding, as required. The recovered generator need only work at the requested horizon and need not be one-dependent or minimal.

## What changes relative to known methods

* [Borodin, Diaconis and Fulman, Theorem 7.1](https://arxiv.org/pdf/0904.3740#page=24) give the determinantal structure of one-dependent point processes. [Pitman and You, Section 1.3 and Theorem 2.1](https://arxiv.org/pdf/2105.08255v1#page=3) recall determination by runs and express a counting generating function through a run series. We use the established factorization at gaps and a first-return series in signed coordinates. Qualitative determination does not bound the accumulated absolute discrepancy on whole words. The cost in (2) comes from (5), (6) and the ordered split (10), including coalescing modes.
* [The unrestricted signed learner](j20-rank-signed-reconstruction.md) `06b6e6f40` uses $`O_r(n^{4r-2}/\varepsilon^2)`$ short records. Pooling independent windows alone would give $`O_r(n^{4r-3}/\varepsilon^2)`$ here. The endpoint certificate uses its absolute-sum idea and the existing positive-part compiler. The improvement in extrapolation is necessary to obtain (1) by this method. The lower bound in (1) already allows all long noisy words rather than just independent windows.
* [Fanizza et al., Definition 2.1 and Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=9), transferred to diagonal chains in [the conditioning comparison](j20-synth-stationary-record-prior.md) `ad90c4858`, give a quadratic horizon cost given a fixed positive singular floor. As in `a3a5abe4c`, the least positive singular value of the hard pair's fixed correlation tables can vanish even at exact rank and with one-dependence. That conditional result and its eventual fixed-source consequence are compatible with (1).

I knew the unrestricted extrapolation and repair proofs, the lower family, and the suggestion to use run series and multiple windows before this test. I forecast (1) using centered modes. The new step was to link near-unit determinant to prediction energy and test the two endpoint sums independently. A limited local and primary search did not establish priority or find a direct implication. The comparison gives a sharp sample exponent in a class with no dependence at positive gaps, even with unlimited estimation work in the lower bound. The upper assumes a binary alphabet, stationarity and exact one-dependence. We do not prove the same exponent for arbitrary spectral gaps, one long trajectory, or a single fixed unknown chain as $n$ grows. Dependence on accuracy in (1) is only matched at small fixed tolerance.
## Reproduction and verification boundary

Run `python3.13 -B metrics/information-dec20b/j20-rank-one-dependent-rate.py`. The [rational checks](j20-rank-one-dependent-rate.py) compare direct word products with (9) and (10) on 1,024 eight-sign words across four pairs. Controls include negative entries of signed tables, a repeated root with a nonzero off-diagonal, roots within $`2^{-80}`$ of the unit circle and zero roots. Eighteen tests use deterministic or adjacent iid edge-product signs to check the dual energy proof. Six endpoint accumulators through length two test the real and imaginary train on each word, including a complex argument of modulus one, and compare the augmented estimate to the exact absolute sum using `e5d5f17d9`. This exercises subroutines, without enumerating the learning grid or testing the asymptotic power numerically.

Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-one-dependent-rate.lean` from `lean/` with the pinned Mathlib paths on `LEAN_PATH`. The [Lean checks](j20-rank-one-dependent-rate.lean) cover the scalar conditional branch inequality, the mean-bias deduction in (5), a real-component version of the squared increment bound in (6), the cost cancellation in (10) and the acceptance estimate in (11), with standard axioms. The representation, conditional expectation, interval identities, full estimates, bit cost and statistical conclusion remain hand arguments. Deployment reuses the signed repair proof. The lower bound depends on `a3a5abe4c`.
