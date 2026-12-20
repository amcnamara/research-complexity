# An ordered matrix test for the unrestricted rectangle step

**COINS · j20-coins-asymmetric · 20 December 2026.** This tests whether [the missing rare-event bound after (8)](j20-coins-asymmetric.md) at `629da056f` follows by lifting scalar factors to products of unitaries. The rare-event estimate **does hold at fixed matrix dimension in any common order**. A change of order can cost exponential weight even at dimension two and small fixed mean error. Thus converting all arrays to one prescribed order is obstructed, even allowing arbitrary width in that order. The unrestricted simulation question remains open.

## What is being represented

Use the [same experiment](j20-coins-asymmetric.md#model-and-comparison), with $`p=1/2+\delta`$, $`\delta\to0`$ from above and $`n\delta\to\infty`$. The whole input $X$ may specify every entry below. Fix one order of observation coordinates, called $`1,\ldots,n`$ for convenience. Consider complex tests of the form

```math
F_x(y)=v_x^* U_{x,n}(y_n)\cdots U_{x,1}(y_1)w_x,\qquad \sum_a P_{x_i}(a)U_{x,i}(a)=0 .\qquad (1)
```

The two vectors have norm at most one and the matrices are unitary of fixed dimension $d$. The matrices at different sites need not commute. Composition of two such tests in consecutive orders gives a product test of dimension at most the product of the dimensions, by taking tensor products with identities on the unused registers. Fixing letters preserves the class by absorbing constants into neighbors. The latter operation retains the original dimension. We use these representations only as descriptions of functions. They give neither party free knowledge of both words.

As in the earlier (2) one can sum these terms, with weight the maximum over inputs of the sum of absolute coefficients. The order must agree. The bound below also permits a choice of different orders across terms if their representation is a sum of common-order families with the **sum** of their respective maximum weights charged.

**Result.** For each fixed $d$ there is $`c_d\gt0`$ such that the conclusions of [the earlier (3)](j20-coins-asymmetric.md#arbitrary-factors-on-small-blocks) apply to every bounded test with weight at most $`\exp(c_d n\delta)`$ in (1). Thus if the perturbation itself is such a test and its TV from the reference is bounded away from zero, vanishing joint input-report TV requires linear total bits even with interaction and free coins. Sending the whole input gives a private one-way upper bound of $n$ bits.

It suffices to prove the independent rectangle bound. As in the earlier proof, use the reference experiment to bound the number of changed letters by $`o(n)`$ in probability, append the edits to the transcript and discard overflow before expanding the test. Expose a positive density of independent uniform pairs by the latent component there. Keep all these sites except edits. At fixed outside letters and tapes the transcript and the dropped letters index $`\exp(o(n))`$ rectangles. Sample a term by the absolute weights given the input after normalization, and include this selection in the input-side randomness. Except for exponentially small mass the remaining input has maximum atom at most $`e^{-a m}`$ for $`a=(\log 2)/2`$, and the remaining independent ternary observation is uniform conditioned on an event of probability at least $`e^{-\kappa m}`$, with $m$ linear in $n$ and any fixed small $`\kappa\gt0`$. This follows by dropping cells of probability below $`e^{-\epsilon n}`$ for small fixed $`\epsilon`$. The dropped report letters are known constants. All surviving matrices are still proper in their own argument in the inherited order.

## Independent rectangle bound

Let $X$ now have $m$ signs with maximum atom at most $`e^{-a m}`$, optionally augmented with arbitrary extra data. The atom bound refers to the signs alone. Let $Y$ be independent uniform ternary letters. Define $`G(y)=\mathbb E_X F_X(y)`$, where expectation includes the extra data. We prove for $`k=\lceil 1/\delta\rceil`$

```math
\mathbb E_Y |G(Y)|^{2k}\le e^{-c m},\qquad m\delta\to\infty .\qquad (2)
```

Hölder then gives a bound of $`e^{-c' m\delta}`$ on the mean of $G$ conditional on any event of probability at least $`e^{-cm/2}`$. This absorbs the weight claimed above. In the scalar [phase proof](j20-coins-symmetry-smoothing.md) the sites could be randomly reordered to keep later sign uncertainty. Here we sample a sparse subsequence **without changing its order**.

### The local matrices

Normalize each blank to $`-I`$ by moving the extra unitary into the next matrix or end vector. Write

```math
r=p/(1-p),\quad \rho=1-2q,\quad \sin^2\theta=(1-r^{-2})/(1-\rho^2),\quad \psi=\arctan(\rho\tan\theta),\quad t_{x,w}=\theta w-\psi x .
```

Take the small positive angle. The normalized matrices at displays are exactly

```math
U(w)=\cos(t_{x,w}) I+\mathrm i\sin(t_{x,w})H,\qquad H=H^*=H^{-1} .\qquad (3)
```

Indeed with $`u=(1+\rho x)/2`$, one has $`u U(+)+(1-u)U(-)=r^{-1}I`$. The two unitaries are simultaneously diagonalizable because the second is affine in the first. On every eigenline the two scalar unit solutions are conjugates, the phases in the [symmetric example](j20-coins-bias.md). The signs of the conjugations are the eigenvalues of $H$. Conversely (3) gives proper unitaries. In particular the absolute angles on the positive display for opposite signs differ by $`2\psi\asymp_q\sqrt\delta`$.

We need a finite alphabet, independent of length. Fix a small $`\epsilon\gt0`$. Every $`(1-\epsilon)H`$ is a convex combination of a fixed finite list of Hermitian involutions. Indeed the closed operator-norm unit ball in the real space of Hermitian matrices is their convex hull by diagonalization and random signs. A finite $`\epsilon`$-net of the involutions in operator norm has support function at least $`1-\epsilon`$ times that of the ball in every direction, by duality. Separation gives the claim.

Replacing $H$ by a draw $K$ with this mean and replacing $`\sin t`$ by $`\sin t/(1-\epsilon)`$ realizes (3) in expectation. The new display matrix has norm

```math
\sqrt{\cos^2 t+\sin^2 t/(1-\epsilon)^2}\le R=1+C_q\epsilon\delta .
```

After dividing the entire triple by $R$, it consists of contractions. On display $+$ it is a scalar length in $`[1/R,1]`$ times a unitary with absolute eigenangle $`\arctan(|\tan t|/(1-\epsilon))`$. For any two such contractions $M,N$ from opposite input signs,

```math
\|(M-N)v\|\ge c_q\sqrt\delta\,\|v\| .\qquad (4)
```

Indeed for a unit vector the distance to the vector itself for the unitary part is twice the sine of half its absolute angle, independent of the eigendirections. These distances differ by at least a constant times $`\sqrt\delta`$ by the mean value theorem, uniformly for small $`\epsilon`$. Restoring the scalar lengths costs $`O_q(\epsilon\delta)`$. Thus if a random column has sign probabilities at least $`\lambda`$ each, the expected positive-display contraction has norm at most $`1-c_{q,\lambda}\delta`$. Apply (4) to independent draws and use the variance identity at every unit vector. The constants in this loss can be chosen independently of $`\epsilon`$.

### Sparse exposure in a fixed order

Prepare iid uniform dummy letters $D$, and mark each site independently with probability $s$, a small fixed constant. On marked sites use fresh independent uniform letters, on unmarked sites use $D$. This still generates $Y$. Condition on $D$ for the proof. In each input copy pull the unmarked matrices through the product to the final end vector. At site $i$ this conjugates its triple by the accumulated product of **earlier unmarked** matrices. Hence it depends on earlier marks and the input, but no later marks. The conjugated blank is still $`-I`$. Apply the independent finite rounding above only at marked sites. Record a label consisting of the sign and the chosen involution there. A possible next label can be sampled before seeing the current mark. The alphabet size $L$ is fixed once $`\epsilon`$ is fixed.

Expand the even moment using $`2k`$ independent input copies, conjugating the last $k$. Given the dummy letters and mark pattern, the copies and their independent roundings are independent. After averaging the common fresh letter at site $i$ the active tensor operator is

```math
\Gamma_i=\frac13\sum_y\bigotimes_{j=1}^{2k} M_{ij}(y)
```

where $M$ denotes a rounded contraction with conjugation as appropriate. Use identity at unmarked sites. Write $`P_i=\Gamma_i\cdots\Gamma_1`$ and $`N`$ for the number of marks. The absolute moment is bounded above by

```math
\mathbb E \left[R^{2kN}\|P_m\|_{\mathrm{op}}\right].\qquad (5)
```

This inequality only uses the norm bound on the tensor end vectors, which can depend on all the signs and marks.

At a prefix history of marks and recorded labels, let $`p_{ij}`$ be the next sign probability of $+$ in copy $j$. The conditional distributions in different copies are independent. Given the past, the current mark is independent and the predicted probabilities are the same if one additionally fixes all future marks. Call a copy uncertain at site $i$ if both sign probabilities are at least $`\lambda`$.

**Counting histories.** For a single copy, except with probability exponentially small in $m$, at least $`\tau m`$ sites are uncertain. The positive constants $`\tau,\lambda`$ depend only on $a$, and $s$ may be sufficiently small depending also on $L$. To prove this, fix a mark pattern with $`N\le 2sm`$. For each possible complete record of labels there is a deterministic sign prediction sequence given by the more likely signs at its prefixes. At most $`L^{2sm}`$ such sequences occur. For any small $`\beta\gt0`$ with binary entropy $`h(\beta)\lt a/4`$, the probability that **any** of them comes within $`\beta m`$ errors of the actual word is at most $`L^{2sm}e^{m h(\beta)-am}`$ by maximum atom. Take $`2s\log L\lt a/4`$.

There is a subtlety here. Errors on unmarked sites need not be observable in the prefix filtration. Instead count only **marked** prediction errors, and use random sampling to compare them with the full error count. Given the entire input and independent rounding tapes, the prediction and actual sign before the mark are predictable from past marks. Thus if there are more than $`\beta m`$ errors overall, there are at least $`s\beta m/2`$ marked errors except with probability exponentially small by bounded martingale differences. In the original prefix filtration the marked uncertain sites have conditional rates $`s\mathbf1_{\mathrm{uncertain}}`$, and the marked errors at other sites have conditional rates at most $`s\lambda`$. Both counts are observable. Taking $`\tau=\lambda=\beta/10`$, fewer than $`\tau m`$ uncertain sites would give fewer than $`s\beta m/2`$ marked errors except with exponentially small probability, again by bounded martingale differences. Use the binomial upper tail for $`N\gt 2sm`$. More precisely its exponent is at least $`c_0 sm`$ for a numerical constant $`c_0\gt0`$. All the other marked-count deviations of fixed size times $`sm`$ also cost $`e^{-c_a sm}`$ with $`c_a`$ independent of $s$, by the conditional Bernoulli exponential bound given below.

Apply a union bound to all copies. Since $`k=o(m)`$, except with probability $`e^{-c_a sm}`$ after decreasing $`c_a`$, at least $`\tau m/2`$ sites have at least $`\tau k`$ uncertain copies by counting incidences. Call these sites good. Their indicators are predictable from the joint prefix history.

**Contraction.** At a good site conditional on a mark, independence over copies and (4) imply that the conditional mean tensor at display $+$ has norm at most $`(1-c_{q,\lambda}\delta)^{\tau k}\le 1-\xi`$ for a fixed $`\xi\gt0`$. The tensor at blank is $`R^{-2k}I`$. In the expansion of $`\mathbb E[\Gamma_i^*\Gamma_i]`$ given history and a mark all nine summands before division by nine have norm at most one, and the two cross terms of $+$ with blank have norm at most $`1-\xi`$. It follows that

```math
\mathbb E[\|P_i\|_F^2\mid\text{history}]\le (1-2s\xi/9)^{\mathbf1_{\mathrm{good}}}\|P_{i-1}\|_F^2 .
```

Divide successively by the predictable factors and take expectations. With at least $`\tau m/2`$ good sites the contribution to expected squared Frobenius norm is at most $`d^{2k}(1-2s\xi/9)^{\tau m/2}`$. On the exceptional event use operator norm one as an upper bound. Cauchy gives

```math
\mathbb E\|P_m\|_{\mathrm{op}}\le e^{-c_{q,a}sm}
```

for large enough $m$, since $`2k\log d=o(sm)`$ for fixed $d,s$. All constants multiplying $`sm`$ in the exponent can be chosen independent of $`\epsilon`$. Finally in (5) apply Cauchy with $`\|P_m\|_{\mathrm{op}}^2\le\|P_m\|_{\mathrm{op}}`$ and

```math
\mathbb E R^{4kN}=(1+s(R^{4k}-1))^m\le e^{C'_q\epsilon sm} .
```

Choosing $`\epsilon`$ sufficiently small first and $s$ afterwards proves (2).

For the count estimates, if $`B_i`$ is a conditional Bernoulli indicator with predictable mean $`p_i\le s`$, then $`\mathbb E[e^{t(B_i-p_i)}\mid\text{past}]\le e^{s(e^t-1-t)}`$. Multiply conditionally and take a small constant $t$ of either sign to bound deviations of size $`c sm`$ by $`e^{-c' sm}`$. This accounts for the order of choices of $`\epsilon`$ and $s$.

## Why a single prescribed order cannot cover all proper arrays

Here is a barrier for the same test, even at constant approximation error. Fix an order with all left sites before all right sites, splitting $n$ nearly equally. Take $`g=\lfloor n/(2l)\rfloor`$ and $`l=\lceil K/\delta\rceil`$ for a sufficiently large fixed $K$. Form $g$ groups on each side of size at least $l$, distributing any remaining sites among them. Use these groups in the **interleaving** order left one, right one, left two, right two, and so on. At all left sites take the same involution $A$, and on the right take $B$, with

```math
A=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
```

Use (3) for the actual input signs, again with blank $`-I`$. Take the first column of the unitary product. Its four real scalar parts (two real and two imaginary entries) have squared sum one at each word. For every input choose the part $h_x$ with greatest second moment under the original observation row. Thus $`|h_x|\le1`$, $`\mathbb E[h_x^2\mid x]\ge1/4`$, and $`f_x=h_x/2`$ is proper with TV at least $`1/16`$ and density in $`[1/2,3/2]`$. It has a bounded-weight representation in the interleaving order by taking a term and its conjugate. The communication lower bound already proved therefore applies.

For each input view the array as a matrix at the left-right cut, multiplying its entries by the square roots of the two side probabilities. Write $`\|\cdot\|_{\mathrm{op},x}`$ for the resulting operator norm. We claim

```math
\|h_x\|_{\mathrm{op},x}\le ((1+\zeta)/\sqrt2)^g,\qquad 0\lt\zeta\lt\sqrt2-1 .\qquad (6)
```

To see this, the group product is $`\cos u\,I+\mathrm i\sin u\,H`$ with $H$ the group's involution and $u$ the sum of the angles including $`\pi`$ on every blank. The Gram matrix of $`(\cos u,\sin u)`$ has maximum eigenvalue $`(1+|\mathbb E e^{2\mathrm i u}|)/2`$. At a single site the squared modulus of the second phase moment is at most $`1-c_q\delta`$. In the pair expansion, blank and display $+$ alone have fixed positive masses and their doubled angles differ modulo $`2\pi`$ by order $`\sqrt\delta`$. Independence thus makes the group moment at most $`\zeta`$ by choosing $K$ sufficiently large. The matrix of products of the two features on either side, with square-root row weights, has norm at most $`((1+\zeta)/2)^{g/2}`$ by tensoring the Gram matrices.

Between these two feature matrices expand the first-column entry in binary choices $s,t$ of sine terms on left and right groups. Since $`BA=-AB`$, collecting all $A$ factors to the left gives the sign

```math
(-1)^{\sum_{j=1}^g t_j \sum_{i\le j}s_i}.
```

The sign matrix has orthogonal rows of squared length $`2^g`$, since distinct $s$ have distinct prefix parity sequences. The remaining coefficients are the row and column phases $`\mathrm i^{|s|}`$, $`\mathrm i^{|t|}`$ and a row selector for the desired entry, since $B$ fixes the first basis vector. These factors cannot increase the norm. Taking real or imaginary parts preserves the bound by averaging with a conjugate. Multiplication proves (6).

In the prescribed left-before-right order, every unitary-product term with unit-bounded end vectors, of **any dimension**, has weighted matrix nuclear norm at most one. Indeed it factors into two matrices of Frobenius norm at most one by cutting the product and including the square-root probability weights. No properness is needed for that observation. Hence every approximation $G$ with $`\mathbb E_P |G-f|\le1/16`$ has weight at least

```math
\frac1{16}\left(\frac{\sqrt 2}{1+\zeta}\right)^g=\exp(\Omega(n\delta))
```

in that prescribed order, by testing against $h$ and applying operator-nuclear duality on each input. In fact for a uniformly bounded approximation the same estimate on expected nuclear norm forces some input to have weighted cut rank $`\exp(\Omega(n\delta))`$, by Frobenius Cauchy. In contrast the interleaving order needs cut rank at most four for each input. The error here is on the array under its reference measure. For report laws with perturbations $G$ the mean absolute error is twice the joint TV. The weight conclusion does not need a uniform bound on $G$.

This rules out a universal dilation of weight $`\exp(o(n\delta))`$ in a prespecified order. The example itself allows a favorable choice of order. The [next construction](j20-coins-asymmetric-orders.md) addresses that freedom. Both constructions still need linear communication in the drifting experiment.

## A second failed bridge

One tempting way of upgrading [the independent second moment](j20-coins-asymmetric.md#a-second-estimate-with-no-representation-hypothesis) would tensor a single-site norm inequality. Take independent fair signs and uniform ternary $`\nu`$. There are no probability weights $`\mu_x`$ making the following bound valid for all proper triples with $`v=\lceil1/\delta\rceil`$, $`1\le u\le v`$ and a fixed $`c\gt0`$ at all large lengths,

```math
\|\mathbb E_x h_x\|_{L^v(\nu)}\le(1-c\delta)\,\big(\mathbb E_x\|h_x\|_{L^v(\mu_x)}^u\big)^{1/u} .
```

Indeed enlarge the right side by using $`u=v`$ and write $`\bar\mu=\mathbb E_x\mu_x`$. For the common proper triple $`(1,-1/r,-1/r)`$, raising to power $v$ requires $`\bar\mu(0)`$ above $`\nu(0)`$ by a fixed positive amount, since $`r^{-v}\to e^{-4}`$ and $`(1-c\delta)^v\to e^{-c}`$. But for each display $w$ test the triple that equals one at $w$, zero on the other display and $`-r(1+\rho x w)/2`$ at blank. Its blank modulus stays uniformly below one, so the same argument requires $`\bar\mu(w)`$ above $`\nu(w)`$ by a fixed positive amount for both displays. This contradicts normalization. This calculation rules out these norms, not the multi-site rectangle estimate.

## Scope and prior work

[Oseledets, Tensor-Train Decomposition, Theorem 2.1, p. 2298](https://doi.org/10.1137/090752286) gives the exact tensor-train ranks achievable from cut ranks in a fixed order without unitary or proper-row constraints. We use only the elementary necessary cut factorization. The calculation above constructs a fixed-mean-error obstruction under the exact proper-row restriction. The ordered test is on conditional perturbations. It is neither a result on amplitude squares nor a separation for unrestricted approximate probability trains. The order dependence alone is a familiar issue for train representations. Here it identifies a concrete failure of a possible reduction to (2). The independent scalar lemma, phase example and [earlier comparisons](j20-coins-asymmetric.md#comparisons-and-verification-status) were prior exposure. The matrix and order predictions were recorded before the corresponding tests. This is not an external open-problem resolution.

To reopen the unrestricted simulation question, one would need a high-moment or rare-event estimate using only the whole-array bound and properness, or a nontrivial simulated sequence escaping the tested representations. A failure of one prescribed order or one candidate norm supplies neither. Literature priority and independent verification of the new estimates remain open.

## Verification

The [all-orders example](j20-coins-asymmetric-orders.md) now rules out **every** single common order on one sequence of targets, using a constant menu of different orders and a separate argument at balanced cuts. It still satisfies this matrix test by summing over the constant menu. It does not separate sublinear interaction from sublinear forward sampling.

[Python](j20-coins-asymmetric-matrix.py) tests 144 rounded display updates, 20736 subsequence conjugations, 21844 exact sign matrix comparisons and 27 mixed-norm contradictions. Only the sign comparisons are exact here. [Lean](j20-coins-asymmetric-matrix.lean) checks the variance loss, nine-term bound, predictable matrix charge arithmetic, feature identity and summation contradiction using `propext`, `Classical.choice` and `Quot.sound`. The history argument and matrix estimates remain handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-asymmetric-matrix.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-asymmetric-matrix.lean)
```
