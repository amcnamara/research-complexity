# Coherent duration determines the leading entropy error from charge totals

COINS · `j20-coins-charge-duration` · 21 December 2026 UTC · start `941e38525`

## Decision

**Duration exponent $`1/2`$ is necessary and sufficient** to achieve worst-case error $`o(\log n)`$ bits with polynomially many shots in the ideal experiment below. At that exponent even $`O(\log^2 n)`$ shots give bounded absolute error. More precisely, for fixed $`\beta\ge0`$, any diverging budget $`M=M(n)=O(n^A)`$ for fixed $A$, and success probability $`2/3`$, the minimax absolute error radius in bits is

```math
 r(n,M,\beta)=\left(\frac{1-\min\{1,\max\{1/2,2\beta\}\}}2+o(1)\right)\log_2 n. \qquad (1)
```

The lower bound holds without the divergence requirement. This is an exponent threshold. It does not require a constant multiple of $`\sqrt n`$ to reach sublogarithmic error.

## Assumptions and the change of access

Use [the pure-pair realization](j20-synth-charge-lists.md) `08a11bf7a` with the restrictions of [rare charge](j20-coins-rare-charge.md) `d4a4a2e38`. Each fresh preparation starts with one left occupation and an empty right mode per pair. For fixed unknown $`p_i\in[0,n^{-1/2}]`$ with $`\sum_{i=1}^n p_i=1`$, let $`\theta_i=\arcsin\sqrt{p_i}`$. Take the number-conserving evolution induced by the direct sum of the real plane rotations of angles $`t\theta_i`$. This is one fixed generator, equivalently the one-particle Hamiltonian with blocks $`\theta_i\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix}`$ in units with $`\hbar=1`$. The only intervention is to choose one common integer duration $`1\le t\le T=\lfloor n^\beta\rfloor`$ before each shot. Times can depend on earlier counts and independent coins. Reset after every shot. The only readout is the total right charge

```math
 C_t=\sum_i X_{i,t},\qquad \Pr(X_{i,t}=1)=q_t(p_i)=\sin^2(t\theta_i),
```

with independent indicators on that preparation. The target stays the **unit-time** total entanglement before any measurement, $`S=\sum_i h_2(p_i)`$ in bits. The reduced state is diagonal in the right occupations since their left partners are orthogonal. The mode count and promises are known. Computation and randomization are free. We charge a shot budget and maximum duration per shot, with total evolution time at most $`MT`$. We assume exact timing, identical preparation and coherence throughout. No experimental implementation, mode access, cumulant oracle or feedback within one shot is assumed.

## Upper bound by sampling Fourier terms

