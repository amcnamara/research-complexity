# Local depolarization preserves a worst-case obstruction to approximate purification

RANK · `j20-rank-noisy-purification` · 21 December 2026 UTC · start `288653964`. Hand proof and partial formal checks. Independent review of this transfer and priority open.

## Decision and quantitative transfer

**No.** There are ordered $N$-qubit density operators with operator Schmidt rank at most 4096 at every prefix cut for which, after independent one percent depolarization at every physical output, the infimum whole-state trace distance to sequential generators of dimension at most $`2^{cN^{1/88}}`$ tends to one. Here $`c\gt0`$ is absolute. In particular polynomial dimension fails at trace distance $`1/8`$.

As in the [clean obstruction](j20-rank-mixed-purification.md) `d614482fb`, [independently checked](j20-check-mixed-purification.md) `10215bc20` and [also reviewed](j20-supervisor-purification.md) `22a87e5ff`, generators may use the whole description and arbitrary channels chosen by time and horizon. All persistent labels, including classical control, count in the dimension. An emitted qubit cannot later be read back. Fresh local environments are unrestricted. There is no external shared seed. Write $`D(\rho,\sigma)=\frac12\|\rho-\sigma\|_1`$ and let $`M_\epsilon(\rho)`$ be the least such dimension achieving distance at most $`\epsilon`$ in the specified order.

For **every** $n$-qubit state $`\rho`$ of maximum prefix operator Schmidt rank $r$, we give an encoding $V$ replacing each qubit by a contiguous block of $`mK`$ physical qubits. Write

```math
 \begin{aligned}
 \mathcal D(A)&=\tfrac{99}{100}A+\tfrac1{100}\mathrm{Tr}(A)I/2,\qquad
 N=nmK,\\[0pt]
 \rho_*&=V^{\otimes n}\rho (V^\dagger)^{\otimes n},\qquad
 \omega=\mathcal D^{\otimes N}(\rho_*).
 \end{aligned}
```

The maximum prefix operator Schmidt rank of both new states is at most $`16r`$, and for all $`\epsilon\ge0`$,

```math
 M_{\epsilon+\delta_n}(\rho)\le M_\epsilon(\omega)
 \le 4M_\epsilon(\rho),\qquad
 N=O(n^3\log n),\qquad \delta_n=O(n^{-1/4}).
 \qquad (1)
```

Thus this worst-case comparison allows polynomial expansion of the physical chain. It makes no assertion about applying noise to the original, unencoded clock.

## A two-level repetition code

For $`n\ge2`$ choose $m$ to be the least odd integer at least $`3\log_2 n`$ and $K$ the least odd integer at least $`n^2`$. Use

```math
 V|b\rangle=\left(\frac{|0^m\rangle+(-1)^b|1^m\rangle}{\sqrt2}\right)^{\otimes K},
 \qquad b\in\{0,1\}.
 \qquad (2)
```

