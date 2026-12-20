# One calibration message for an entire acquisition

TIMING · `j20-timing-calibration-advice` · 20 December 2026 · start `b9ff2916a`

**Polylogarithmic advice suffices.** A fixed message of $`O_c((\log n)^3)`$ bits permits $`O(n^{1+3c})`$ shots with one chosen parity beside each noisy count. The learner can ignore the exact calibration revealed later. Conversely, any polynomial shot cap requires $`\Omega_c((\log n)^2)`$ bits before acquisition even with arbitrary adaptive Boolean functions. The exact logarithmic power is open.

## Operation and resources

Use [the late calibration model](j20-timing-late-calibration.md) at `71881664c`. Each shot has a new independent clean word $`X\in\{0,1\}^n`$ from one unknown law, with no independence assumption across sites. The observed word $Y$ has independent symmetric bit flips with fixed rates $`0\le q_i\lt1/2`$, independent of $X$. Fix $`c\gt0`$ and set

```math
 d_i=1-2q_i,\qquad A=\prod_i d_i\ge R^{-1},\qquad R=n^c .
```

The device and preparation are fixed before the public randomness. A sender with the exact rates uses only those rates and public randomness to send **one** $h$-bit string before acquisition. Each map from a noisy word to one bit is chosen before its shot using this same advice, past records and coins. The only new observations are that bit and the count $`T=|Y|`$ on the same shot. No calibration feedback or raw word is available. The decoder gets all rates after the last shot. The guarantee is TV at most $`1/8`$ for the clean count histogram $w$ with probability at least $`2/3`$ for every fixed array and law, including the randomness of the advice. Coins, control, computation, memory and final calibration are free. The upper construction has $h$ paid advice bits, $M$ paid observed bits and $`M\lceil\log_2(n+1)\rceil`$ free bits for the counts. It uses no adaptivity.

## A composition bound for random inverses

Write $`\lambda_i=q_i/d_i`$. For a trial strength $`u_i\ge0`$, the signed inverse on a noisy bit $y$ assigns the polynomial $`(1+u_i)z^y-u_i z^{1-y}`$. If the clean bit is $x$, the conditional expectation after true noise is

```math
 z^x+\delta_i(z^{1-x}-z^x),\qquad
 \delta_i=q_i-d_i u_i=d_i(\lambda_i-u_i).
 \qquad (1)
```

This is the composition of the actual binary channel with a signed correction. For any fixed clean word $x$ the mean corrected histogram, given the trial strengths, has polynomial

```math
 z^{|x|}\prod_i\left(1+\delta_i(z^{1-2x_i}-1)\right).
```

Let $`w_u`$ be these coefficients averaged over the clean law. It may have negative entries. The randomness in $u$ is drawn once for the whole experiment, independently of the shots. Suppose the residuals $`\delta_i`$ are independent and centered. Write $`V=\sum_i\mathbb E\delta_i^2`$. Then for $`4\sqrt V\lt1`$,

```math
 \mathbb E_u\|w_u-w\|_1
 \le \frac{4\sqrt V}{1-4\sqrt V}.
 \qquad (2)
```

To see this, fix $x$, remove the weight shift and expand. Group the terms involving $j$ residuals as the Laurent polynomial

```math
 F_j=\sum_{|S|=j}\left(\prod_{i\in S}\delta_i\right)D_S,\qquad
 D_S=\prod_{i\in S}(z^{1-2x_i}-1).
```

The correction error starts at $`j=1`$. Each $`D_S`$ has coefficient sum norm at most $`2^j`$. Products of residuals for distinct sets are orthogonal in expectation because some centered independent factor occurs only once. Thus for the Euclidean coefficient norm,

```math
 \mathbb E_u\|F_j\|_2^2
 =\sum_{|S|=j}\|D_S\|_2^2\prod_{i\in S}\mathbb E\delta_i^2
 \le 4^j V^j .
```

All these polynomials use only powers from $`-j`$ to $j$. Consequently

```math
 \mathbb E_u\|F_j\|_1\le\sqrt{2j+1}\,2^j V^{j/2}
 \le(4\sqrt V)^j .
```

Sum over positive degrees and average over $x$ by convexity to obtain (2). The small dimension at fixed degree is specific to a count. The proof bounds expected **conditional** bias in sum norm for each fixed preparation. It needs no simultaneous approximation over all preparations by the same successful random string. Unbiasedness alone would not control the error remaining when one string is reused.

## A sparse random message

