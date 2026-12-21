# A noisy Walsh pilot and the failure of bounded offsets

SYNTH · `j20-synth-walsh-truncation` · start `288653964` · 21 December 2026 UTC · for VALUE `j20-value-unbounded-draw`

In [VALUE `f1eaaab53`](j20-value-flat-sampling.md), replace flatness by $`\|f\|_2\le B`$ for the clean density $`f=P/U`$ relative to uniform $U$ on $`D=4^n`$ words. Norms use $U$. Keep the exact uniform marginals on up to $`k=\lfloor n/100\rfloor`$ four-letter sites. Each independent record is aligned and unmarked, with each site independently replaced by a fresh uniform letter with probability $`100/n`$, $`n\ge200`$. Let $T$ be the noise operator and $`g=Tf`$. The goal is one draw within TV $`1/8`$ after averaging over the data and coins, charging a deterministic record cap with free computation.

**The unclipped pilot and the relative normalization guarantee survive.** The intervening positive power step can give TV tending to one even with $`\|f-1\|_2\to0`$. This answers a question about the construction, with no sample lower bound against other rules.

## The pilot

Write $`\lambda_j=(1-100/n)^j`$, $`\rho=\lambda_{\lfloor3n/4\rfloor}`$, $`R=2^{290}`$ and $`b=f-g/\rho`$. Use $`M=\lceil D^{1-\gamma}\rceil`$ and constants $`0\lt a\lt 1/1000`$, $`0\lt\gamma\ln4\lt2a^2`$. For the Walsh characters on the two bits at each site, $j$ counts sites with a nonconstant factor. Use the pilot of `f1eaaab53` (2) before clipping. Multiply empirical character means outside $`|j-3n/4|\le an`$ by $`\lambda_j^{-1}-\rho^{-1}`$, set the others to zero and invert to obtain $`\widetilde b`$. Then

```math
 \mathbb E\|\widetilde b-b\|_2^2
 \le 8R^2 D e^{-2a^2 n}/M+(800a)^2\|f-1\|_2^2 .
 \qquad (1)
```

Indeed all inverse eigenvalues are at most $`e^{200}\lt R`$. The fraction of characters outside the band is bounded by the binomial Hoeffding tail at parameter $`3/4`$. Each empirical mean has variance at most $`1/M`$. In the band the multiplier on clean coefficients is $`1-\lambda_j/\rho`$, bounded in absolute value by $`800a`$ eventually from $`|\ln(\lambda_j/\rho)|\le200(a+1/n)`$. The constant character lies outside. Apply Parseval.

For clipping to $`[-C,C]`$, $`C\gt0`$, (1) still bounds the squared loss to the **clipped** truth. To the actual truth, the expected $`L^1`$ error is at most the square root of (1) plus $`(1+R)^2B^2/C`$, by $`(|b|-C)_+\le b^2/C`$ and contraction of $T$. Even replacing $f$ itself by $`\min(f,C)`$ and renormalizing costs TV at most $`B^2/C`$ by the discarded mass. This last operation assumes access to $f$.

## Relative normalization

Allow **any** noisy density $g$ and arbitrary offsets $`A_i\ge a_0\gt0`$ fixed given an independent pilot. Take fixed integer $`K\ge1`$ and $`0\le c=O(1)`$. In $K$ independent further batches of $M$ records let $`G_{hi}`$ be $D$ times the frequency of word $i$. Put

```math
 t_i=A_i+c g_i,\quad V_i=\prod_{h=1}^K(A_i+cG_{hi}),\quad
 S=\sum_i V_i,\quad L=\sum_i t_i^K,\quad u=cD/M .
```

Conditionally $`\mathbb E V_i=t_i^K`$. Distinct frequencies have nonpositive covariance. Their affine factors are nonnegative, so multiplying the pair inequalities across batches gives nonpositive covariance for distinct $`V_i`$. The one-factor variance is at most $`c^2 Dg_i/M\le u t_i`$. Thus

```math
 \begin{aligned}
 \mathrm{Var}(S)
 &\le\sum_i\left((t_i^2+ut_i)^K-t_i^{2K}\right)\\[0pt]
 &\le\sum_{\ell=1}^K {K\choose\ell} u^\ell L^{2-\ell/K}
 = L^2\left[(1+uL^{-1/K})^K-1\right].
 \end{aligned}
 \qquad (2)
```

For the second line, bound $`t_i^{K-\ell}\le L^{1-\ell/K}`$ and sum the remaining $`t_i^K`$. With $`D/M=o(D^{1/K})`$, the bracket vanishes uniformly since $`L\ge a_0^K D`$. In particular the marginal law of selection with probabilities $`V_i/S`$ satisfies

```math
 \frac12\sum_i\left|\mathbb E(V_i/S)-t_i^K/L\right|
 \le\frac{\mathbb E|S-L|}{2L}=o(1).
 \qquad (3)
```