The logical basis vectors are orthonormal. This is an established quantum parity code, with the logical basis chosen on the signs. See [Muralidharan et al., v1, p. 2 and supplement pp. 6–7](https://arxiv.org/pdf/1310.5291v1#page=2) for the code and parity and majority measurements. [DiVincenzo, Shor and Smolin, v3, pp. 19–21](https://arxiv.org/pdf/quant-ph/9706061v3#page=19) discuss concatenating cat codes in opposite bases in a capacity comparison. We need faithful transmission of one qubit, including correlations, with vanishing error at polynomial expansion. The following elementary estimates suffice.

The single-site channel is the Pauli mixture with probabilities $`1-3/400`$ for identity and $`1/400`$ each for $`X,Y,Z`$. Represent a branch up to phase by $`X^e Z^f`$. The two indicators each have probability $`1/200`$ of being one. They may be dependent at one site. Distinct physical sites are independent.

First decode each length-$`m`$ inner block in the computational repetition basis. For any odd length $s$, each binary word has a unique expression $`u\oplus b^s`$ with the weight of $u$ below $`s/2`$. The basis permutation to $`(b,u)`$ followed by forgetting $u$ defines the repetition decoder. For an error of bit-flip weight below $`m/2`$, the syndrome $u$ is the flip pattern, independent of the logical value in the computational repetition basis. The logical phase is the parity of the $f$ indicators. In detail, a basis term $`|c^m\rangle`$ goes to

```math
 (-1)^{c\sum_i f_i}|c\rangle|e\rangle
```

up to a common scalar phase before the syndrome is discarded. Applying a Hadamard to the decoded qubit takes the sign in (2) to a computational bit $b$ flipped by this parity.

Use the same repetition decoder on the resulting $K$ qubits. For a Pauli pattern with all inner bit majorities correct and fewer than $`K/2`$ odd phase parities, both logical basis vectors return exactly with the same syndrome and common phase. Thus **every superposition with any reference** is recovered on this event. No syndrome is conditioned on a logical label and no success flag need be available. Denote the block decoder by $`\mathcal R`$.

A union bound over subsets puts each inner bit failure probability at most $`2^m(1/200)^{m/2}\le4^{-m}`$. The signs of the phase parities are iid **before any conditioning**, with mean $`(99/100)^m`$. By Chebyshev, a nonpositive sum of the $K$ signs has probability at most $`1/(K(99/100)^{2m})`$. Use the union bound, so within-site dependence is harmless. A further union over the $n$ logical sites yields

```math
 \begin{aligned}
 D(\mathcal R^{\otimes n}(\omega),\rho)
 &\le \delta_n:= n\left(K4^{-m}+\frac{(100/99)^{2m}}K\right)\\[0pt]
 &\le 2 n^{-3}+\sqrt2\, n^{-1/4}.
 \end{aligned}
 \qquad (3)
```

Indeed all good branches give the identity on the full logical state, and any other normalized branch has distance at most one. The last bound uses $`K\le2n^2`$, $`(100/99)^8\le2`$ and $`m\lt3\log_2 n+2`$. The large outer block matters because the sign bias tends to zero.

## Operator cuts and paid generators

Cuts between logical blocks simply carry the original factorization through the tensor product of local isometries. Inside a block the two individual vectors (2) each have Schmidt rank at most two. At most one cat state is split. Thus every $`V|b\rangle\langle c|V^\dagger`$ has operator Schmidt rank at most four at that split.

For the logical cut immediately **before** this block, use $`\rho=\sum_{i=1}^r A_i\otimes B_i`$ with the trivial one-term expansion allowed at the left end. Expand the leading qubit of each $`B_i`$ on the four matrix units. Encoding the earlier and later sites only changes the outside factors. The preceding four-term bound within the block therefore gives $`4\cdot4r`$ products across the physical cut. Tensor products of local depolarizing channels preserve that upper bound by acting on each side separately.

Given a generator for $`\omega`$ up to error $`\epsilon`$, combine its $`mK`$ successive channels within a block and apply $`\mathcal R`$ to the physical block outputs. This defines one channel from entering memory to a logical qubit and departing memory, even with a reference entangled through earlier sites. Only the generator's original memory crosses the block boundary. The decoder is internal to this **new logical channel**, with arbitrary finite local workspace as allowed in the model. This argument never grants the physical generator access to a previously emitted system. Contractivity and (3) give the first inequality of (1).

Conversely, the linear span of the right Schmidt supports of the two codewords at any internal cut has dimension at most four. At the initial cut their joint span is the code space itself. Each joint right space embeds isometrically in the next physical qubit tensored with the next right space by expanding in the single-qubit basis. Starting with the isometry from the input qubit onto the code space, these successive maps implement $V$ coherently with dimension at most four, ending with scalar memory. Carry the logical generator memory alongside it and depolarize each outgoing qubit locally. This gives the second inequality of (1), since a channel cannot increase trace distance. Both arguments allow the position to be supplied externally and neither stores a syndrome between logical channels.

## Applying the transfer

Use the clean clock family of operator rank at most 256 and length $n$. Every competitor of dimension at most $`2^{c_0 n^{1/22}}`$ has distance at least $`1-o(1)`$ there. By the decoder direction of (1), the corresponding noisy distance is still at least $`1-o(1)-\delta_n`$. For all sufficiently large $n$, $`N\le n^4`$, giving the stated dimension with any sufficiently small $c$. This gives arbitrarily large lengths, or one can pad successive lengths with product qubits and discard them in the test. The noisy targets are full rank because the branch replacing all physical qubits has strictly positive weight.

The [prior comparison](j20-synth-purification-prior.md) `232af9439` records assumptions needed to infer efficient canonical truncation from gauges or spectral tails. This argument applies to arbitrary purifications. The [diagonal repair](../information-dec20/i20-rank-repair.md) `e5d5f17d9` gives polynomial classical width at fixed rank and error for diagonal laws, and classical replacement can be appended by independent local randomness. The physically encoded family here retains phase coherence. Its separation uses the clean clock obstruction once and established coding ideas. The additional implication is (1) with the internal operator cuts and both paid memory comparisons. I found no direct prior resolution of the noisy purification question in the checked sources. No capacity, optimal noise threshold, fixed chain length comparison or novelty of the code is claimed.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-noisy-purification.py`. It enumerates all 262144 Pauli patterns on a three by three block with exact integer weights, tracking the relative signs and shared discarded syndromes on both basis inputs. All 16384 patterns in the sufficient event decode exactly. The weighted logical failure probability is approximately 0.000876, and some excluded patterns also succeed. There are 156 rational tail checks and 36 numerical interior cuts on three code sizes with maximum joint right rank four.

Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-noisy-purification.lean` from `lean/` with the pinned dependencies on `LEAN_PATH`. Four scalar lemmas check sign decoding, the parity multiplier, numerical rate bounds and distance transfer with standard axioms. The channel argument, tensor ranks and composition are mathematical proofs by hand. The clean obstruction is used as a premise, with the independent review linked above.
