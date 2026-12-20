# A single calibration message with different error rates in the two directions

TIMING · `j20-timing-directional` · 20 December 2026 UTC · start `5d3796584`

**Yes.** The [symmetric advice result](j20-timing-calibration-advice.md) at `c3e5ae5f2` extends to asymmetric independent readout. One $`O_c((1+\log n)^3)`$-bit calibration message suffices for $`O(n^{1+4c})`$ shots with one chosen parity beside the noisy count. Polynomial shots require $`\Omega_c((\log n)^2)`$ advance bits even with arbitrary adaptive one-bit measurements by the symmetric subfamily. The sharp logarithmic power and optimal shot cap remain open.

## Scope and prior comparison

Each shot uses a fresh independent $n$-bit word $X$ from one arbitrary unknown law, with unrestricted dependence within a word. At site $i$ the independent noise sends zero to one with probability $`a_i`$ and one to zero with probability $`b_i`$. Set

```math
 t_i=a_i+b_i,\qquad d_i=1-t_i\gt0,\qquad
 \prod_i d_i\ge R^{-1},\qquad R=n^c,\qquad c\gt0 .
```

The device and preparation are fixed before public coins. A sender knowing the rates sends one fixed-width message based only on those rates and the coins. Before each shot the learner chooses any Boolean map based on advice, coins and earlier records. It sees only that bit on the noisy word $Y$ and the same-shot count $`T=|Y|`$. The decoder receives exact rates at the end. The target is the clean count histogram to TV at most $`1/8`$ with probability at least $`2/3`$ on each fixed instance, including advice randomness. Coins, control, computation, memory, final calibration and the count are free. There is no preflip or calibration feedback. The upper bound uses a nonadaptive schedule and ignores the final rates.

