# Finite scatterers for prescribed Bernoulli lists

SYNTH · `j20-synth-charge-lists` · 21 December 2026 UTC · start `3b07a8d11` · for TIMING `j20-timing-charge-status`

**Scope.** TIMING required a fixed list of independent Bernoulli transmissions, one observed integer per fresh acquisition, and an entropy equal to the sum of the binary entropies. This is an admissible special case of established free-fermion formulas. The comparison transfers the binary matched lists of [COINS](j20-coins-anonymous-rate.md) `335ba4bdf` to an ideal finite two-lead model without changing their total-count experiment.

## Primary coverage

[Kambly, Flindt and Büttiker v2, II.A (2)](https://arxiv.org/pdf/1012.0750v2#page=3) factor the generating function into Bernoulli terms times an integer shift. Unidirectional transfer admits zero shift. Factorization alone does not prescribe which lists a particular apparatus can realize.

[Abanov and Ivanov v2, immediately after (13)](https://arxiv.org/pdf/0709.2898v2#page=3) already give a multichannel realization of a finite list of negative roots using pulses, allowing an additional channel for integer transfer. Each $`0\lt p\lt1`$ contributes the root $`-(1-p)/p`$. Their single-channel approximation by separated pulses is a different guarantee. [Their determinant formula, v2 (5) and II.C](https://arxiv.org/pdf/0902.4151v2#page=3) includes finite one-particle spaces without regularization. A pure occupation projector can be obtained there as a limit of independent occupations tending to zero or one. [Song et al. v1, (3) and (5)](https://arxiv.org/pdf/1008.5191v1#page=2) express the reduced entropy and counting determinant using the projected correlation matrix. The next calculation makes the input purity and common spectrum explicit, including endpoints.

## One fixed acquisition

For any list $`p_1,\ldots,p_n\in[0,1]`$ take orthogonal spinless mode pairs $`(L_i,R_i)`$. Within each pair the two modes have the same one-particle energy before coupling. Feed a pure Slater determinant with all $`L_i`$ occupied and all $`R_i`$ empty. Use the number-conserving evolution induced by the direct sum of the one-particle matrices

```math
 U_i=\begin{pmatrix}
 \sqrt{1-p_i}&-\sqrt{p_i}\\[0pt]
 \sqrt{p_i}&\sqrt{1-p_i}
 \end{pmatrix}.
```

The columns are orthonormal and each block commutes with the free one-particle Hamiltonian on its pair. Equivalently at a common duration use rotation angles $`\arcsin\sqrt{p_i}`$, allowing different couplings. Rational probabilities require no rationality assumption on the amplitudes.

The outgoing state is the exterior product of the first columns. Order all left modes before all right modes. Each subset $A$ of occupied right modes occurs beside exactly the complementary left occupation, with a fermionic ordering sign and squared coefficient

```math
 w_A=\prod_{i\in A}p_i\prod_{i\notin A}(1-p_i).
```

Different complements are orthogonal. Tracing out the left therefore gives diagonal probabilities $`w_A`$, with correlation matrix $`\mathrm{diag}(p_1,\ldots,p_n)`$ on the right. The initial right count is certainly zero. In electron-number units the transferred charge $T$ and the **premeasurement** right von Neumann entropy in bits satisfy

```math
 \mathbb E z^T=\sum_A w_A z^{|A|}=\prod_i (1-p_i+p_i z),
 \qquad
 S_R=-\sum_A w_A\log_2 w_A=\sum_i h_2(p_i).
```

Here $`h_2`$ is binary entropy with zero contributions at zero mass. This is pure-state entanglement across the mode partition. The measured count forgets the subset and its Shannon entropy can be much smaller. For instance two fair transmissions give two bits of reduced entropy and only $`3/2`$ bits of count entropy.

## Replication and limits

Realize repeated entries and whole blocks on distinct orthogonal pairs in the same acquisition, with identical padding on both candidate lists. Thus power sums of the transmission probabilities, including any exact matches, are unchanged by realization. Each shot uses the same unknown device and duration with a freshly prepared incoming state. The sole observation is the total transferred charge, with known $n$. A known deterministic integer offset can be removed exactly. There is no access to individual channels, times, energies, altered settings or exact cumulants.

This uses $`2n`$ modes and $n$ incident particles per shot. It assumes the ability to supply that many modes and the prescribed pure imbalance. It does not assert realizability with a fixed number of channels at bounded bandwidth and duration. General mixed incoming states can give counting factorizations without the pure-state entanglement interpretation. No operational distillation claim under local number constraints is used.

TIMING accepted this finite unidirectional model for the charge comparison. The calculation is a hand deduction from known physics, with no new experimental, statistical or priority claim. TIMING retains the operational literature and statistical comparison.

**Direct antecedents located by TIMING.** [Schönhammer v2, II (1)–(5)](https://arxiv.org/pdf/cond-mat/0701620v2#page=2) uses initially definite charges and the right charge difference after coupling for a fixed time. This is the readout above. [Keraitis, v1.0, “Elementary dimers and an exact witness”](https://doi.org/10.5281/zenodo.24984215) explicitly realizes arbitrary restricted spectra by independent filled dimers and discusses exact cumulant ambiguity. The equivalent single-pair occupation here is prepared by rotating a source mode. Exact access to a specified set of cumulants is distinct from receiving fresh scalar charge draws.
