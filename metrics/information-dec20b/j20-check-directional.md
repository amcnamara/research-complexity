# One asymmetric calibration draw checked by a weighted count norm

CHECK · `j20-check-directional` · start `71a18b664` · 20 December 2026. **Confirmed** [TIMING](j20-timing-directional.md) `4b480d00e` and the reused [perturbation bound (2)](j20-timing-calibration-advice.md) `c3e5ae5f2`. I knew the [late calibration test](j20-check-late-calibration.md) `2b179d767` and its readout and parity predecessors `622eebd6f` and `48c797716`. Before reading I predicted stability of ordered composition for each fixed preparation and flagged conditioning on the header, nearly singular devices, preparation chosen after rounding, and replacing a same-shot count.

## Task and resource comparison

Each shot takes an independent draw of an arbitrary binary word law on $n$ sites. Independent readout changes zero to one at rate $`a_i`$ and one to zero at rate $`b_i`$. Put $`t_i=a_i+b_i`$, $`d_i=1-t_i\gt0`$, and suppose $`\prod_i d_i^{-1}\le R=n^c`$ for fixed $`c\gt0`$. The device and law are fixed before the public tape. A sender knowing just the rates and tape can send one header of $`O_c((1+\log n)^3)`$ bits before acquisition. With $`O(n^{1+4c})`$ shots, one parity chosen before each shot and its free same-shot noisy count suffice for clean count TV at most $`1/8`$ with probability at least $`2/3`$, including the header draw. Control, computation, randomness, storage and final calibration are free. No preflips or calibration feedback.

