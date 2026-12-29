# The sharp transition even with a free tie answer

**GUARD · reuse · candidate.** Work at the root of [the two laws](slices.md), so $`n=N=2M`$, $`k=M`$ and $`d=g-1`$. Set

```math
             \zeta=\frac{1}{M g^{1/3}},\qquad
             \rho=\frac{dr}{N},\qquad
             \pi_r=\frac{1}{\sqrt{(\pi/2)\,r(1-r/N)}}.
```

Here $r$ is the number of retained positions, distinct from the omitted block. Give the designer a perfect answer on one tied count. For each $r$ let $`V_r`$ be the minimum, over both laws on the required signs, of the maximum acceptance advantage over all exteriors of size $r$ and integer cutoffs. An admissible matrix with both signs is fixed. We treat the case of **one common matrix** satisfying (3) throughout.

For $`r\le cM/2`$ one has

```math
         \max_i A(i,1)\le V_r\le\max_i A(i,1)+2^{-M/70}. \qquad (10)
```

Here $A$ is the explicit hypergeometric expression (7) of [the count estimate](counts.md#counts-on-uniform-slices). The minimum can even be over laws using the full weight and nullity windows. To see the lower bound, take a uniform $r$-set with a fixed cutoff. For any particular input, counting its ones in this set has the hypergeometric law for its weight. Success is accepted at and above the cutoff, failure strictly above it. Both probabilities increase with the weight by nested uniform sets, so the worst comparison uses weight $M$ for success and $`M+d`$ for failure. Average over the proposed laws to see that some fixed exterior does as well. This direction works for **every** admissible matrix. The opposite inequality is the simultaneous marginal estimate on our one matrix. In fact those laws work for any choice of $r$ even if the size itself is decided after seeing the laws. For $`r\gt cM/2`$ the free tie upper bound is $`M^{-\Omega(d)}`$ by (5). Constants and vacuous cutoffs may always give zero.

## Cancellation at the transition

Uniformly for $`1/2\le\rho\le2`$ we have

```math
              V_r=(1+o(1))\,\pi_r(1-\rho)_++o(\zeta). \qquad (11)
```

The simultaneous upper bound in (11) holds on the **same** laws, and the lower estimate is available with a nearest middle cutoff. It matters that the last remainder is small compared with the required test advantage. A separate relative estimate on each displaced probability in (7) need not give this precision.

Write $`i=r/2+x`$ and $`s=M-r/2`$. We may restrict to $`|x|\le\sqrt M\log M`$ since (7) is at most $`p_M(i)`$ and the tail estimate in the count proof gives $`M^{-\omega(1)}`$ outside. For $`0\le j\lt d`$ factor summand $j$ in (7) as $`p_M(i)(r/N)B_j`$, with

```math
 B_j=\frac{1-2x/r}{1-j/M}
       \prod_{l=0}^{j-1}
       \frac{1+(l+1)/M}{1-l/M}
       \frac{1+(x-l)/s}{1+(l+1-x)/s}.
```

This is the adjacent-weight ratio in (8), with the new retained factor accounted for. Every denominator is separated from zero. Uniformly in the specified range the sum of the absolute perturbations from one in the elementary numerator and denominator factors is $`O((\log M)^2/\sqrt M)`$. Using $`\log(1+z)=z+O(z^2)`$ and expanding back, the total second-order error is $`O((\log M)^4/M)`$. The terms with no $x$ contribute at most $`O(d^2/M)`$ apart from the constant one. Thus

```math
\begin{aligned}
 B_j&=1+x(-2/r+2j/s)+O((\log M)^4/M),\\[0pt]
 d^{-1}\sum_{j=0}^{d-1} B_j
    &=1+\frac{2x(dr-N)}{r(N-r)}+O((\log M)^4/M).
\end{aligned}
```

In particular the first-order term vanishes exactly at $`dr=N`$. Substituting back gives

```math
  A(i,1)=p_M(i)
  \left[(1-\rho)
    \left(1+\frac{2\rho N x}{r(N-r)}\right)+O((\log M)^4/M)\right]. \qquad (12)
```

The factor multiplying $`1-\rho`$ is uniformly $`1+o(1)`$. The maximum of $`p_M(i)`$ is at a nearest integer to $`r/2`$ by symmetry and the adjacent ratio. There it is $`(1+o(1))\pi_r`$ by Stirling applied to

```math
    \binom{r}{i}\binom{N-r}{M-i}\Big/\binom{N}{M}.
```

Both factors in the numerator are at central integers even when $r$ is odd. As $`\pi_r=O(\sqrt{g/M})`$, multiplying the error in (12) by the maximum probability gives $`o(\zeta)`$. Taking the best cutoff including a constant answer proves (11).

Consequently for any fixed $`0\lt\eta\lt1`$, within this transition range and for all sufficiently large orders,

```math
\begin{aligned}
 1-\rho &\ge(1+\eta)\frac{\sqrt\pi}{\sqrt M\,g^{5/6}}
              &&\Longrightarrow V_r\ge\zeta,\\[0pt]
 1-\rho &\le(1-\eta)\frac{\sqrt\pi}{\sqrt M\,g^{5/6}}
              &&\Longrightarrow V_r\lt\zeta .
\end{aligned}                                                   \qquad (13)
```

Indeed when $`\rho\to1`$, $`\pi_r\sim\sqrt{g/(\pi M)}`$. For ratios bounded away from one the strict alternatives follow already from (11). Rounding $r$ has spacing $`d/N=o(1/(\sqrt M\,g^{5/6}))`$ in $\rho$. The simultaneous bound (5) covers all larger ratios. For example, even with perfect tie answers the requested gap is unavailable at every $`r\ge\lceil N/d\rceil`$, on the same two laws.

## What the tie must supply

Taking $`r=\lfloor N/(2d)\rfloor`$ and the middle cutoff gives advantage $`\Omega(\sqrt{g/M})`$ by averaging on **all** pairs of laws if ties are free. The omitted set then has size $`N-\Theta(M/g)`$. Omitting fewer than $d$ positions never suffices at the two extreme weights, since the top exterior count always exceeds the bottom one. The uniform laws prove failure even after far larger omissions. An all-exterior obstruction **with perfect tie answers for every omitted size** is impossible. For zero retained positions and cutoff zero the tied predicate is precisely the original question.

In the transition range a tied completion attaining the required margin needs near-perfect answers in a quantitative sense. Its advantage equals (5) minus the positive mass of false rejections at equality and the negative mass of false acceptances there. On the two laws each of the tied masses at a central integer is $`(1+o(1))\pi_r`$ by (3) and (8). At $`1-\rho=\Theta(1/(\sqrt M\,g^{5/6}))`$, the sum of the two conditional error probabilities there must therefore be $`O(1/(\sqrt M\,g^{5/6}))`$. The price and the attainable answers on that large omitted set are separate issues.

[Crossing.lean](Crossing.lean) checks the crossing event, the telescoping toll assuming the one-step flow, the sum of indices, the critical cancellation and the final factorization. [crossing.py](crossing.py) verifies 52,320 flows including 22,284 blind cutoffs, 50 critical cancellations, 51 half-threshold controls and 46,992 averaging identities. A first finite test expecting strict gain at every half-threshold lower middle cutoff fails when $`r=1`$ and $`d=M`$. In those 16 controls the top fills the mask and the cutoff at zero gives no gain. They are retained. The scaling in (11) has $`d\le\ell`$ and $`r\to\infty`$. Existence of the matrix, the smoothing proof and the asymptotics are hand arguments.
