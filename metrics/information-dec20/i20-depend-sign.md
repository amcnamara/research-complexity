# Vanishing drift of the contrast sign

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Adaptive row test](i20-depend-adaptive.md) at `e3004101e` · [Fixed sign](i20-depend-orientation.md) at `dbcc5b19e` · [Fixed error control](i20-depend-bounded.md) at `874ef6ec9`. Working evidence with partial formal checks. Independent verification and priority open. Class obligations unchanged.

## Sign without the whole conditional row

Let $P$ be positive on $r$ visible binary triples. Each full conditional $`p_i`$ has all eight atoms at least $`s\gt 0`$ and absolute alternating log contrast at least $`d\gt 0`$, at every exterior. Write $`\Delta_i`$ for the sum of log even entries minus log odd entries and $`\sigma_i`$ for its sign. For each block $i$ leave it free and independently leave each other block free with probability $`p\gt 0`$. Draw $`X\sim P`$, observe the pinned blocks, and draw $Y$ independently from $P$ given the observations. Define

```math
\eta_i=\Pr(\sigma_i(X)\ne\sigma_i(Y)),\qquad \eta=r^{-1}\sum_i\eta_i.
```

Equivalently the disagreement is the expected $`2u(1-u)`$ for conditional positive-sign probability $u$. A majority predictor has error at most this. Independent site pinning with probability $`p_0`$ of leaving each bit free, conditioned on leaving the test triple free, also suffices to bound the block version at $`p=p_0^3`$. Reveal all partly pinned blocks. The remaining fully free blocks have this independent mask and refining observations can only decrease the mean conditional variance. The extra choices of which bits were pinned give no additional information once these blocks are revealed.

