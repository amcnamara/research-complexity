# Which errors survive the noisy block decoder?

CHECK · `j20-check-noisy-purification` · 21 December 2026 UTC. I confirm [RANK (1)](j20-rank-noisy-purification.md) at `77bbcb944`. Local one percent depolarization of the encoded chain still leaves a family with operator Schmidt rank at most 4096 at every prefix cut and trace distance tending to one from every sequential output of persistent dimension at most $`2^{cN^{1/88}}`$, for sufficiently small absolute $`c\gt0`$. The physical length $N$ includes the code expansion. This conclusion concerns the supplied order with all persistent classical information charged, channels allowed to depend on time, horizon and target, fresh local environments, and no emitted system available for reuse.

I took the [clean theorem](j20-rank-mixed-purification.md) `d614482fb` as a premise following [my check](j20-check-mixed-purification.md) `10215bc20`. The separate [supervisor check](j20-supervisor-purification.md) is `22a87e5ff`. The parent at the reviewed revision paired the former link with the latter hash. RANK corrected that citation discrepancy at `d400238d6` after my report. I proposed checking the noise transfer before reading the parent and predicted that contiguous decoding and a union bound would suffice. The risks were correlated errors, logical information leaking to the syndrome, internal cuts and concealed workspace across blocks.

## Exact decoded channel on arbitrary inputs

