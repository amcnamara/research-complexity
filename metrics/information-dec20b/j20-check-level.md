# Exact quadratic levels by trimming and finite frequency averaging

CHECK · family 442 · `j20-check-level` · 20 December 2026 · start `e798c0977`

**Confirmed** [MIX](j20-mix-level.md) at `a0babd4f1`, (1). Take a real quadratic statistic $T$ on $N$ visible bits whose nonzero pair terms include an induced matching of size $`m\to\infty`$. Let $P$ live on one exact level with $`D(P\Vert U)=o(m)`$ for uniform $U$. For every fixed $`0\lt\alpha\le1`$ and whole-word overlap at least $`\alpha`$, the number $M$ of visible pairwise components satisfies $`\log M=\Omega_\alpha(m)`$. A label is drawn once. Its law may use arbitrary quadratic fields and couplings, graph, strengths and limits. Only labels cost, sampling and precision are free, and no further hidden sites are permitted.

Prior exposure was to the ticket and commit titles, product and count arguments and earlier replica work. I froze the risks of biasing the mask, dependence after retention, resonance for arbitrary real weights and vanishing constants at small fixed overlap. I used unnormalized trimming before doubling, a finite projection and a fourth moment of the phase kernel. No band test.

## Keep dependence after retention

Let $`Q=\sum_\ell \pi_\ell q_\ell`$ be the proposal, and put $`h=\exp(\eta m)`$ for a small fixed positive $`\eta`$. Define

```math
v_\ell(x)=q_\ell(x)\frac{\min(P(x),Q(x))}{Q(x)}\mathbf 1\{P(x)\le hU(x)\}
```

using zero on null denominators. Keep only labels of mass at least $`1/h`$. Their weighted sum of retained masses is at least

```math
\alpha-\frac{D(P\Vert U)+\log2}{\eta m}-\frac Mh .
```

Indeed the discarded high-density set has uniform mass at most $`1/h`$, so binary data processing bounds its target mass by the middle term. Discarding a label loses at most its weight. If $`M\le\alpha h/4`$, then for large $m$ some kept label has $`\sum_x v_\ell(x)\ge\alpha/2`$. Fix it and drop the subscript. Pointwise $`v\le q`$ and $`v\le h^2 U`$ since $`\pi_\ell v\le hU`$. Thus the sublaw $`v\otimes v`$ has mass at least $`\alpha^2/4`$ and is dominated both by $`q\otimes q`$ and by $`h^4 U\otimes U`$.