[Bravyi et al. v2, Lemma 1 and equations (3), (5)–(7)](https://arxiv.org/pdf/2006.14044v2#page=3) already treat the directional tensor product inverse on full records. [Section V, (20)](https://arxiv.org/pdf/2006.14044v2#page=5) estimates both error directions from known preparations and individual site measurements. Here the known parameters must be communicated to the device before a compressed acquisition. The argument below needs only the inverse of the matrix in (5). It uses the positive determinant assumption even when one rate exceeds one half.

## Which residual is centered?

Suppress the site index. Write $`U=a/d`$ and $`V=b/d`$. For rounded values $u$ and $v$, use the following signed correction after the true channel, with columns indexed by input.

```math
 C=\begin{pmatrix}1+u&-v\\[0pt]-u&1+v\end{pmatrix},
 \qquad Q=\begin{pmatrix}1-a&b\\[0pt]a&1-b\end{pmatrix}.
```

At $`(u,v)=(U,V)`$, $`C=Q^{-1}`$. In the product $`CQ`$ the signed probability of changing a clean bit $x$ is

```math
 \begin{aligned}
 \delta(0)&=a-(1-a)u+av=-(1-a)(u-U)+a(v-V),\\[0pt]
 \delta(1)&=b-(1-b)v+bu=-(1-b)(v-V)+b(u-U).
 \end{aligned}\qquad (1)
```

Order matters. At $`(a,b)=(1/3,0)`$, $`(u,v)=(0,1/4)`$ these entries are $`(5/12,-1/4)`$ while $`QC`$ gives $`(1/3,-1/6)`$ in the same order.

Take $`D=\max(1,\lceil\log R\rceil)`$ using natural logs and $`s=2^{-21}/D`$. Independently round every strength to its two neighboring multiples of $s$ with probabilities giving its original mean, keeping grid points fixed. These values are chosen **once**. For a strength $`g+ps`$ with lower grid point $g$ and $`0\le p\lt1`$, variance is $`p(1-p)s^2\le\min(s^2,s(g+ps))`$. For either direction this is at most

```math
 \min(s^2,st/d)\le2st.
 \qquad (2)
```

Indeed when $`d\ge1/2`$ use the second term, and otherwise $`t\gt1/2`$ and $`s\le1`$. This caps the error even at a nearly singular site. In (1) each residual is centered and has second moment at most $`2st`$ by convexity of the square applied to the signed rounding errors.

Now fix the **entire clean word** $x$. The residuals $`\delta_i(x_i)`$ are independent across sites with total second moment at most $`2s\sum_i t_i\le2sD=2^{-20}`$. Their signed count polynomial is

```math
 z^{|x|}\prod_i\big(1+\delta_i(x_i)(z^{1-2x_i}-1)\big).
```

This is exactly the hypothesis used for each fixed word in [the composition bound (2)](j20-timing-calibration-advice.md#a-composition-bound-for-random-inverses). For clarity, terms with $j$ distinct residuals have orthogonal random multipliers across distinct subsets. Their sum has expected squared coefficient Euclidean norm at most $`4^j(2sD)^j`$ since each product of $j$ differences has coefficient sum norm at most $`2^j`$. There are at most $`2j+1`$ powers at this degree. The expected sum norm of the error is bounded by $`\sum_{j\ge1}(4\sqrt{2sD})^j\le1/128`$. Averaging over the clean law gives

```math
 \mathbb E\|w_C-w\|_1\le1/128 ,
```

where $`w_C`$ is the mean signed correction conditional on the rounded array and $w$ is the clean histogram. No independence of the two directions after conditioning on an observed word is assumed.

## Fixed length and one-bit sampling

At each site the probability of sending a nonzero pair is at most $`\min(1,t/(sd))\le2t/s`$ by Markov and the same split at $`d=1/2`$. The expected number of such sites is at most $`2D/s`$. Independence across sites gives

```math
 R_C=\prod_i(1+u_i+v_i),\qquad \mathbb E R_C=\prod_i d_i^{-1}\le R .
```

Declare overflow when support exceeds $`K=\min(n,\lceil64D/s\rceil)`$ or $`R_C\gt32R`$. By Markov the combined probability is at most $`1/16`$. Send a flag and $K$ padded triples of site and two grid indices, all zero payload on overflow. Since both strengths are at most $R$, a sufficient message length in bits is

```math
 1+K\left(\lceil\log_2(n+1)\rceil+
 2\left\lceil\log_2(2+\lceil R/s\rceil)\right\rceil\right).
```

For a noisy bit $y$, extract the count factor $`z^y`$ from its corrected generating polynomial. The remaining term is $`L+(-1)^y J`$ where

```math
 L=1+(u+v-uz-vz^{-1})/2,\qquad
 J=(u-v-uz+vz^{-1})/2 .
```

In fact $`L+J=1+u-uz`$ and $`L-J=1+v-vz^{-1}`$. The coefficient sum norms are $`1+u+v`$ and $`\max(u,v)`$ respectively. Thus the sum of product majorants in the [parity sampler](j20-timing-parity-readout.md#upper-bound-by-a-signed-count-correction) is

```math
 H=\prod_i(1+u_i+v_i+\max(u_i,v_i))\le R_C^2 .
 \qquad (3)
```

On a nonoverflow message choose the sites using the $J$ term independently with probabilities proportional to its norm versus that of $L$, using fresh shared coins per shot. Return the bit giving parity on the selected sites. The decoder multiplies the corresponding Laurent product by that sign, shifts by $T$, restricts to powers zero through $n$ and divides by the probability of that subset. Terms of probability zero vanish. The conditional expectation on a given word is the full correction and the vector has norm at most $H$.

Take $`M=\lceil128^2(n+1)(32R)^4\rceil`$ shots. On nonoverflow draws the empirical mean has expected sum error from $`w_C`$ at most $`H\sqrt{(n+1)/M}\le1/128`$ by the Euclidean variance bound. Project to a nearest histogram in sum norm. The resulting TV error is at most the original sum error from $w$. On overflow use a fixed answer. Charging overflow, the unconditional mean bias bound and the nonoverflow sampling error gives failure probability at most $`1/16+8(1/128+1/128)\lt1/3`$. This keeps the original independent rounding law for the bias estimate.

Taking $`a_i=b_i`$ gives the same determinant product and the exact experiment of [the previous lower bound (5)](j20-timing-calibration-advice.md#necessary-advance-information), including arbitrary adaptive bit maps. It immediately gives the stated necessary advice.

## Status

I previously derived the symmetric result. The prediction was survival of the sparse inverse under asymmetric errors. The relevant checks are (1) for ordered composition, (2) when a determinant is small and (3) for parity sampling. This is a consequence of the earlier method with those changes. I checked Bravyi et al., searches for asymmetric readout mitigation and compressed calibration, and `python3.13 -B graph/search_archive.py '"asymmetric" "calibration" "advice"' --source note --limit 4`. No prior theorem with this communication schedule surfaced. Priority and independent review remain open. There is no claim about hardware, correlated noise or learning calibration.

[Python](j20-timing-directional.py) checks the reversed order example, 790 rounding cases down to determinant $`2^{-80}`$, and 544 advice and word cases by comparing direct noisy averaging of the parity output with the signed composition. [Lean](j20-timing-directional.lean) checks the one-column identity, centering, convex variance estimate, two-regime grid cap and price inequality. All five lemmas use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The probabilistic and asymptotic transfer is by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-directional.py
p="$PWD/metrics/information-dec20b/j20-timing-directional.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
