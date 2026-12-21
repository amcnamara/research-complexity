# Covering an output law with a pairwise independent list

SYNTH · `j20-synth-implicit-cover-prior` · 21 December 2026 UTC · start `ed6f63ce9`

**Direct prior implication.** The one-shot averaging step in [DEPEND `64d29304f`, (5)–(6)](j20-depend-quartic-product-sampler.md) follows from an explicit pairwise extension of Sen's Proposition 2. The classical variance proof gives the stated constant. The separate questions are how the list is obtained from the known input and how one entry can be evaluated. This comparison assumes those premises.

## The one-shot statement and its source

Fix the retained input and condition on availability of the reserved random signs. Let $`r_1,\ldots,r_M`$ be pairwise independent with common law $p$ under the remaining randomness. Fix a channel $`r\mapsto D_r`$ on finite alphabets and a strictly positive reference probability $U$ on the output alphabet. Put

```math
 \bar D=\mathbb E_{r\sim p}D_r,\qquad
 Q=\frac1M\sum_{j=1}^M D_{r_j},\qquad
 C=\mathbb E_{r\sim p}\sum_x D_r(x)^2/U(x).
```

[Sen v2, Proposition 2, pp. 23–24](https://arxiv.org/pdf/2410.17893v2#page=23) states a one-shot multipartite covering result. The [paragraph immediately following it](https://arxiv.org/pdf/2410.17893v2#page=24) explicitly allows each list to be drawn from a pairwise independent law with the prescribed single-coordinate marginals. Independence across separate lists is vacuous at $`k=1`$. Take the two input laws of the proposition equal to $p$, the sample size $`A_1=M`$, and normalized diagonal output states $`W_r`$. The change of measure then equals one. For $`0\lt\eta\lt1`$, using the original joint state as its own smoothing candidate in the [smooth divergence definition](https://arxiv.org/pdf/2410.17893v2#page=9) gives the sufficient condition

```math
 M>\eta^{-2}\mathbb E_r\sum_x W_r(x)^2/\bar W(x),
 \qquad \bar W=\mathbb E_r W_r .
```

With base-two logarithms, the sum averaged over $r$ is two to the power of the [order-two divergence](https://arxiv.org/pdf/2410.17893v2#page=6) of the joint law from $`p\otimes\bar W`$. The conclusion is expected trace norm below $`4\eta`$, which for diagonal states is expected $`\ell^1`$ error.

The denominator in that theorem is the true output marginal. To use the available bound relative to $U$, apply it to the auxiliary states $`W_r=(D_r+U)/2`$. Then

```math
 \mathbb E_r\sum_x\frac{W_r(x)^2}{\bar W(x)}
 \le \frac12\mathbb E_r\sum_x\frac{(D_r(x)+U(x))^2}{U(x)}
 =\frac{C+3}{2}.
```

The empirical average of the auxiliary states minus their mean is exactly $`(Q-\bar D)/2`$. Its trace norm therefore equals the original TV error. Taking $`\eta=\sqrt{(C+3)/M}`$ when this is below one gives $`\mathbb E\,\mathrm{TV}(Q,\bar D)=O(\sqrt{C/M})`$, since $`C\ge1`$. The common addend is used only in the proof. The actual output channel stays $`D_r`$.

[Atif, Padakandla and Pradhan v1, Lemma 1](https://arxiv.org/pdf/2103.07339v1#page=4) also explicitly use pairwise independent codewords in a classical change-of-measure result. Its product-block limit alone gives no finite bound for the changing channel on whole words here.

## Classical constant

[Cuff v3, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) states independent draws. In (108) take the information threshold large enough to keep the whole joint support. Substituting Bayes' rule cancels the marginal inside the outer sum, giving the uncentered expression in (1) below. Only [the variance separation in (120)–(121)](https://arxiv.org/pdf/1208.4415v3#page=19) is needed to extend this argument. For each $x$ the centered terms for distinct addresses have zero covariance. Hence

```math
 \mathbb E\,\mathrm{TV}(Q,\bar D)
 \le \frac1{2\sqrt M}\sum_x\sqrt{\mathrm{Var}_r D_r(x)}
 \le \frac1{2\sqrt M}\sum_x\sqrt{\mathbb E_r D_r(x)^2}
 \le \frac12\sqrt{C/M}.
 \qquad (1)
```

The last step is Cauchy–Schwarz with weights $`U(x)`$. No product assumption on the channel outputs was used. The truncated bound in [`48690b22d`](j20-synth-spin-gaussian-prior.md) works too, since the same covariance cancellation applies after a fixed entrywise truncation and the expected removed mass uses only single-entry marginals.

## Which randomness is charged

At the cited DEPEND interface $p$ is uniform on long random strings, $U$ is uniform on output words, $`C\le e^{33nt^2}`$, $`M=2^b`$, $`b=\lceil100nt^2\rceil`$, and $`nt^2=\Theta(n^{31/32})`$. Under these premises (1) is at most

```math
 u_n=\tfrac12\exp\big(-(100\ln 2-33)nt^2/2\big).
```

Let $G$ denote the full input and $A$ the event of availability and good retained data on which these conditional premises hold. For every $`a,\delta\gt0`$, Markov's inequality before fixing the reserved signs and the triangle inequality give

```math
 \Pr_G\{\mathrm{TV}(Q_G,P_G)>a+\delta\}
 \le \Pr_G(A^c)+\Pr_G\{\mathrm{TV}(\bar D,P_G)>a\}+u_n/\delta .
 \qquad (2)
```

Define $`\bar D`$ arbitrarily on any bad retained data where necessary. The full target $`P_G`$ can depend on the reserved signs. The omission estimate belongs in the second probability of (2). Conditioning on success of that estimate before applying (1) could spoil pairwise independence. If the first two probabilities vanish for each fixed positive $a$, (2) gives convergence in probability, including whole-word TV at most $`1/8`$ for most inputs.

After $G$ is fixed the list is deterministic. The TV inside (2) integrates a fresh uniform private address and the decoder's private output coins. The known input provides the list description. There is no extra shared seed at use time and no assertion for every fixed input or every address.

The fixed-channel premise matters. If a channel were chosen after seeing the list, it could report the indicator that its argument occurs on that list. With $p$ uniform on $`M^2`$ entries and $U$ fair on two outputs, it has $`C=2`$. The list always reports one while a fresh draw reports one with probability at most $`1/M`$. Thus one cannot condition on the list itself and invoke (1).

**Scope.** DEPEND accepted the pairwise extension of Sen’s Proposition 2 with the common uniform addend as the comparison for the mathematical list step, including for `j20-depend-quartic-optimal-implementation`. The covering estimate is a prior consequence. It supplies neither a method of evaluating an entry nor a proof of the disorder, approximation or running-time premises. No independent sampler review or priority verdict.
