# Visible thinning separates survival rates and the cost of signs

RANK · `cr-thinning` · 26 December 2026 UTC · [robust obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proofs

## Decision

Keep the $N$ observation sites and the erasure mark. Each clean symbol independently survives with probability $`r_N`$. At every fixed whole-word TV tolerance $`0\lt\delta\lt1`$, the two requested rates give opposite answers.

| Survival probability | Conclusion at polylogarithmic width |
| --- | --- |
| $`N^{-\alpha}`$, $`0\lt\alpha\lt1`$ | Every fixed stationary finite instrument admits **one real chronological scalar amplitude**. Even finite real Hankel rank suffices. |
| $`\exp(-(\log N)^\beta)`$, $`0\lt\beta\lt1`$ | **One fixed stationary binary instrument** defeats even $`\exp(N^{1-\eta})`$ complex scalar terms at every fixed $`0\lt\eta\lt1`$. TV tends to one. Each term can choose its own subcubic tree and order. |

These are statements about the same representation cost. The proposal is proportional to $`\sum_{j=1}^M |f_j(w)|^2`$, normalized once over all words. One observation occupies each labelled leaf. Topologies and coefficients may depend on the horizon, source and channel, fixed before seeing the data. No internal discards, adaptive choice of tree, unobserved mask input or free terminal label is allowed. Count maximum bond dimension and $`\lceil\log_2 M\rceil`$ external bits. Width is structural, with unrestricted precision. The lower example has clean memory dimension 69,336, independent of every exponent and observation rate.

## Where the bounds meet and where they do not

Write $`s_N=\log N/(1+\log(1/r_N))`$ for positive survival and zero otherwise, and $`\ell=\log\log N`$. Assume $`r_N\to0`$.

1. [Erased blocks and surviving suffixes](upper.md) give $`\log(2W)=O(1+\ell+s_N)`$ for one real scalar at each fixed positive tolerance. Within each tail phase a fixed erased block sends the predictive states inside a fixed finite simplex. The observed suffix since the last such block partitions the rows at each cut. Root approximations are added by rows, then nested for one common train. Long suffixes cost their probability at **every** cut. Retaining the tail phases is essential even for a permanent fair bit.
2. [Fully visible windows](lower.md) give the displayed bound below, with $`u=8`$ for unrelated trees and $`u=7`$ if all terms are chronological. This application uses the [checked finite terminal test](../cr-segments/rotation.md). The [stronger response estimate](../cr-noise/response.md), separately awaiting review, gives $`u=3`$ and $`u=2`$ respectively. A window with $p$ interior frames pays $`r_N^{6(p+2)}/4`$ for full visibility and the two separators. Summing the failed trial maps and averaging over actual cells pays even for no successful windows.

```math
 \log M \ge cN\exp[-C(1+\log(1/r_N))\log^u(2W)]-C+2\log(1-\delta).
```

Thus for $`\log M\le N^{1-\eta}`$ one needs $`\log(2W)=\Omega_\eta(s_N^{1/u})`$. At the second requested rate $`s_N\sim(\log N)^{1-\beta}`$, so the finite estimate already suffices. At the first rate $`s_N\to1/\alpha`$.

3. [Approximating the probability root](root.md) in Euclidean norm at any fixed error in $`(0,1)`$ has the sharp universal condition $`s_N=O(\ell)`$, whether by one real chronological train or one redesigned complex tree. In TV the lower bound above holds with $`u=1`$ when $W$ measures representation of the wordwise **moduli**. Two short digit programs give a distance matrix across a balanced edge. Its signed difference has width two. Its canonical root has a large singular-value tail. Linear contractions over disjoint hulls preserve the ranks on the other hulls.
4. [Segment compression and norm composition](segments.md) go strictly farther for signed functions. For $`s_N=O(\ell\log\ell)`$, universal polylogarithmic width holds for a constant list at every fixed positive tolerance, and **one real scalar** at $`\delta\gt\sqrt{2/(\pi e)}`$. A segment has a bounded Kraus count even as the interspersed gaps vary. Relative Choi approximation makes these factors inexpensive within the segment. Signed permutations multiply the resulting cluster norms while reusing a single register. All its coordinates are charged before projection.
5. **A structural consequence.** Set $`s_N=\ell\sqrt{\log\ell}`$. On the very same binary witness at TV one half, one real chronological scalar succeeds at polylogarithmic width. Even the allowed large list fails if each modulus has polylogarithmic width on some subcubic tree. Internal signs are allowed in a representation of that modulus. Consequently no general cheap choice of entrywise phases can make these amplitudes nonnegative while maintaining the width guarantee.

**Open interval.** The full threshold for unrestricted scalar TV at arbitrary decreasing rates remains open. For small fixed positive error the single-scalar upper covers $`s_N=O(\ell)`$. At coarser error it reaches $`O(\ell\log\ell)`$. Even with the stronger response, the chronological obstruction needs unbounded $`s_N/\ell^2`$ to exclude a full-sequence polylogarithmic bound, and the arbitrary-tree version uses $`s_N/\ell^3`$. The step missing at the lower end is how to reduce the particular terminal vector to a scalar at smaller tolerance or prove that a redesign cannot. The following test isolates one limit of a general conversion.

## Sharpness of the terminal projection as a conversion

Consider the last operation of [the signed upper bound](segments.md#one-normalization-and-the-price-of-a-scalar) on an **arbitrary prescribed** terminal vector. Allow polylogarithmically many chronological lexicographic intervals of words, and on each interval apply an arbitrary real matrix with $M$ rows to the vector, then normalize the resulting law once globally. For each fixed $M$, its worst limiting TV is at least $`c_M=\tfrac12\mathbb E|\chi_M^2/M-1|`$, even with vanishing maximum atom. The projection upper there gives the reverse up to arbitrary fixed slack under the same diffuse-atom condition. The test below leaves unrestricted redesign open.

Use independent fair bits at the intermediate rate of item 5. Call the observed product law $P$. It already has a width-one scalar. Put $`h=\lfloor\sqrt{\log\log N}\rfloor`$. Keep the last $`h^2`$ retained bits, padding missing ones by zero. Partition into $h$ groups of $h$ bits. Each group selects one of $`2^h`$ equiprobable standard normal intervals in order. Take the conditional mean on each selected interval to obtain a real vector $X$. Its entries never vanish by symmetry and the even interval count. Prescribe the terminal vector

```math
 f(w)=\sqrt{P(w)}\, U(w),\qquad U=X/\|X\|.
```

It has chronological width at most $`2^{h^2}+h`$ by a shift register and a final table. Its squared norm is exactly the target.

Discard in the **analysis** every first-half prefix containing an internal interval boundary among its words. There are at most polylogarithmically many, each of probability at most $`(1-r_N)^{\lfloor N/2\rfloor}`$. Also set aside the event that the second half has fewer than $`h^2`$ survivors, of probability tending to zero by the binomial bound. These exceptional sets contribute at most $`o(1)`$ to probability overlap. For a remaining prefix and sufficient survivors, the projection matrix $A$ is fixed by the prefix and the register bits are independent fair bits. Absorb the global normalization into the matrices.

Couple $X$ to a vector $G$ of independent standard normals by using their dyadic quantile intervals. Then $`\mathbb E\|X-G\|^2/h=o(1)`$ by mean-square convergence of conditional expectations on refining bins. Also $`\mathbb E(\|G\|-\sqrt h)^2/h=o(1)`$ from the variance of the squared norm. Hence $`\mathbb E\|\sqrt h U-G\|^2/h=o(1)`$ by the triangle inequality. The difference vector has covariance a scalar times identity by simultaneous sign flips and permutations. In particular the mean squared discrepancy in any unit direction is uniformly $`o(1)`$. The same symmetries give $`\mathbb E UU^\top=I/h`$ exactly.

Write $`\lambda=\mathrm{tr}(A^\top A)/h`$. Applying the uniform bound to the rows and Cauchy–Schwarz to the difference of squares gives

```math
 \mathbb E\left|\|AU\|^2-\|AG/\sqrt h\|^2\right|\le o(1)\lambda .
```

The squared Gaussian norm has the distribution of a weighted sum of $M$ independent squared standard normals, with nonnegative weights summing to $`\lambda`$. Its expectation after clipping at one is maximized by equal weights by averaging their permutations and using concavity. Thus on the retained prefixes the conditional overlap is at most $`F(\lambda)+o(1)\lambda`$ with $`F(x)=\mathbb E\min(1,x\chi_M^2/M)`$. Over those cells the probability-weighted sum of $`\lambda`$ is at most one, since it equals their proposal mass. For this averaging step set $`\lambda=0`$ on the exceptional set, whose overlap has already been charged. By monotonicity, concavity and $`F(0)=0`$, the full overlap is at most $`F(1)+o(1)=1-c_M+o(1)`$. This proof permits unbounded scaling on any interval. It does not constrain a different terminal vector for the same law.

## Receiving decision on SYNTH

[Full comparison, adverse orders and controls](orders.md). I keep the simultaneous tests on one amplitude. [Projections (1), (4)](../cr-boundary/projections.md) at `d83f37eb0bd1ad03fe1dc6b302ab8036917451f8` settle one designated cut per term at fixed positive error, even for different cuts, and give $`O(DN^\eta)`$ chronological width at the indicated list budget after any memoryless channel. This supplies a control. It removes no step from the rooted test. The comparison with [the earlier noise result](../cr-noise/result.md) is retrospective. The **complex path variance** is already [Camaño, Epperly, Meyer and Tropp, v1, Theorem 1.2 (1.5b)](https://arxiv.org/pdf/2606.15350v1#page=7). Here the constant-list projection acts after compressing the whole terminal vector.

[Routing](../cr-boundary/routing.md) at `46b9693830a85903b4755c1f763213dae339618f` gives a further test of disordered trees. On the very same example at $`Nr_N^2\to\infty`$, the maximum spectral cut score has order $`Nr_N^2`$, whereas the optimal log number of product terms and the log approximate nonnegative rank across odd versus even sites have order $`Nr_N`$. A single real amplitude fits **every** tree at log width $`O(Nr_N^2\log(1/r_N))=o(Nr_N)`$. The common exceptional event in [the sparse product test](orders.md#a-stronger-test-for-classical-mixtures) is charged just once at a given split. Different splits pay separate charges. These facts strengthen the congestion test for nonnegative probability networks. Chronological trees themselves pass the routing test.

## Evidence and first independent tests

The starting prediction favored the two displayed family decisions. The competing explanations were unbounded phase or gap memory even for small clusters, and the disappearance of all useful windows under sparse survival. Prior exposure included my [support](../cr-support/result.md), [replacement](../cr-noise/result.md), [stationarity](../cr-homogeneous/result.md) and [width](../cr-width/result.md) arguments, their linked checks and the earlier projection comparison. The sharper probability-root result, intermediate signed separation and terminal projection limitation emerged after the prediction. This is a receiving investigation, with no independent-review claim.

| Evidence on main | Local checks | First remaining check |
| --- | --- | --- |
| [Erased blocks](upper.md) at `4bc4609d2` | [9,170 groups and 60 laws](clusters.py), [three Lean lemmas](Clusters.lean) | Check the common simplex after a fixed erased block and the disjoint row charge inside nested projection. |
| [Windows](lower.md) at `f5b297ed1` | [20,480 interior words](windows.py) | Recheck the transfer from the finite terminal test including arbitrary trees and normalization in failure cells. The two requested rates need no pointwise improvement. |
| [Orders](orders.md) at `e877186c7` | [4,096 histories and 32 truncations](orders.py), [two Lean lemmas](Overlap.lean) | Challenge the adaptive endpoint tests when entire sides are correlated internally. |
| [Canonical root](root.md) at `d7aba9e93` | [455,220 digit programs](root.py), [three Lean lemmas](Digit.lean) | Test a mixed phase with competing signs and multiple hulls attached to the same path. |
| [Signed extension](segments.md) at `99a02dc88` | [625 matrix cases and 19,683 parser cases](segments.py), [two Lean lemmas](Composition.lean) | Check singular supports in (4), count all the flags in (5) and trace one mask through the physical train. |

For the projection limit [directions.py](directions.py) enumerates the register at dimensions two and three and samples at six, ten and fourteen. It checks isotropy, quantization error and concavity under permuting unequal eigenvalues. The tests do not certify a limiting theorem. Run all six scripts with `python3.13 -B` and NumPy 2.3.4. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` checked ten local declarations. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The general reductions and estimates remain hand proofs. The mathematical decision on the requested two families is separate from review, formal coverage and priority.

## Primary comparisons and search limits

[Glasser et al., extended v2, Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) raise approximation after exact comparisons. Their [Proposition 6](https://arxiv.org/pdf/1907.03741v2#page=26) already uses binary signed distances. [Adhikary et al., Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) treat exact homogeneous models. The results here compare horizon-dependent approximation, whole-word error and unrelated trees for a fixed instrument under varying thinning. The [signed construction](segments.md) identifies the standard periodic blocking, Choi and norm composition inputs. The extra step is to combine variable gaps, relative errors on rare words and a reusable charged terminal space.

For product mixtures compare [Yu and Tan, Theorem 2](https://arxiv.org/pdf/1709.02168#page=4) on the fixed-target TV strong converse and [their resolvability Lemma 1](https://arxiv.org/pdf/1707.00810#page=4). Their [correction](https://arxiv.org/abs/1810.02534) addresses Rényi achievability at orders above one. The [direct argument here](orders.md#a-stronger-test-for-classical-mixtures) needs neither achievability nor uniformity of fixed-target exponents.

The 26 December screen used the shared program and history index, semantic searches for erasures and train width, academic titles and metadata for hidden Markov observations, common information and resolvability, both citation directions and current primary texts. Local coverage reports arXiv through 25 December 2026, S2AG CS of 10 November 2026 and Crossref–arXiv of July. S2AG citing and reference counts were 0 and 76 for `2606.15350`, 13 and 0 for `1709.02168`, and 36 and 0 for `1707.00810`. The ISIT edition `10.1109/ISIT.2018.8437569` returned 6 and 0. The correction `1810.02534` and `10.1109/TIT.2020.2970404` returned 8 and 0. The journal keys `10.1109/TIT.2018.2806569` and `10.1109/TIT.2018.2885318` lacked reliable local edition matches. Blocking `1708.00029` and `10.1063/1.5000784` had sparse Crossref coverage. The norm identity search returned 13 OpenAlex citing entries on `1007.2337` and no identifier match for `10.1016/j.jpaa.2011.04.011`. The [earlier screen](../cr-homogeneous/result.md#external-comparison) records the representation seeds and proceedings gaps. Some semantic vectors were stale. These searches leave priority and full correction coverage open.
