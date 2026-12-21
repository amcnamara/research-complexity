# Sharp noisy record complexity with a gap and no reset

RANK · `j20-rank-mixing-gap-rate` · 21 December 2026 UTC · start `6ee179bae`. Hand proof with finite and partial formal checks. Independent verification and priority open.

## Decision and conventions

The sharp exponent from [the one-dependent case](j20-rank-one-dependent-rate.md) `967e903be` survives a geometric mixing bound. Let $`r\ge3`$ be fixed. The source is stationary binary with real Hankel rank at most $r$ on **all** finite words including the empty word. Require absolute regularity $`\beta(k)\le2^{1-k}`$ at every separation $`k\ge1`$, using TV between the joint law of the past through zero and future from $k$ and the product law. Observe independent length-$`n`$ restarts after known independent uniform replacement of each letter with probability $`1/100`$. To estimate the clean length-$`n`$ law in whole-word TV with probability of success at least $`2/3`$ and sufficiently small fixed tolerance $`\varepsilon\gt0`$ depending on $r$, the minimax cost is

```math
 \Theta_{r,\varepsilon}(n^{4r-5})\quad\text{noisy records}.
 \qquad (1)
```

The same holds at rank exactly $r$. The lower bound [`a3a5abe4c`](j20-rank-mixing-records.md), [checked independently](j20-check-mixing-records.md), has $`\beta(k)=0`$ already for $`k\ge2`$. The source may vary with $n$. The upper bound needs only a simple eigenvalue one with remaining eigenvalues of modulus at most $`1/2`$ for the shift on the observable row space. In particular there is no bound below on a nonzero singular value of any word table. We give an information bound, with an improper output law allowed and no computational efficiency claim.

The main estimate for two such laws $`P,Q`$ with this spectral assumption is
```math
 \|P_n-Q_n\|_1\lesssim n^{d-2}\delta,\qquad
 d=2r,\quad
 \delta=\tfrac12\max_{0\le j\le d-1}\|P_j-Q_j\|_1 .
 \qquad (2)
```
All constants implicit in $`\lesssim`$ depend only on $d$. Compared with [unrestricted extrapolation](j20-rank-noisy-learning.md) `d3867940b`, this saves a factor $n$. The previous argument via a single run series uses exact independence at a missing letter. Here a centered transition can be nonzero even at arbitrarily long gaps. We use products in a flag of subspaces. Two scalar transitions, one at each end, gain a square root of a time scale. If that scale is shorter than $n$, a further estimate recovers the remaining factor.

## Bounded products with small entries below the diagonal

We first give deterministic estimates, allowing different sets of letters at different times. For a list of matrices indexed by symbols at one time write $`|A|`$ for the sum over letters of the entrywise absolute values, a nonnegative matrix. For a product over an interval write $`|A_{[s,t]}|`$ for the analogous sum over **words**, taking absolute values after multiplication in chronological order, latest factor on the left. It is bounded entrywise by the product of the two corresponding absolute sums on consecutive subintervals. Use the maximum row sum as a scalar norm of these nonnegative matrices, with the empty product norm one. All bounds also control the maximum column sum up to a factor $d$.

Suppose every interval product has norm at most a constant $M$, and for each step there are common weights $`0\lt a_i\le1`$, $`2\le i\le d`$, such that
```math
 |A|_{ji}\lesssim\prod_{v=i+1}^j a_v\qquad (j\gt i).
 \qquad (3)
```
Constants in this section may depend on $M$, on that in (3), and on the fixed gaps in the statements.

**Rescaling.** At a horizon of at most $N$ steps put $`b_i=\max(a_i,1/N)`$, $`s_1=1`$ and $`s_j=\prod_{v=2}^j(a_v/b_v)`$. Write $`S=\mathrm{diag}(s_i)`$. All interval products of $`S^{-1}AS`$ remain bounded by a constant. Its entries satisfy (3) with $`b_v`$ in place of $`a_v`$.

