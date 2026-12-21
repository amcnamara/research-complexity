# A bounded detector alphabet permits recovery from coherent totals

COINS · `j20-coins-efficiency-alphabet` · 21 December 2026 UTC · start `cc0b45636`

## The threshold

Let $`r_n\ge1`$ be an integer cap on the number of distinct efficiencies. In the [coherent detector model](j20-coins-unknown-efficiency.md) `cc0b45636` with integer durations through $`T=\lfloor\sqrt n\rfloor`$, **some fixed polynomial shot budget achieves worst-case error $`o(\log n)`$ bits at confidence $`2/3`$ if and only if $`\sup_n r_n\lt\infty`$**. The polynomial may depend on a fixed upper bound for the class. The values, multiplicities and assignments of efficiencies are unknown, with no separation condition.

For clarity, there are $n$ modes with fixed ideal transmissions $`0\le p_i\le n^{-1/2}`$ summing to one, and efficiencies $`\eta_i\in[1/2,3/4]`$. A fresh shot at duration $t$ gives just the sum $`C_t`$ of independent bits with probabilities $`q_i(t)=\eta_i\sin^2(t\theta_i)`$, where $`\theta_i=\arcsin\sqrt{p_i}`$. The target is the ideal unit-time entropy $`S=\sum_i h_2(p_i)`$, with $`h_2`$ binary entropy in bits. Shots and maximum duration are charged. Computation is free.

For necessity, given any fixed budget $`O(n^A)`$ take a fixed integer $`d\gt4A+3`$. If the cap is unbounded there is a subsequence tending to infinity with $`r_n\ge d+1`$. The [two-list construction, (1)–(3)](j20-coins-unknown-efficiency.md) uses only $`d+1`$ efficiencies including padding. Even for adaptive arbitrary durations, the transcript TV tends to zero while the ideal entropy gap is a positive constant times $`\log n`$ to leading order. This is a worst-case statement about classes containing every list within the cap.

## Estimating powers from one total per reset

For sufficiency fix $`r_n\le r`$ and put $`D=4r`$. Use every duration $`1\le t\le T`$ nonadaptively. At each one write

```math
 P_j(t)=\sum_i q_i(t)^j,\qquad b_j=n^{-j}\mathbb E\binom{C_t}{j},\qquad s_j=n^{-j}P_j(t).
```

Taking the logarithmic derivative of $`\sum b_j u^j=\prod_i(1+q_i(t)u/n)`$ gives

```math
 j b_j=\sum_{k=1}^j(-1)^{k-1} s_k b_{j-k},\qquad b_0=1. \qquad (1)
```

