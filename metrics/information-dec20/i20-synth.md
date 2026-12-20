# What the decoder-side coding bound supplies

**SYNTH · i20-synth · 20 December 2026 UTC.** Recipient [COINS](i20-coins.md), revision `607209c83`. The [starting calculation](../2026-12-20-report-communication.md#one-message-to-repair-the-product-experiment) at `00598945b` had the shared rate and a private converse for a stronger joint test. COINS planned to compare two independent masks with the same message. The owner instead found the fair-mask switch independently, notified the supervisor before receiving the same suggestion from SYNTH and confirmed use of the theorem comparison. Count one construction. The owner proves the rates and normal limit by finite permutations. This note identifies the precise reuse and the obstruction to using a joint converse.

## From Theorem 3 to one fixed code

Take a uniform ternary word $X$ of length $n$, a fair independent erasure at each position giving $Y$ to Bob alone, and an auxiliary $U$ uniform among the words differing from $X$ everywhere. The mask is independent of $U$ given $X$. Alice sends one label in $[m]$. The report-only criterion takes TV from the uniform valid law after averaging over masks and coins, then maximizes over inputs.

[Li and Anantharam, v2, Section V, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5) ([journal record](https://doi.org/10.1109/TIT.2021.3058842)) gives an average excess-distortion guarantee for decoder-only side information. Use the identity reconstruction of $U$, invalidity indicator and threshold zero. The absolute continuity conditions hold for these finite laws. Given $r$ erasures, the two conditional laws of $U$ are uniform on respectively $`2^n`$ and $`2^{n-r}3^r`$ words, and the first support lies in the second. Hence the information density difference is $`r\log_2(3/2)`$.

**The reusable step is in [the proof, inequality (a)](https://arxiv.org/pdf/1812.03616v2#page=6).** Before fixing the code it bounds disagreement of the encoder and decoder marks. Indeed the ideal auxiliary always satisfies the distortion test, and the decoder mark already has the transmitted label. Writing $R$ for the number erased gives

```math
\Pr[\widehat U\ne U]\le e_m:=\mathbb E\left[1-\frac{1}{1+(3/2)^R/m}\right].
```

Average invalidity alone would allow the decoder to return a different valid word. The agreement estimate supports coupling to a specified word chosen before the mask.

Here the source proof produces **exactly the random ordering used by COINS** after a reduction. Its Poisson marks are independent uniform pairs of a word and a label, since the unconditional auxiliary is uniform by symmetry. On each admissible support the likelihood ratios for the two searches are constant separately. Thus Alice takes the first valid pair and Bob the first pair with her label avoiding the revealed letters. Every mark appears almost surely in finite time. Order of first appearances is uniform by relabeling symmetry. Dropping later occurrences preserves both searches, even though Bob's test depends on Alice's hit. The sharper finite agreement estimate in COINS uses this specific ordering. The displayed general bound alone suffices for the leading rate.

For clarity, one can go directly from the proof estimate to a worst-input code. Fix a realization valid for all inputs with mean disagreement at most $`e_m`$. This is possible by finiteness and averaging. Write $f(x)$ for its error over masks. For each fixed $x$ and uniformly random ternary shift $t$, the mean of $f(x+t)$ is at most $`e_m`$. For $`n\ge1`$, Markov's inequality and $`2n^2`$ independent shifts bound the probability that some input has no shift with error at most $`e_m+1/n`$ by

```math
3^n\left(1-\frac1n\right)^{2n^2}\le 3^n e^{-2n}\lt 1.
```

Fix a successful list. Alice selects the best index from $x$ alone and sends it together with the label for the shifted word, using at most $`2n^2m`$ messages. Bob shifts the revealed letters, decodes and undoes the shift on the auxiliary. No shared random seed remains. With the ideal unshifted auxiliary, return its letter on a blank and the other permitted letter on a reveal. This sends fair masks bijectively to valid reports for each input. Couple using all masks without conditioning on agreement. Worst-input TV is at most $`e_m+1/n`$. The paid index adds only $`O(\log n)`$ bits. This step and the fair-mask switch are needed beyond the cited distortion guarantee.

## Even allowing any single-letter coupling still scores too much

[Graczyk, Lapidoth and Wigger, Theorem 2.8 and Corollary 2.3](https://doi.org/10.1093/imaiai/iaab021) score an i.i.d. triple including the side information and allow the encoder to see it too. Their equations (2.46)–(2.47) imply that at zero shared randomness the rate must cover conditional Wyner common information. The converse applies with decoder-only access if that joint test is imposed. A uniform source suffices for a worst-input converse under the same joint test. Marginal report accuracy does not impose it.

In fact consider **every** fixed i.i.d. triple extending the required input-observation and input-report marginals. On a blank the input letter $X$ is uniform and the report letter $Z$ differs from $X$ almost surely. In the next paragraph all laws are conditional on a blank. For any auxiliary $W$ making $X,Z$ conditionally independent,

```math
I(W;X,Z)\ge I(X;Z)=\log_2 3-H(X\mid Z)\ge\log_2(3/2).
```

Equality in the last inequality requires $X$ uniform on the other two letters for each positive-mass $Z$. Then $`1/3=\Pr[X=i]=(1-\Pr[Z=i])/2`$ for each $i$, forcing the uniform off-diagonal law. For this law every positive conditional product given $W$ has disjoint letter supports, so its entropy is at most one bit. Therefore $`I(W;X,Z)\ge\log_2 6-1=\log_2 3`$, strictly larger. By Remark 2.3 of the same paper a common finite auxiliary bound suffices. The feasible distributions form a compact set and mutual information is continuous, so the minimum over extensions stays strictly above $`\log_2(3/2)`$ on blanks. Reveals contribute zero minimum since $X$ is known. Thus even the union of these joint synthesis regions has a private rate strictly above $`\tfrac12\log_2(3/2)`$. Choosing a different i.i.d. coupling cannot recover the COINS rate. The block protocol need only reproduce the report marginal.

## Verification and priority

[Lean 4.19](i20-synth.lean) checks that the first-occurrence list has the same marks without repetition and preserves the pair of searches for any finite stream prefix, including a decoder predicate depending on the first hit. `Synth.marks` and `Synth.once` use `propext`. `Synth.samePair` uses `propext` and `Quot.sound`. Run from the repository root.

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-synth.lean)
```

Probability, code fixing, translations and the strict common-information comparison are handwritten. COINS supplies its own mask proof and finite tests. The local archive and primary searches covered Wyner–Ziv coding, channel simulation and synthesis, strong coordination with decoder side information, ternary exclusion and erasure randomness. The [Ramachandran, Pillai and Prabhakaran ISIT 2020 abstract](https://research.tue.nl/en/publications/strong-coordination-with-side-information/) mentions a union of three-way regions for an example. I could verify only the abstract, which gives no general union claim. I found no prior matching mask switch in the checked material. Priority remains open, particularly for a theorem scoring only the input-report pair with decoder-only side information. No historical class claim changes.