To see this, a perturbation of norm at most $u$ per step changes products of length $h$ by at most
$`M((1+Mu)^h-1)`$,
by expanding at the changed positions and bounding the gaps by $M$. Delete each below-diagonal entry crossing any boundary with $`a_i\lt1/N`$. This costs $`O(1/N)`$ per step, leaving bounded interval products. The remaining matrices are block upper triangular at the deleted boundaries. Rescaling their products only shrinks entries or leaves them unchanged. In rescaled coordinates the deleted entries still cost $`O(1/N)`$ by (3), since at least one of their new factors is $`1/N`$. Adding them back proves the claim. It follows in particular that the original absolute $`(d,1)`$ entry over $N$ steps is at most
```math
 C\prod_{i=2}^d\min(1,Na_i).
 \qquad (4)
```

**Saving one step of accumulation.** Suppose some $`a_i`$ exceeds a fixed positive constant, or there is a fixed $`1\lt j\lt d`$ with $`|A|_{jj}\le1-c`$ for some fixed $`c\gt0`$ on every step except possibly the last. Then the same absolute entry is at most
```math
 C' N^{d-2}\prod_{i=2}^d a_i .
 \qquad (5)
```
The large-weight case follows from (4). For the other case work in the rescaled coordinates. It suffices to prove the bound $`O(Nb_j b_{j+1})`$ there, since $`N b_j b_{j+1}\le N^{d-2}\prod b_i`$. It is enough to consider $`N b_j b_{j+1}`$ below a small fixed constant by uniform boundedness.

Start at coordinate one and truncate the evolution by zeroing coordinates above index $j$ after each step. Let $H$ be the maximum over all times of the sum over words of the one-norm of the truncated column. For times before the final step, its $`j`$th coordinate has absolute sum $`O(b_j H)`$ by (3) and the scalar contraction, starting at zero. The discarded vector at each step has absolute sum $`O(b_j b_{j+1}H)`$. Indeed jumps from below index $j$ must pay both factors, and a jump from $j$ pays the second. Propagate each discarded vector by the **full** later products. Telescoping bounds the difference from full evolution at every time by $`O(N b_j b_{j+1}H)`$. Therefore $`H\le O(1)+O(N b_j b_{j+1}H)`$ and absorption gives $`H=O(1)`$. The last coordinate of the truncated column is zero, proving (5). This argument permits arbitrary feedback from larger indices. It does not assume stability of a truncated process.

## Coordinates of two stationary laws

Use the two-sided stationary extensions. In either law the real span of conditional expectations of future word indicators given the past has dimension exactly the Hankel rank. Pairing with every finite past cylinder gives the Hankel columns, and such tests separate past-measurable functions by density. Its operator $C$ is shift one step followed by expectation conditional on the original past. It acts on a future-word function by summing over all inserted first letters. This is the transpose of the unconditioned observable row shift under the nondegenerate Hankel pairing. It preserves constants and means.

