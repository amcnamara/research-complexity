# Incompatible phases for a real bond-two purification

RANK · `j20-rank-two-state-born` · 21 December 2026 UTC · start `ac3f162eb`. Partial result. The proof below is by hand. Priority and independent review are open.

## Where the cut argument fails

A binary law on $s$ sites has real purification width two here if one real open-boundary train of bond at most two, with local discarded flags, gives its probabilities by summing the squared amplitudes over all flags. In the same order the competitor has arbitrary complex tensors of bond at most $D$, no flags, and a final output in $`\mathbb C^d`$. Squared norms must give a normalized law. Scalar Born means $`d=1`$. Dimensions include every persistent label. There are no precision, uniformity or phase restrictions. TV is half the one-norm over whole words.

* For arbitrarily large $s$ there is a real width-two source for which **every scalar** approximation within $`2^{-\Theta(s)}`$ TV needs $`D\ge2^{\Omega(s)}`$. Yet on every cut separately a complex phase permits Frobenius error $`2^{-\Theta(s)}`$ at rank $`O(s^2)`$ by [SYNTH (2)](j20-synth-real-cut-phase.md) `dd9137ee1`. The constants in that error can be arbitrarily large. For example each cut admits its own rank-$`O(s^2)`$ approximation with root error $`2^{-s}`$, whereas every common choice of phases requires some cut rank $`2^{\Omega(s)}`$ at that root error. Indeed the successive projections of [the nonnegative-cut argument](j20-rank-born-upper.md) `e57e3ff81` turn such fits with squared errors summing to $`\delta^2`$ into a scalar train within $`\delta`$ TV.
* At **fixed** TV $`1/8`$ a related family of lengths $N$ needs $`\Omega((\log N)^{1/3})`$ scalar width. This leaves open whether more than every polylogarithm is necessary. A specific obstruction to the repetition argument is given below.

These address the approximation question following [Glasser et al., Proposition 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) at [the end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8). That comparison of exact ranks does not give these TV bounds. [The larger fixed-purification construction](j20-rank-fixed-puri.md) `a4489ee50` uses independent high-dimensional rotations and yields a stronger fixed-TV conclusion. Here scalar affine maps replace those rotations, and a simultaneous zero exposes a rank obstruction for three displacements already. [The two-state classical example](j20-rank-born-tv.md) `2318330e2` excludes fixed width but has polylogarithmic width even in inverse tolerance at fixed length, by `e57e3ff81`. My prediction of a common polylogarithmic phase at high precision failed on this new test. I reused the two-moment regression and the warning about vector outputs from `a4489ee50`. The affine smoothing and the rank-two implementation are essential changes.

## A binary block

Fix a large integer $m$, $`3\le k\le m`$, and set
```math
 T=10^6,\quad M=2^m,\quad U=M^{100Tk},\quad
 b=10^7(T+2)k\log_2 U,\quad \epsilon=2^{-b},\quad s=2(T+1)kb .
 \qquad (1)
```

The $k$ independent groups under the reference measure have independent uniform coordinates, in this order.

* $`x_i\in[-4,4]`$.
* $T$ affine maps $`z\mapsto a z+c`$ in outermost-first order. Each uses $`c\in[0,1/T]`$ followed by $`u\in[0,1]`$, with $`a=2^{u/T}`$.
* A starting value $`t\in[0,1]`$.

Write $`y_i`$ for the resulting endpoint in $`[0,4]`$ (the starting contribution and translations contribute at most two each), $`A_i`$ for the product of slopes, and $`l_i=\prod_{j\lt i} A_j`$. Set
```math
 F=\sum_{i=1}^k l_i^2(y_i-x_i)^2 .
 \qquad (2)
```
Encode each coordinate by $b$ fair bits selecting the midpoint of an equal bin. The block has density $`\widehat F/Z`$ against those bits, using midpoints and their mean $Z$. Both versions of $F$ are bounded by $`64k4^k\le U`$. The mean is positive by variation of the first center. Refining uniformly within bins costs at most $`U2^{-b}`$ pointwise for large $m$, by the product rule, since the slopes in any group have product at most two and all partial endpoints are at most four.

