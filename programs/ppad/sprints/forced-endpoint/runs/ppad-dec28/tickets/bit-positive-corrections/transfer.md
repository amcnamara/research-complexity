# No positive multiplier of the proposed price suffices for general scores

Write $`\|\cdot\|_{\rm coef}`$ for the sum of absolute coefficients in the ordinary multilinear monomials $`[U\subseteq X]`$ of the free coordinates. It bounds every absolute value and is submultiplicative, since multiplication takes unions. Norms indexed by a number below use the chosen product probability law.

## Claim and quantifiers

Use the single [signed sample](sample.md) on all $`n`$-sparse inputs among $`4^n`$ addresses. Put

```math
 \sqrt n\le\lambda\le n^{3/5},\qquad
 D=\left\lfloor\frac{\lambda}{k h}\right\rfloor,\qquad
 W(X)=1+2 S_X^{2D},
 \quad k=\ell^2,\quad h=\lceil\sqrt{\log_2\ell}\rceil,\quad
 \ell=\lceil\log_2 n\rceil .
```

This is an odd positive integer and counts at most $`1+2 N_X^{2D}=\exp(O(\lambda))`$ signed units before cancellation. Both scores will receive this same factor.

Fix constants $`0\lt\delta\lt1/2`$, $`C,c_0\gt0`$. After seeing the sample one can choose **any** restriction and law from [the estimates](sample.md#uniform-estimates) with this $\delta$. Choose **any** two real functions $`F_i`$ of the free bits with

```math
 1\le |F_i(X)|,\qquad \|F_i\|_{\rm coef}\le e^{C\lambda}.
```

Each may include both an original signed score and its own positive correction. Choose **any** powers $`a,c\ge0`$ with $`r=a+c\ge c_0 n/\lambda`$. For all sufficiently large $n$,

```math
 Y=|WF_1|^a |WF_2|^c,\qquad
 \boxed{\ln\frac{\|Y\|_4}{\|Y\|_1}=\Omega(n/\ell^{14}).}         \qquad (1)
```

Thus the obstruction applies even when the exponent pair is chosen last. In fact the lower bound holds for every pair in that range. The estimate is superpolynomial in the face cap on the original ratio scale. It has no parity premise.

## Reducing all corrections to one polynomial weight

Let $`V=|F_1|^{a/r}|F_2|^{c/r}`$, so $`Y=(WV)^r`$. Set

```math
 q=\lfloor n/(\lambda\ell^{12})\rfloor,\qquad
 B=F_1^{2\lfloor qa/(2r)\rfloor}F_2^{2\lfloor qc/(2r)\rfloor},\qquad
 M=(\mathbb E_\pi V^q)^{1/q}.
```

Here $q$ denotes a moment order, distinct from the probe budget. We have $`1\le B\le V^q\le e^{4C\lambda}B`$ and $`\|B\|_{\rm coef}\le e^{C\lambda q}`$. This uses even powers, including zero, and explains why the two corrections may be arbitrary and unrelated.

Use the central interval $J$ of sizes within $`n/\ell^3`$ of $`\mu=\mathbb E_\pi |X|`$. It lies above $`\delta^2 n/2`$ for large $n$. Its complement has probability at most $`2e^{-n/(2\ell^6)}`$. For a centered bit the log moment generating function has zero value and derivative at zero and second derivative at most one by the tilted variance. Multiply the resulting exponential bounds over bits and apply Markov in both directions. Consequently

```math
 \mathbb E_\pi [J] B\ge\tfrac12\mathbb E_\pi B
 \ge\tfrac12 e^{-4C\lambda}M^q .                             \qquad (2)
```

Indeed $`\mathbb E B\ge1`$ and $`\lambda q\le n/\ell^{12}`$. Throughout $J$ the sample sizes $`N_X`$ lie between $`N_-,N_+`$ with $`N_+/N_-=1+o(1)`$. In (1) of the sampling proof the binomial ratio between either endpoint and the center costs only $`\exp(O_\delta(k/\ell^3))`$ by multiplying $k$ factors. Both sample sizes exceed every fixed power of $n$.

## Tilting the signs without paying for the corrections twice

Use $`s=\sqrt n/\ell^5`$, $`d=\lfloor n/\ell^5\rfloor`$ and

```math
 G_z(X)=\sum_{j=0}^d z^j P_j(X),\qquad 0\le z\le 2s .
```

Here $`P_j`$ are the normalized elementary symmetric coefficients of the selected signs present at $X$. Two different facts will matter. Pointwise on typical inputs $G_z$ is nearly a positive density. Against a bounded-coefficient polynomial it has much lower effective degree as a function of $z$.

**Pointwise estimates.** On $J$ the full polynomial is

```math
 \mathcal G_z=\prod_{u\in I_X}(1+z\sigma_u/\sqrt{N_X})
           =\exp(z Z_X-z^2/2+o(1)).
```

The error in the logarithm is $`O((2s)^3/\sqrt{N_-})=o(1)`$. Pair opposite signs first, so the paired factors are $`1-z^2/N_X`$ and the remaining $`|S_X|`$ factors have the same sign. For every $t\ge0$ it follows that

```math
 \sum_j t^j |P_j(X)|\le e^{t^2/2+t|Z_X|}.
```

On $`|Z_X|\le u=\sqrt n/\ell`$, the truncation error is at most $`2^{-d}\exp(8s^2+4su)\le e^{-\Omega(d)}`$ by using $t=4s$. In particular on $`s\le z\le 2s`$ and $`-u\le Z_X\le s/4`$, the absolute value of $G_z$ is at most $`e^{-\Omega(s^2)}`$.

For all inputs in $J$, $`|G_z|\le\exp(O(d\ln n))`$. For $j\ge1$ take $`t=n^{-2}`$ in the coefficient bound and use $`|Z_X|\le n^2`$, giving $`|P_j|\le e^2 n^{2j}`$. The part of $J$ with $`|Z_X|\gt u`$ has probability at most $`(8/\ell)^{v_2}`$, $`v_2=\lfloor n/\ell^3\rfloor`$, by [the moment bound](sample.md#uniform-estimates). This absorbs the last estimate even multiplied by $`e^{C\lambda q}`$.

**Mass bound.** Equation (2) of the sampling proof with monomial one gives $`\mathbb E_\pi [J]G_z\le1+o(1)`$ by summing a geometric series with ratio $`2s e^{-c_\delta k}`$. Inside $`|Z_X|\le u`$ the negative part is bounded by the truncation error. Outside, use the just-proved tail bound. Therefore, writing $`G_z^+=\max(0,G_z)`$,

```math
 \mathbb E_\pi [J]G_z^+\le2 .                               \qquad (3)
```

**Extrapolation.** Put $`T=\lceil C_1 \lambda q/k\rceil`$ for a constant $`C_1`$ sufficiently large in terms of $C,\delta$. In particular $`T=\Theta(n/\ell^{14})`$ and $`T\lt d`$ eventually. In $`\mathbb E_\pi [J] B G_z`$ discard powers of $z$ above $T$, leaving a polynomial $P(z)$. The absolute error is at most

```math
 e^{C\lambda q}\sum_{j\gt T}(2s e^{-c_\delta k})^j
 \le e^{-\Omega(kT)}.                                      \qquad (4)
```

This follows by expanding $B$ into monomials and applying the uniform bound (2) of the sampling proof. Uniformity in the coefficients costs only the single norm factor displayed here.

At some $`z\in[s,2s]`$ we have $`|P(z)|\ge(4e)^{-T} P(0)`$. Indeed interpolate at $`s(1+i/T)`$ for $`i=0,\ldots,T`$. Each absolute interpolation weight at zero is at most $`(2T)^T/(i!(T-i)!)`$. Summing gives at most $`(4T)^T/T!\le(4e)^T`$. Since $`P(0)=\mathbb E_\pi [J]B\ge1/2`$, (4) is negligible.

For this $z$ restrict to the event $`A=J\cap\{s/4\lt Z_X\le u\}`$. The weighted absolute contribution from its complement in $J$ is at most

```math
 e^{C\lambda q}\left(e^{-\Omega(s^2)}
       + e^{O(d\ln n)}(8/\ell)^{v_2}\right)=e^{-\Omega(s^2)} .
```

Here $`s^2=n/\ell^{10}`$ dominates $`\lambda q`$. On $A$ the negative part costs at most $`e^{C\lambda q-\Omega(d)}`$ by the same truncation estimate. Thus the interpolated absolute value forces **positive** mass on $A$. Using (2) and $`\lambda=o(T)`$ yields

```math
 \mathbb E_\pi [A]G_z^+ V^q\ge e^{-O(T)}M^q .               \qquad (5)
```

This is where bounding the first moment of the positive part in (3) is essential. Estimating (5) solely by a pointwise upper bound for the density would lose too much upon raising the moment order.

## Paying for the rare set

For the nonnegative measure with density $`[A]G_z^+`$ apply the power mean inequality from $q$ to $r$. Its mass is at most two and $`r\ge q`$ eventually. By (3) and (5),

```math
 \mathbb E_\pi [A]G_z^+ V^r\ge e^{-O(rT/q)} M^r .
```

On $A$, $`G_z^+\le e^{O(su+s^2)}`$ and $`W\ge W_{\rm hi}=1+2(\sqrt{N_-}s/4)^{2D}`$. Hence

```math
 \ln\mathbb E_\pi Y\ge r\ln(M W_{\rm hi})-O(rT/q+su+s^2).    \qquad (6)
```

Outside the union $E$ of the following three exceptional events, $`Y\le (M W_{\rm lo})^r \exp(rD\ln\ell/2)`$, where $`W_{\rm lo}=1+2(\sqrt{N_+}s/\ell)^{2D}`$.

* The size misses $J$.
* In $J$, $`|Z_X|\gt s/\ell`$.
* $`V\gt M\exp(D\ln\ell/2)`$.

The size estimate, the first moment order $`v_1`$ of [the sample](sample.md#uniform-estimates) and Markov at order $q$ give

```math
 \pi(E)\le 2e^{-n/(2\ell^6)}+(8/\ell)^{v_1}
                 +e^{-qD\ln\ell/2}
          \le e^{-\Omega(n/\ell^{14})}.
```

By the size ratio on $J$, $`\ln(W_{\rm hi}/W_{\rm lo})\ge D\ln\ell`$ eventually. The error terms in (6) are $`o(rD\ln\ell)`$. Indeed $`T/q=O(\lambda/\ell^2)`$, $`D\ln\ell=\Theta(\lambda\sqrt{\ln\ell}/\ell^2)`$ and $`su+s^2=O(n/\ell^6)`$. Thus for large $n$, $`\mathbb E_\pi [E]Y\ge \mathbb E_\pi Y/2`$. Hölder bounds the left side by $`\pi(E)^{3/4}\|Y\|_4`$, proving (1).

All constants may depend on the fixed bias and dimension margin, the correction cost exponent and the lower cutoff on total powers. The tables are fixed independently of those choices.

## Multiplying just one score

For any fixed $\eta\gt0$, the same conclusion holds for $`Y=|WF_1|^a|F_2|^c`$ if $`a\ge\eta r`$. Keep the same $V,B$ and the entire argument through (5). Replace the lower bound in (6) by

```math
 r\ln M+a\ln W_{\rm hi}-O(rT/q+su+s^2).
```

Use threshold $`M\exp(\eta D\ln\ell/2)`$ for $V$ and upper bound $`M^r W_{\rm lo}^a\exp(\eta rD\ln\ell/2)`$ off the exceptional set. This only changes a constant in the Markov exponent. The gain is at least $`aD\ln\ell`$ before subtracting the threshold loss and lower order terms. In particular one can take $`\eta=1/2`$ for $`c\le a`$. This excludes a repair that only looks for a shared positive factor.