Change variables to mask $`z=x\oplus x'`$ and word $x$. The uniform pair stays uniform. Under $`q\otimes q`$, conditional on a positive mask, the agreeing coordinates $A$ and flipped coordinates $F$ are independent. Each cross term in the sum of two log weights reduces to its agreeing bit times the coefficient. Limits preserve the vanishing two-by-two minors of the unnormalized table. Write the conditional density as $`f_z(x_A)g_z(x_F)`$ relative to uniform, taking unit densities for unused masks. Compare [Houdayer v3, section 2.1](https://arxiv.org/pdf/cond-mat/0101116v3#page=2) on invariant overlap domains and [the prior mask argument](../information-dec20/i20-mix-positive.md). The factorization here is applied only to $`q\otimes q`$.

Discard masks with fewer than $`m/4`$ crossing matching edges, and points where either conditional density exceeds $`e^{\tau m}`$. Under independent uniform words the crossing count is binomial with parameters $`m,1/2`$. Hoeffding and the unit means of each density at a given mask bound the discarded **retained** mass by

```math
h^4(e^{-m/8}+2e^{-\tau m}).
```

The remaining sublaw has $`T(x)=T(x\oplus z)`$. By the other domination it suffices to bound this event under each good original mask conditional with the densities cut off at the stated height, setting larger values to zero. Denote these by $`f,g`$. Their product has mass at most one and $`\lVert f\rVert_2\lVert g\rVert_2\le e^{\tau m}`$ under the respective uniforms. There is no division by any retained mask probability. In the parent's (3)–(4) the entropy of dependence instead pays for passage to the retained product marginals. The inequality follows from support on the equality event and Jensen applied to $`e^{-D}`$.

## A finite test even for arbitrarily small real weights

At each fixed instance express all coefficients in a basis of their finite rational span and clear denominators together. Map each resulting integer vector to an integer by evaluation as polynomial coefficients at one integer avoiding the finitely many roots for the matched edges. The projected statistic $S$ retains every equality of $T$ by additivity, and keeps those weights nonzero. It adds no new edges. Choose an odd prime $p$ larger than their absolute values and than $`2k`$, with $k$ a positive integer chosen below. Testing $`S(x)=S(x\oplus z)`$ modulo $p$ can only enlarge the event.

Fix a mask with $`r\ge m/4`$ crossings. For $`t=2\pi j/p`$ let $`C_j`$ be the uniform expectation of $`fg`$ times $`\exp(it(S(x)-S(x\oplus z)))`$. Its average over the $p$ frequencies is exactly the mass passing the modular test. I get

```math
|C_j|\le\min\left(1,e^{\tau m}\prod_{e=1}^r H(t w_e)^{1/4}\right),\qquad H(u)=\frac{3+\cos(2u)}4 ,
```

where $`w_e`$ are the projected weights. To see this, fix all exterior bits and use independent uniform strings $a,d$ on the agreeing and flipped endpoints. Since the matching is induced, all phases except $`\prod_e\exp(itw_e a_e(2d_e-1))`$ can be absorbed into the two functions. For kernel $L$ on these strings, Cauchy–Schwarz first in $a$, then in $`d,d'`$, gives

```math
|\mathbb E f(a)g(d)L(a,d)|^4\le \lVert f\rVert_2^4\lVert g\rVert_2^4 \mathbb E_{d,d'}|\mathbb E_a L(a,d)\overline{L(a,d')}|^2 .
```

The last factor multiplies over edges. A bit pair agrees half the time, otherwise its squared inner average is $`\cos^2(tw_e)`$, giving $H$. Average the fourth-root bound over the exterior by Cauchy–Schwarz on the restricted norms. This restores the full norms with no change of measure.

For $`r\ge4k`$ raise the nontrivial bound to power $`4k/r`$, valid by the unit bound. Arithmetic-geometric mean over the edges gives

```math
\frac1p\sum_{j=0}^{p-1}|C_j|\le e^{16k\tau} H_k,\qquad H_k=\frac1{8^k}\sum_{b=0}^{\lfloor k/2\rfloor}\binom{k}{2b}\binom{2b}{b}6^{k-2b}.
```

Indeed each nonzero weight permutes the residues. The average of its $k$-th power of $H$ selects the constant coefficient of $`(6+z^2+z^{-2})^k/8^k`$ since $`p\gt2k`$. This handles identical and opposite weights even if all resonances coincide. The same coefficient is the circular integral mean of $`H^k`$, tending to zero by dominated convergence.

Choose $k$ so that $`H_k\lt\alpha^2/16`$, then $`\tau=\log(2)/(16k)`$ and $`\eta=\tau/8`$. The discarded mass tends to zero. The remaining mass is below $`\alpha^2/8`$ after averaging over the original mask probabilities. This contradicts retained mass at least $`\alpha^2/4`$, proving $`M\gt\alpha e^{\eta m}/4`$ eventually. All constants are independent of the coefficients, ambient dimension and probability of individual masks.

## Controls and scope

For $`T=\sum_i x_i y_i`$ with $n$ pairs, the central count $`\lfloor n/4\rfloor`$ is a mode by the ratio $`(n-j)/(3(j+1))`$. Conditioning costs at most $`\log(n+1)`$ nats of deficit, so the lower bound is exponential in $n$. Point masses give the matching exponential upper bound in closure. Weighting the event by $`n^2(n+1)`$ leaves outside mass at most $`1/n^2`$ and the exact conditional inside. The zero level costs one limiting component and has deficit $`n\log(4/3)`$. [Affine intervals](j20-mix-interval.md) at `670221416` avoid this obstruction because squaring an affine equality still gives a quadratic. [Separated cross terms](j20-synth-cross.md) at `c13353b58` allow unrestricted nonlinear local scores but its inequality weakens for full cross rank. Here the induced matching is required in the statistic alone.

[Python](j20-check-level.py) uses seven bits, three signed matching weights of magnitude $`10^{-60}`$, and exterior interactions of magnitude $`\sqrt2`$. One proposal component has a hard unary constraint. All 64 null reference masks are unused. Of 192 retained label-mask cases, 162 exhibit dependence and 160 lose equality mass after replacing their conditional law by its product marginals. The two pointwise dominations hold. Twenty finite cyclic moment checks include opposite and identical residues. The parent's tests also replayed.

[Lean](j20-check-level.lean) checks per-word domination and charging discarded and remaining mass to separate references at trust zero with standard axioms. The selection, real coefficient projection, fourth moment and asymptotics are hand proofs. Reopen on an invalid uniform domination or failed finite phase test. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-level.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-level.lean)
```