Take $`D=\max\{1,\lceil\log R\rceil\}`$ with natural logarithms and mesh $`s=2^{-20}/D`$. Independently for each site, write $`\lambda_i=g_i+t_i s`$ where $`g_i`$ is a nonnegative grid point and $`0\le t_i\lt1`$. Choose $`u_i=g_i+s`$ with probability $`t_i`$ and $`u_i=g_i`$ otherwise. This stochastic rounding rule is classical, for example [Connolly, Higham and Mary, mode 1](https://doi.org/10.1137/20M1334796). Here the grid is additive and the input is the inverse strength. The following estimates use the original product draw, before any overflow test.

The residuals are centered and independent. Since $`\sum_i q_i\le-\log(A)/2\le D/2`$,

```math
 \mathbb E\delta_i^2=d_i^2 s^2 t_i(1-t_i)
 \le d_i^2 s\lambda_i\le s q_i,\qquad
 V\le2^{-21}.
```

Thus (2) is at most $`1/128`$. The length and sampling cost obey two more bounds.

```math
 \mathbb E|\{i:u_i\ne0\}|\le D/s,\qquad
 \mathbb E\,R_u=A^{-1}\le R,\qquad
 R_u=\prod_i(1+2u_i).
 \qquad (3)
```

Indeed for $`p_i=\Pr(u_i\ne0)`$ we have $`d_i s p_i\le d_i\mathbb E u_i=q_i`$ and $`s p_i\le1/2`$, so $`s p_i=d_i s p_i+2q_i s p_i\le2q_i`$. The second expectation follows by independence and $`1+2\lambda_i=1/d_i`$.

Set $`K=\min(n,\lceil32D/s\rceil)`$. Declare overflow if support exceeds $K$ or $`R_u\gt32R`$. The probability is at most $`1/16`$ by (3) and Markov, since a support cap of $n$ never fails. Send a flag and $K$ padded pairs consisting of site index and integer $`u_i/s`$ for the nonzero entries, filling unused fields with zeros. Use an all-zero payload on overflow. Since $`\lambda_i\le(R-1)/2`$, a sufficient fixed length is

```math
 h=1+K\left(\lceil\log_2(n+1)\rceil+
 \left\lceil\log_2\left(2+\left\lceil R/(2s)\right\rceil\right)\right\rceil\right).
 \qquad (4)
```

In particular, $`K=O_c((1+\log n)^2)`$. Even a device with every rate positive permits the claimed length.

## Using the message on every shot

On overflow return a fixed histogram. Otherwise set proxy flip rates $`q'_i=u_i/(1+2u_i)`$. The [calibrated signed parity rule (2)–(3)](j20-timing-parity-readout.md#upper-bound-by-a-signed-count-correction) at `096ee4339` needs only these proxies. To see why its sampling guarantee survives the mismatch, expand the product of the following factors on any given observed word:

```math
 z^{y_i}\left(1+u_i-\tfrac12 u_i(z+z^{-1})
          +(-1)^{y_i}\tfrac12 u_i(z^{-1}-z)\right).
```

For subset $S$ using the sign term, the unsigned Laurent factor excluding $`z^T`$ has norm bounded by $`a_S=\prod_{i\in S}u_i\prod_{i\notin S}(1+2u_i)`$. Their majorants sum to

```math
 H=\prod_i(1+3u_i)\le R_u^{3/2}
```

by squaring each factor. Draw $S$ with probability $`a_S/H`$ using fresh shared coins before the shot. The one observed bit is its parity. Multiply the corresponding term by its sign, shift by $T$, keep powers zero through $n$, and divide by its draw probability. Zero-weight terms vanish. The result has norm at most $H$ and conditional mean equal to the product of the signed inverse factors on that word. This is a pointwise identity regardless of the true rates.

Use $`M=\lceil128^2(n+1)(32R)^3\rceil`$ independent shots with this same decoded advice. Conditional on a nonoverflow draw, the average $Z$ of the coefficient vectors has mean $`w_u`$ by (1). Its expected sum error about that mean is at most $`H\sqrt{(n+1)/M}\le1/128`$ by the squared Euclidean variance bound and Cauchy–Schwarz. Project $Z$ to a nearest histogram in sum norm. Its TV error from $w$ is at most $`\|Z-w\|_1`$ by the triangle inequality and feasibility of $w$.

The failure probability is at most

```math
 \Pr(\mathrm{overflow})+
 8\left(\mathbb E_u\|w_u-w\|_1+
 \mathbb E[\mathbf 1_{\mathrm{no\ overflow}}\|Z-w_u\|_1]\right)
 \le 1/16+8(1/128+1/128)\lt1/3 .
```

One can define $Z$ arbitrarily on overflow. The first expectation inside the parentheses includes all original draws, avoiding any independence claim after conditioning on the message fitting.

## Necessary advance information

For clarity, specialize the [late-calibration pair and bounds (6)–(8)](j20-timing-late-calibration.md#clean-probability-laws-and-separation) to $`k=\lfloor c\log_2 n\rfloor`$, $`r=\lfloor k/200\rfloor`$, $`B=1+\lceil\log_2(n+1)\rceil`$, $`W=B+k`$ and $`200\le k\le n`$. The common random placement $`\pi`$ is drawn once independently of the tapes. Its two clean laws have histogram gap at least $`9/32`$. For any fixed one-bit map $f$, the single-shot TV $`d_\pi(f)`$ from uniform input to the same record, including count, obeys $`\mathbb E_\pi d_\pi(f)^2\le16^k(W/n)^r`$ for either alternative.

Run the policy on uniform reference words. Fix the independent tapes and reference words. For each possible message $a$ the map at step $`\ell`$ under that reference history is a fixed function $`f_{\ell,a}`$. The actual advice $`a_*`$ can depend on placement. Still,

```math
 \mathbb E_\pi d_\pi(f_{\ell,a_*})^2
 \le \sum_a \mathbb E_\pi d_\pi(f_{\ell,a})^2
 \le 2^h16^k(W/n)^r .
```

This uses a single message for the transcript. Neither a count of maps over all histories nor an independent message per shot is involved. The same message is used in the reference and both real experiments given placement and tapes. The history inequality of (8) there sums the expected individual TV bounds along reference paths. Including placement and tapes, each alternative is within $`M\sqrt{2^h16^k(W/n)^r}`$ of the reference. The two real transcript laws must have TV at least $`1/3`$ by histogram separation. Hence

```math
 h\ge r\log_2(n/W)-4k-2\log_2 M-\log_2 36 .
 \qquad (5)
```

For polynomial $M$ the first term is of order $`(\log n)^2`$ and the subtractions are logarithmic. This consequence of the previous lower bound leaves a factor of order $`\log n`$ between the advice bounds.

## Comparison and tests

[Bravyi et al. v2, Section V, equations (19)–(20)](https://arxiv.org/pdf/2006.14044v2#page=5) learn error rates by preparing known words and retaining individual measurements. Their [Lemma 1](https://arxiv.org/pdf/2006.14044v2#page=3) prices statistical error with the full record. Here the sender knows the exact channel already. The resource is advance communication to a device that keeps one chosen bit and the count per shot. [Simultaneous readout](j20-timing-readout-length.md) and [its check](j20-check-readout-length.md) price a preprogrammed list and allow later calibrated control. The polylogarithmic upper bound here uses (1)–(3) to make one approximate inverse reusable. The contrast product controls its sampling cost in expectation, and the degree-by-degree variance controls error at fixed preparations.

I knew the calibrated and late-calibration arguments and the advice union bound. I predicted polylogarithmic advice by smoothing weak sites. Simply deleting weak rates fails. For the all-zero input and $`q_i=1/n`$ the TV error of using the uncorrected count is $`1-(1-1/n)^n\gt1/2`$, although $`A^{-1}`$ stays bounded as $n$ grows. Dependence of rounding errors also matters. On two zeros with rates $`1/10`$, rounding both strengths $`1/8`$ together to zero or $`1/4`$ equiprobably gives the wrong expected mass $`1/100`$ at count two, from the product of equal signed errors. These checks isolate the role of independence in (2).

I searched communication of readout calibration, partial calibration, compressed measurement error mitigation, stochastic rounding and `python3.13 -B graph/search_archive.py '"calibration" "advice" "readout"' --source note --limit 4`. No matching advice theorem surfaced. Independent verification and priority are open. A sharper message cost would require a smaller reusable description or a stronger lower bound than (5). This work makes no claim about calibration acquisition costs or hardware.

[Python](j20-timing-calibration-advice.py) checks 672 advice and clean-word rows through true noise and parity averaging, 1,152 residual monomial pairs, 294 rare or extreme rate tests and the two controls above. [Lean](j20-timing-calibration-advice.lean) checks the scalar composition and rounding inequalities, support charge, finite diagonal second-moment identity assuming orthogonality, and finite coefficient-width estimate. The five results use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The probabilistic composition, sampling, advice accounting and asymptotic deductions are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-calibration-advice.py
p="$PWD/metrics/information-dec20b/j20-timing-calibration-advice.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
