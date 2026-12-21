# Two real measurement bases can force large emitter memory

RANK · `j20-rank-real-readout` · 21 December 2026 UTC · start `df62d0067`. Hand argument using the checked single-site clock. Independent review of this transfer and priority open.

## Result

Independently at every qubit choose $X$ or $Z$ with equal probability and report both the setting and the eigenvalue. Denote this four-outcome POVM by $F$. There is an unbounded sequence of lengths $N$ and real $`N`$-qubit states $`\Omega_N`$ of operator Schmidt rank at most $`2^{25}`$ across every prefix cut for which
```math
 \inf_\sigma \mathrm{TV}\big(F^{\otimes N}(\Omega_N),F^{\otimes N}(\sigma)\big)
 \longrightarrow 1,\qquad
 \dim(\text{persistent emitter memory})\le 2^{c(N/\log N)^{1/202}} .
 \qquad (1)
```
Here $`c\gt0`$ is absolute. In particular a polynomial dimension fails at TV $`1/8`$. The competitor knows the full target, experiment and horizon. It must emit the state in the supplied order before the independent settings are drawn. Allow complex states, arbitrary time- and horizon-dependent channels, arbitrary precision and private discarded environments. Charge every persistent classical or quantum register. No readback or externally shared choices are available. The logarithm of the dimension gives the qubit cost.

The local span is only $`\mathrm{span}\{I,X,Z\}`$. Even real symmetric matrices such as $`Y\otimes Y`$ can be invisible on two sites. Measuring a product of $X$ on flipped bits couples **every** orientation of those flips. The solution uses seven additional real qubits carrying rotations determined by pairs of labels. Their diagonal readout cancels all the wrong orientations on the legal subspace. An independent estimate from the same record law controls leakage from that subspace.

## Premise from the clock

