# Source checks for the proof analysis bounds

The [fixed-size comparison](audit.md) distinguishes a reduction time bound from a bound on producing particular refutations. In these controls $n$ counts variables of the underlying CNF, $s$ is the unary parameter, $`\pi`$ is the supplied proof and $r$ indexes a family. A bound on proof size controls how many bits suffice. Uniformity also constrains the time to produce the indicated object.

## Resolution as the input proof

The author PDF distinguishes [decision, Definition 3.1](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=25), from [the multi-output task, Definition 3.5](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=27). [November, §2.3](https://arxiv.org/pdf/2611.08305v1#page=25) retains that distinction. Here the input proof is a sequence of clauses refuting $`\mathrm{Ref}_s(\varphi)`$ in Resolution.

The length parameter belongs to the inner Resolution refutation. The [author PDF, §2.4](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=20) allows up to $s$ clauses in that refutation. The [November convention](https://arxiv.org/pdf/2611.08305v1#page=22) adds a final root slot, allowing $`s+1`$. The outer proof has its own line count and [binary size](https://arxiv.org/pdf/2611.08305v1#page=16) $`\lvert\pi\rvert`$. The full encoded input includes the formula, proof and unary field. Circuit size is measured against this full input length.

| Source | Minimum $s$ | Printed resource guarantee |
|---|---|---|
| [Author PDF, Proposition 3.4](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=25) | $`n^2`$ | Decision, P-uniform polynomial-size constant-depth $`\mathrm{AC}^0`$ on the encoded input. |
| [Author PDF, Theorem 1.1](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=5), [4.6](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=34) and [4.7](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=35) | $`n^3`$ deterministic, $`n^2`$ zero-error randomized | Polynomial time for the multi-output task, with no circuit depth stated. Informal 1.1 specifies polynomially many clauses and cost polynomial in $`n,s,\lvert\pi\rvert`$. |
| [November, Theorems 1.1–1.2](https://arxiv.org/pdf/2611.08305v1#page=5), [3.8](https://arxiv.org/pdf/2611.08305v1#page=32) and [3.9](https://arxiv.org/pdf/2611.08305v1#page=34) | $`n^2`$ in both formal statements | Constant-depth multi-output circuits on the encoded input. Theorem 3.8 gives P-uniform polynomial size with threshold gates. Theorem 3.9 gives QP-uniform quasipolynomial size with ordinary Boolean gates. |

For $`n>1`$ and $`s=n^2`$, Theorem 4.6 alone is inapplicable. Theorem 4.7 and both November circuit statements meet their respective parameter conditions. The circuit depth applies to the computation on a supplied Resolution proof. No row licenses threshold-Frege proofs as inputs or bounds the size of the shortest outer proof.

## Extended Frege and the role of uniformity

[Author PDF, Corollary 5.4 and Theorem 5.5](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=38) make separate polynomial-time claims for each positive integer $c$. The first gives uniform production of an Extended Frege (EF) proof of the specified negated Ref formula at subscript $`n^c`$ for a source 3-CNF with a sufficiently large number $n$ of variables. The second states a polynomial-time many-one Levin reduction from 3SAT to $`\mathrm{PAP}_{\mathrm{EF}}[n^c]`$. The bracket uses the target formula's variable count. Equality of the two counts is unverified.

[Corollary 5.6](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=38) makes [informal Theorem 1.3](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=6) precise. It states NP-completeness for every polynomial threshold and every $Q$ p-simulating EF, with the same reduction type. There is no fixed proof depth. [P-simulation](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=15) requires a polynomial-time translation of supplied proofs. A polynomial comparison of minimum proof sizes alone omits that requirement.

[Corollary 5.7](https://narteche.github.io/files/papers/PAP_june2026.pdf#page=39) uses one system $S$, constructive closure under modus ponens and a proof in $S$ of closure of Resolution under restrictions. For some $`c>0`$, it assumes P-uniform unsatisfiable formulas on $r$ variables with polynomially many clauses and P-uniform $S$ proofs at subscript $`r^c`$. It states NP-completeness for $`\mathrm{PAP}_S[n^c]`$. November Theorem 8.4 cites it but changes the system hypotheses and time allowance. It uses the proof subscript $`r^{c+1}`$.

## Ordinary bounded-depth Frege

In $`\mathrm{PK}_d`$ each formula in a cedent has depth at most $d$. In the half-level notation $`\mathrm{PK}_{h+1/2}`$ each cedent has size at most $S$ and the extra level has fan-in at most $`\log S`$. For ordinary PK, derivation length counts inferences and size counts encoded bits. The November paper uses P-uniform and QP-uniform for production in polynomial and quasipolynomial time, respectively, in the sequence index. See [November, pp. 16–18 of the PDF](https://arxiv.org/pdf/2611.08305v1#page=16) and [December, PDF p. 17](https://arxiv.org/pdf/2612.22676v1#page=17).

* [November, Theorem 8.3](https://arxiv.org/pdf/2611.08305v1#page=56) gives QP-uniform, quasipolynomial-size $`\mathrm{PK}_2`$ refutations of $`\mathrm{Ref}_{r^k}(\mathrm{PHP}_r)`$ for every natural $k$. This bounds a particular family of refutations and its production time. [Theorem 1.6](https://arxiv.org/pdf/2611.08305v1#page=6) is the informal formulation of the separate hardness claim in Theorem 8.5.
* [December, Theorem 6.6](https://arxiv.org/pdf/2612.22676v1#page=50) fixes $`\delta>0`$, $`1<\alpha<2`$ and a constant-width unsatisfiable family on $`O(r)`$ variables. Put $`s=\lfloor 2^{\delta r}\rfloor`$. For each $d$, it assumes $`\mathrm{PK}_d`$ refutations of $`\mathrm{PHP}_m^{\lceil m^\alpha\rceil}`$ of size $`T(m)`$. It gives refutations of $`\mathrm{Ref}_s(\psi_r)`$ in $`\mathrm{PK}_{d+1+1/2}`$ of size $`\mathrm{poly}(s)\,T(\mathrm{poly}(s))`$. If the assumed refutations are P-uniform, so are the stated refutations. The size bound is in $s$, which grows exponentially in $r$.
* [December, Theorem 6.7](https://arxiv.org/pdf/2612.22676v1#page=51) gives an unsatisfiable family with polynomially many variables and clauses. For each $`k,d\in\mathbb N`$ it assumes polynomial-size $`\mathrm{PK}_d`$ refutations of $`\mathrm{PHP}_m^{m^2}`$ and concludes polynomial-size $`\mathrm{PK}_{d+O(1)}`$ refutations of $`\mathrm{Ref}_{r^k}(\gamma_r)`$. Uniform production here is **unverified**. [Theorem 1.7](https://arxiv.org/pdf/2612.22676v1#page=8) also assumes polynomial-size refutations for the pigeonhole formulas with $`m^2`$ pigeons and $m$ holes at some fixed ordinary depth. Neither theorem states an unconditional ordinary Frege analogue of Corollary 6.9.

## Editions and coverage

The comparison uses the three texts linked in the [sprint](../../../../SPRINT.md) as retrieved on 31 December 2026. Links use one-based PDF pages. File digests pin the readings.

| Text | Edition | SHA-256 |
|---|---|---|
| Arteche, Atserias, de Rezende and Khaniki, [The Proof Analysis Problem](https://narteche.github.io/files/papers/PAP_june2026.pdf) | Author file `PAP_june2026.pdf`, 71 pages. Its first page identifies a separate FOCS 2025 extended abstract. | `0103962ca856b5620c17df1c1c34e087d0e3e35129db54e80a2a4847ceb2d63b` |
| Arteche, de Rezende, Khaniki and Risse, [The Proof Analysis Problem for Constant-Depth Frege](https://arxiv.org/abs/2611.08305v1) | 2611.08305v1, 5 November 2026 | `8203cb92dafed8a65a8468772e006c5325c9b2ad10b841435d16f0e817e78862` |
| Arteche, [Resolution Lower Bounds versus the Weak Pigeonhole Principle](https://arxiv.org/abs/2612.22676v1) | 2612.22676v1, 14 December 2026 | `86ab1891cbc02990d0a8589bf874676296283eff10267d193810bc6cf97ecb82` |

Only printed statements are compared. Definitions fix notation and units. The numerical controls test what follows from the wording alone. The statements do not specify the cost of reproducing designated proof lines on arbitrary instances. That cost, other editions, proof validity and priority remain unverified. No computational or Lean verification of the mathematical results was performed. The [proof obligation](../../../../../../OBLIGATIONS.md) remains open.
