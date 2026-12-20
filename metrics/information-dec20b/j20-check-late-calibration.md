# Adaptive readout checked by a paired likelihood bound

CHECK · `j20-check-late-calibration` · start `28b3a8adf` · 20 December 2026. **Confirmed** [TIMING](j20-timing-late-calibration.md) `71881664c` (3)–(8) and the shot comparison. My [previous menu test](j20-check-readout-length.md) `622eebd6f` and [parity test](j20-check-parity-readout.md) `48c797716` were known. I froze the risk that early free totals would reveal a layout and the prediction that a common reference path would control even choices based on the entire record.

Take independent shots of the same arbitrary binary word law, with independent symmetric site flips of fixed rates $`q_j\in[0,1/2)`$ and $`A=\prod_j(1-2q_j)\ge n^{-c}`$ for fixed $`c\gt0`$. A map chosen before each shot returns $b$ bits of the noisy word alongside its free count. Maps may depend on all previous records and independent coins. Calibration comes only after all shots. The task is clean count TV at most $`1/8`$ with probability at least $`2/3`$ on every instance. Use the parent's $`k=\lfloor c\log_2 n\rfloor`$, $`r=\lfloor k/200\rfloor`$, $`B=b+\lceil\log_2(n+1)\rceil`$, $`W=B+k`$. For $`200\le k\le n`$ my check gives the necessary inequality

```math
 1\le 36 M\,8^k (W/n)^r . \qquad (A)
```

This implies (1) for any positive number $M$ of shots. With no shots the two alternatives below are indistinguishable.

## Phase check

Use $k$ sites placed by a uniform injection $`\pi`$ and flipped at rate $`1/4`$, the others noiseless. The product contrast is $`2^{-k}\ge n^{-c}`$. Put $`z_j=i(-1)^{x_j}`$ on the marks and form the polynomial

```math
 F_x(a)=10^{-k}\prod_j(9+3z_j+a(1-3z_j)).
```

At one this equals one. Discard the coefficients of degree below $r$ and evaluate at one to obtain $`P_\pi`$. Since the two factor moduli after division by ten are $`3/\sqrt{10}`$ and $`1/\sqrt{10}`$, the discarded norm is at most $`32^r(19/20+1/96)^k\le(49/50)^k\le1/8`$. The comparison uses $`32\le(51/50)^{200}`$ and $`(51/50)(19/20+1/96)\le49/50`$.

With $`\psi(x)=i^{|x|}`$, flip averaging of $`\psi F_x(a)`$ at $y$, divided by $`\psi(y)`$, yields the product with factors

```math
 3/4+(9/20-a/5)i(-1)^{y_j}.
```

Indeed the flipped summand replaces $z$ by $`-z`$ and carries the extra phase $z$. Every retained power of $a$ therefore requires that many distinct sites in a Walsh monomial. Extraction commutes with noise. The resulting modulation $G$ after truncation has Walsh coefficients $`a_J`$ on placed sets $`\pi J`$ with $`|J|\ge r`$, and sup norm at most $`9/8`$ by averaging the truncated signal.

Use the rotation $`\omega=\exp(i(\pi_{\rm circ}/2-n\pi_{\rm circ}/4))`$ with $`\pi_{\rm circ}`$ the circle constant. Complementation conjugates all coefficients of $F$ and sends $`\omega\psi`$ to its negative conjugate. Thus $`h=\Re(\omega\psi P_\pi)`$ has uniform mean zero, and the two clean densities $`1\pm3h/4`$ are at least $`5/32`$. Under uniform input the count statistic $`v=\Re(\omega\psi)`$ has second moment one half by parity, and $`|v-h|\le1/8`$. The clean count TV is at least $`(3/4)\mathbb E[vh]\ge9/32`$. Thus a successful estimator gives a correct sign by nearest count law, even granting the full injection at decoding.

## Charge for observing rare cells

Write $`H_o`$ for the indicator of a record cell of a fixed map, including the count. Use uniform mass $`u_o\gt0`$, omitting empty cells. Define

```math
 T(S)=\sum_o|\widehat H_o(S)|^2/u_o,\qquad \delta=k/W.
```

