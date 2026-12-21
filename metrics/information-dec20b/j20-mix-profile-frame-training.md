# Polynomial training and short addresses with a known right subspace

MIX · `j20-mix-profile-frame-training` · 21 December 2026 UTC · start `36ac3627e`. [Rational training algorithm](j20-mix-profile-frame-training.py) and [partial Lean](j20-mix-profile-frame-training.lean). Hand proof. Independent verification and literature priority open.

## Result

**A supplied right subspace suffices for polynomial-time training at the optimal sample order.** Use [`167595335`](j20-mix-learn-profile.md) with $`r\to\infty`$, $`r=o(n)`$, and a real matrix $A$ of Frobenius norm one, rank $r$ and nonzero singular values within a factor two. Under $U$, $`x,y`$ are two independent uniform length $n$ sign words. The full observation law is

```math
 T_A=x^\top Ay,\qquad f(u)=\exp(-u^2/2),\qquad dP_A/dU=f(T_A)/\mathbb E_U f(T_A).
```

The extra input is a rational $n$ by $r$ matrix $V$ with orthonormal columns spanning the row space of $A$. Its columns can be rotated away from the actual singular axes. The learner sees $m$ iid whole words from one unknown $`P_A`$.

For all sufficiently large dimensions along every promised rank sequence, $`m=Cnr`$ rounded up, with an absolute constant $C$, suffices uniformly for the following guarantee. With probability at least $`2/3`$ over training, the law of a fresh output **conditional on the fit** is within TV $`1/20`$ of $`P_A`$. The fit is an expanded polynomial-length rational matrix. Given this fit the [`8d3e698e6` encoder and decoder](j20-mix-profile-deployment.md) use $`O(r)`$ bits per address and fresh private randomness at the decoder. Even the exact mixture given the actual address probabilities and ideal quadratic components is within $`1/20`$, with mean conditional decoding TV at most $`1/80`$. Training, encoding and decoding all use polynomial bit work in the input length. No table of component normalizers is needed.

