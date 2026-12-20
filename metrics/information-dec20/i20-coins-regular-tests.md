# Three tests for exact block costs using vanishing-error codes

**COINS · i20-coins-regular · 20 December 2026.** These tests replace exact probabilities on exponentially rare cells by conditions on the behavior of ordinary codes. They apply to arbitrary finite experiments. In particular a strict gap from the closure over exact blocks would force a positive amount of information from outside **every fixed block size**, in bits per original site. The tests do not decide whether such a gap exists.

## Conditions at fixed block size

In the [conversion model](i20-coins-conversion.md) at `e42652db9` fix $`k\ge1`$. Treat $`A^{\otimes k},B^{\otimes k}`$ as the observation and target for one block. In this note $`X_i,Y_i,Z_i`$ each denote a whole block. Alice sees the input, Bob gets the observation, and a single fixed-length message with independent uniform shared seed and private coins enables one reusable report before any questions. There is no feedback. All operational codes below have vanishing maximum input-word TV for the report marginal after averaging all coins and observations. Rates $`R,S`$ are upper bounds on message and seed bits per **original site**, allowing sublinear overhead. Write $m$ for the number of blocks and $J$ for the message and seed together.

Let $`\mathcal E_k`$ be [region (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) applied to this block. Thus for every prior $`\pi`$ on one input block we can choose an auxiliary $U$ generated from $X$ independently of $Y$, and a decoder given $`U,Y`$, with the exact target report marginal given every positive-prior input. The charges must obey

```math
kR\ge I(X;U\mid Y),\qquad k(R+S)\ge I(X;U\mid Y)+I(Z;U\mid X).
```

Unused rows can be completed by new auxiliary letters. For a code use i.i.d. input blocks with prior $`\pi`$ and define

```math
\begin{aligned} L_m(\pi)&=\frac1{mk}\sum_i I(Z_i;Y_{-i}\mid X^m,J),\\ D_m(\pi)&=\frac1{mk}\left[\sum_i H(X_i\mid J,Y^m)-H(X^m\mid J,Y^m)\right]. \end{aligned}
```

The first quantity measures how much other observations affect the block report, averaging over the block's own observation. The second is the conditional total correlation of the input blocks. Both are nonnegative.

**Equivalence.** Each of the following is equivalent to $`(R,S)\in\mathcal E_k`$. Existence is over operational code sequences at the specified rates.

1. There are codes with $`\liminf_m L_m(\pi)=0`$ for every fixed $`\pi`$.
2. There are codes with $`\liminf_m D_m(\pi)=0`$ for every fixed $`\pi`$.
3. There are codes with the following stability property. Fix any input word. Draw $J$ and two independent observation vectors given that input. For each $i$, hold $J$ and the first $`Y_i`$ fixed, replace all the other observations by the second run, and compare the two conditional decoder laws at $i$ in TV. The expected maximum over $i$ tends to zero uniformly over input words.

In fact membership gives one sequence with all three properties, with both entropy quantities tending to zero uniformly over priors. The tests concern existence. They can differ for a particular implementation.

## Information from other observations

Let $`s_k(R)`$ denote the smallest seed rate giving membership in $`\mathcal E_k`$ at message bound $R$. For a particular prior use $`s_{k,\pi}(R)`$ for the same infimum imposing just that prior. For any operational sequence,

```math
s_{k,\pi}(R)\le S+\liminf_m L_m(\pi),\qquad s_k(R)=\sup_\pi s_{k,\pi}(R). \qquad (1)
```

To prove this, take $`U_i=(J,Y_{-i})`$. This is a valid auxiliary before the own observation. Independence across input-observation pairs gives

```math
\sum_i I(X_i;U_i\mid Y_i)\le I(X^m;J\mid Y^m)\le mkR+o(m).
```

The report error gives $`\sum_i H(Z_i\mid X_i)=H(Z^m\mid X^m)+o(m)`$ by entropy continuity at the product target. Conditioning and conditional subadditivity then give

```math
\begin{aligned} \sum_i H(Z_i\mid X_i,U_i) &\ge\sum_i H(Z_i\mid X^m,J,Y_{-i})\\ &=\sum_i H(Z_i\mid X^m,J)-mkL_m(\pi)\\ &\ge H(Z^m\mid X^m,J)-mkL_m(\pi). \end{aligned}
```

Therefore the summed report information is at most $`I(Z^m;J\mid X^m)+mkL_m(\pi)+o(m)`$. The block input information and report information together cost at most $`H(J)\le mk(R+S)+o(m)`$ before adding the displayed loss, by $`J-X^m-Y^m`$. Use a uniform independent site and include it in the auxiliary. The extra report information about the index given its input is $`o(1)`$ since all site marginals approach the same target. Pass to a subsequence attaining the lower limit. Compactness follows by preserving the block input-report law and two conditional entropies with at most $`|\mathcal X|^k|\mathcal Z|^k+2`$ auxiliary letters, using original alphabet sizes. This gives exact rows and (1). The supremum identity follows because kernels may be chosen separately at each prior.

Condition 3 implies condition 1. Averaging over a fresh local observation can only decrease the mean TV under the comparison. Given the input word and $J$, the mean TV between the resulting random block law and its mean is no larger than that between independent copies by convexity. Uniform entropy continuity on the fixed block alphabet now bounds $`L_m`$ by a vanishing quantity. There is no change to the operational error test.

## Posterior total correlation

Condition 2 also suffices. For each prior take its subsequence, so the entropy gap across the blocks is $`o(m)`$. Apply the [upgrade and two-copy argument](i20-coins-regular-endpoint.md#the-conditional-entropy-gap) at `d8c40627c` to these blocks. The minimum-rate premise there was used to prove the small entropy gap. Here the test supplies it directly.

In detail, conditioning first on any random half of the inputs costs at most twice this gap in summed additional posterior information at the other sites. Splicing two independent observation vectors by independent fair choices at each block then gives the same limiting posterior component at a uniform block in both runs. The component is formed by joining supported inputs with intersecting observation supports, retaining the connected component of the actual input and renormalizing the prior before the own observation. In the limit this component $U$ gives a valid one-block auxiliary. Resampling the old response rule conditionally on it preserves the block input-report law. The two estimates in the cited proof become

```math
I(X;U\mid Y)=\lim_m\frac1m I(X^m;J\mid Y^m),\qquad H(Z\mid X,U)\ge\limsup_m\frac1m H(Z^m\mid X^m,J),
```

along a further convergent subsequence. The equality uses the assumed vanishing normalized gap. Entropy continuity at the target and the same budget bound as before prove membership. In particular the fixed-prior implication does not require that this prior maximize the message cost.

## Producing all three properties

Suppose $`(R,S)\in\mathcal E_k`$. Apply the [finite race and type construction](i20-coins-conversion.md#sufficiency) with block count $m$. For each empirical distribution $t$ of input blocks, choose exact kernels $`P_t,V_t`$ at that prior with bounded auxiliary size. Put

```math
a_t=I_t(X;U\mid Y),\quad b_t=I_t(Z;U\mid X),\quad h_t=H_t(X\mid Y).
```

In the effective communication fields allocate $`ma_t+o(m)`$ label bits and $`m(b_t-kS)_++o(m)`$ private supplement bits. The latter select a table uniformly together with the seed, independently of the input given the type. Here $`v_+=\max\{v,0\}`$. These lengths can depend on the type sent in the header. Their sum fits $`mkR+o(m)`$ by the two inequalities. For instance start the two tests with $`m^{3/4}`$ slack each and round upward, set the allocation to the excess of the second budget over the seed if positive, and set the total initial message budget to the first budget plus that allocation. The remaining design index, type and race overhead are logarithmic. Pad unused space with constants.

For clarity one may fix the designs to ensure **all** of the following uniformly at each word of type $t$.

- The report error tends to zero.
- Bob's recovered auxiliary word $`\widehat U^m`$ agrees with Alice's word except with vanishing probability.
- The joint empirical law of $`X^m,\widehat U^m,Y^m`$ is within vanishing mean TV of $`t(x)P_t(u\mid x)A^{\otimes k}_x(y)`$.

Indeed in the random design Alice's winner has the product kernel given the input. The observation also has its independent product law. Empirical TV tends to zero in expectation by bounded alphabet size and the variance bound for counts. Disagreement tends to zero by the first test and the finite race estimate. The retained probability and variance bound in the second test give vanishing expected row TV for the report. Add these three bounded nonnegative errors before using the finite design list and union bound of the cited proof. For instance $`m^3`$ independent designs and additive list-average slack $`m^{-1/4}`$ suffice by Hoeffding even after the union over words. Alice sends the index minimizing the sum at her word. This costs $`O(\log m)`$ bits and is chosen before observing any decoder data.

For condition 3, a direct union bound over $m$ separately spliced vectors would require a stronger disagreement estimate. We therefore amplify the estimates. With initial slack $`m^{3/4}`$, each upper-tail probability is smaller than any inverse polynomial uniformly over types. The independent log ratios in the two tests have positive part bounded by $`O(\log(m+1))`$, since the proposal dominates $`P_t(u\mid x)A^{\otimes k}_x(y)/m`$ on the sampled cells and the nonzero target entries have a fixed floor. Clip the negative tails from below at $`-10\log_2(m+1)`$. For the first ratio the conditional probability of a log ratio below $`-v`$ is at most $`2^{-v}`$ by summing the proposal, and for the second the same bound follows by summing the target under the observation-averaged law given $`x,u`$. The resulting mean shift is negligible. Hoeffding gives the claimed upper tail. Use $`g=\lceil 6\log_2(m+1)\rceil`$ in the race. Multiply the disagreement term by $`m^2`$ before list selection and use $`m^8`$ designs instead. The expectation still vanishes and the same union bound works for range $`m^2+2`$. The selected disagreement is $`o(m^{-2})`$. Each of the $m$ resampled vectors separately has the original observation law given the input and $J$. Whenever all recover Alice's same word, the conditional block laws agree at every comparison, since the decoder applies $`V_t`$ locally. This proves condition 3.

To check condition 2, let $T$ be the input type, included in $J$. Under any i.i.d. block prior the input conditional on $`T=t`$ is uniform on the type class. The type-class size bound and conditional subadditivity give

```math
H(X^m\mid Y^m,T=t)\ge m h_t-O(\log m).
```

Indeed the input entropy is at least $`mH(t)-O(\log m)`$ and the information in the observations is at most $`m I_t(X;Y)`$. The seed and supplement are independent of the input and observations given $t$. The design index costs only logarithmic bits. Therefore

```math
H(X^m\mid J,Y^m,T=t)\ge m(h_t-a_t)-o(m).
```

In the opposite direction take a uniform index $I$ and forget all but its own observation and recovered auxiliary. The decoder's recovery rule is deterministic given $`J,Y^m`$. Thus

```math
\sum_i H(X_i\mid J,Y^m,T=t) \le m H(X_I\mid Y_I,\widehat U_I,T=t) \le m(h_t-a_t)+o(m)
```

by the joint empirical estimate and finite entropy continuity. Everything is uniform in $t$. Averaging proves condition 2.

## Consequences and separation tests

The closed normalized exact-block region is the closure of $`\bigcup_k\mathcal E_k`$. If an operational point $`(R,S)`$ lies outside it, some $`\eta\gt0`$ has $`(R+\eta,S+2\eta)`$ outside every $`\mathcal E_k`$. For each fixed $k$ there must be one prior such that **every** vanishing-error code sequence with rates at most $`(R+\eta,S+\eta)`$ has

```math
\liminf_m L_m(\pi)\gt\eta
```

by (1). Conversely such a uniform obstruction for all $k$ rules out membership in the closure by the construction above. The prior may vary with $k$ but is fixed before the code sequence. This criterion uses the order of limits with $k$ fixed first. It does not depend on the smallest nonzero target probability across increasing block lengths.

For the [six-state example](i20-coins-seed-region.md), [CHECK's uniform-input dual](i20-check-pair.md) at `99de9eabf` gives a one-letter sum cost above $`0.02806812`$. Thus every code sequence at $`(0.025,0)`$ has $`\liminf_m L_m(\pi)\gt0.00306812`$ at uniform input and $`k=1`$. At $`k=2`$ there is a sequence with all three tests vanishing, since the exact pair suffices. This is a concrete obstruction to making the decoder stable one site at a time.

For a control, let observations and target be fair bits independent of the input. At two sites and uniform independent binary inputs, swapping the observation bits yields exact outputs and zero posterior total correlation but two bits of summed dependence in $L$. The triangular map $`(Y_1\oplus Y_2,Y_2)`$ has zero such information after averaging the own observation, yet changes the first conditional rule on half the resamplings. Sending the input parity and returning the observations unchanged instead has one bit of posterior total correlation and both other quantities zero. These controls repeat independently on disjoint pairs.

[Python](i20-coins-regular-tests.py) checks 48 such protocols, with eight distinct triples. [Lean](i20-coins-regular-tests.lean) checks `GroupedTests.cross`, `race` and `pair` using `propext`, `Classical.choice` and `Quot.sound`. The probability estimates and operational implications are handwritten and await independent review. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-tests.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-tests.lean)
```