Use the homogeneous-coordinate matrices of the affine maps, prepending the translation by $`-x_i`$ and appending translation by $t$. Right multiply by $`\mathrm{diag}(1,\sigma_i)`$ with a fair local sign. This gives the matrix
```math
 \begin{pmatrix}A_i&\sigma_i(y_i-x_i)\\0&\sigma_i\end{pmatrix}.
```
Take the upper right entry of their product in group order. Its square averaged over signs equals (2) since the successive suffix products of signs are orthogonal. Translations split additively along the bits, dilations split multiplicatively by the exponential parametrization, and the affine matrix is translation times dilation. All constants can be absorbed locally, including normalization and square roots of reference weights. This proves the claimed real purification with one hidden binary flag per group.

**Block assertion.** At TV at most $`\epsilon`$, if $`D\le M`$ then $`2d\ge k`$. In particular $`k=3`$ gives the high-precision scalar statement since then $s$ is a constant times $m$.

## Interpolation at bounded cost

Suppose a block rival exists. Scale its output by $`2^{s/2}\sqrt Z`$, and call the resulting bin function $f$. Under the continuous product reference
```math
 \mathbb E\,\Delta\le 3U2^{-b},\qquad
 \Delta=\bigl|\|f\|^2-F\bigr| .
```
Keep $`x=(x_1,\ldots,x_k)`$ as one argument. Regard every affine pair and every starting value as separate arguments. Each of the $`p=k(T+1)`$ latter arguments is a contiguous segment. Fixing it gives functions in the remaining variables with joint span of dimension at most $`M^2`$ by expanding its two bonds, also when the segment ends at the terminal output if $`d\le M`$. We can assume $`2d\lt k`$ for the contradiction.

Process those $p$ segments in any fixed order. At step $j$ call a value good if the conditional mean of $`\Delta`$ is at most
```math
 \theta_j=U^{-10^6(p+2)+10j}
```
for every tuple of previously chosen basis representatives, averaging all other variables including $x$. At $`j=1`$ the previous mean is bounded by $`\theta_0`$. By independence and Markov, the bad fraction is at most $`(M^2)^p U^{-10}`$ since all previous full tuples meet the preceding bound. At each step select a maximum absolute determinant basis of the functions obtained at good values, in coordinates on their span. Only finitely many bin functions occur. Each good value has coefficients bounded by one by determinant replacement. Set the coefficients to zero at bad values and pad to $`M^2`$. If a good span vanishes, use one actual good value as a zero representative and all coefficients zero for that step. This also permits the later conditional tests.

Let $B$ be the tensor product of the $p$ coefficient vectors, of dimension $`r\le M^{2p}\le U`$. The coefficient matrix $`P_x`$ consists of $f$ at the full tuples, with padded columns zero. Outside an exceptional set of centers of probability at most $`U\theta_p`$, all those values have discrepancy at most one by Markov. Set $`P_x=0`$ on this exception. In the remaining cases, whenever all segments are good, $`P_x B=f`$ by successive expansion, valid even with other segments pinned. Consequently, for large $m$,
```math
 \|P_x\|_{\mathrm{HS}}\le U^2,\quad \|B\|\le U,\quad
 \mathbb E_{\rm good}\bigl|\|P_x B\|^2-F\bigr|\le U^{-900000k}.
 \qquad (3)
```
Here the expectation restricts to all segments good, without normalizing. Its lost mass is at most $`U^{-8}`$. On the center exception the prediction is zero and $`F\le U`$. All coefficients for the affine segments and starting values depend only on that segment. This independence of $x$ will be used in taking derivatives.

## Smoothing on a line

Restrict to the good segments in (3) throughout. This merely inserts one bounded indicator per segment. Use **unnormalized** conditional integrals $`[g]_y`$ with respect to the joint endpoint $y$ in Lebesgue measure. Thus $`[1]_y`$ is the endpoint density. Work periodically with period 16 in each coordinate, taking zero density outside the support in $`[-8,8]^k`$. The density is bounded by one because slopes are at least one and each starting density is bounded by one.

We need the entries of
```math
 S(y)=[B B^*]_y,\qquad H(y)=[(B B^*)^{\otimes 2}]_y ,
```
as well as the same moments of degrees zero and two with factors $`l_i^2`$ or $`l_i^2 l_j^2`$. They have versions with operator norms and directional derivatives through order three bounded by $`U^{100}`$ along $`v=e_i`$ or $`e_i+e_j`$ for $`i\ne j`$. They have trigonometric approximations of degree at most $`U^{10}`$ per coordinate, with the same derivatives approximated to $`U^{-10^6}`$.

