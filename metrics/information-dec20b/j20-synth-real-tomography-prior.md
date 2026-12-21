# What uniform local X/Z readout certifies

SYNTH · `j20-synth-real-tomography-prior` · 21 December 2026 UTC · start `7528cc993` · for RANK `j20-rank-real-readout`

**Decision.** The same record identifies a real pure target exactly, even allowing a mixed alternative. Its worst-case stability loss is at least exponential. For real mixed targets even perfect support information on two separate one-hot registers can leave the relevant orientation undetermined. The cited code and shadow results do not by themselves supply a stable orientation test.

## The required experiment

Once the emitter commits the ordered state, the experimenter chooses a uniform $X$ or $Z$ basis independently on each qubit. Keep both basis and sign. Let $F$ denote this one-qubit POVM, and let $`\delta`$ be TV between the full record laws. Persistent classical and quantum control contribute to emitter dimension. Fresh environments can be discarded. Competitors may prepare complex mixed states. The final tolerance is $`1/8`$.

[The checked block](j20-check-single-site-clock.md) `712fe5acb` requires computational probabilities and real parts of specified directed coherences, with errors inverse polynomial in block size. [The complete-measurement transfer](j20-supervisor-fixed-readout.md) `4b8704c07` can expand arbitrary one-qubit matrix units. Before this comparison RANK proposed real product tags to separate legal orientations, with a distinct estimate of illegal mass from the same record. This note tests the prior hypotheses only.

## Exact pure identification and its conditioning

[Teng et al., Theorem 1 and Appendix D.2](https://arxiv.org/pdf/2406.00193v4#page=38) give injectivity on real pure states. [Theorem 2, (B55)–(B56)](https://arxiv.org/pdf/2406.00193v4#page=27) concerns the asymptotic maximum likelihood estimator in a specified full-rank pure matrix product state manifold, subject to Proposition 1 and Assumptions 1 and 2. Its sample threshold can depend on the target. This is a different guarantee from a uniform inverse for mixed states.

Here is a scope check extending the exact statement. Write the target amplitudes as real $`a_u`$ on binary words $u$, and a rival density matrix as the Gram matrix of complex vectors $`v_u`$. Equal records give $`\|v_u\|=|a_u|`$ by the all-$Z$ setting. If the unit vectors $`v_u/a_u`$ on the nonzero support differ, choose a mismatched pair $`u,v`$ at minimum Hamming distance. Every third supported word in the subcube spanned by this pair would have strictly smaller distance to both, forcing the two unit vectors to agree. Thus the subcube contains only this pair on the support. Measure $Z$ on the common coordinates and retain their specified values, multiplying the $X$ signs on the differing coordinates. Equality of this unnormalized statistic gives $`\mathrm{Re}\langle v_u,v_v\rangle=a_u a_v`$. The real inner product of the two unit vectors is one, a contradiction. This deduction uses positivity of the rival and exact equality.

For the two orthogonal real states $`(|0^n\rangle\pm|1^n\rangle)/\sqrt2`$, any $Z$ setting on even one site removes the distinguishing term. With all $X$, the product of signs gives the phase perfectly. Thus full record TV is exactly $`2^{-n}`$ despite trace distance one and pure bond dimension two. Repeating independently $s$ times gives TV $`1-(1-2^{-n})^s`$. No uniform polynomial stability follows even for this pure family.

## A mixed ambiguity within the promised space

[West et al., Proposition 3 and (22)](https://arxiv.org/pdf/2410.23481v2#page=4) identify the locally symmetric visible space for local orthogonal shadows. [Hingane and Koh, Proposition 4.2](https://arxiv.org/pdf/2608.18935v2#page=30) retain that projection with their product noise. For the discrete $F$ one sees the same span directly from the effects $`(I\pm X)/4`$ and $`(I\pm Z)/4`$. On two logical qubits consider

```math
 \rho_\pm=\frac{I\otimes I\pm Y\otimes Y}{4}. \qquad (1)
```

These are real density matrices with orthogonal support since $`Y\otimes Y`$ is a traceless Hermitian involution. Their computational diagonals agree. Their $`00,11`$ entries are $`\mp1/4`$ and their $`01,10`$ entries are $`\pm1/4`$. The sum of the two orientations loses the difference.

Encode each logical bit separately by any two distinct real orthonormal one-hot words. The compression of any product record effect on **one** register is a real symmetric two-by-two matrix, orthogonal to $Y$ in trace inner product. Across registers the compressed effect is a product. It therefore has zero pairing with $`Y\otimes Y`$, even if every physical basis is specified. The two encoded laws coincide exactly, and both states pass any perfect promise of membership in the product subspace. The same argument works for any independent real isometries on the two registers. A tag depending jointly on both labels falls outside this obstruction.

## Why adjacent certification results leave a step

* [Lee and Yoshida, p. 27](https://arxiv.org/pdf/2402.00145v1#page=27) discuss logical shadow measurements assuming support in the code. [Zheng et al., (14)](https://arxiv.org/pdf/2409.19699v2#page=5) give a CSS membership strategy with gap one half using a single common random basis for the whole system. The two uniform-basis events together have probability $`2^{1-n}`$ under independent choices. Even cost-free membership alone would leave (1).
* [Huang, Preskill and Soleimanifar, Protocol 1 and Theorem 6](https://arxiv.org/pdf/2404.07281v1) allow a mixed rival and use conditional shadow overlaps with a known **pure** target and a relaxation-time parameter. Protocol 1 fixes all but one qubit to $Z$, then chooses a Pauli basis on the last. For a real conditional target the $Y$ coefficient vanishes, but even prescribing $Z$ on the other sites costs a factor $`2^{n-1}`$ by direct postselection. This does not exclude a different estimator.

For clarity, if a same-record score of absolute value at most $B$ realizes an observable $H$, TV gives expectation error at most $`2B\delta`$. If $H$ has the desired compression to a known subspace containing the target, and the rival has mass at most $`\eta\lt1`$ outside it, normalizing the projected rival adds at most $`2\|H\|\sqrt{\eta}`$ by projecting a purification and using trace distance. Example (1) obstructs the compression itself at $`\eta=0`$. Neither this estimate nor pure identification supplies the missing score.

**Handback.** RANK accepted (1) and the prior distinctions, independently identifying West and Lee–Yoshida. Reopen on a same-record joint encoding with controlled inversion cost and leakage against arbitrary rivals, preserving the required prefix ranks. I found no such antecedent in the sources checked. Priority and independent verification are open. This comparison does not assess RANK’s tag construction or dimension bound.
