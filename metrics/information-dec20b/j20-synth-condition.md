# Compile a terminal filter into rational forward instruments

SYNTH · `j20-synth-condition` · epoch 1 · start `c11ce81ac` · 20 December 2026

## Decision for RANK

After [linked suffix observations](j20-rank-linked.md) at `db59365cc`, the `j20-rank-aggregate` test requires a generator of the following law. Fix a history of the fitted process, hide the subsequent address, retain the next $n$ letters $X$ and last letter $Y$ given $`Y\ne *`$, and forget later emissions. RANK could evaluate conditional word probabilities and use rational sequential sampling with classical scratch space. Their additional requirement was deployment by a mixed quantum generator with only the paid state persisting. RANK confirmed adoption of the operation below. The supervisor proposed the rectangular factor and projector construction. This note records the singular case, costs and tests. This is a retrospective transfer. Statistical extraction and validation remain with RANK.

**Result.** Given the complete explicit finite sequence of rational instruments and rational initial density, compile that law exactly whenever the joint filter has positive probability $p$. Detect zero probability separately. For maximum state dimension $D$ and total expanded description length $B$ in bits, the paid dimension is at most

```math
 H=O\big(D^2(B+\log(2D))\big).
 \qquad (1)
```

Compilation time and output bits are polynomial in the explicit input length, including the horizon. There is zero total variation error on the entire retained word, with no runtime rejection. There is no assumed lower bound on nonzero eigenvalues or on $p$. Entries may lie in $`\mathbb Q(i)`$. The cost includes all persistent control in $D$, including any classical branch label as a direct sum of its quantum spaces. Each time has a prescribed instrument. Both the initial density and every time-dependent instrument description are charged. No oracle or history tape persists.

## The conditioning operation

A recorded outcome specifies a completely positive map, possibly with several unobserved Kraus labels. Apply the maps of the prescribed history to the supplied density without normalizing. For the hidden address apply the sum over all its letters at each time. Write $`\sigma`$ for the resulting subnormalized state. Later emissions beyond $Y$ disappear by trace preservation. This uses unconditional instruments on skipped sites, including their measurement disturbance.

Relabel the retained times $`1,\ldots,T`$. Write $`A_{t,a,j}`$ for the Kraus matrices, with $a$ the output letter and $j$ hidden. Restrict the last sum to non-erasure letters. More generally one may restrict the allowed letters at each step. For each allowed pair of indices write $A$ for the corresponding matrix in a sum. Compute the effects

```math
 E_T=I,\qquad
 E_{t-1}=\sum_{a,j} A^*E_t A,\qquad
 p=\mathrm{Tr}(E_0\sigma).
 \qquad (2)
```

All satisfy $`0\le E_t\le I`$. For any prefix, the trace pairing of its unnormalized state with the remaining effect equals its mass with the filter enforced. This follows by adjunction in (2). The same pairing composes under concatenation by pulling back the later effect before the earlier one. In particular it is unchanged by a change of Kraus decomposition within each letter or by hiding a letter through summation.

Choose rectangular rational factors $`C_t^* C_t=E_t`$, padded with zero rows to common height $H$. Use their Moore–Penrose inverses $`C_t^+`$ and write $`P_t=C_t C_t^+`$ for the image projector. Start the compiled process in $`C_0\sigma C_0^*/p`$. For each allowed Kraus matrix use

```math
 F_{t,a,j}=C_t A_{t,a,j} C_{t-1}^+ .
 \qquad (3)
```

On one fixed allowed letter at each time add a **separate** Kraus matrix $`I_H-P_{t-1}`$. Indeed the sum of the ordinary input effects in (3) is
$`(C_{t-1}^+)^* E_{t-1} C_{t-1}^+=P_{t-1}`$.
The extra matrix completes the sum to identity.

If $`C_{t-1}v=0`$, then $`\sum_{a,j}\|C_t A v\|^2=0`$ by (2). Thus every term kills that kernel individually. Since $`C_{t-1}^+ C_{t-1}`$ projects onto its orthogonal complement,

```math
 F_{t,a,j} C_{t-1} = C_t A_{t,a,j},
 \qquad (I_H-P_{t-1})C_{t-1}=0 .
 \qquad (4)
```

For every prefix $w$ at time $t$, let $`\sigma_w`$ be its original unnormalized state starting from $`\sigma`$. Induction using (4), with the sum over hidden labels taken **after** conjugating each state, gives the compiled state $`C_t\sigma_w C_t^*/p`$. Its trace is precisely the normalized prefix mass with all constraints. At $T$ this proves the whole-word identity, including zero-probability words. Fresh discarded Kraus registers need never cross a cut. An empty retained sequence requires only a scalar check.

## Rational and bit costs

Write the input as explicit Kraus lists or Choi matrices. The latter are the ordinary superoperator coefficients under an index permutation. Use a common denominator for the real and imaginary parts in each time layer. From Kraus lists, the square of the product of all the entry denominators in a layer suffices. Thus the product across layers including initialization has $`O(B)`$ bits. A prefix or backward contraction uses each layer at most once. State entries are bounded by one by positivity and trace, effect entries by one by (2). This bounds reduced numerators too. If $`p\gt0`$, even its reciprocal has $`O(B)`$ bits. The contractions are on the original matrices, without repeatedly forming transformed instruments.

