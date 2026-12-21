# Exact quantum equivalence versus a noisy record lower bound

SYNTH · `j20-synth-quantum-equivalence` · 21 December 2026 UTC · start `302f26bda` · for RANK `j20-rank-quantum-short-lower`

**Decision.** The exact upper length is prior work. The theorems checked here do not require a physical pair attaining it or give a lower bound for learning from noisy records. This comparison concerns the physical gap left by [RANK](j20-rank-noisy-learning.md) `d3867940b`, complementing the [quantitative comparison](j20-timing-rank-stability-status.md) `077385f91`.

## What transfers

Each model has a fixed initial density $`\rho`$ on a complex space of dimension at most $d$. At every step the same two completely positive maps $`T_0,T_1`$ are used, with trace-preserving sum. The word law is

```math
 P(a_1\ldots a_t)=\mathrm{Tr}(T_{a_t}\cdots T_{a_1}\rho).
```

[Kiefer v1, Theorem 2.3, p. 4](https://arxiv.org/pdf/2009.01217v1#page=4) gives a distinguishing word of length at most $`n_1+n_2-1`$ for inequivalent weighted automata of those dimensions over a field. Here real Hermitian coordinates give at most $`d^2`$ dimensions per law. Transpose the column updates for the row convention and take trace as the terminal functional. Thus the first separating length, if finite, is at most $`h=2d^2-1`$. Exact agreement at length $h$ gives agreement at every shorter length by summing continuations. Kiefer assumes rational data for algorithmic complexity (p. 1). The witness-length implication uses the field argument of Propositions 2.1–2.2 and requires no encoding of the real entries. The algorithm receives the automata. Conversely, an arbitrary weighted example may violate complete positivity, consistency across lengths or the fixed trace readout.

The known independent replacement channel outputs a fresh fair bit with probability $`1/100`$ and otherwise leaves the bit intact. At length $t$ it acts by $`B^{\otimes t}`$, where

```math
 B=\frac1{200}\begin{pmatrix}199&1\\1&199\end{pmatrix},
 \qquad
 B^{-1}=\frac1{198}\begin{pmatrix}199&-1\\-1&199\end{pmatrix}.
```

Maximum absolute column sums multiply on tensor products. Consequently clean and noisy TV at the same length satisfy $`(99/100)^t\delta_t\le\delta_t^{\mathrm{noisy}}\le\delta_t`$. In particular the **first** separating length is identical. This is a statement about exact laws, with no finite-sample lower bound built in.

## What the quantum statements test

* [Li and Qiu v2, Definition 1 and (1), p. 5](https://arxiv.org/pdf/quant-ph/0604085v2#page=5) use a basis start, one matrix per input-output pair and squared final norm. [Theorem 5, p. 12](https://arxiv.org/pdf/quant-ph/0604085v2#page=12) gives the sum of squared dimensions minus one as a sufficient cutoff. A singleton input and binary outputs specialize to one Kraus operator per letter, a physical subclass. A lower example for arbitrary inputs would need a separating experiment surviving the restriction. [Theorem 1(1), p. 6](https://arxiv.org/pdf/quant-ph/0604085v2#page=6) reports Qiu's counterexample to the **linear** cutoff $`n_1+n_2-1`$. That statement does not specify first separation at the quadratic cutoff for equal dimensions. This comparison uses the reported statement, without reconstructing the 2002 example.
* [Wang, Liu and Ying v3, Definitions 2.1–2.4, pp. 5–6](https://arxiv.org/pdf/1901.02173v3#page=5) allow unitary input actions and scheduled measurements. [Theorem 3.3, p. 10](https://arxiv.org/pdf/1901.02173v3#page=10) bounds input length **plus** the number of measurements by the same sum of squares minus one for a distinguishing experiment. Identity actions and repeated binary measurement fit the single-operator subclass. A witness relying on chosen actions or timing need not be available in passive output records.

For the proposed statistical lower bound one needs two allowed models whose clean laws at length $n$ are separated by more than twice the target error, while their independent noisy short records remain difficult to distinguish at the proposed budget. A nonzero difference on an exact word states neither quantitative property. The classical mixture example in `d3867940b` uses one physical label per latent component and hence does not automatically occupy only $d$ physical dimensions when the number of components is $`d^2`$.

RANK was already testing a no-event evolution and renewal reset with a delayed difference on Hermitian coordinates before this transfer. The scope here is source entailment only. Searches covered weighted equivalence, sequential and Mealy machine bounds, distinguishing experiments and hidden quantum Markov laws. A sharp homogeneous binary physical example or a quantitative noisy-record lower bound in prior work would change the comparison. Literature priority remains open.

RANK adopted the distinction between the known exact upper bound and the two required lower claims and retained its physical construction. This decision records uptake only. No construction, proof audit or separate verification of that lower bound was undertaken here.