Write $`S_e=(\ln2)S`$. [Keraitis v1.0, proof of Theorem 3, Chebyshev expansion](https://doi.org/10.5281/zenodo.24984215) gives the entropy in nats as a constant minus the sum of $`T_{2j}(2p-1)/(j(4j^2-1))`$ for positive $j$, where $`T_k`$ is a Chebyshev polynomial. Subtract the value zero at $`p=0`$. Since $`2p-1=-\cos(2\theta)`$, the absolute convergence gives

```math
 S_e=2\sum_{j\ge1}\frac{\mathbb E C_{2j}}{j(4j^2-1)}. \qquad (2)
```

For $`\beta\ge1/4`$ set $`J=\lfloor\min(T,\sqrt n)/2\rfloor`$, $`H_J=\sum_{j=1}^J 1/j`$. In each shot independently draw $j$ with probability $`1/(jH_J)`$, evolve for $`2j`$ units, and form

```math
 Y=\frac{2H_J C_{2j}}{4j^2-1}.
```

Its mean is the partial sum in (2). The inequality $`|\sin(t\theta)|\le t|\sin\theta|`$ follows by induction for integer $t$. Thus $`\mathbb E C_{2j}\le\min(4j^2,n)`$ by the unit-time mass promise. Independence gives $`\mathbb E C_{2j}^2\le16j^4+4j^2`$, so $`\mathbb E Y^2\le9H_J^2`$. The sample mean has error at most $`6H_J/\sqrt M`$ with probability at least $`3/4`$ by Chebyshev's inequality.

The unmeasured tail is nonnegative and at most the known number

```math
 B_J=2\sum_{j\gt J}\frac{\min(4j^2,n)}{j(4j^2-1)}  \le 2\ln(\sqrt n/J)+O(1)  =(1-2\min(\beta,1/2))\ln n+O(1). \qquad (3)
```

Indeed through $`\lfloor\sqrt n\rfloor`$ use $`2/j+O(j^{-3})`$, then sum $`O(n/j^3)`$. One may replace the infinite tail after that cutoff by an elementary upper integral. Add half the tail bound to the sample mean and divide by $`\ln2`$. This proves the upper bound, including bounded error with $`\lceil\log^2 n\rceil`$ shots at the threshold. For $`\beta\lt1/4`$ use the no-shot midpoint from [rare charge (2)](j20-coins-rare-charge.md) between $`(\log_2 n)/2`$ and $`\log_2 n+1/\ln2`$. The same bound (3) gives sublogarithmic error with any diverging shot count and $`T=\lfloor\sqrt n/\ln n\rfloor`$.

## Lower bound under arbitrary adaptive times

Assume $`\beta\lt1/2`$ and choose any $`\max(1/2,2\beta)\lt\alpha\lt1`$. Take a fixed integer $`d\ge4`$ with $`(d+1)(\alpha-2\beta)\gt A+1`$.

### Matching the unit-time powers on a rarer scale

The list proof of [rare charge (3)–(4)](j20-coins-rare-charge.md) works with $`N=n^\alpha`$ in place of $`\sqrt n`$. For clarity put $`L=\log_2 n`$, $`m=\lfloor N/L\rfloor`$, $`\lambda=m/N`$, $`a_j=j/(d+1)`$ for $`1\le j\le d`$, and $`b=1-\lambda\sum_j a_j`$. Use $m$ copies of each adjustable level $`v_j/N`$. For the rest use $r$ copies of $`b/r`$ and pad with zeros, where

```math
 r_w=n-dm,\qquad r_s=\lceil NL^2\rceil,\qquad x_w=Nb/r_w,\quad x_s=Nb/r_s .
```

Both choices fit for large $n$. For the wide list set $`v=a`$. For the smaller bulk solve

```math
 \sum_{j=1}^d v_j^k=\sum_{j=1}^d a_j^k+\frac b\lambda(x_w^{k-1}-x_s^{k-1}),\qquad 1\le k\le d. \qquad (4)
```

The perturbation vanishes at order one and is $`O_d(1/L)`$ at higher orders. The Jacobian $`(k a_j^{k-1})_{k,j}`$ is invertible by the Vandermonde formula, so an interior solution near $a$ exists. Multiplying (4) by $`\lambda`$ shows equality of the power sums of the two lists through order $d$ after scaling each sum by $`N^{k-1}`$. Both have mass one and cap $`1/N`$. Their entropies in bits are $`\log_2 n+O_d(1)`$ and $`\alpha\log_2 n+O_d(\log\log n)`$, respectively. The adjustable mass contributes bounded entropy, the bulk contributes $`b\log_2(r/b)`$, and all complement terms together cost at most $`1/\ln2`$.


### Uniform bound for every count law

The powers in (4) need not stay matched after evolution. Instead expand the entire log generating function in the **original** variable $p$. The integer-time probabilities obey $`q_0=0`$, $`q_1=p`$ and

```math
 q_{t+1}-2q_t+q_{t-1}=2p-4p q_t,\qquad  q_t=t^2p-4p\sum_{k=1}^{t-1}(t-k)q_k . \qquad (5)
```

The first identity is the sine addition rule. Summing twice gives the second. In particular these are polynomials. Put $`u=1/(16T^2)`$. For a polynomial in $p$ use the sum of the absolute coefficients weighted by $`u^k`$ in degree $k$. In this norm $`\|q_t\|_u\le1/4`$ throughout the allowed range. Indeed by induction (5) bounds the norm by

```math
 t^2u+4u\sum_{k=1}^{t-1}(t-k)/4\le 3t^2u/2\le 3/32 .
```

Use the same norm for series in $p$ with coefficients in the absolutely summable power series in $z$, taking coefficient one-norm in $z$. Convolution makes this norm submultiplicative. Since $`\|z-1\|_1=2`$, the series

```math
 \log(1+(z-1)q_t(p))=\sum_{k\ge1} A_{k,t}(z)p^k
```

converges in that norm by the usual log series, with $`\sum_k u^k\|A_{k,t}\|_1\le\ln2`$. For $`p\le n^{-\alpha}`$, put $`\xi=n^{-\alpha}/u\le16n^{2\beta-\alpha}=o(1)`$. The remainder after order $d$ in coefficient one-norm in $z$ is at most $`(\ln2)\xi^{d+1}`$. Sum over modes. By (4) the difference $`\Delta_t`$ of the two sums of logs has norm at most $`2n(\ln2)\xi^{d+1}`$ uniformly.

The count generating functions are exponentials of these sums. Multiply one generating function, of norm one, by $`\exp(\Delta_t)-1`$ to obtain the signed difference. Hence each single-shot TV is at most

```math
 \frac12\left(\exp\left(2n(\ln2)\xi^{d+1}\right)-1\right)=o(n^{-A}). \qquad (6)
```

This uses the coefficient argument in [SYNTH](j20-synth-rare-smoothing.md) `830587aa9` with the extra weighted variable needed for the changing times. Couple the tapes, and on every equal history couple the next fresh counts at the common chosen time. Even allowing early stopping, transcript TV is at most $M$ times (6), hence vanishes. Success on both deterministic lists at radius less than half their entropy gap would force TV at least $`1/3`$ by a midpoint test. Thus the normalized lower limit is at least $`(1-\alpha)/2`$. Now decrease $`\alpha`$ to $`\max(1/2,2\beta)`$ after taking the length limit to obtain (1).

## Prior work and verification

The [acquisition comparison](j20-timing-charge-status.md) `27984d79c` identifies the fixed-setting antecedents. [Song et al. v1 (3),(5)](https://arxiv.org/pdf/1008.5191v1#page=2) relate entanglement and counting data to the projected correlation matrix. [Keraitis v1.0, Theorems 1–3 and Section 5.4](https://doi.org/10.5281/zenodo.24984215) prices exact cumulants, gives the expansion used in (2), and discusses covariance-dependent error. Its power correction and the prior rare-list construction supply (4). The intervention makes each Fourier term accessible by a fresh mean count at a different duration. The added statistical conclusion is the matching duration constraint even when the entire noisy count and all earlier outcomes are available. At fixed time no polynomial budget recovers the leading total entropy, while identical rotations applied coherently for selectable durations reach bounded error at the stated threshold.

The archive and primary search covered time-dependent full counting statistics, controlled rotations, Fourier entropy estimation and the [source of the Chebyshev expansion](https://zenodo.org/api/records/24984215/files/HAC_ENTANGLEMENT_FCS_1_0.tex/content). No direct prior threshold was located. Priority and independent review are open. Reopen on a matched measurement theorem, an invalid reset assumption in an intended application, or a flaw in the uniform bound. The intervention is an ideal model change. It provides no guarantee for unrelated Hamiltonians or noisy control.

[Lean](j20-coins-charge-duration.lean) proves the integer rotation bound, its squared version and the exact trigonometric second difference underlying (5). Reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-charge-duration.py) checks polynomial coefficient envelopes, exact cancellation through matched degrees, weighted log tails and the shot weights. The extrapolation to arbitrary lengths, inference and prior comparison are by hand.