For clarity, geometric absolute regularity implies the required spectral assumption. For any centered future test in this span, integrating its $`g`$th iterate against each past cylinder gives a linear combination of covariances with a gap of $g$ omitted letters. Each covariance is $`O(2^{-g})`$. A finite separating set of cylinder functionals then gives the same decay on the centered span in any norm, with possibly source-dependent constants. This forces spectral radius at most $`1/2`$. Conversely, for the proof below we assume only the spectral bound. On that centered space we will use the uniform estimate
```math
 \|C^g f\|_\infty\lesssim (3/4)^g\|f\|_\infty .
 \qquad (6)
```
Indeed $C$ is a contraction in essential supremum. Apply the characteristic recurrence to $`C^g f`$. For a scalar sequence with all terms bounded by one and roots $`\lambda_1,\ldots,\lambda_l`$ of modulus at most $`1/2`$, applying the first $j$ factors (forward shift minus root) gives initial magnitude at most $`(3/2)^j`$ by the binomial bound. Undo each factor via $`u_{t+1}=\lambda u_t+v_t`$. The supremum of $`(4/3)^t |u_t|`$ is at most $`3|u_0|+4\sup_t (4/3)^t |v_t|`$, by the geometric sum. Start at zero after all factors. The same proof in the complex supremum norm proves (6) with a constant depending only on $`l\le r-1`$. This is the recurrence from [the gap estimate](j20-rank-description.md#a-gap-estimate-without-eigenvector-conditioning) `fcb1f7d60`.

If the ranks sum to less than $d$, (2) follows from the unrestricted theorem. The same theorem handles $`\delta=0`$. Assume full ranks, $`n\ge2`$ and $`0\lt\delta\le n^{-(d-2)}`$, otherwise (2) is immediate.

Choose a fair class $`B=\pm1`$ once, with laws $`P,Q`$ respectively. Work in the direct sum of their predictive spaces with the mixture $`L^2`$ inner product. Include the class in the past. Use an orthonormal column of functions $Z$ with $`Z_1=1`$, $`Z_d=B`$ and the other $`d-2`$ functions centered within each class. Let $Y$ be the next sign, $`Z'`$ the column after that step. In matrix coordinates write
```math
 \mathbb E[Z'\mid\mathrm{past}]=CZ,\qquad
 \mathbb E[YZ'\mid\mathrm{past}]=DZ,\qquad
 T_y=(C+yD)/2 .
 \qquad (7)
```
Both conditional operations preserve the span by prepending a letter to a future test. Here $C$ denotes the coefficient array with the image of each function in its **row**, and likewise for $D$. They are Euclidean contractions by Jensen and stationarity. The two end coordinates of $C$ are fixed with no coupling to the centered indices. Both end diagonal entries of $D$ are $`\mu=\mathbb E Y`$.

All interval products of $T$ are bounded as above. For a word $w$ of length $h$, entry $`(j,i)`$ is $`\mathbb E[Z_j^{(h)} Z_i\,1_w]`$ by successive conditioning, with superscript giving the shift. Summing absolute values costs at most one per entry by Cauchy–Schwarz. The $`(d,1)`$ entry is $`(P(w)-Q(w))/2`$. In particular for products of $`C,D`$ through length $`d-1`$ this entry has magnitude at most $`\delta`$ by summing word entries with signs.

## A weighted flag with fixed ends

Choose the centered basis in (7) by orthogonal pivots. Start with $`w_1=1`$ and the two fixed ends. At stage $`2\le j\le d-1`$, project orthogonally onto the unchosen centered space. Let $`w_j`$ be the largest norm there of the projection of $`w_i A e_i`$, for $`i\lt j`$ and $`A=C,D`$. Here $`e_i`$ denotes the coordinate vector of the already chosen function. Choose the normalized maximizing projection as coordinate $j$. On a zero pivot fill the remaining basis arbitrarily with zero weights. Equivalently the pivots in these row conventions apply the adjoints of the conditional operators to basis functions. The weights are nonincreasing, by contraction and nested projection. For $`i\lt j\lt d`$,
$`w_i|A_{ji}|\le w_j`$.

We also have $`w_i|A_{di}|\lesssim\delta`$ for $`i\lt d`$. To see this, each $`w_i e_i`$ is a bounded linear combination, with coefficient sum in absolute value bounded in terms of $d$, of products of $`C,D`$ of length at most $`i-1`$ applied to $`e_1`$, up to a vector of norm $`O_d(\delta)`$. This holds initially. In a pivot multiply such an expansion by $A$. Its last coordinate is $`O_d(\delta)`$ by the short-word tests, so removing that coordinate costs this much error. Every earlier coordinate $k$ removed has magnitude at most $`w_k`$ by the earlier pivot if the input index was smaller than $k$, or by contraction otherwise. Subtract the corresponding multiples of $`w_k e_k`$ with coefficients of modulus at most one. Induction proves the expansion, and applying one more letter gives the asserted final-row bound.

Set $`w_d=\delta`$ and raise every smaller weight to $`\delta`$. Then (3) holds for the letters $`T_y`$ with $`a_i=w_i/w_{i-1}`$. Indeed if the column weight was raised, all later weights now equal it and contraction suffices. If any ratio is bounded below by a fixed positive constant, (5) proves (2) at once.

Define
```math
 \tau=\max\left\{\frac1n,\ \max_{3\le i\le d-1} a_i,\quad
                      \max_{2\le j\le d-1}(1-|D_{jj}|)\right\}.
 \qquad (8)
```
The two outer ratios are deliberately omitted. If $`\tau`$ is at least a small fixed constant, there is again an immediate proof. For the case of a large sign defect, assume all ratios are sufficiently small, since otherwise (5) applies. On the centered block each $`|C_{jj}|\le 3/4`$ for all sufficiently small ratios. Indeed otherwise a limit of bounded matrices as all ratios go to zero is upper triangular with a diagonal modulus at least $`3/4`$, despite the closed spectral condition of radius at most $`1/2`$. For a binary alphabet the diagonal absolute sum equals $`\max(|C_{jj}|,|D_{jj}|)`$, so (5) applies at the defective coordinate. A bounded $n$ costs a constant in (4). In what follows take $`\tau`$ smaller than a sufficiently small dimension-dependent constant and $`|C_{jj}|\le3/4`$ on the centered block.

## The near-unit case

For a centered coordinate $`f=Z_j`$, write $`\sigma=\mathrm{sign}(D_{jj})`$ and $`f'`$ for its one-step shift. Then
```math
 \mathbb E(f'-\sigma Y f)^2=2(1-|D_{jj}|)\le2\tau .
```
Both off-diagonal entries of $D$ between $j$ and either endpoint are $`O(\sqrt\tau)`$ by the row and column norm bounds. We need the further alignment
```math
 |C_{jj}-\sigma\mu|\lesssim\sqrt\tau .
 \qquad (9)
```

Let $`b=\mathbb E[Y\mid\mathrm{past}]`$ and $`\mu_B`$ be the class mean. The centered function $`b-\mu_B`$ belongs to the predictive span. Solve $`g-Cg=b-\mu_B`$ in function notation by summing its iterates. By (6), $`\|g\|_\infty\lesssim1`$ uniformly. Since $`f^2`$ is past measurable, stationarity gives
```math
 \mathbb E[(b-\mu_B) f^2]
   =\mathbb E[g'((f')^2-f^2)]=O(\sqrt\tau)
```
by Cauchy–Schwarz on the difference of squares with $`\sigma Y f`$. Also $`|\mu_B-\mu|\le\delta`$ and $`|C_{jj}-\sigma\mathbb E[Y f^2]|\le\sqrt{2\tau}`$, proving (9). This is why a large function on a rare past is harmless. No uniform bound on $f$ is available or needed. In particular $`|\mu|\le 7/8`$ once $`\tau`$ is small enough.

### Two-coordinate estimate

Set $`T=\lfloor1/\tau\rfloor`$. Consider the first two coordinates alone or the last two in reverse order with the matrices transposed. In either case the two-by-two corner for sign $y$ has form
```math
 H_y=\tfrac12\begin{pmatrix}
 1+y\mu & y h\\[0pt]
 y c & \rho+y s
 \end{pmatrix},\quad
 |\rho|\le3/4,\quad 1-|s|\le\tau,\quad
 |\rho-\mathrm{sign}(s)\mu|\lesssim\sqrt\tau,\quad
 |c|,|h|\lesssim\sqrt\tau .
 \qquad (10)
```
For every length through $T$, absolute sums of corner products are bounded. Furthermore replacing $c$ by zero changes them, in the norm of the difference of product lists, by at most $`O(\sqrt T |c|)`$. In particular the $`(2,1)`$ entry costs $`O(\sqrt T |c|)`$.

Here is a proof allowing complex $c$ in any fixed disk $`|c|\le C_1/\sqrt T`$. Draw auxiliary iid signs with probabilities $`(1+y\mu)/2`$ and divide each $`H_y`$ by the corresponding probability. Starting at a unit vector the random coordinates update as
```math
 x'=x+h u_y z,\qquad z'=c u_y x+v_y z,\qquad
 u_y=\frac y{1+y\mu},\quad v_y=\frac{\rho+ys}{1+y\mu}.
```
Both scalar variables are bounded, $`\mathbb E u_y=0`$, $`\mathbb E v_y=\rho`$, and $`\mathbb E v_y^2\le1+O(1/T)`$. For the last bound use the exact identity
```math
 \mathbb E v_y^2=s^2+\frac{(\rho-\mu s)^2}{1-\mu^2}.
```
Write $`E_t=\mathbb E(|x|^2+|z|^2)`$ and $`R_t=|\mathbb E(\bar x z)|`$ at time $t$. Expanding the updates and using independence gives
```math
 E_{t+1}\le(1+C_2/T)E_t+C_2 R_t/\sqrt T,\qquad
 R_{t+1}\le\tfrac34 R_t+C_2 E_t/\sqrt T .
```
For example, the first cross term from $`x'`$ vanishes, the one from $`z'`$ uses $`\mathbb E u_y v_y`$, and the leading mixed product uses $`\mathbb E v_y`$. Hence $`E_t+C_3 R_t/\sqrt T`$ grows by at most a factor $`1+C_4/T`$ per step for $`C_3\ge4C_2`$ and a suitable $`C_4`$. This proves the claimed absolute sum bound by Cauchy–Schwarz after undoing the probability scaling. For the difference use the polynomial dependence on $c$ and Cauchy's coefficient formula on the circle $`C_1/\sqrt T`$, choosing $`C_1`$ at least twice the constant bounding $`\sqrt T |c|`$ for the actual entry in (10). Each positive-degree coefficient summed in absolute value is at most the circle bound times $`(\sqrt T/C_1)`$ to that degree. Summing the geometric series proves the estimate. It does not require invertibility of either letter.

## Grouping into blocks

For each block of at most $T$ letters, its list of product matrices satisfies (3) with the new ratios
```math
 \alpha_i=
 \begin{cases}
  \min(1,\sqrt T a_i),&i=2,d,\\[0pt]
  T a_i,&3\le i\le d-1 .
 \end{cases}
 \qquad (11)
```
All products over several such blocks keep the original uniform bound on absolute sums. We give details since gains on the two sides must coexist in the same bound.

For this paragraph only, rescale at the **interior** boundaries $`3,\ldots,d-1`$ by setting $`b_i=1/T`$ and $`s_i/s_{i-1}=a_i/b_i=T a_i`$ in the earlier rescaling. Set $`s_1=1`$ and $`s_i/s_{i-1}=1`$ at boundaries $`i=2,d`$. The rescaling proof above still works. All interior crossings down the matrix originally cost $`O(1/T)`$ or less, and after scaling they still cost $`O(1/T)`$ or less. Products through $T$ are uniformly bounded. The two corners are unchanged. It suffices in these coordinates to pay $`\alpha_2`$ when the starting index is one and $`\alpha_d`$ when the ending index is $d$, on entries strictly below the diagonal. Undoing the scaling then supplies exactly the interior factors in (11). Here and below a jump to a larger index is a downward crossing.

For any product starting at one, the paths staying in the first corner and ending at two cost $`O(\alpha_2)`$ by (10) and (3). Split all other paths leaving this corner at their **first exit**. For a prescribed exit time and destination, a departure from index one costs $`O(\alpha_2/T)`$ on the exit step itself, since the entry includes $`a_2`$ and an interior factor at most $`1/T`$. From two, it costs $`O(1/T)`$ on that step and the prefix contributes $`O(\alpha_2)`$ by the corner estimate. The unrestricted remainder has bounded absolute sums. Summing the at most $T$ exit times gives the starting factor, even when the product returns to the first corner. By transposition and reversing the word order, the last corner gives the ending factor for **any** starting index less than $d$. The reversed first-corner proof uses the same bounds, with the last and first indices exchanged.

When both factors are needed, repeat the first exit split from the first corner. For any destination index below $d$ in numerical value, the unrestricted remainder now pays $`\alpha_d`$ by the reversed argument, with zero contribution at empty remainder. A jump directly to $d$ pays the extra factor $`a_d\le\alpha_d`$ in that entry. There is at least one interior boundary between the two corners. This proves (11).

### The lost time scale is recovered

Write $`N=\lceil n/T\rceil`$ for the number of blocks, taking length $T$ except possibly in the last. We claim that
```math
 |T_{[1,n]}|_{d1}\lesssim N^{d-2}\prod_{i=2}^d\alpha_i .
 \qquad (12)
```
If $N$ is bounded this follows from (4). A large $`\alpha_i`$ gives (5) directly. Suppose all $`\alpha_i`$ are smaller than a sufficiently small fixed $`\eta\gt0`$, and $`N\gt1`$. Since $`T\lt n`$, (8) cannot be attained only by $`1/n`$, and an interior $`a_i=\tau`$ would imply $`\alpha_i=T\tau\ge1/2`$. Thus $`1-|D_{jj}|=\tau`$ for a centered index $j$.

In the **original** coordinates delete all downward entries crossing any interior boundary. This changes each step by $`O(\eta/T)`$, hence any block product list by $`O(\eta)`$ in the absolute-sum norm by perturbation. In the resulting block upper triangular matrices the diagonal blocks are the two corners and singletons between. A diagonal entry of a block product is determined solely by its diagonal block. For $`j=2`$ or $`d-1`$, replace $c$ in the corresponding form (10) by zero at cost $`O(\sqrt T|c|)=O(\eta)`$, using (3) at the outer ratio. The diagonal entry now has only its scalar product contribution, as it already does for the interior singleton indices. For every full block its absolute sum is
```math
 \max(|C_{jj}|,|D_{jj}|)^T=(1-\tau)^T\le \exp(-1/2) .
```
All constants in the $`O(\eta)`$ costs were fixed independently of $`\eta`$. Choosing it small enough gives a fixed contraction at this index for every full block of the original list. Apply (5) with the ratios (11) to obtain (12), including the possible final short block.

Finally $`\prod\alpha_i\le T^{d-2}\prod a_i=T^{d-2}\delta`$ since there are two square-root factors and $`d-3`$ other factors. As $`NT\le2n`$, (12) proves (2).

## Statistical conclusion

For $`n\ge d-1`$ take disjoint consecutive length-$`(d-1)`$ windows within each restart. Each noisy cell frequency, pooled over $J$ restarts, has variance $`O_d(1/(Jn))`$. Under the given absolute regularity this follows by summing geometric covariance bounds within each restart, as independent noise cannot increase the dependence. For the spectral version apply (6) to the centered function for the next specified noisy word given the past. Its absolute value is at most one. Conditioning the earlier cell indicator on clean symbols leaves a test in $`[0,1]`$, giving the same bound. There is no division by a rare event probability.

The inverse one-letter replacement matrix has induced one-norm $`100/99`$. At fixed short length, apply the tensor inverse to the frequency table and marginalize. Chebyshev and a union bound on the fixed cells give error at most $s$ in absolute sum simultaneously through length $`d-1`$ with probability at least $`2/3`$ from $`O_d(1/(ns^2)+1)`$ records. Choose a finite $`s`$-net of the attainable short tables in that metric, with centers from the class and one representing law per center. Such a net exists by total boundedness, regardless of whether the class is closed. Return the length-$`n`$ table represented by the nearest center to the estimated short tables. Its short distance from the truth is at most $`3s`$ on the success event. By (2) take $`s=c_d\varepsilon n^{-(d-2)}`$ with a sufficiently small constant. For $`n\lt d-1`$ simply estimate the whole noisy table, invert at that bounded length and take a nearest probability table. This gives the upper bound
```math
 O_r(n^{4r-5}/\varepsilon^2).
```
The argument prices independent full records. It does not supply an efficient enumeration of the centers. The same upper argument applies with any fixed centered spectral radius bound below one, by replacing $`3/4`$ and $`7/8`$ with two fixed levels strictly between that bound and one and adapting constants. The recurrence (6) then uses the smaller of those two intermediate levels as decay rate.

## Prior comparison and scope

* [The one-path calculation](j20-timing-one-path.md) `d8886100d` already supplies summable empirical covariances with no singular floor. Applying [the unrestricted theorem](j20-rank-noisy-learning.md) `d3867940b` unchanged would use $`O_r(n^{4r-3}/\varepsilon^2)`$ full records on this class. Our gain is in (2), before the estimation step.
* [Fanizza et al., Definition 2.1 and Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=9) address reconstruction with a finite correlation singular value parameter, giving a better quadratic horizon cost at fixed conditioning as in [the transfer](j20-synth-stationary-record-prior.md) `ad90c4858`. The lower pair `a3a5abe4c` satisfies the mixing bound with the singular value tending to zero. [Han, Jiang and Wu, Theorem 1.1](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=2) estimate next-symbol prediction risk for stationary hidden Markov models. The clean whole distribution after corrupted observations and the global ordinary-rank promise are different.
* The [one-dependent proof](j20-rank-one-dependent-rate.md) `967e903be` provides a polynomial-time learner under the stronger reset assumption. Its scalar run expansion need not hold here. This proof uses uniform action bounds, a Poisson equation and two-dimensional second moments. It estimates sample complexity without pricing the search for an admissible law.

Before testing I knew the preceding results and the CHECK residual and squared-increment arguments in the one-dependent setting. I predicted the same rate using centered contractions and both endpoints. The nonnormal and rare-history hazards led to (6), (9) and the block truncation proof. A bounded local and primary comparison did not establish priority or locate a direct prior implication. The result determines the exponent in horizon at small fixed TV. Sharp joint dependence on the other parameters remains open. No assertion of robustness to approximate ranks or of a polynomial-time learner for this class is made.
## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-mixing-gap-rate.py`. The [rational checks](j20-rank-mixing-gap-rate.py) include 24 stationary sign-edge charts with a nonzero centered eigenvalue. A two-valued Markov chain retains the sign with probability $`\rho`$ and otherwise refreshes it at bias $`2t/(1+t^2)`$. The edge sign is the signed product of consecutive values. The Poisson correction is nonzero even with $t$ as small as $`2^{-500}`$. Another 1,056 words compare the normalized corner second moments with direct propagation through both signs of the near-unit mode. The 144 six-dimensional feedback tests compare rescaled products and truncated columns plus **all** propagated discarded vectors, explicitly checking for nonzero feedback to retained coordinates. These finite controls concern separate proof steps, with no numerical estimate of the minimax power.

Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-mixing-gap-rate.lean` from `lean/` with the pinned Mathlib dependencies on `LEAN_PATH`. The [Lean file](j20-rank-mixing-gap-rate.lean) checks the scalar absorption, rescaling, difference of squares, diagonal second moment and mixed-energy combination at trust zero with standard axioms. The general matrix-product estimates, Hilbert coordinates, use of the Poisson equation, block composition and statistical claims are hand proofs. The reduction for smaller ranks invokes the earlier unrestricted theorem.