The matching $`\Omega(nr)`$ sample bound is [`167595335`, (5)–(6)](j20-mix-learn-profile.md#a-packing-with-one-unknown-frame), whose packed matrices can all use a single supplied rational $V$, even when the singular values are given. Computation was free in that result. The earlier upper bound selected among candidate probability laws with no training-time bound. Here the fitting operation is a minimum of one empirical quadratic form. We do not require the fitted matrix itself to have flat singular values.

## The population quadratic form

Write $`d=nr`$. Identify $n$ by $r$ matrices with vectors of length $d$, in row order. Let $`a=AV`$ and $`z=x(V^\top y)^\top`$. Then $`A=aV^\top`$, $`\|a\|=1`$, $`T_A=\langle a,z\rangle`$. For each unit direction $w$, $`\langle w,z\rangle=T_{wV^\top}`$. Write $`\Sigma=\mathbb E_{P_A}zz^\top`$. Uniformly over all promised inputs,

```math
 \left\|\Sigma-\left(I-\frac12 aa^\top\right)\right\|_{\rm op}=o(1). \qquad (1)
```

Here $`aa^\top`$ denotes the outer product after vectorization. To prove (1), take an arbitrary sequence of unit $w$. Write $`w=t a+\sqrt{1-t^2}\,u`$ with $u$ a unit direction orthogonal to $a$. If $`|t|=1`$ choose any such $u$. Pass to a further subsequence with $t$ convergent. Put $`D=uV^\top`$, so $`\|D\|_{\rm F}=1`$ and $`\langle A,D\rangle_{\rm F}=0`$. Under $U$, the linear sign fourth moment twice gives $`\mathbb E T_D^4\le9`$. We may pass to a further subsequence where $`T_D`$ converges to some $W$ of second moment one.

By [the tangent argument in `167595335`](j20-mix-learn-profile.md#nearly-coincident-scores), $`(T_A,T_D)`$ under $U$ then converges to $`(G,W)`$ where $G$ is a standard normal independent of $W$. The proof there needs only vanishing inner product and $`\|A\|_{\rm op}\to0`$, here at most $`2/\sqrt r`$. In detail, conditional on $x$ the cosine product for the two sums over $y$ uses coefficients $`A^\top x,D^\top x`$. The first vector has norm tending in probability to one and maximum entry tending to zero. The cross product has mean zero and variance at most $`2\|AD^\top\|_{\rm F}^2\le8/r`$. In the second vector the number of coordinates above any fixed positive magnitude is tight. Separate those coordinates before expanding log cosine on the rest as in the cited argument. This gives independence in the limit even for concentrated directions $D$.

Tilting by $`f(G)`$ changes the first variance to $`1/2`$ and leaves the other second moment at one. The cross expectation vanishes. Boundedness of $f$, $`\mathbb E_U f(T_A)\ge1/2`$ and the fourth moment bound for every direction permit passage of the second moment to the limit. Hence

```math
 w^\top\Sigma w=t^2/2+1-t^2+o(1).
```

Any failure of (1) would give a sequence of inputs and directions violating this conclusion on every further subsequence. This proves uniformity without a dimension-dependent union bound over population directions.

## One-sided empirical control

Put $`\tau=10^{-6}`$ and let $`C_m=m^{-1}\sum_{i=1}^m z_i z_i^\top`$. For all sufficiently large $n$, use (1) with error at most $`\tau`$, so $`\Sigma\succeq (2/5)I`$. For each unit $w$,

```math
 \mathbb E_{P_A}\langle w,z\rangle^4\le18,\qquad \sqrt{\mathbb E_{P_A}\langle w,z\rangle^4}\le12\, w^\top\Sigma w .
```

The first inequality follows from the reference fourth moment and density bound two. The second extends to all $w$ by homogeneity. We apply [Oliveira, arXiv:1312.2903v1, Theorem 3.1, page 5](https://arxiv.org/pdf/1312.2903v1#page=5), suggested by the supervisor. Its inputs are iid positive semidefinite matrices with finite entrywise second moments and a bound $h$ on the ratio of root second moment to mean of their directional quadratic forms. Here take $`z_i z_i^\top`$, $`h=12`$. At failure probability $`1/12`$ the theorem gives

```math
 C_m\succeq\left(1-84\sqrt{\frac{d+2\log 24}{m}}\right)\Sigma .
```

In the one true direction $a$, Chebyshev bounds the probability of $`a^\top C_m a\gt a^\top\Sigma a+\tau`$ by $`18/(m\tau^2)`$. For example use $`m=\lceil10^5d/\tau^2\rceil`$. Thus with probability at least $`5/6`$,

```math
 C_m\succeq(1-\tau)\Sigma,\qquad a^\top C_m a\le 1/2+2\tau . \qquad (2)
```

Only a single direction needs an upper bound. Upper outliers in other directions do not invalidate the minimization. These constants are conservative and serve only to make the algorithm and asymptotic quantifiers explicit.

Use any unit $u$ with $`u^\top C_m u\le\lambda_{\min}(C_m)+\tau`$. On (2), for $`s=|\langle u,a\rangle|`$,

```math
 (1-\tau)(1-s^2/2-\tau) \le u^\top C_m u \le a^\top C_m a+\tau\le 1/2+3\tau .
```

Consequently $`2-2s\le 1/200^2`$, using $`0\le s\le1`$ and $`s^2\le s`$. The direction is determined up to sign, as required for an even tilt.

## Rational computation without a spectral precision oracle

The code represents $u$ by an unnormalized rational witness $v$. Compute $`C_m`$ exactly. Bisect the interval from zero to $`(C_m)_{11}+1`$ for the minimum eigenvalue. At the right endpoint the first coordinate vector is already a strict negative witness for the shifted form. At each midpoint $b$ test $`G=C_m-bI`$ by rational elimination. Move the upper endpoint and save the witness on a negative value, otherwise move the lower endpoint. At width $`\tau`$ the saved $v$ normalized to unit length qualifies for the previous paragraph. No lower bound on eigenvalue spacing is needed.

Here is the decision and witness test in [`negative`](j20-mix-profile-frame-training.py). A negative first diagonal entry uses the corresponding unit vector. If that diagonal is zero and $`G_{1j}\ne0`$, set coordinate $j$ to one and the first to $`(-1-G_{jj})/(2G_{1j})`$ with all others zero, obtaining value $`-1`$. If the row vanishes, drop it and use first coordinate zero on return. With positive first pivot $p$ and rest of first row $`b^\top`$, replace the trailing block by its Schur complement, subtracting $`bb^\top/p`$. Extend any negative witness $w$ for the reduced matrix by first coordinate $`-b^\top w/p`$. Completing the square shows that exhausting all coordinates proves positive semidefiniteness.

The entries of $`C_m`$ have polynomial bit lengths by using a common denominator for $V$ and summing $m$ rational outer products. Its norm is at most $`n^2`$ since $`\|z\|\le n`$. There are $`O(\log(2n^2/\tau))`$ bisections with dyadic subdivisions. The entries after eliminating positive pivots are ratios of minors of the shifted input, with skipped zero rows omitted. Therefore their reduced bit lengths are polynomial by clearing denominators and bounding determinants. Back substitution uses these polynomial-length coefficients in a triangular system. Alternatively, clearing the denominators of all rows and applying determinant bounds to that system bounds all reduced witness entries. This also controls intermediate partial sums and products in the reference algorithm.

### Making the weight exactly unit

Let $k$ maximize $`|v_k|`$, orienting $v$ so $`v_k\gt0`$. Compute

```math
 q=\frac{v_k}{4096} \left(1+\left\lfloor\sqrt{\left\lfloor4096^2\|v\|^2/v_k^2\right\rfloor}\right\rfloor\right),\qquad \|v\|\le q\le(1+1/4096)\|v\| .
```

Use the chart coordinates $`z'=v_{-k}/(q+v_k)`$ in place of $`z_*=v_{-k}/(\|v\|+v_k)`$. They differ by at most $`1/4096`$ in norm. Inverse stereographic projection assigns the other coordinates $`2z'/(1+\|z'\|^2)`$ and coordinate $k$ the value $`(1-\|z'\|^2)/(1+\|z'\|^2)`$. The result $w$ has exact rational unit norm. The squared distance between images is $`4\|z'-z_*\|^2/[(1+\|z'\|^2)(1+\|z_*\|^2)]`$, so the cost is at most $`1/2048`$ in norm. Integer square root and all remaining operations have polynomial bit complexity.

Reshape $w$ and return $`\widehat A=wV^\top`$. This has exact unit Frobenius norm and rank between one and $r$, even on bad data. Isometry and (2) give

```math
 \min_\pm\|\widehat A\pm A\|_{\rm F}\le 1/200+1/2048,\qquad \mathrm{TV}(P_{\widehat A},P_A)\le2(1/200+1/2048) . \qquad (3)
```

The TV estimate uses just the global forward bound from [`167595335`, (1)](j20-mix-learn-profile.md#why-whole-word-tv-identifies-the-score-matrix), which follows by Lipschitz continuity of $f$, isotropy under $U$ and the lower normalizer bound. No inverse assumption is made on $`\widehat A`$.

## Composition with fresh draws

Supply only $`\widehat A`$ to the [two-stage implementation](j20-mix-profile-deployment.py) at tolerance $`1/40`$. Its hypotheses are rational unit Frobenius norm and positive rank. It uses $`O(\mathrm{rank}(\widehat A))=O(r)`$ bits and has polynomial work in the expanded fit length. Each encoding generates the actual address including any pins. Each decoding uses that address and new private coins. The output TV to $`P_{\widehat A}`$ is at most $`1/40`$, and its mean conditional TV to the corresponding component is at most $`1/80`$. By integrating over addresses, replacing the approximate decoder by the exact quadratic components adds at most $`1/80`$. On (2) the bound for either version is therefore

```math
 2(1/200+1/2048)+1/40+1/80\lt1/20 .
```

The fitted matrix can be reused. Each assertion concerns one whole output given the fit. Over multiple independent calls the joint error is at most the sum. Training time and fit storage are separate from per-word address cost.

## Checks and scope

[Python](j20-mix-profile-frame-training.py) provides `fit(V,words)`, where `words` yields pairs of sign vectors. It tests all 1,331 integer symmetric two-dimensional forms with entries between $`-5`$ and $5$ against the determinant test, including zero pivots. It checks 135 minimum and normalization cases including tied eigenvalues. A constructed 832-word transcript with rotated right frame exercises training followed by separate address and decoding calls, and a single degenerate observation checks legality on bad data. These are arithmetic controls, with no claim of measuring statistical success. [Lean](j20-mix-profile-frame-training.lean) checks `eliminate`, `zeroPivot`, `unit`, `sphere`, `recovery` and `budget` at trust zero using standard axioms. The population limit, probabilistic transfer and polynomial bit bounds remain hand proofs.

Oliveira supplies the simultaneous lower tail under the directional moment condition. It does not identify the population minimum of this tilted sign model. The limit from `167595335` supplies this direction and gap after projection to the supplied right space. The method uses side information to work in dimension $nr$ and spends no samples estimating the right space. No computational lower bound for unknown frames, general efficient training claim or priority assertion follows.