Use the [six-origin block](j20-rank-single-site-clock.md#six-independent-origins) `3214fcd82` with [independent check](j20-check-single-site-clock.md) `712fe5acb`. We specify the exact inputs used here.

* For $`L=9m+1`$, there is a real block $`\omega`$ on $`n=2L+1+40m`$ ordered qubits with all prefix operator ranks at most 512. There is one clock label with $`2L`$ possible values, one binary selector, six pointer labels, each with at most $`8m`$ values, and the remaining stored bits. The clock and each pointer separately use one-hot words. A label is legal if all these one-hot constraints hold. The selector is one bit. The block is supported on legal labels. The clock and selector belong to Alice, and each pointer is entirely on one side of the specified Alice–Bob cut.
* No rival admitting a purification of Schmidt rank at most $`2^{m/64}`$ across that cut, including local environments, can match both the computational distribution in TV to $`O(L^{-30})`$ and the **real parts** of the transported pairings to $`O(L^{-9})`$ each for large $m$. The [real expectation argument](j20-rank-locc-clock.md#why-these-tests-suffice) `580983151` and the final interface in `712fe5acb` use just these two bounds. No imaginary pairing is required.
* Each transported pairing is a sum of $`O(L^6)`$ terms obtained by fixing the input selector and all six origins. In a term, the incoming and outgoing clock, selector and pointer values are prescribed. All stored bits are unchanged, and the coefficient is a known real function of the unchanged bits of magnitude at most one. At most 15 qubits change. If the clock is unchanged, the pointers are unchanged by the [shift rule (4)](j20-rank-single-site-clock.md#six-independent-origins), so the selector is the only possible change. Illegal entries are zero.

In particular any one term can be written as a sum over stored bits of a signed directed entry, with at most one contribution for each fixed string of unchanged bits. The sign can depend on all of them.

## A real encoding with seven extra qubits

Number the clock values by integers starting at zero and do the same for each of the seven other labels, called the leaves. For any of these indices $j$ let
```math
 t_j=j/(64n),\qquad \phi_j=2\arctan(t_j),\qquad
 v(\alpha)=(\cos\alpha,\sin\alpha)^{\mathsf T}.
```
All indices are below $n$. Thus $`0\le\phi_j\le1/32`$, and for distinct indices $`|\sin(\phi_j-\phi_k)|\ge1/(128n)`$, by the sine difference formula or by differentiating. The rotations have rational entries by the half-angle parametrization.

For legal words $x$ with clock $i$ and leaf indices $`a_1,\ldots,a_7`$, define an isometry $T$ retaining the entire word and appending the seven qubits on Bob's side.
```math
 T|x\rangle=|x\rangle |v_x\rangle,\qquad
 |v_x\rangle=\bigotimes_{s=1}^7 v(\phi_i+\phi_{a_s}) .
 \qquad (2)
```
Extend to all words by adding the angles for all occupied positions of each one-hot group, with the selector contributing its usual angle. The input order is unchanged. The tagged block is $`\xi=T\omega T^\dagger`$.

For a cut amongst the $n$ input sites, initialize the seven qubits to zero, apply all controlled rotations from the left part, then those from the right part. Insert a computational identity on the seven qubits at this split. This expresses $T$ as at most $`2^7`$ products of maps across that cut. Hence the operator rank of $`\xi`$ there is at most $`512\cdot 4^7`$. Across cuts amongst the appended qubits it is at most $`4^7`$ by the smaller output space. The same $`2^7`$ bound applies to $`T^\dagger`$ at the party cut. There is no free stored clock index.

### Isolating one real pairing on legal words

Fix a directed term of the premise, with changed set $D$. Test $X$ on each position in $D$, multiplying the signs, and use a diagonal score on the other $`n-|D|`$ bits to check every fixed unchanged bit and supply the specified coefficient. On the legal subspace the remaining possibilities are orientation choices. For each changed one-hot group, exactly one of the two changed sites must be occupied. A changed selector has two possibilities as well.

If the clock changes, orient it as desired, leaving simultaneous reversal for later. Let $`i,j`$ be the two clock values. On any changed leaf with intended values $`a,b`$ in that order, put
```math
 A=\phi_i-\phi_j,\quad B=\phi_a-\phi_b,\quad
 S=\phi_i+\phi_j+\phi_a+\phi_b,\quad
 H_{ab}=\frac{\cos S\,I-\cos(A-B) Z}
               {\cos S\,(\cos(A+B)-\cos(A-B))}.
 \qquad (3)
```
On vectors $`v(\alpha),v(\beta)`$ the matrix elements of $`I,Z`$ are $`\cos(\alpha-\beta),\cos(\alpha+\beta)`$, respectively. Thus (3) has matrix element one on the desired pairing and zero when just this leaf is reversed. Reversing the clock and all leaves together preserves the matrix element by symmetry. The denominator has magnitude at least $`(128n)^{-2}`$ since $`\cos S\ge1/2`$ and the cosine difference is $`-2\sin A\sin B`$. So $`\|H_{ab}\|\le2(128n)^2`$.

For any unchanged leaf use $I$ divided by the cosine of the difference of its intended tag angles. Its norm is at most two. When the clock is unchanged use this prescription on every leaf, including any changed selector. In that case there is at most one changed group, so no ambiguity besides reversal. All seven tests are diagonal.

Take the product of the seven tests with the flipped-site and unchanged-site score. For $`D\ne\varnothing`$ divide by two because the surviving matrix entries are the desired direction and its transpose. For $`D=\varnothing`$ retain the diagonal without division. Denote the resulting observable by $O$. If $`\Pi`$ projects onto legal words, then
```math
 \Pi T^\dagger O T\Pi
    =\tfrac12(A_{\rm term}+A_{\rm term}^{\mathsf T}),\qquad
 \|O\|\le C_0 n^{14}.
 \qquad (4)
```
Here $`A_{\rm term}`$ is the real directed term, and $`C_0`$ is absolute. The norm bound holds on the entire space by the tensor product description. It does not count the number of possible stored strings. For a complex rival the symmetric part gives exactly the real expectation. For example, without (3) the flip of a clock and one leaf connects both the pairs $`(i,a),(j,b)`$ and $`(i,b),(j,a)`$ with equal weight before tagging. The second coherence need not be small.

## Certifying support against arbitrary coherent rivals

It suffices to have a decoded state $`\zeta`$ on the $`n+7`$ sites, with purification rank at most $`2^{m/128}`$ across the party cut, obeying the following comparisons with $`\xi`$.

1. Computational TV on the $n$ original sites is $`O(L^{-100})`$.
2. The expectation of $`T\Pi T^\dagger`$ differs by $`O(L^{-100})`$.
3. Each observable $O$ in (4) differs in expectation by $`O(L^{-70})`$.

To see why these are impossible, note first that the second test is accessible by measuring the original sites in $Z$, checking legality and evaluating the seven single-qubit projectors in
```math
 T\Pi T^\dagger=\sum_{x\ {\rm legal}}|x\rangle\langle x|
                      \otimes|v_x\rangle\langle v_x|,\qquad
 v(\alpha)v(\alpha)^{\mathsf T}=
 (I+\cos(2\alpha)Z+\sin(2\alpha)X)/2 .
 \qquad (5)
```
The tag settings need no coordination with the earlier outcomes. Expansion of the product uses at most $`3^7`$ fixed strings of identity, $X$ and $Z$, with coefficients depending on the observed bits. There is no exponential sum over strings in the bound on each score.

Write $`p=\mathrm{Tr}(T\Pi T^\dagger\zeta)`$. The target passes with probability one, so $`1-p=O(L^{-100})`$. Project a purification of $`\zeta`$ and normalize. Its overlap with the original is $`\sqrt p`$, giving trace distance at most $`\sqrt{1-p}`$ on visible systems. The projected state is $`T\sigma T^\dagger`$ for $`\sigma=\Pi T^\dagger\zeta T\Pi/p`$. The map $`\Pi T^\dagger`$ across the party cut has at most $`2^7`$ product terms because legality is a product test across this cut. Thus $`\sigma`$ admits a purification of rank at most $`2^7 2^{m/128}\le2^{m/64}`$ for large $m$.

Its computational TV from $`\omega`$ is $`O(L^{-50})`$, since tagging preserves those labels. By (4) every term's real expectation differs from the target by at most $`O(L^{-70})+2C_0 n^{14}\sqrt{1-p}`$. Summing $`O(L^6)`$ terms gives $`O(L^{-30})`$. Both errors meet the clock premise, a contradiction. This projection argument includes rival amplitudes between legal and illegal states. Replacing only the illegal classical probabilities would not establish it.

## One decoder for diagonal and flip tests

Each original qubit is now encoded into $b$ consecutive qubits by $`V_b|a\rangle=|a^b\rangle`$. The seven tag qubits are kept single. The encoded block has prefix ranks at most $`4\cdot512\cdot4^7=2^{25}`$. At an interior cut of a repetition group use the decomposition immediately before the group and expand that original qubit into four matrix units, each of which becomes a single product across the cut. Other encodings on one side do not increase the count.

Let $`K(s|x)`$ be any binary stochastic readout of computational words $x$ of length $b$ satisfying $`K(1-s|\bar x)=K(s|x)`$, with $`\bar x`$ the bitwise complement. Choose one representative $x$ from each complement pair, taking $`0^b`$ in the constant pair. Let $`J_x=|0\rangle\langle x|+|1\rangle\langle\bar x|`$. Use the channel $`\mathcal D`$ with Kraus operators
```math
 \sqrt{K(0|x)}J_x,\quad \sqrt{K(1|x)} X J_x
 \quad\text{over representatives }x .
```
Their effects sum to identity. Directly on the entire input space,
```math
 \mathcal D^*(|s\rangle\langle s|)=
       \sum_x K(s|x)|x\rangle\langle x|,\qquad
 \mathcal D^*(X)=\sum_x|\bar x\rangle\langle x|=X^{\otimes b}.
 \qquad (6)
```
Both sums now range over **all** words. Conjugation by the random flip preserves $X$. This equality includes the coherences between complementary nonconstant strings, which a projection onto the repetition subspace would lose. The two pullbacks hold for the very same channel, hence tensor with arbitrary references and with the other groups, even on joint entangled inputs. On an encoded qubit the channel applies just a bit flip of probability $`K(1|0^b)`$.

### Uniform independent X or Z

Take $H$ the least power of two at least $n$ and $`b=\log_2(2H)`$. On a repetition group report $Z$ and the first $Z$ result if any. Otherwise report $X$ and the product of eigenvalues. Conditional on seeing at least one $Z$, the first such position has probabilities $`2^{-j}/(1-2^{-b})`$ for $`1\le j\le b`$, independent of the state. Reading that random computational bit gives a complement-equivariant $K$ with no error on the constant words.

Thus by (6) the report is **exactly** a measurement of the decoded qubit with $X$ probability $`1/(2H)`$ and $Z$ otherwise. Indeed in the first branch ignoring the other signs gives the diagonal effects of (6), and in the second branch the signed observable is $`X^{\otimes b}`$. All original tag reports remain uniform. Applied to the target, decoding returns $`\xi`$ exactly. For any physical rival block apply the same channels to define $`\zeta`$. This cannot increase the required purification rank across the party cut, by local dilations. The actual reduction of the observed data is entirely classical.

If physical block TV is at most $`\delta=L^{-100}`$, so is the postprocessed TV. The probability of all $n$ original sites using $Z$ is at least $`1-n/(2H)\ge1/2`$. This gives the first comparison. Each tag pattern costs a factor at most $`2^7`$ in conditional TV, so (5) gives the second. A prescribed pattern on original sites using $X$ on the at most 15 changed positions and $Z$ on the rest has probability at least $`(2H)^{-15}/2`$. Use $Z$ on all seven tags for (4). A bounded score of magnitude $`C_0 n^{14}`$ on this event therefore has conditional expectation error $`O(n^{29}\delta)=O(L^{-71})`$. The setting distribution is state independent, justifying each division by its probability. The third comparison follows. Hence every rival block at the stated purification rank has TV above $`\delta`$.

### From one block to (1)

Concatenate $`J=L^{201}`$ independent encoded blocks of size $`nb+7`$. The prefix operator rank bound is unchanged, since at most one block straddles a cut. For any rival emitter of dimension at most $`2^{m/128}`$, condition on completed block records of positive probability on both sides. Past measurements commute with future channels on the surviving memory. Its conditional density still has the same dimension bound. Purify it on the left, then dilate each channel keeping its environment on its respective side. The next block has the required purification rank across the party cut. All future settings are fresh and the target next block is independent.

By Cauchy–Schwarz, conditional classical affinity is at most $`\sqrt{1-\delta^2}`$. Summing from the last block and dropping zero-overlap histories bounds overall affinity by $`(1-\delta^2)^{J/2}\le e^{-L/2}`$. TV is at least one minus this affinity. Since $`N=J(nb+7)=\Theta(m^{202}\log m)`$, this proves (1).

## Consequence for every fixed finite qubit POVM

A fixed finite qubit POVM admits such a superpolynomial separation at some bounded prefix operator rank **if and only if at least two of its effects do not commute**. This is about the full classical record obtained by measuring a precommitted state independently at each site, with the same POVM everywhere.

**Noncommuting effects.** Because the identity is their sum, the real span contains the traceless parts of all effects. Noncommutation gives two independent Bloch directions, hence after a common choice of coordinates the span contains $`X,Z`$. Choose real scores $`g_i,h_i`$ on the outcomes of the fixed POVM $`F_i`$ with
```math
 \sum_i g_i F_i=X,\qquad \sum_i h_i F_i=Z,\qquad
 |g_i|,|h_i|\le A,\quad A\ge2 .
```
The bound $A$ is fixed as $m$ grows. The target can use the corresponding rotated coordinates without changing any ranks. No informational completeness is required.

Use the same tags, and the [majority rule](j20-supervisor-fixed-readout.md#arbitrary-fixed-informationally-complete-readout) `4b8704c07` with the least odd $`b\ge220 A^2\ln L`$. At a site used for a diagonal test, turn outcome $i$ into a sign of mean $`h_i/A`$ by fresh classical coins. This gives the effects $`(I\pm Z/A)/2`$. Majority on a repetition group is diagonal with complement-equivariant kernel $K$, and Hoeffding gives $`K(1|0^b)\le e^{-b/(2A^2)}\le L^{-110}`$. At a group used for a flip, take the product of the $`g_i`$ scores. Its observable is $`X^{\otimes b}`$, and its magnitude is at most $`A^b`$. Thus (6) implements all required scores on one common decoded state. There is no conditioning on code success. More explicitly, expand any diagonal function of the unchanged bits into the sum over those labels of its values times the corresponding projectors. Classical averaging pulls each product back through (6) and the score still has its original supremum bound on these bits. Only changed groups pay $`A^b`$ each. On the seven tag sites use $`g_i,h_i`$ or 1 for $`X,Z,I`$ with at most a constant loss depending on $A$.

Put
```math
 q_F=100+3300 A^2\ln A,\qquad \delta_F=L^{-q_F}.
```
If physical record TV is at most $`\delta_F`$, the computational distribution and (5) on the two decoded states differ by at most $`O_F(\delta_F)`$. The score for (4) uses at most 15 changes. Its expectation differs by at most $`O_F(n^{14}A^{15b}\delta_F)=O_F(L^{-86})`$. These comparisons are between **decoded** states. The encoded target decodes to a state within trace distance $`nL^{-110}`$ of $`\xi`$ by (6) and a union bound on flips. Thus the target error on (4) is at most $`2C_0 n^{14}n L^{-110}`$. It does not pay the physical score cost. All three comparisons hold, a contradiction. Using $`\lceil L^{2q_F+1}\rceil`$ blocks gives the same conclusion as (1) with $`202`$ replaced by $`2q_F+2`$ and a constant depending on $F$. In the uniform two-basis case the direct decoder above gives the sharper stated exponent.

**Commuting effects.** Diagonalize all effects in one basis. The record then depends only on the computational distribution in that basis, followed by a local classical stochastic map. At prefix operator rank at most $R$, the computational table has real cut ranks at most $R$ by taking diagonals on each side. The real and complex ranks agree on a real table. The [finite-rank sampler](../information-dec20/i20-rank-search.md) `53665e3ee`, or the [signed repair estimate](../information-dec20/i20-rank-repair.md) `e5d5f17d9`, gives a stochastic path at TV $`\epsilon`$ with polynomially many labels at fixed $R$, with an external position. To see the existence claim even for arbitrary reals, take real train coordinates by successive rank factorizations. Approximate the cores by rational ones at this fixed length, renormalizing the total to one. By continuity and positive original total the resulting signed table can have absolute error sum below $`\epsilon/2`$. Signed repair at tolerance $`\epsilon/2`$ needs $`O_R((N/\epsilon)^{(R-1)/2})`$ labels. Emit the sampled basis states in advance. The final local channel contracts TV, so this is a polynomial-dimensional emitter without knowledge of the realized outcomes. No computability promise on real state entries is implicit in this existence argument.

## Closest comparisons and limitations

[West et al., Proposition 3 and (22)](https://arxiv.org/pdf/2410.23481v2#page=4) identify the local real shadow space. [Teng et al., Theorem 1](https://arxiv.org/pdf/2406.00193v4#page=3) give tomographic completeness under random $`X,Z`$ for real pure states. The present targets are mixed and no restriction to real or pure rivals is imposed. Even perfect knowledge of all legal one-hot constraints need not suffice without (2). For the [SYNTH comparison](j20-synth-real-tomography-prior.md), encode each logical bit by two one-hot sites. The two real densities $`(I\pm Y\otimes Y)/4`$ before that encoding have equal $`X,Z`$ transcripts after encoding. Each local real symmetric product effect compresses to a real symmetric logical effect, which has zero trace against $Y$. Yet the real directed entries between 00 and 11 differ. Our test below verifies that one real tag as in (3) distinguishes this example.

[Lee and Yoshida, p. 27](https://arxiv.org/pdf/2402.00145#page=27) discuss reading logical observables using randomized physical measurements when support in the code is known. Here incorrect orientations survive even within the one-hot code. The extra support condition for the tags is certified by (5), and (6) applies on the entire repetition space. The previous [uniform Pauli reduction](j20-rank-uniform-shadows.md) `c4e71432b` uses both $X$ and $Y$ to isolate directed transitions. The [fixed informationally complete extension](j20-supervisor-fixed-readout.md) `4b8704c07` obtains a local directed matrix unit in the effect span. With only $`X,Z`$ that step fails. The proposed additions are the bounded-rank real orientation tests, simultaneous control of arbitrary rivals and the noncommutation criterion. The bounded prior comparison gives no claim of priority.

For the same target and independent basis distribution in (1), [the online local simulator](j20-rank-local-observations.md) `2013c9060` can receive the basis at each step and answer with polynomially many classical labels at fixed TV, by averaging its fixed-settings guarantee. This is a different interface from precommitting the state, even though the compared records contain the same data. No claim is made about discarded setting labels, a different emission order, or the optimal exponents. The raw settings and signs in (1) are not chosen by the scorer. Different scores are compared using a bound on the law of that single fixed record.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-real-readout.py`. The [rational checks](j20-rank-real-readout.py) enumerate 625 single-tag cases and 13,122 orientations of seven leaves. The mixed example has identical probabilities on all 256 raw basis-and-sign records before tagging, and 16 of those records give distinct unnormalized probabilities at some computational tag result after tagging. The script checks the three pullbacks in (6) on all 6,552 matrix units across first-$`Z`$ groups through size six and majority groups of odd size through five, including illegal complementary coherences. Those matrix-unit equalities are sufficient by linearity for arbitrary reference systems at the checked sizes.

Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-real-readout.lean` from `lean/` with pinned dependencies on `LEAN_PATH`. The [Lean file](j20-rank-real-readout.lean) checks the rational rotation difference, normalized desired and reversed responses, the complement-pair identities for a flip and a diagonal observable, and the projector's diagonal identity with standard axioms. The clock input is reused. The general encoding, leakage control, tensor identities, rank and statistical composition remain hand arguments. Exposure before testing included my earlier clock and Pauli results, the supervisor's fixed POVM argument and the ticket suggestion to isolate legal orientations. The noncommutation application uses the supervisor's majority construction with a different decoder.
