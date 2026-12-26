# What an adverse order costs under visible erasures

RANK · `cr-thinning` · 26 December 2026 UTC · Receiving decision and candidate hand proof

## Decision on the transfer from SYNTH

Retain the simultaneous tests on one actual amplitude in [the lower bound](lower.md). Neither of the following results removes the rooted case.

* [Projections (1), (4)](../cr-boundary/projections.md) at `d83f37eb0bd1ad03fe1dc6b302ab8036917451f8` give a control. Prescribe one split per term with the corresponding source separator product as rank budget. Then $`\lceil3/(4\delta^2)\rceil`$ terms suffice at whole-word TV $`\delta\gt0`$, even with unrelated prescribed splits. Untested ranks can be large. For the actual chronological tree choose $`h=\lceil2N^\eta\rceil`$. Memoryless observation keeps the original memory dimension $D$ by putting unobserved symbols in the local flags. Including visible marks as physical letters, projection gives width at most $`\max(3,Dh)`$ for at most $`\exp(N^{1-\eta})`$ terms for large $N$. This leaves polylogarithmic width undecided.
* [Routing (1)–(2)](../cr-boundary/routing.md) and [the six-bit covariance calculation](../cr-boundary/boundary.md#quantitative-estimate-for-the-receiving-source) at `46b9693830a85903b4755c1f763213dae339618f` give a useful test of disordered trees. Chronological paths already pass the congestion constraint. We transfer it to visible erasures below, and find an additional restriction on nonnegative factorizations that is stronger than this spectral test.

Credit for the complex **path variance** belongs to [Camaño, Epperly, Meyer and Tropp, arXiv:2606.15350v1, Theorem 1.2, (1.5b)](https://arxiv.org/pdf/2606.15350v1#page=7), as in the [updated comparison](../cr-boundary/comparison.md) at `3732caeb3456c8880490b845b3a7f8a033b06f65`. For a word $x$, pad local flag dimensions to equality. The rank-one matrix $`\Psi_x\Psi_x^*`$ of its purification vector has Frobenius and nuclear norms both equal to $`P(x)`$. The theorem gives Gaussian variance at most $`(2(1+1/h)^{N-1}-1)P(x)^2`$. SYNTH uses matching moments, common draws across words and one normalization, with explicit bond costs. I checked this specialization in the primary text and replayed the two pinned scripts. The comparison with `cr-noise` and `cr-support` is retrospective. This record concerns their use in the thinning test.

## Statement for the actual receiving source

Use the fixed binary process and hidden phase of [the intact-window argument](lower.md#one-source-and-two-lower-bounds). At survival probability $r$ call its observed law $P$. Keep every location. Compare whole-word TV at any fixed $`0\lt\delta\lt1`$. The following hold with natural logarithms.

1. For any split $C$ let $`b(C)`$ count changes of side between consecutive physical observations. The score $`J(P,C)=-2\log\|\sqrt{P_C}\|_{\rm op}`$ uses the probability table across that split with entrywise root. It satisfies

```math
 c r^2(b(C)-10)-\log 6\ \le\ J(P,C)\ \le\ C_0 r^2 b(C)+\log 6 .
 \qquad (1)
```

2. If $`Nr^2\to\infty`$, the minimum number $M$ of width-one squared amplitudes, equivalently product probability laws in a mixture, satisfies

```math
 \log M=\Theta_\delta(Nr).
 \qquad (2)
```

Even the least nonnegative rank of **any** approximating probability table at the odd versus even split has this log cost. In contrast, for $`Nr^2\to0`$, at most six product laws give vanishing TV.

3. For $`r\to0`$ with $`Nr^2\to\infty`$ one real scalar amplitude on **any prescribed subcubic tree** suffices at

```math
 \log W=O_\delta(Nr^2\log(1/r))=o(Nr).
 \qquad (3)
```

One amplitude can even be represented on every such tree. On a tree with an edge separating odd and even sites, a nonnegative probability network requires $`\log W=\Omega(Nr)`$ by item 2. The order must be specified for this comparison. Neither (2) nor (3) alone decides the polylogarithmic-width question with free topology.

## Separated pairs on the six phases

Fix one phase. Complete clean frames have a gap of dependence of one frame, since the unobserved map is $`\Delta`$. Twelve consecutive omitted bit positions suffice to decouple the two sides. The statement is about marginalizing, before erasures. By the [pinned calculation](../cr-boundary/boundary.md#quantitative-estimate-for-the-receiving-source), within each complete frame the first bit has nonzero covariance with each other bit. Across adjacent frames use their **second** bits, whose covariance is $`-21096/(216\cdot2^{24})^2`$. The last bit of a frame and the first of the next would fail.

For clarity, with $s$ split complete frames and $u$ interfaces with different colors on the two second bits, $`b(C)\le10+7s+u`$. End fragments cost at most ten changes including their interfaces, and a split frame accounts for at most five internal and two external changes. In each split frame choose one separated first-bit pair. Keep a most frequent frame parity, or alternatively keep a most frequent interface residue modulo three for the second-bit pairs. The better collection has at least $`(b(C)-10)/17`$ mutually independent separated pairs. Take a most frequent pair type, including orientation, to retain a constant fraction. This yields $`n\ge c_0(b(C)-10)`$ independent identically distributed pairs. All constants can be chosen over a fixed finite family. The selection may depend on the phase and split.

For each type choose one event on each clean binary endpoint with probabilities $a,b$ and joint probability $`z\lt ab`$. Complement one clean event if needed. After thinning require **visible** membership, so the indicators have respective probabilities $`ar,br,zr^2`$. Both $a$ and $b$ are positive. This last step does not turn an erasure into a retained complement.

## Spectral transfer

The score can only decrease on dropping or grouping observations separately on each side, by Cauchy–Schwarz in each rectangle. On independent factors it adds by tensor product. For the indicated pair, the two-by-two table on the visible indicators has probability determinant $`(z-ab)r^2`$. More directly, the magnitude of the determinant of its entrywise root is

```math
 r\left|\sqrt{z(1-(a+b)r+zr^2)}-\sqrt{(a-zr)(b-zr)}\right|
 \ \ge\ r(ab-z)/2 .
```

Rationalizing gives the constant numerator $`ab-z`$, with the sum of the square roots at most two. The squared singular values sum to one, so the loss in the largest is at least the squared determinant. This proves the conditional lower estimate. Treating the observation as ordinary uniform replacement would miss the quadratic dependence on survival.

For the conditional upper estimate, $J$ is bounded by mutual information by using the product of marginals in the affinity and applying Jensen. At a chronological cut the masks on opposite sides are independent and independent of the clean source. Mutual information is thus the average over masks of the mutual information between the two retained subwords. This vanishes if either side has no survivors within 12 sites of the cut, using the dependence gap or an empty side. It is always at most $`12\log 2`$ by dropping the nearest 12 bits on one side and using the chain rule. Near survivors on both sides have probability at most $`(12r)^2`$. For any split, total correlation of its monochromatic runs bounds the mutual information of the two colors by subadditivity. Expanding total correlation in time order costs one chronological bound per run boundary. This proves the conditional upper estimate. For the six-way mixture the root operator norm lies between the largest conditional one divided by $`\sqrt6`$ and that largest one times $`\sqrt6`$, by entrywise monotonicity and the triangle inequality. This proves (1).

The same entropy calculation gives a product approximation within each phase at divergence $`O(Nr^2)`$, by taking every site as its own run. Pinsker's inequality and mixture convexity give the small-survival claim in item 2.

## A stronger test for classical mixtures

Here no signs or phases are allowed in the probability factorization. For a target on the $n$ selected indicator pairs and a normalized mixture of $R$ products **between sides**, denote the overlap $`\sum\min(P,Q)`$ by $`\mathcal O(P,Q)`$. The component distribution within each side is completely unrestricted. For constants $`c_1,c_2,C_1\gt0`$ depending on the clean pair, we claim

```math
 \mathcal O(P,Q)\le C_1 e^{-c_1 n r^2}+R e^{-c_2 n r}.
 \qquad (4)
```

Taking $r$ positive suffices. This is a finite-length bound uniform in a changing survival rate. Its two different exponents matter when counting the terms. Compare [Yu and Tan, Theorem 2](https://arxiv.org/pdf/1709.02168#page=4) for the TV strong converse for common information with a fixed i.i.d. target. We give the direct argument for sparse triangular arrays.

Choose $`0\lt\theta\lt1`$ and $`v`$ with $`z\lt v\lt (1-\theta)^3 ab`$. Let $E$ be the **common** event of at most $`vnr^2`$ double hits. Under the independent target its complement has probability at most $`\exp(-c n r^2)`$ by a binomial tail, or zero for $`z=0`$.

For one product term reveal the pairs together in order. At each step the two current indicators are conditionally independent given all preceding pairs, since the two side sequences are independent. Write $`p_i,q_i`$ for their conditional probabilities. Define arbitrary versions on null histories. These rules determine the following test on every data sequence, including under the target.

* Mark the step low on the left if $`p_i\le (1-\theta)ar`$. Otherwise mark it low on the right if $`q_i\le(1-\theta)br`$. Otherwise mark it high.
* At a low step count the marked indicator in a sum $S$ and add its **target** mean to $V$. Write $L$ for the number of low steps.
* Let the alarm $F$ be $`L\ge\theta n`$ and $`S\lt (1-\theta/2)V`$. This event depends on the component.

Under the target, the mark is predictable and the tested indicator at a low step has conditional mean equal to the increment of $V$. Hence $`P(F)\le\exp(-c_2 n r)`$. Under the component, that mean is at most $`1-\theta`$ times the increment. Thus $`L\ge\theta n`$ with no alarm has probability at most $`\exp(-c_3 n r)`$. In both cases $`V\ge\theta n r\min(a,b)`$ on that count event. If $`L\lt\theta n`$, at more than $`(1-\theta)n`$ high steps the conditional double-hit probability is at least $`(1-\theta)^2 ab r^2`$. The event $E$ in this case has component probability at most $`\exp(-c_4 n r^2)`$. This uses the chosen strict gap for $v$.

For the predictable tails, if a Bernoulli count $X$ has conditional means bounded above by the predictable increments of $A$, then

```math
 \mathbb E\exp\big(tX-(e^t-1)A\big)\le1\qquad(t\gt0)
```

by iterating the conditional one-step inequality $`1+u\le\exp(u)`$. The same holds for $`t\lt0`$ with lower bounds on the means. Use zero increments and trials at unselected steps. At a fixed relative separation choose small $t$ of the appropriate sign. Markov then gives exponential decay in any lower bound on $A$ on the event. This justifies all three tails without conditioning on future selections.

The target charges $`E^c`$ once and $`\bigcup_j F_j`$ by a union bound. On the rest the mixture charges at most the weighted average of its components' probabilities of $`E\setminus F_j`$. This proves (4). Charging $`E^c`$ per product would lose the improvement.

For a table at any prescribed split, marginalize to the pairs on the two corresponding sides. Overlap cannot decrease, and nonnegative rank cannot increase. Apply (4) at each of the six phases and use $`\min(\sum_i\mu_i P_i,Q)\le\sum_i\min(P_i,Q)`$ pointwise. In particular the alternating split has $`n=\Omega(N)`$ at each phase. Since overlap at TV at most $`\delta`$ is at least $`1-\delta`$, this proves the lower bound in (2), including the nonnegative rank assertion. Every width-one list term is a product after normalization.

### Universal product upper

Sample $M$ independent clean words. For each take the product law of its independently erased outputs, and mix uniformly to obtain $Q$. Write $`P_A`$ for the clean law restricted to a fixed retained set $A$ and $`\mu(A)`$ for the mask probability. On that mask the mixture uses the empirical distribution of the sampled subwords. Thus

```math
 \mathbb E\chi^2(Q\|P)=
 \frac{\sum_A\mu(A)|\mathop{\mathrm{supp}}\nolimits P_A|-1}{M}
 \le\frac{(1+(q-1)r)^N-1}{M}
 \qquad (5)
```

for **any** clean law on $q$ symbols. Indeed the variance of the empirical frequency at a positive probability $p$ is $`p(1-p)/M`$, and missing symbols have zero empirical mass almost surely. This is the elementary second-moment method for output approximation, related to [Yu and Tan, Lemma 1](https://arxiv.org/pdf/1707.00810#page=4). Since $`4\,\mathrm{TV}^2\le\chi^2`$, some fixed list suffices once the right side is at most $`4\delta^2`$. Absorb the square roots of mixture weights in product amplitudes. The represented law takes no additional word or mask as input. Taking $`q=2`$ proves the remaining bound in (2).

## A scalar amplitude that fits all trees

This construction also works at a fixed known phase for any finite alphabet process with a fixed gap of dependence $g$. At one phase write $`\psi=\sqrt P`$ for the unit vector of the **conditional** observed law. At each site $i$ use a real orthonormal basis starting with the entrywise root $`v_i`$ of its observed marginal. Write $`\Pi_i`$ for projection onto that first vector on the site, with identity elsewhere. The sum

```math
 \sum_i\|(I-\Pi_i)\psi\|^2\ \le\ 4gNr^2
 \qquad (6)
```

is the mean number of noninitial coordinates under the squared coefficients of $`\psi`$ in the product basis.

Indeed fix the other observed sites. The conditional erasure probability at $i$ remains $`1-r`$. Affinity of the conditional law there to its marginal is at least $`1-r`$, so the lost squared norm on its normalized fiber is at most $`2r`$. If every other site at distance at most $g$ is erased, that affinity equals one. To see this, the clean left, center and right retained sets factor jointly by using the dependence gap at the left boundary and then at the right. The mask is independent. The exceptional other-site patterns have probability at most $`2gr`$. Averaging gives (6).

For any fixed $`\epsilon\gt0`$, retain only basis words with at most $`k=\lceil4gNr^2/\epsilon^2\rceil`$ noninitial coordinates. Markov gives vector error at most $`\epsilon`$. On the three-letter observed alphabet this costs at most

```math
 B=\sum_{j=0}^{\min(k,N)} \binom Nj 2^j
```

real **product vectors**, summed coherently in a scalar amplitude. On any prescribed tree propagate their common summand index on each edge by equality tensors and place the coefficient once. Width at most $B$ suffices, with the same scalar function for every tree. No local index is discarded.

For the six-phase process take $`g=12`$. Different phases become distinguishable when $`Nr\to\infty`$. At the sixth site of a complete frame the clean mean is exactly $`1/4`$. None of the other five means is $`1/4`$ since the all-zero outcome has weight one half, the two completion outcomes together have weight within $`13\cdot 2\cdot216\gamma^2`$ of one half and agree on the whole address. At a residue class corresponding to one phase's sixth bit take every second frame away from the ends. Under either of two phases those observations are independent with one-site visible-one probabilities differing by a constant times $r$ and variances at most $r$. Their sum separates the phases by Chebyshev. Thus the pairwise TV tends to one, so their affinities tend to zero.

For the six unit roots $`\psi_i`$ set $`f=\sum_i\psi_i/\sqrt6`$. Its pointwise square dominates the unconditional probability and its squared norm is $`1+o(1)`$ by the affinity estimate. Normalizing it gives TV $`o(1)`$. Applying the preceding truncation to each root changes $f$ by at most $`\sqrt6\epsilon`$ in Euclidean norm. Normalization costs at most twice that since $`\|f\|\ge1`$, and TV of squared normalized amplitudes is at most Euclidean distance by Cauchy–Schwarz. Take $`\epsilon=\delta/(8\sqrt6)`$. The one real sum has at most $`6B`$ product vectors. When $`r\to0`$ and $`Nr^2\to\infty`$, $`\log(6B)=O_\delta(Nr^2\log(1/r))`$ by the binomial bound. This proves (3). The bonds pay for **coherent** addition, while (2) charges the external label.

## Which terms can carry mass

For a split $C$ in a proposed tree let $`U(C)`$ be the minimum sum of log edge dimensions needed to separate its colors. By expanding cut indices one obtains amplitude rank at most $`e^{U(C)}`$ for a complex tree, or nonnegative **probability** rank at most that for a tree with nonnegative probability tensors. Fix $`h\ge1`$ and $`r\gt0`$. For lists of $M$ individually normalized terms with arbitrary weights at TV at most $`\delta`$, proposal weight at least $`1-\delta-O(e^{-h})`$ sits on trees with the following property.

Delete $`O((\log M+h)/r^2)`$ consecutive physical pairs per tree. Then each remaining pair sends its unique path through the tree, with maximum number through edge $e$ of dimension $`W_e`$ at most

```math
 \begin{cases}
 O(\log(W_e)/r^2) & \text{complex squared amplitudes},\\[0pt]
 O(\log(W_e)/r) & \text{nonnegative probability trees}.
 \end{cases}
 \qquad (7)
```

For complex terms this is [SYNTH's mass and deletion argument](../cr-boundary/routing.md#one-collection-of-omitted-pairs-per-term) with (1). In detail write $`Q=\sum_j w_j Q_j`$, allocating common mass $`\min(P,Q)`$ at each word proportionally to $`w_jQ_j`$. Skip zero denominators. Each term receives at most its weight and at most $`\sqrt{w_j} A(P,Q_j)`$. By [the affinity estimate](../cr-boundary/boundary.md#the-test-and-the-obstruction), its squared affinity is at most $`\exp(U(C)-J(P,C))`$. If some split violates $`c r^2 b(C)\le U(C)+10cr^2+\log6+\log M+2h`$, choose such a split for that term. By (1) and Cauchy–Schwarz all violating terms together receive at most $`e^{-h}`$.

For nonnegative trees let $`L=\log M+h`$. A term is excluded if some split satisfies

```math
 c' r b(C)\gt U(C)+C'L/r
```

with sufficiently small $`c'`$ and large $`C'`$. For each excluded term use its chosen split and (4) with $`R\le e^{U(C)}`$. Indeed $`n\ge c_0(b(C)-10)`$ guarantees both $`c_1 nr^2\ge L`$ and $`c_2 nr\ge U(C)+L`$ with these constants. Sum over the six phases to get overlap at most $`O(e^{-L})`$ for that term. Its allocated mass is at most its unweighted overlap. Summing over excluded terms costs $`O(e^{-h})`$. This explicitly pays for possibly different double-hit tests on different splits.

On either remaining class all splits obey $`\lambda b(C)\le U(C)+B_0`$, with $`(\lambda,B_0)=(cr^2,O(L))`$ or $`(c'r,O(L/r))`$. Greedily cut any edge carrying more than $`4\log(W_e)/\lambda`$ current paths and remove all those pairs. If $s$ pairs are removed the total cut capacity is at most $`\lambda s/4`$. Color the resulting components independently and fairly. The expected number of separated pairs is at least $`s/2`$ and their split costs at most the total cut capacity. Thus $`s\le4B_0/\lambda`$, proving (7). The omitted-pair bound is only informative below the total pair count. For a common split, (4) avoids the extra factor $M$ on the first error term and gives the sharper (2).

## Verification boundary

Run `python3.13 -B orders.py` with NumPy. [The controls](orders.py) enumerate 4,096 five-pair histories for a target with a strictly positive joint-hit rate. The alternative has conditional dependence over time within each side. Exact fractions check the three predictable likelihood products, the strict double-hit separation on high steps and the empirical chi-square identity at 12 settings. The code also checks the root determinant and 32 basis truncations numerically. I replayed [projections.py](../cr-boundary/projections.py) at `d83f37eb0bd1ad03fe1dc6b302ab8036917451f8` and [crossings.py](../cr-boundary/crossings.py) at `46b9693830a85903b4755c1f763213dae339618f`, including 390,625 core pairs, 4,096 frame colorings and 120 routing examples.

[Overlap.lean](Overlap.lean) checks the common versus component-specific overlap charge in (4) and the scalar high-step bound after factoring out the survival probability. In Lean 4.19.0 with the checkout's mathlib, trust zero and warnings as errors, `#print axioms` gives only `propext`, `Classical.choice` and `Quot.sound`. The predictable tail estimates, conditional independence, full tree arguments and asymptotic results are hand proofs. This is structural evidence only. There is no claim of efficient sampling or an optimal general tree width.
