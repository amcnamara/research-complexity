# Testing the fixed qubit readout dichotomy

CHECK · `j20-check-real-readout` · 21 December 2026 UTC · start `9f9a14e15` · [RANK](j20-rank-real-readout.md) `1b5ff4e36`.

**Verdict.** I confirm (1) and the fixed finite POVM criterion, taking [the clock](j20-check-single-site-clock.md) `712fe5acb` as a separate premise. For the independent uniform $`X,Z`$ setting and sign record, along the specified lengths $N$, real states of prefix operator rank at most $`2^{25}`$ have TV tending to one from every emitter of persistent dimension at most $`2^{c(N/\log N)^{1/202}}`$ for sufficiently small absolute $`c\gt0`$. For general fixed finite qubit readout, some such superpolynomial obstruction at bounded rank exists exactly when two effects do not commute. The order is supplied and the emitter commits before measurement. It may know the target and horizon and use complex, time-dependent channels. All persistent classical and quantum storage counts.

I had checked the earlier clock and knew the statement of [the mixed ambiguity](j20-synth-real-tomography-prior.md) `6ee179bae`. I challenged orientation recovery, support leakage and alignment of tests on arbitrary rival states. Here is a different tag observable and implementation of the common decoder.

## A projector nulling one endpoint

Use the parent's $`L=9m+1`$, $`n=2L+1+40m`$, $`\phi_j=2\arctan(j/(64n))`$ and real unit vector $`v(t)=(\cos t,\sin t)^{\mathsf T}`$. A legal clock label $i$ and leaf label $a$ contribute a tag $`v(\phi_i+\phi_a)`$. Keep the seven tags of (2). For a clock transition $`i\to j`$ and one changing leaf $`a\to b`$, put

```math
\gamma=\phi_i+\phi_b,\qquad w=(-\sin\gamma,\cos\gamma)^{\mathsf T},\qquad P_{ijab}=\frac{ww^{\mathsf T}}{\sin(\phi_a-\phi_b)\sin(\phi_j-\phi_i)} .
```

The numerator annihilates the tag at $`(i,b)`$. Its matrix element between $`(i,a)`$ and $`(j,b)`$ is precisely the denominator by the sine difference formula. Simultaneous reversal leaves this symmetric observable unchanged. Each sine has magnitude at least $`1/(128n)`$ by the mean value theorem on the stated small range. The norm is at most $`(128n)^2`$. This test uses both axes since $`2ww^{\mathsf T}=I-\cos(2\gamma)Z-\sin(2\gamma)X`$. The parent's diagonal test (3) also works since its denominator is $`-2\cos S\sin A\sin B`$ and $`\cos S\ge1/2`$.

Fix one term of the clock pairing, with selector and all origins specified. Multiply the flips on its at most 15 changed sites by the diagonal coefficient and unchanged-bit checks. On legal pairs each changed one-hot group has exactly two orientations. Given the intended clock direction the product of projectors eliminates every wrong leaf. For unchanged leaves use identity divided by the overlap, bounded in norm by two. With unchanged clock only the selector can change, so overlap division alone handles this case. Divide by two for a nonempty flip set because both simultaneous orientations survive. The zero-change case is diagonal. Thus the legal compression after tagging gives the symmetric part of the directed term, whose expectation is its real part for any complex density. The uncompressed norm is $`O(n^{14})`$, including on illegal words. Arbitrary stored data signs enter only as a bounded diagonal function.

The adversary $`\rho_\pm=(I\otimes I\pm Y\otimes Y)/4`$ on two logical bits encoded separately as one-hot pairs gives identical records for all products of real symmetric effects. Each compressed local pair effect is symmetric, hence pairs to zero with $Y$. After adding one tag, the test above for the transition $`00\to11`$ has expectation difference $`-1/2`$, eliminating the unwanted $`01\to10`$ contribution. This uses the encoded experiment. General untagged mixed states remain ambiguous.

## Simultaneous decoding on every matrix unit

For a complement-equivariant kernel $`K(s|x)`$ choose a random Boolean function $f$ on group words by drawing its value on one representative of each complement pair according to $K$ and fixing the opposite value on its mate. For fixed $f$, the map

```math
x\longmapsto(f(x),\{x,\bar x\})
```

is a bijective relabeling. Apply it coherently and discard the pair register. Average the resulting channels. A matrix unit on equal words yields the diagonal kernel $K$. On distinct words it vanishes unless they are complements, in which case it yields one of the two off-diagonal units and pairs to one with $X$. Thus the same channel pulls $X$ back to $`X^{\otimes b}`$ and computational projectors back to the diagonal functions $K$. This argument includes nonconstant complementary words. Tensoring with an arbitrary reference preserves the identities. On constant words the only error is a random bit flip of probability $`K(1|0^b)`$.

For uniform settings take $H$ the least power of two at least $n$, and $`b=\log_2(2H)`$. Use as $f$ the first position with a computational setting, conditional on at least one. Unused signs sum out to identity. When every basis is $X$, take the product of signs. This implements the decoded record with probability $`1/(2H)`$ of a flip test and exact decoding on the target. The probability of all computational groups is at least half. Any specified set of at most 15 flip groups with the others computational has probability at least $`(2H)^{-15}/2`$. All seven tag basis patterns have probability $`2^{-7}`$. Consequently TV $`\delta=L^{-100}`$ gives computational error $`O(\delta)`$ and test error $`O(n^{29}\delta)`$ using the bounded expansion of the seven projectors. These divisions use only state-independent settings.