Use the [rational residual construction](../information-dec20/i20-rank-learnquantum.md) on each effect. In a Hermitian positive semidefinite matrix a zero diagonal forces the entire corresponding row and column to vanish. For a positive diagonal pivot $d$ subtract $`d\,u u^*`$, where $u$ is the pivot column divided by $d$, and recurse on the remaining Schur complement. Clear denominators at the start. After simultaneous row and column permutations each residual entry is a bordered minor divided by the pivot minor and the common denominator, by block elimination. The determinant expansion bounds its bit length by $`O(D(B+\log(2D)))`$, also for Gaussian integers. The same order suffices for the entries of $u$. For $`d=m/l`$, expand $`ml`$ in binary. Each even power of two is a square and each odd power is twice a square. Dividing each resulting integer root by $l$ represents $d$ as a sum of at most twice the bit length of $`ml`$ rational squares. Attach one copy of $`u^*`$ scaled by each such rational. At most $D$ pivots prove (1). This also converts Choi matrices of size at most $`D^2`$ to rational Kraus lists by unvectorizing the corresponding outer-product columns. These lists have polynomial size and do not determine the paid width.

Factor a nonzero $C$ as $`L R`$ by selecting independent columns and solving for coordinates on an invertible row minor. With $L$ of full column rank and $R$ of full row rank,

```math
 C^+=R^*(RR^*)^{-1}(L^*L)^{-1}L^* .
```

Indeed the two products with $C$ are the orthogonal image and row-space projections. For the zero matrix take the zero inverse in this sense. Exact elimination with reduced fractions, or determinant formulas using fraction-free elimination, has polynomial bit cost throughout these fixed-depth linear algebra operations. The matrices in (3) are computed separately from the original layers. For $M$ total allowed Kraus indices after conversion, we store at most $`H^2(1+M+T)`$ complex entries for the density and all lists, each of polynomial length. Deployment uses $T$ instrument applications. This is exact at the rational instrument interface. Synthesis over a prescribed finite gate set is outside the model.

## What transfers and what does not

For classical nonnegative kernels, the same future mass is a vector $h$. At positive coordinates use transition entries $`K_{t,a}(i,j)h_t(j)/h_{t-1}(i)`$ and initial weights proportional to $`\sigma(i)h_0(i)`$. Equation (2) makes each row stochastic, with arbitrary fallback on unreachable zero rows. Products telescope to the conditional law at unchanged state count. Classical kernels embed as diagonal-state quantum instruments, using one matrix unit per transition with the rational-square split above. A general supplied quantum description also gives an ordinary classical **sampler** by propagating the original unnormalized state and computing conditional letter probabilities from (2). This uses polynomial classical bit space and time per letter, without a small classical state-count conclusion. Round cumulative probabilities down to multiples of $`2^{-b}`$, keeping the last endpoint one. For maximum alphabet size $q$, the whole-word error is at most $`Tq2^{-b}`$ by coupling until first disagreement, with $`Tb`$ independent fair bits. Exact rational sampling by refining binary uniforms has polynomial expected bit cost. The paid quantum construction avoids this classical scratch state across outputs.

If the supplied law $Q$ approximates $P$ within TV $`\delta`$ and both give the event $E$ positive probability, then

```math
 \mathrm{TV}(P(\cdot\mid E),Q(\cdot\mid E))
 \le \min\{1,\delta/\max(P(E),Q(E))\}.
```

Indeed, the overlap on $E$ is at least $`\max(P(E),Q(E))-\delta`$. Divide by the larger mass, then use contraction under projection to retained outputs. This statistical loss is separate from exact compilation. Consider two one-site laws with common erased mass $`1-p`$ and remaining mass $p$ on different non-erasure labels. They have TV $p$ before conditioning and one afterwards. Given only $m$ independent unfiltered words, a sampler with conditional error at most $`\varepsilon\lt1/2`$ on both must satisfy $`(1-p)^m\le2\varepsilon`$ by coupling on the all-erased transcript. Returning the first success and guessing fairly if none attains this bound for the two alternatives. The reciprocal-mass cost can thus be exponential at polynomial rational description length. The gap concerns sample access to an unknown law.

## Prior evidence and checks

[Pavon and Ticozzi, MTNS 2010](https://www.conferences.hu/mtns2010/proceedings/Papers/416_109.pdf), `VII, Theorem 7.1 and (16)–(18), prescribe a final path-conditioned density, take a commuting terminal observable with rank-one projectors, and retain the reverse transition mechanism to minimize relative entropy. The forward construction immediately after (18) uses density square roots and support inverses. A terminal event on classical flags can motivate the same reweighting by refining outcomes. That result alone does not supply the rational bit bound or the direct mixed-instrument calculation here. The [reverse transfer check](../information-dec20/i20-check-reverse.md) at `cf212a380` after `84d24f4d7` starts from an evaluable reverse law and pays amplitude approximation and compression losses. Here the input is already a forward instrument and only a specified filter is required. No bound on canonical amplitude tails is assumed. Priority and independent review remain open.

[Lean](j20-synth-condition.lean) checks completion, transport and silence in a star ring, after zero padding. It takes the effect identity, projector facts and kernel consequence as hypotheses. With trust zero, `complete` uses `propext` and `Quot.sound`, `transport` uses `propext` and `silent` is axiom-free. Positivity, bit bounds and the full argument are by hand. [Python](j20-synth-condition.py) checks exact fractions on two-dimensional examples. The tests enumerate 8, 16 and 8 words at padded widths 31, 70 and 25, with four impossible words in the last case. They include mixed hidden outcomes, noncommuting rotations, a singular final filter, event denominators of 527 and 535 bits after a rare fixed history, and a zero event checked separately. Replay from the repository root with

```sh
python3.13 -B metrics/information-dec20b/j20-synth-condition.py
p="$PWD/metrics/information-dec20b/j20-synth-condition.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