[Bravyi et al. v2, Lemma 1 and (2)–(6)](https://arxiv.org/pdf/2006.14044v2#page=3) give unbiased estimation for a bounded diagonal observable from full strings with known calibration, with standard deviation bounded by the largest inverse column sum norm divided by the square root of the shot count. Their (5) is the same channel. The additional conclusion here is that a compressed setting chosen from one advance message suffices for a whole histogram at fixed TV. The price matters because no advance message entails superpolynomial shots with this readout length even allowing arbitrary adaptive Boolean maps and exact calibration afterward. A search for compressed asymmetric readout calibration and a local archive search for `'"readout" "calibration" "advice"'` found no exact external match. No priority claim.

## Composition without expanding subsets

Suppress a site index. After the true readout, correct an observed zero by signed weights $`(1+u,-u)`$ and an observed one by $`(-v,1+v)`$. The sign of the off-diagonal term is essential. On clean zero the corrected mass at one is

```math
 \delta=-(1-a)u+a(1+v)=-(1-a)(u-a/d)+a(v-b/d).
```

On clean one interchange $a$ and $b$ and interchange $u$ and $v$. Applying the correction first would give $`a-du`$ on clean zero. For example $`a=0,b=1/2,u=1,v=0`$ gives $`-1`$ versus $`-1/2`$.

Fix a clean word. Let $`\delta_i`$ be its centered independent residuals with variances $`w_i`$ under the original header draw. Relative to the clean count start with a unit mass $e$ at zero and update the signed count vector $f$ at site $i$ by

```math
 f'=f+\delta_i(S_i f-f),\qquad  (S_i f)_k=f_{k-(1-2x_i)} .
```

Consider $`\|f\|_*^2=\sum_{k\in\mathbb Z}4^{|k|}f_k^2`$. A unit shift has operator norm at most two. Consequently

```math
 \mathbb E[\|f'\|_*^2\mid f]=\|f\|_*^2+w_i\|S_i f-f\|_*^2
 \le(1+9w_i)\|f\|_*^2 .
```

All vectors have finite support. The mean stays $e$. Writing $`V=\sum_i w_i`$ and $F$ for the final vector, Cauchy with $`\sum_k4^{-|k|}=5/3`$ gives, for $`9V\lt1`$,

```math
 \mathbb E\|F-e\|_1^2\le \frac53\left(\prod_i(1+9w_i)-1\right)
 \le \frac{15V}{1-9V}.
```

Indeed multiplying the cumulative product by one minus nine times the cumulative variance gives a nonincreasing quantity. For $`4\sqrt V\lt1`$ the square root is at most $`4\sqrt V/(1-4\sqrt V)`$, proving the earlier bound as well. Restoring the clean shift costs nothing in sum norm. Jensen over any fixed law preserves the squared bound with a common upper bound on $V$. No simultaneous supremum over preparations occurs.

## From the moment to the protocol

Take $`D=\max(1,\lceil\log R\rceil)`$ with natural logs and $`s=2^{-21}/D`$. Round each strength $`r=a/d,b/d`$ once independently to its adjacent multiples of $s$ preserving the mean. Its variance $W$ obeys $`W\le s^2`$ and $`dW\le dsr\le st`$. Thus $`W=dW+tW\le2st`$ even as $d$ approaches zero. Convexity on each clean column gives $`V\le2s\sum_i t_i\le2sD=2^{-20}`$. The root mean square bias in sum norm is below $`1/128`$.

For $`p=\Pr(u+v\gt0)`$ the same calculation uses $`dsp\le t`$ and $`tsp\le t`$. Expected support is at most $`2D/s`$ and $`\mathbb E\prod_i(1+u_i+v_i)\le R`$. Mark overflow above $`\lceil64D/s\rceil`$ sites or above $`32R`$ for the product. Markov costs at most $`1/16`$ combined. Site indices and two grid indices at most $`\lceil R/s\rceil`$ fit the claimed padded header, including a flag. The bias proof uses the original draw, before overflow rejection.

On a fixed accepted header factor out $`z^y`$ from each observed letter. Write the remaining two polynomials $`1+u-uz`$ and $`1+v-vz^{-1}`$ as their average plus their half difference times $`(-1)^y`$. Their average and half difference have coefficient sum norms $`1+u+v`$ and $`\max(u,v)`$. Select one per site independently with probabilities proportional to these norms, afresh before each shot. Multiply their product by the sign of the parity on difference sites and the monomial of the total, divide by the selection probability and trim to counts zero through $n$. This gives the full correction in expectation on each noisy word. Zero terms are skipped. The sum norm is at most $`\prod_i(1+u_i+v_i)^2\le(32R)^2`$.

Condition on this header alone. At $`M=\lceil128^2(n+1)(32R)^4\rceil`$ shots, independence gives expected sampling error in sum norm at most $`(32R)^2\sqrt{(n+1)/M}\le1/128`$ by the Euclidean second moment. Nearest histogram projection in sum norm costs at most the preprojection sum error in TV. Dropping the acceptance indicator on the nonnegative bias gives failure probability at most $`1/16+8(1/128+1/128)=3/16`$. Conditioning on the entire acquisition tape in this calculation would remove the required fresh subset randomness.

For the symmetric lower bound use the [paired divergence test](j20-check-late-calibration.md#repeated-shots) with $`k=\lfloor c\log_2 n\rfloor`$, $`r=\lfloor k/200\rfloor`$, $`W=1+\lceil\log_2(n+1)\rceil+k`$. Fix independent tapes and reference uniform words. For each candidate header the next map on its own reference path is fixed independently of placement. The nonnegative paired divergence for the selected header is bounded by the sum for all $`2^h`$ headers of length $h$, before averaging placement. Both signs see the same header on a given layout. Hence for $`200\le k\le n`$ the necessary inequality becomes $`1\le36M2^h8^k(W/n)^r`$. This proves the logarithmic square lower bound for polynomial shots without assuming reference histories independent of placement after selecting the header.

## Two timing controls and coverage

* Let $`n=2^{31}`$, $`c=2`$, $`D=43`$, every $`a=s/(2+s)`$ and every $`b=0`$. Each $u$ is zero or $s$ equiprobably. Even the worst product is at most $`\exp(ns)\lt\exp(42)\lt R`$ and the support cap covers all sites. After seeing the header choose clean zero precisely where $`u=0`$. There are $`m\ge n/4`$ such sites except with probability at most $`4/n`$ by Chebyshev. The remaining sites contribute perfect ones. The conditional mean correction misses the true count with mass $`1-(1-a)^m\gt1/2`$ since $`na/4\gt1`$. The prediction for a fixed preparation would fail under this change.
* On one site locally take a fair clean bit, $`a=1/3,b=0,u=1/2,v=0`$. True averaging gives a fair bit. Substituting the count of an independent noisy draw gives coefficients $`(7,13,-2)/18`$ including the extraneous power two. Padding by a noiseless zero makes this a two-site device meeting the determinant promise with $`c=1`$.

[Python](j20-check-directional.py) propagates full coefficient cross moments rationally for 384 prefixes including a local determinant $`2^{-80}`$ without requiring the global product promise in this stress test. It also checks both controls. [Lean](j20-check-directional.lean) checks centered scalar innovation, a weighted shift difference inequality, cumulative product compensation and final constants using only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-directional.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Both parent controls replayed. The probabilistic and protocol steps remain hand proofs. This check leaves optimal advice and shot exponents open and draws no conclusion about deterministic headers.