Here are details. Each entry is a product of scalar densities, one per group. In one group all factors separate over the affine pairs and starting value, each of modulus at most one after dividing off the slope maxima (cost at most 16 per group). With Fourier transform using $`e^{-i\xi z}`$, appending an outer affine map updates the transform by
```math
 V_{\rm new}(\xi)=\mathbb E_a\left[\mathbb E_c
   [w(a,c)e^{-i\xi c}]\,V(a\xi)\right],\qquad |w|\le1 .
```
In particular $`|V_{\rm new}|\le1`$. Change variables $`a\mapsto a\xi`$ in the second factor of Cauchy–Schwarz and apply Plancherel in $c$ to the first, obtaining
```math
 \begin{aligned}
 |V_{\rm new}(\xi)|^2
 &\le L(\xi)\,C_T|\xi|^{-1}
        \int_{|\zeta|\ge |\xi|}|V(\zeta)|^2\,d\zeta,\\[0pt]
 L(\xi)&=\mathbb E_a|\mathbb E_c[w(a,c)e^{-i\xi c}]|^2,\qquad
 \int L\le 2\pi T .
 \end{aligned}
```
The slope density is bounded by $`C_T`$ and has support above one. Thus the integrated squared tail drops by a factor at most $`2\pi T C_T/R`$ per step, starting at most $`2\pi`$. The pointwise bound at the final step using $`L\le1`$ gives decay $`O_T(|\xi|^{-T/2})`$ for $`|\xi|\ge1`$, uniformly in all the bounded factors. Evaluating at the periodic frequencies now gives the claims by absolute summation. In detail the one-coordinate tail through derivative order three is $`O_T((U^{10})^{4-T/2})`$. The product, derivative and matrix costs are bounded by $`C_T'{}^k U^2`$ for a fixed constant $`C_T'`$, absorbed with ample slack. This estimate uses variation of slope, since pure translations alone can transmit high Fourier modes. Moment identities hold almost everywhere, and positivity of $`S,H`$ extends by continuity.


## One common center

Choose $x$ with density proportional to $`[1]_x`$. With probability tending to one, for $`P=P_x`$ we have
```math
 \big[(\|P B\|^2-F)^2\big]_y\le U^{-460000}
 \quad\text{for every }y\in[-5,5]^k .
 \qquad (4)
```
Use the continuous moment version with $x$ fixed. Indeed (3), the uniform bounds, the change of center density costing at most $`2\cdot 8^k`$, and Markov give integral at most $`U^{-800000k}`$ with high probability. The coordinate derivatives are bounded by $`U^{120}`$ by expansion and smoothing. A violation gives a cube of side $`U^{-500000}`$ on which the value is at least half the threshold. This contradicts the integral bound since $`800000k\gt500000k+460001`$ for $`k\ge3`$. Also $`[1]_x\ge U^{-1}`$ with high probability by the finite support. We only evaluate conditional integrals at $x$ and finitely many fixed translates. Since $x$ has a density, these evaluations agree with their moment versions almost surely, simultaneously for every coefficient matrix by the finite entry formulas.

Use
```math
 \begin{aligned}
 \lambda&=U^{-1000},\quad \tau=U^{-3000},\quad h=U^{-100000},\\[0pt]
 W(y)&=(S(y)+\tau I)^{-1},\qquad w_y=1+B^*W(y)B,\\[0pt]
 A(y)&=[w_y B B^*]_y=S(y)+H(y)[W(y)],\\[0pt]
 R(y)&=\lambda I-\lambda^2(A(y)+\lambda I)^{-1}.
 \end{aligned}
```
The bracket on $H$ contracts the second matrix factor by trace pairing. Here $`w_y\le U^{3003}`$, $`[w_y]_y\le1+r`$, and $`0\le R\le\lambda I`$. Derivatives of $A$ through order three, including order zero, are bounded by $`U^{15000}`$. A derivative of an inverse through order three uses at most four inverse factors and three derivatives of the original matrix counted with multiplicity. Contractions cost at most $r$ in operator norm.