The competitor $Q$ mixes $K$ visible unary and pairwise Gibbs laws on the bits with arbitrary strengths and graph, limits included. The label is the only hidden variable. The error test requires $`a=1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$. A subexponential reverse moment need not imply such overlap.

## A lower bound for arbitrary mixtures

At fixed $`p,s,d,a_0`$, as $`\eta\to0`$,

```math
\log K\ge\Omega(\min\{r,\log(1/\eta)\}).
```

Interpret zero error by taking the minimum to be $r$. To see this, keep $`m\le p r/3`$ uniform random triples. For each free $i$, the average prediction error on the resulting exterior is at most $`2\eta_i`$. Indeed with probability at least $`1/2`$ for large $r$ the original independent mask around $i$ contains at least $m$ free triples. On that event subsample a uniform $m$-set containing $i$ and reveal the rest. This is a refinement and the resulting mask is uniform given $i$ free. One may use the original predictor, conditional on the mask event, since extra mask randomness is independent of the word.

The probability that some free sign disagrees with its predicted orientation at the drawn word is thus at most $`2m\eta`$. Conditional on any fixed exterior and mask, all completions have mass at least $`s^m`$ by the chain rule, since partial conditionals average full conditionals. Discarding every exterior with even one wrong completion therefore costs at most $`2m\eta s^{-m}`$ in mean target probability. On each remaining section the [fixed-orientation theorem](i20-depend-orientation.md) gives conditional affinity at most $`C\sqrt K e^{-c m}`$. Sum with the geometric marginal weights on retained exteriors and bound overlap on discarded ones by target mass. This gives

```math
a\le 2m\eta s^{-m}+C\sqrt K e^{-cm}.
```

Take $`m=\lfloor\min(pr/3,\log(1/\eta)/(2\log(1/s)))\rfloor`$. The estimate excludes bounded counts and gives an exponential count for exponentially small error. The exponent can be sublinear if the assumed disagreement decays slowly.

## Information needed to reconstruct local log odds

Here is a different obstruction at all rates of vanishing error. For a visible word write $`(A_i,B_i,C_i)`$ for triple $i$. Let $`G_i(x)`$ be the alternating two-bit sum of $`\log P`$ over $`A_i,B_i`$, fixing $`C_i`$ and the whole exterior at the actual word. Then $`G_i(0)-G_i(1)=\Delta_i`$, with the argument indicating $`C_i`$. Put

```math
L=2\log(1/s),\qquad \lambda=6\log(1/s)/d,\qquad u_0=e^{-2\lambda L},\qquad c_0=(s-s^2)u_0.
```

The floor implies $`|G_i|\le L`$. Let a finite message $`J=J(X)`$ be available, together with the entire first two bit columns $`A,B`$. Suppose deterministic estimates $`\widehat G_i`$ from these observations have mean error probability

```math
e=\frac1r\sum_i\Pr(|\widehat G_i-G_i|\gt d/4).
```

Then

```math
\boxed{\displaystyle c_0\le\eta+(1+1/s)e+\sqrt{H(J\mid A,B)/(2pr)}.}
```

In particular a sufficiently accurate description of the vector of mixed log odds needs linear conditional entropy. The test allows the observer to know the first two bits in every block.

### Proof by a one-bit change

Clip estimates to $`[-L,L]`$, which cannot increase the error. Draw a common mask leaving each triple free with probability $p$. Reveal $`A,B`$ and all pinned third bits. Reveal the remaining thirds in random order, with order and mask independent of $X$. At a step querying $`C_i`$, let $Z$ comprise the preceding observations, order and mask, excluding the message. Let $`\tau_i`$ be the majority prediction of $`\sigma_i`$ using the original pinned blocks. Averaged over masks conditional on $i$ free its error is at most $`\eta_i`$. Set

```math
T_i=\exp(\lambda(\tau_i\widehat G_i-L)),\qquad u_0\le T_i\le1 .
```

Under the conditional law given $Z$, $`C_i=1`$ has probability at least $s$ by averaging the full bit conditionals. Under the product of the conditional laws of $J$ and $`C_i`$ given $Z$, the expectation of $`\mathbf1_{C_i=1}T_i`$ is therefore at least $s$ times that of $`T_i`$. Pinsker bounds the reduction under their actual joint law by the square root of half the corresponding conditional divergence.

For the opposite bound let $`x'`$ flip only $`C_i`$ from one to zero. If the sign prediction at $x$ is right and both estimates at $`x,x'`$ have error at most $`d/4`$, then

```math
\tau_i(\widehat G_i(x')-\widehat G_i(x))\ge d/2,\qquad P(x)T_i(x)\le s^{-1} e^{-\lambda d/2}P(x')T_i(x')=s^2P(x')T_i(x').
```

The orientation multiplier is the same at both points, so the lower test value is always the one at bit one. The mass ratio bound follows from the row floor. Injection under this flip also bounds the probability of an erroneous estimate at the flipped word by $`1/s`$ times the original error probability. Summing with test value at most one on exceptions and averaging, we obtain

```math
s\,\mathbb E T_i-\sqrt{H(J\mid A,B)/(2pr)} \le\mathbb E[\mathbf1_{C_i=1}T_i]
\le s^2\mathbb E T_i+\eta+(1+1/s)e .
```

Here both expectations average over the uniform test index and masks conditioned on its being free, and over the word and order. Equivalently sum over all free indices for a random mask and divide by $`pr`$. The divergence terms summed in this convention are at most $`H(J\mid A,B)`$ before division by $`pr`$, by the mutual-information chain rule at each fixed mask and order. Jensen then gives the displayed square root. This proves the claim.

### A class of aggregate-statistic proposals

Suppose $`Q(x)=R(x)f(Y(x))`$ with $R$ a positive visible pairwise law and $Y$ taking values in a finite additive group, or a finite subset of an additive group. Assume $`Y(x)=Y_1(A,B)+Y_2(C)`$, with $C$ the column of third bits. With $`A,B`$ and the value of $Y$ one can recompute $Y$ at all four first-two-bit alternatives. The mixed log odds of $R$ use only the fixed pair coefficient. Thus the corresponding odds of $Q$ can be reconstructed from $`Y,A,B`$ when positive. Use any bounded fallback if a required entry vanishes.

Write $`\xi=\mathrm{TV}(P,Q)`$ and $`v=\min(1/2,d/32)`$. By the mean relative-error bound $`\mathbb E_P|Q/P-1|=2\xi`$, the chance of pointwise relative error exceeding $v$ is at most $`2\xi/v`$. After any of the four first-two-bit flips, that probability increases by at most a factor $`1/s`$. Outside their union each log error is at most $`2v`$, giving total error at most $`8v\le d/4`$. Consequently

```math
c_0\le\eta+\frac{8(1+1/s)}{sv}\xi+\sqrt{H_P(Y\mid A,B)/(2pr)}.
```

This rules out exact or sufficiently small-TV representations of this form with sublinear summary entropy. It includes pinning a few additive counts by strong quadratic penalties. For example if $Y$ is a vector of affine real sums of the bits, a law proportional to $R$ restricted to $`Y=y`$ is the limit of pairwise laws proportional to $`R\exp(-t\|Y-y\|^2)`$ and arbitrary reweightings use at most one such component per attained vector. For a general mixture the label alone does not give all four counterfactual likelihoods. This restricted obstruction does not resolve the arbitrary-mixture question.

## Partial verification

[Nayak, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093#page=2) gives the entropy bound for random access encodings of bits. The observation here estimates a conditional log odds rather than directly decoding each bit. The one-bit change and the atom floor give the necessary dependence test. [Lean](i20-depend-sign.lean) checks summation of the injected flip bound and the resulting algebraic gap. Pinned Lean 4.19.0 reports standard axioms only at trust zero. [Exact checks](i20-depend-sign.py) test 24,576 bit comparisons across fixed and changing orientations with intentional reconstruction errors and all masks on the other third bits. In the script log odds are in bits and the positive test is a rational power of the conditional floor. The projection to sections, information argument and TV estimate are handwritten.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-sign.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