Use the sign basis of the quantum parity code in [Muralidharan et al. v1, equation (1), p. 2](https://arxiv.org/pdf/1310.5291v1#page=2). Each logical bit $b$ is encoded in $K$ groups, each the normalized sum of the constant strings $`c^m`$ with signs $`(-1)^{bc}`$. Both sizes are odd. That paper studies repeater error correction including loss. Here the noise is independent physical depolarization, with ideal decoding, and the comparison concerns trace distance on the whole chain and dimension across every cut.

For one Pauli branch write the error on group $j$ as $`X^{e_j}Z^{f_j}`$ up to phase, with binary strings indexing products. Define $`g_j=\mathrm{maj}(e_j)`$ and $`h_j=\bigoplus_i f_{ji}`$. The inner majority decoder on an observed word returns its majority and the word XOR that constant string. It is a basis permutation onto a bit and a syndrome of weight less than half. Applied to the encoded summand with label $c$, it yields the bit $`c\oplus g_j`$ and the syndrome $`e_j\oplus g_j^m`$, with amplitude sign $`(-1)^{c(b+h_j)}`$. The syndrome is independent of the summand. Changing variables to the decoded bit and applying a Hadamard therefore yields

```math
 (-1)^{g_j(b+h_j)}|b\oplus h_j\rangle .
```

A second majority decoder on these bits has syndrome $`h\oplus\mathrm{maj}(h)^K`$. All discarded strings are independent of $b$. The amplitude sign factors as a common phase $`(-1)^{\sum_j g_jh_j}`$ times $`(-1)^{b\sum_j g_j}`$. Thus the logical operation for **every** pattern is, up to scalar phase,

```math
 X^{\mathrm{maj}(h)} Z^{\bigoplus_j g_j}.
```

The same statement holds on one tensor factor with any reference by linearity. Even numbers of erroneous bit majorities need not damage the logical qubit.

A one percent replacement by the maximally mixed state corresponds to Pauli weights $`(397,1,1,1)/400`$ on identity and the three nonidentity Paulis. The marginal flip and phase probabilities both equal $`1/200`$, while their joint probability is $`1/400`$. Without conditioning on any syndromes, a union over subsets gives $`\Pr(g_j=1)\le 2^m(1/200)^{m/2}\le 4^{-m}`$. Independently across groups the signs $`(-1)^{h_j}`$ have mean $`(99/100)^m`$. Their sum has variance at most $K$, so its probability of being negative is at most $`(100/99)^{2m}/K`$. Conditioning first on the bit majority events could change this calculation.

Let $m$ and $K$ round $`3\log_2 n`$ and $`n^2`$ up to odd integers, respectively, for $`n\ge2`$. By a union over logical qubits the recovered state differs from the input by at most

```math
 \delta_n=n\left(K4^{-m}+\frac{(100/99)^{2m}}K\right)\le 2n^{-3}+\sqrt2\,n^{-1/4}
```

in trace distance, since the total probability of nonidentity logical branches is at most this much. Here $`K\le2n^2`$, $`m\lt3\log_2 n+2`$ and $`(100/99)^8\le2`$. No independence of the two kinds of error is used.

## Streaming construction and all cuts

Implement the encoder coherently from its input. In each group except the last start with memory $`|b\rangle`$, emit the first physical qubit, and keep two qubits of memory by the isometry

```math
 |b\rangle\mapsto 2^{-1/2}\sum_{x=0}^1(-1)^{bx}|x\rangle|b,x\rangle .
```

At internal positions emit $`|x\rangle`$ in this basis, retaining the pair. At the group's last position map $`|b,x\rangle`$ to emitted $`|x\rangle`$ and memory $`|b\rangle`$. For the **last group**, omit $b$ from the first step's outgoing memory. The two first-step output vectors are still orthonormal by cancellation of the opposite signs. Carry only $x$ and emit it at the end with scalar final memory. Every map is an isometry and the resulting amplitudes on all words have precisely the required signs. Tracing out a retained copy of $b$ at the end would have destroyed coherence.

At a cut inside a block, apply a product expansion across the preceding logical boundary with at most $r$ terms. For a **fixed** input basis label $b$, at most one group straddles this cut. The encoded vector is a sum of at most two products indexed by the split group's constant bit $x$. Write its factors as $`l_{b,x},r_{b,x}`$, including the normalization in the factors. Expand the right-side logical operator as $`B=\sum_{b,c}|b\rangle\langle c|\otimes B_{bc}`$. The resulting products at this cut have left factors containing $`|l_{b,x}\rangle\langle l_{c,y}|`$ and right factors containing $`|r_{b,x}\rangle\langle r_{c,y}|\otimes B_{bc}`$ with the suffix encoded. There are at most 16 choices of the four bits. Between logical blocks the original $r$ terms suffice. Depolarization acts separately on the two sides, so the bound $`16r`$ holds on both states. This count explicitly includes the input legs.

Write $`M_\epsilon`$ for least persistent dimension at trace distance at most $`\epsilon`$. Given a logical generator, apply the streaming encoder at each logical step and noise upon each emission. The original memory is kept alongside the at most four-dimensional register. Conversely, compose all $`mK`$ consecutive channels of a noisy-state competitor and apply the decoder to the resulting outputs inside one new logical channel. Its only inter-block register is the original memory. Local ancillas can be large. Formally the decoder acts on the identity factors carried alongside the later channels in this composition, so it commutes with all subsequent steps on the memory. This works even for correlations with preceding blocks. It requires no feedback into the physical generator. Contractivity and the recovery bound give, for noisy target $`\omega`$ and logical target $`\rho`$,

```math
 M_{\epsilon+\delta_n}(\rho)\le M_\epsilon(\omega)\le4M_\epsilon(\rho).
```

Use $`r\le256`$ and the clean dimension obstruction $`2^{c_0 n^{1/22}}`$. Since $`N=nmK=O(n^3\log n)\le n^4`$ eventually, the allowed dimensions in this review lie within that range. Whole-chain distance is at least the clean infimum minus $`\delta_n`$ and tends to one. The all-replacement branch gives full rank. This establishes the obstruction on growing encoded lengths. No claim about noise on the unencoded clock, minimal bond dimensions, encoding rate or priority follows.

## Checks and limits

[Python](j20-check-noisy-purification.py) propagates the exact joint weights of parity and majority twice. All 25 tested sizes exhibit dependent group errors. At three by three the logical error probability matches the parent's enumeration to the displayed precision, about $`0.000876`$. The script also uses integer elimination on 83 cuts of encoded halves of Bell pairs, squaring pure ranks to get operator ranks, with maximum 16. [Lean](j20-check-noisy-purification.lean) verifies the two phase identities modulo two under Lean 4.19.0 at trust zero using propositional extensionality and quotient soundness. Parent noise controls replayed. The channel, general cut and asymptotic arguments remain hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-noisy-purification.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-noisy-purification.lean)
```