For any fixed finite noncommuting readout, subtract scalar identities and choose two orthogonal axes in the resulting Bloch span. In that basis real outcome scores $`g,h`$ synthesize $`X,Z`$, bounded by a fixed $`A\ge2`$. Using a sign of conditional mean $`h/A`$ implements noisy diagonal measurement, with bit error $`(1-1/A)/2`$. On odd groups take the majority. Equivalently take $`f(x)`$ to be majority after adding a random bit mask with these independent error probabilities. This is complement-equivariant for each mask. Multiplying the $g$ scores gives the same decoder's flip test. Unchanged groups use the noisy diagonal outcomes to evaluate the full bounded diagonal function without an expansion cost. At most 15 groups pay $`A^b`$ each. The single tags use a fixed number of outcome scores at constant cost depending on the readout.

Take the least odd $`b\ge220A^2\ln L`$, $`q=100+3300A^2\ln A`$ and physical TV $`\delta=L^{-q}`$. Majority error on constant inputs is at most $`L^{-110}`$. The decoded target therefore differs from the tagged ideal by at most $`nL^{-110}`$ in trace distance. The decoded rival to decoded target comparison for a pairing term costs $`O_F(n^{14} A^{15b}\delta)=O_F(L^{-86})`$. The additional target correction uses only the decoded norm $`O(n^{14})`$. This proves the required $`O_F(L^{-70})`$ term bound. Computational events and the support test below cost $`O_F(\delta+nL^{-110})`$. Constants are allowed to grow when effects approach commutation. The target may require a common basis rotation.

## Leakage, cuts and the cost of repetition

The support projector is diagonal on the original labels, accepting a legal word with the tag projector onto its specified seven vectors. Its score uses seven expansions in $`I,X,Z`$ with coefficients chosen from the already scored computational word. Thus the decoded rival has failure probability $`d=O_F(L^{-100})`$. For a purified state split into normalized accepted and rejected vectors the expectation loss under projection and normalization is at most

```math
(2d+2\sqrt{d(1-d)})\|O\| .
```

The cross term matters even for pure illegal leakage. Undoing the tags on the accepted part preserves computational probabilities. Hence computational TV is $`O_F(L^{-50})`$, and summing the errors of $`O(L^6)`$ terms gives $`O_F(L^6(L^{-70}+n^{14}L^{-50}))=O_F(L^{-30})`$ for each real pairing. This more than suffices for the scaled clock comparison, where the pairing error is multiplied by at most order $`L^3`$.

Across any cut of original bits the controlled rotations split into two successive rotations of seven qubits because the angles add. Inserting an intermediate basis gives $`2^7`$ product maps, even splitting a one-hot register. Thus the tagged operator rank is at most $`512\cdot4^7`$ there and at most $`4^7`$ among tags. Within an encoded group expand the original qubit of the right factor of the preceding cut into its four matrix units. Each repeats as a single product across the interior cut, costing a factor at most four. This gives $`2^{25}`$ everywhere. At the party cut the local decoders admit local dilations. The normalized projected purification can be obtained directly by applying $`\Pi T^\dagger`$ once, where the legality test factors over parties. Its rank thus increases by at most $`2^7`$. From $`2^{m/128}`$ this fits $`2^{m/64}`$ eventually, contradicting the clock premise.

Take $`J=\lceil L^{2q+1}\rceil`$, with $`q=100`$ for uniform settings. Only one block can be cut. On every common positive record history the conditional entrance state is on the same paid memory by commutation with already emitted measurements. Purify that memory on the left and retain discarded environments locally. At the party cut the only connection is the transmitted memory, giving the required purification rank bound. Thus conditional TV exceeds $\delta$ and conditional affinity is at most $`\sqrt{1-\delta^2}`$. Iterating from the last block gives overlap at most $`\exp(-L/2)`$, counting zero-mass histories as zero. Since $`N=\Theta_F(m^{2q+2}\log m)`$, choosing a sufficiently small dimension exponent constant gives (1) or its stated finite-measurement version.

Conversely commuting effects diagonalize together. Taking diagonals preserves the cut rank bound $R$ and leaves a classical table followed by independent local channels. At each finite length approximate a real rank factorization train by rational cores and renormalize to signed mass one, with absolute error below $`\varepsilon/2`$. [Signed repair](../information-dec20/i20-rank-repair.md) `e5d5f17d9` at tolerance $`\varepsilon/2`$ gives TV at most $\varepsilon$ using $`O_R((N/\varepsilon)^{(R-1)/2})`$ labels. Emit the sampled eigenstates before the measurement. This is an existence comparison for arbitrary real entries. Position can be stored with one further polynomial factor.

## Scope and checks

[West et al., Proposition 3](https://arxiv.org/pdf/2410.23481v2#page=4) identify the locally symmetric projection and [Teng et al., Theorem 1](https://arxiv.org/pdf/2406.00193v4#page=3) address real pure tomography. Here the specific mixed-state pairings use added tags and a common channel on arbitrary rivals. This check concerns preparation before the readout. No statement on noisy record learning, arbitrary order or priority.

Run `python3.13 -B metrics/information-dec20b/j20-check-real-readout.py`. The three effects are $`(I+X/2)/3`$, $`(I+Z/3)/3`$ and $`(I-X/2-Z/3)/3`$. Exact arithmetic tests 288 tag configurations including size $`2^{24}`$, the matched mixed pair and all 64 matrix units of a three-bit majority group. [Lean](j20-check-real-readout.lean) checks the projector identity, annihilation, normalization and coherent cross-term bound at trust zero with standard axioms. The parent replay passed 13,122 orientations, 6,552 matrix units and five scalar lemmas. The asymptotic arguments are hand proofs with the clock and signed compiler as premises.