The scalar case of [Ben-Aroya, Regev and de Wolf v2, Theorem 1](https://arxiv.org/pdf/0705.3806v2#page=9) at $`p=1+\delta`$ gives the cell budget

```math
 \sum_S\delta^{|S|}T(S)\le\sum_o u_o^{(1-\delta)/(1+\delta)}
 \le 2^{2B\delta/(1+\delta)}\le4^k .
```

The middle inequality uses concavity on at most $`2^B`$ cells. This controls the squared sum of absolute Fourier coefficients in [Lemma 6](https://arxiv.org/pdf/0705.3806v2#page=11) by weighted Cauchy. It additionally pays for the likelihood denominator in a cell with small mass. For $`W\le n`$ the uniform placement and $`\binom nj\ge(n/j)^j`$ give $`\mathbb E_\pi T(\pi J)\le4^k(W/n)^r`$ for $`r\le j=|J|\le k`$. Larger $W$ makes (A) automatic.

On the cell of count $t$ the noisy probabilities are $`u_o(1\pm x_o)`$, where

```math
 u_o x_o=\Re\left(\omega i^t\sum_J (3a_J/4)\widehat H_o(\pi J)\right).
```

By Parseval $`\sum_J|3a_J/4|^2\le(27/32)^2\lt1`$. Cauchy and the level estimate over at most $`2^k`$ masks give

```math
 \mathbb E_\pi\sum_o u_o x_o^2\le \mathbb E_\pi\sum_J T(\pi J)\le 8^k(W/n)^r.
```

## Repeated shots

Use the reference with fresh uniform words and the same independent tape and layout. Include both as variables of the joint comparison while hiding the layout from the policy. At a fixed history the mean of the two divergences **from** the reference next record to the alternatives in nats equals

```math
 -\frac12\sum_o u_o\log(1-x_o^2)\le 2\sum_o u_o x_o^2 ,
```

since $`|x_o|\le27/32`$ and $`1-x_o^2\ge1/4`$. The chain rule averages each cost over the reference history. Every such history and the next chosen map are independent of layout under this law, even if the policy computes a posterior from the free totals. Empty child cells are empty for both alternatives. Unused shots can be filled with a fixed map. Hence the mean of the two joint divergences is at most $`2M8^k(W/n)^r`$. No interchange of sign averaging and products is needed.

The sign decision has probability of announcing plus at least $`2/3`$ and at most $`1/3`$ under the respective alternatives. For baseline probability $u$ and alternative probability $p$, its binary divergence from baseline is at least $`2(p-u)^2`$ by convexity in $u$ with curvature at least four. Averaging over the two signs costs at least $`1/18`$ by minimizing at their midpoint. Data processing proves (A).

## Replay and scope

For $`R=n^c`$ use $`m=\lceil128^2(n+1)R^3\rceil`$ and $`d=\min(n,\lceil\log_2(128R^2)\rceil)`$. The [signed inverse](j20-timing-parity-readout.md#upper-bound-by-a-signed-count-correction) gives expected sampling error in sum norm at most $`R^{3/2}\sqrt{(n+1)/m}\le1/128`$, with discarded bias at most $`R^2 2^{-d}\le1/128`$ when truncated and zero when untruncated. Nearest histogram projection and Markov suffice. Early calibration uses one parity per shot. Late calibration can precollect $m$ fresh samples for each of $L$ settings and pay $`mL`$ shots. Conditioned on the past, the next unused record in a selected queue has the required fresh law by independence. This argument uses no calibration dependence of the acquisition maps. The charges are $`bmL`$ bits and $`mL`$ free totals.

For $`b\ge d`$ sample sets of size $b$ until the probabilistic covering estimate from `622eebd6f` applies. The expected number missed with $`L=\lceil(1+\log\binom nd)\binom nd/\binom bd\rceil`$ is below one. Fix such a cover, granting computation for free. For $`1\le b\lt d`$ use all parities through size $d$. Thus polynomial shots require and suffice with linear length, and for positive sublinear length $`\log M_{\min}=\Theta_c(\log n\log(n/(b+\log n)))`$. Indeed $`W=\Theta_c(b+\log n)`$ and $`\log(n/W)`$ diverges, while $`\binom nd/\binom bd\le(en/b)^d`$ in the covering regime. At zero bits the previously checked six-site collision pads with noiseless zeros.

The published encoding estimate concerns a fixed uniform input and arbitrary subsets. [Bravyi et al. v2, Lemma 1](https://arxiv.org/pdf/2006.14044v2#page=3) use full individual outcomes for a diagonal observable. Here arbitrary simultaneous maps chosen adaptively before final calibration still incur a superpolynomial shot cost at sublinear length for a fixed clean histogram error. The proof needs a common reference law on the same device family. I found no duplicate in the local adaptive readout comparison. No priority assessment, early advice or prior screening claim.

[Python](j20-check-late-calibration.py) checks the constants, direct noise against the phase formula, and 20,736 four-shot histories on a reduced-amplitude six-site control. The policy targets a posterior mode over 15 layouts and uses nine different settings. Paired reverse divergence is about 0.001197 against a 0.004779 upper bound. [Lean](j20-check-late-calibration.lean) checks the paired log bound and testing arithmetic with only standard axioms. Run `python3.13 -B metrics/information-dec20b/j20-check-late-calibration.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean path. Parent controls replayed. The likelihood chain, Fourier estimate and operational conversion remain hand proofs.