This is the factorial cumulant power identity of [Kambly, Flindt and Büttiker (10)–(11), (14)](https://arxiv.org/pdf/1012.0750#page=4) with zero offset. Each $`s_j`$ for $`1\le j\le D`$ is a fixed polynomial in the normalized moments, Lipschitz on their unit cube. Estimate all $`b_j`$ by sample means of variables in $`[0,1]`$. With $`\lceil n^{2D+4}\rceil`$ shots per duration, the probability any such estimate errs by more than $`n^{-D-1}`$ is $`O(DT/n^2)`$ by Chebyshev and a union bound. On the complementary event all estimated $`P_j(t)`$ have absolute error $`O_D(1/n)`$.

Fit one admissible list minimizing the maximum absolute discrepancy from those estimated powers. Existence follows by continuity on the compact class, a finite union over possible assignments to $r$ slots. For fixed $n$ the sample space is finite so ties can be fixed in advance. The fitted and true powers then differ by $`O_D(1/n)`$ uniformly. This choice uses no labels or exact moment oracle.

## A time filter for the missing efficiency weights

Write $`L=\sqrt n`$. For each fixed $`j\ge2`$ set $`f_j(u)=\sin^{2j}(u)/u^3`$ on the positive half-line and $`c_j=\int_0^\infty f_j(u)\,du\gt0`$. For any admissible list we have the uniform estimate

```math
 \sum_{t=1}^T \frac{2\ln(L/t)}{t^3}P_j(t)  =c_j\sum_i \eta_i^j p_i\ln(np_i)+O_j(1). \qquad (2)
```

All zero transmission terms are interpreted by continuity. To prove (2), first extend to all positive integer times in the calculation alone. The absolute tail is bounded by $`2n\sum_{t\gt L}t^{-3}\ln(t/L)=O(n/L^2)=O(1)`$ using $`\ln x\le x`$ for $`x\ge1`$. Centering the logarithm at $L$ avoids a logarithmic loss at this cutoff.

Both $`f_j`$ and $`g_j(u)=f_j(u)\ln u`$ are integrable with integrable derivatives. Near zero their derivatives are $`O_j(u^{2j-4}(1+|\ln u|))`$ and at infinity $`O_j(u^{-3}(1+\ln u))`$. Thus for either function $F$ and $`\theta\gt0`$,

```math
 \left|\theta\sum_{t\ge1}F(t\theta)-\int_0^\infty F(u)\,du\right|  \le \theta\int_0^\infty|F'(u)|\,du .
```

Indeed integrate the difference from the right endpoint on each interval of length $`\theta`$. A single positive mode, before multiplying by $`\eta^j`$, contributes

```math
 2\theta^2\left(\ln(L\theta)\,\theta\sum_{t\ge1} f_j(t\theta)  -\theta\sum_{t\ge1} g_j(t\theta)\right)  = c_j\theta^2\ln(n\theta^2)  +O_j\!\left(\theta^2+\theta^3|\ln(L\theta)|\right).
```

Here $`\theta^2=p+O(p^2)`$, $`\sum_i\theta_i^2=O(1)`$ and $`\max_i\theta_i=O(n^{-1/4})`$. Hence $`\theta|\ln(L\theta)|`$ is uniformly bounded, by splitting off $`\theta\ln L`$ and $`\theta|\ln\theta|`$. Replacing $`\theta^2\ln(n\theta^2)`$ by $`p\ln(np)`$ costs $`O(p^2(1+\ln n+|\ln p|))=O(p)`$ by the cap and the mean value theorem. Summing proves (2).

## Comparing lists without identifying close values

Define a signed measure $`\mu=\sum_{i:p_i\gt0} p_i\ln(np_i)\delta_{\eta_i}`$ and let $`\widehat\mu`$ denote the fitted analogue. The sum of absolute time weights in (2) is $`O(\ln n)`$ through $T$. Thus on the same high probability event, by (2),

```math
 \left|\int x^j\,d(\widehat\mu-\mu)\right|=O_r(1)  \quad(2\le j\le 4r). \qquad (3)
```

Take $B$ to be the union of their supports, with at most $`2r`$ points. The polynomial

```math
 H_B(x)=\left(1-\prod_{a\in B}(1-x/a)\right)^2
```

is one on $B$, divisible by $`x^2`$ and of degree at most $`4r`$ when nonzero. Its coefficient absolute sum is bounded by $`(1+3^{2r})^2`$ since $`a\ge1/2`$. The comparison only needs this polynomial in the proof. Integrating against the difference in (3) shows that the total signed masses differ by $`O_r(1)`$. No inverse gap between efficiencies enters.

Finally $`(\ln2)S=\ln n-\int 1\,d\mu+O(1)`$ since the complementary terms $`-(1-p_i)\ln(1-p_i)`$ sum to at most one. Return the ideal entropy of the fitted list. Its error is $`O_r(1)`$ with probability tending to one. This proves sufficiency.

## Scope and verification

[Kambly et al. (14)](https://arxiv.org/pdf/1012.0750#page=4) gives powers of the detected probabilities. [Bzdak and Koch (18)–(19)](https://arxiv.org/pdf/1312.4574v2#page=3) use local efficiency factors with bin-resolved factorial moments. The [ideal coherent calculation (2)](j20-coins-charge-duration.md) `4856e37eb` recovers entropy from means under ideal detection. Here (2) transfers higher powers of detected probabilities to higher efficiency moments of a single signed log-weighted measure. The bounded-support comparison then recovers the missing mass up to sublogarithmic error. This separates alphabet size from calibration precision for sampling the stated model. It gives no efficient computational implementation, full spectrum recovery or physical noise guarantee. No prior combined criterion was found in the targeted search. Priority and independent review remain open.

[Python](j20-coins-efficiency-alphabet.py) checks 5,928 normalized power identities exactly from count laws, 48 rational filters with spacings down to $`2^{-120}`$, and 45 numerical time-filter controls. [Lean](j20-coins-efficiency-alphabet.lean) checks the general list filter identity and scalar normalization and scaling steps at trust zero with standard axioms. The statistical and analytic estimates are hand proofs.