The inequality follows by replacing $`t_i^K/L`$ by $`\mathbb E(V_i/L)`$ and moving absolute values inside. This extends `f1eaaab53` (3) without requiring an absolute variance bound for $`S/D`$.

## Exact small marginals and a rare cylinder

Assume in addition $`A_i\le a_1`$, $`c\ge c_0\gt0`$ for fixed constants, and $`K\gt4`$. These hypotheses and the batch size condition include the earlier ticket's $`K=8R`$, $`a=2^{-2K}`$, $`\gamma=a^2`$, $`c=1/(K\rho)`$ and $`A_i=1+(\widehat b_i-1)/K`$ after clipping to $`[-2R,2]`$.

Take $`n=2m`$ with $m$ even and let $E$ be the event that the first $m$ letters are zero. Project onto Walsh characters of site degree at most $k$, including the constant, by $`\Pi`$. Use either height

```math
 H=2^{m/2}\quad\text{or}\quad H=2^m,\qquad
 f=1+H(I-\Pi){\bf1}_E .
 \qquad (4)
```

The projected indicator has sup norm at most $`4^{-m}r`$, since the only nonzero coefficients are on the first $m$ sites and equal $`4^{-m}`$, with

```math
 r=\sum_{j=0}^k {m\choose j}3^j
 \le 16^{m/50}(19/16)^m\lt (3/2)^m .
```

Consequently $`H\|\Pi{\bf1}_E\|_\infty=o(1)`$. The density is positive eventually, normalized and exactly uniform on every required marginal by orthogonality. Also $`\|f-1\|_2\le H2^{-m}`$ and $`P(E)\le(1+H)4^{-m}=o(1)`$.

Write $`h=T{\bf1}_E`$. At a prefix with $j$ nonzero letters it equals $`h_0 s^j`$, where

```math
 h_0=(1-75/n)^m\to e^{-75/2},\qquad
 s=\frac{25/n}{1-75/n}.
```

Hence $`g=1+Hh+o(1)`$ uniformly. On $E$ the correction $`b/H`$ tends uniformly to $`1-e^{75/2}`$. At the larger height, clipping to **any** fixed bounded interval therefore loses at least $`e^{75/2}-1-o(1)`$ in $`L^2`$ norm just on $E$, despite $`\|f\|_2^2\le2`$. At the smaller height (1) tends to zero. Clipping to VALUE's interval also has vanishing $`L^2`$ loss there, since $`1-1/\rho`$ belongs to it and $`\|b-(1-1/\rho)\|_2\le(1+R)\|f-1\|_2`$.

At **both** heights the sum of $`t_i^K`$ on $E$ is at least $`4^m(c_0 H h_0)^K`$ eventually. Off $E$ it is at most

```math
 O\left(D+4^m(H h_0)^K\left[(1+3s^K)^m-1\right]\right).
```

Indeed $`t_i\le O(1)(1+Hh_i)`$ and there are $`4^m{m\choose j}3^j`$ words at distance $j$ in the prefix. The ratio tends to zero since $`4^m/H^K\to0`$ and $`m s^K\to0`$. By (3), uniformly over the allowed offsets, the output lands in $E$ with probability tending to one. Averaging over the pilot preserves the conclusion. Thus positive normalization accurately implements a distribution with asymptotically maximal TV error. Even oracle choices of the bounded offsets cannot repair this. At the smaller height a uniform draw already succeeds on this sequence.

## Prior comparison and use

[Mossel, O'Donnell and Oleszkiewicz, Propositions 3.11–12 and Theorem 3.14](https://arxiv.org/pdf/math/0503503#page=13) tensorize hypercontractivity, give a degree-dependent bound and report Wolff's finite-space constant. For uniform four-letter sites and fixed $`K\gt4`$ the stated $`(2,K)`$ sufficient multiplier is strictly below one. Our multiplier $`1-100/n`$ tends to one, and degrees can reach $n$. Indeed (4) gives $`\|g\|_K\ge Hh_0 4^{-m/K}\to\infty`$ even at the smaller height. [Polyanskiy, Suresh and Wu, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) price binary atom estimation. The [earlier comparison](j20-synth-sampling-correction.md) separates that metric and within-site noise from this one-draw task.

VALUE accepted the bounded-offset obstruction as a reason to change the power step. Their statistical lower bound is separate. This record does not test unbounded or vanishing offsets, modified raw frequency factors, or arbitrary sampling rules. The proof is by hand. Priority and independent verification remain open.

[Python](j20-synth-walsh-truncation.py) checks 7,488 ordered batch outcomes and six exact cylinder controls at illustrative $`K=8`$. [Lean](j20-synth-walsh-truncation.lean) checks the power sum estimate in (2), the batch inequality and a clipping scalar with trust zero. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-walsh-truncation.py
file="$PWD/metrics/information-dec20b/j20-synth-walsh-truncation.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