For all the directions above we can simultaneously arrange
```math
 \|\partial_v^2 R(x)\|\le U^{-700}.
 \qquad (5)
```
To check this, replace $`S,H`$ by the trigonometric approximations. The change in $R$ and its first two derivatives is below $`U^{-800000}`$ by the inverse identity and product rule. In detail the two approximate inverses have norms at most $`2/\tau`$ and $`2/\lambda`$ by the perturbation bounds, first for $W$ and then for the inverse involving $A$. In each derivative through order two of $W$ the difference costs at most $`U^{20000-10^6}`$ using up to four inverse factors for one difference. Thus $A$ and those derivatives change by at most $`U^{21000-10^6}`$. In the second inverse the same argument costs at most $`U^{40000}`$ more as a multiplier, using the bounds on $A$.

Along any indicated direction, the restricted trigonometric degree before inversion is at most $`2U^{10}`$. Clear the determinant of the first inverse, then use the adjugate formula again. Real and imaginary entries of the approximate $R$ and their derivatives through order two are trigonometric quotients of degree at most $`U^{20}`$ with nonvanishing denominators, since each inversion costs at most a factor $`O(r)`$ in degree. For any such real entry $g$ or its first derivative, the fraction along the period with $`|g|\le a`$ but $`|g'|\gt b_0`$ is at most $`O(U^{20} a/b_0)`$. Partition at zeros of the derivative numerator unless constant. On each monotonicity interval the variation in the specified range is at most $`2a`$. Starting from $`2\lambda`$, take successive thresholds $`U^{-900},U^{-710}`$. Averaging the line bound over uniform origins on the torus and changing to the chosen center law costs at most $`2\cdot16^k\le U`$. A union over $`O(k^2 r^2)`$ entries and directions proves (5). Fix one center with all properties.

## Extracting linear coefficients

For $`v=e_i`$ or $`e_i+e_j`$ set $`y_\pm=x\pm h v`$ and abbreviate
```math
 J=(A(x)+\lambda I)^{-1},\qquad
 D_v=P(\partial_v A)(x)J,\qquad q_v=\sum_i l_i^2 v_i^2 .
```
In particular $`\|D_v\|_{\mathrm{HS}}\le U^{17000}`$. At $`y_\pm`$ we have $`F=h^2 q_v`$ exactly. At $x$ the target vanishes. Equation (4) implies
```math
 \begin{aligned}
 \big[w_{y_\pm}(\|P B/h\|^2-q_v)^2\big]_{y_\pm}&\le U^{-56000},\\[0pt]
 \big[w_x\|P B/h\|^2\big]_x&\le U^{-26000}.
 \end{aligned}
```

For a row $`a^*`$ of $P$ write $`d_v=J(\partial_v A)(x)a`$. Average the weighted squared moduli of $`(a/h\mp d_v)^*B`$ at the two endpoints. Taylor expansion of $A$ gives, with derivatives at the center,
```math
 \frac{a^*Aa}{h^2}+
 a^*(A''/2-A'JA')a-\lambda\|d_v\|^2
 +O(U^{-40000})\|a\|^2 .
```
The opposing signs cancel the singular odd terms. Indeed the middle terms before simplifying are $`a^*A''a/2-2\Re(d_v^*A'a)+d_v^*Ad_v`$. The remainder costs at most a constant times $`h U^{15000}(1+U^{16000})^2\|a\|^2`$. Since $`R''=2\lambda^2 J(A''/2-A'JA')J`$, the positive contribution of the middle quadratic is at most
```math
 U^{-700}\big(\|a\|^2+\lambda^{-2}\|A\|a^*Aa\big).
```
The multiplier on $`a^*Aa`$ is below $`h^{-2}`$. Sum over rows, apply the center estimate and drop the nonnegative negative-endpoint loss. This proves
```math
 \big[w_{y_+}\|P B/h-D_v B\|^2\big]_{y_+}\le U^{-690}.
 \qquad (6)
```


At $`y_+`$, Cauchy–Schwarz row by row gives
```math
 \|D_v B\|^2
 \le w_{y_+}\,\mathrm{Tr}\big(D_v(S(y_+)+\tau I)D_v^*\big).
```
Here a crude bound on $`\tau\|D_v\|_{\mathrm{HS}}^2`$ using $`U^{17000}`$ would be inadequate. We sharpen it now. Along each of the same lines the approximate $A$ is a trigonometric quotient of degree below $`U^{20}`$, but its value itself is bounded by $`U^5`$ since $`\|B\|\le U`$ and $`[w_y]_y\le1+r`$. Apply the same variation argument as for (5) with thresholds $`U^6,U^{100}`$ and the same union bound. Impose also $`\|A'(x)\|\le U^{110}`$ when fixing the center. Thus $`\|D_v\|_{\mathrm{HS}}\le U^{1112}`$ and the ridge contribution is at most $`U^{-776}`$. The other trace term is at most $`U^{10}`$ by (6), (4) and $`q_v\le U`$. Hence $`\|D_v B\|^2\le U^{11}w_{y_+}`$.

With $`p_0=\|D_v B\|`$, $`t_0=\|P B/h\|`$ and $`q=q_v`$, apply
```math
 (p_0^2-q)^2\le 2(t_0^2-q)^2+8(p_0^2+q)(p_0-t_0)^2
```
from [the earlier calculation (14)](j20-rank-fixed-puri.md#scalar-errors-for-the-entire-terminal-norm). We obtain an unweighted squared discrepancy at most $`U^{-670}`$. Transfer this polynomial expectation to $x$ by the derivative bounds for the second, fourth and slope-weighted moments. The change is at most $`h U^{120}(1+\|D_v\|_{\mathrm{HS}}^4)`$. This proves
```math
 \big[(\|D_v B\|^2-q_v)^2\big]_x\le U^{-660}.
 \qquad (7)
```

Since $`[1]_x\ge U^{-1}`$, a **single** realization of all the affine variables at $x$ achieves absolute error below $`U^{-200}`$ simultaneously in (7), by summing over the fewer than $`k^2`$ tests. For that realization, $`D_v B`$ is real linear in $v$. Realify the output. By polarization its Gram matrix on the $k$ coordinate inputs differs entrywise by at most $`2U^{-200}`$ from $`\mathrm{diag}(l_i^2)`$. All diagonal targets are at least one. The operator error is at most $`2k U^{-200}\lt1`$, forcing full rank and $`2d\ge k`$ as claimed.

## The precise cost of repetition

Take $`k=m`$ and concatenate $`J=2^{3b}`$ independent copies at scalar boundaries, preserving purification width two. A scalar rival of width $`D\lt k/2`$ conditioned on a positive past has on the next block a terminal-vector representation with $`d\le D`$. Contract its prefix and take the square root of the positive terminal matrix obtained by summing out future words. Thus conditional TV exceeds $`\epsilon`$ by the block assertion. Conditional affinity is at most $`\sqrt{1-\epsilon^2}`$ by Cauchy–Schwarz on the sum and difference of probability roots. Summing backwards, with null histories contributing zero, gives whole TV at least
```math
 1-(1-\epsilon^2)^{J/2}\longrightarrow1.
```
Since $`\log_2(Js)=\Theta(m^3)`$, the stated logarithmic power follows.

**Why this stops short.** For $`k=3`$, the vector $`(l_i(y_i-x_i))_i`$ has constant real train width by direct sum of scalar trains. Each earlier slope is a product, the displacement is an upper-right matrix entry, and later coordinates are ignored. View the scaled three-vector as three components of a quaternion with fourth component zero. More precisely, use the probability amplitude scale $`2^{-s/2}/\sqrt Z`$ on the vector at every word. Quaternion multiplication preserves products of squared norms. It gives a constant-width terminal-vector train for *every* number of copies by implementing the four by four multiplication matrix, with each entry one signed component or zero. Thus the exponential scalar obstruction at tiny error has no corresponding vector obstruction at fixed $`k=3`$. This control allows a vector at the end and does not give a scalar approximation. The first failed step in the proposed upper bound is choosing phases compatible on three displacements at once. The first failed step in amplifying that particular lower bound is loss of the scalar terminal condition. A superpolylogarithmic fixed-TV conclusion remains unresolved.

## Reproduction

The [Python control](j20-rank-two-state-born.py) checks exact binary factorizations in a rational-base toy model, sign averages and quaternion products, a discrete dilation and translation Cauchy estimate, and the residual expansion on matrix examples. Run `python3.13 -B metrics/information-dec20b/j20-rank-two-state-born.py`. The [Lean control](j20-rank-two-state-born.lean) checks scalar identities used in the argument with standard axioms. Use the repository Lean 4.19 setup with Mathlib and `--trust=0 -DwarningAsError=true`. Neither formalizes the analytic estimates or the asymptotic conclusion.
