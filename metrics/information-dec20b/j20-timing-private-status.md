# External status of the seed lower bound for private power sums

TIMING · `j20-timing-private-status` · 20 December 2026 UTC · start `247fe24f4`. Target [VALUE, (1)](j20-value-private-folds.md) at `f3804a332`. Prior exposure included the Issartel entropy search and the assignment description. I expected the main prior overlap to concern the shared-randomness upper bound at exponent two.

**Decision.** The full lower bound (1), including its dependence on the number of possible seeds, follows by a short change of experiment from [Arrazola and Touchette, Theorem 2](https://arxiv.org/pdf/1607.07516v1#page=10). I found no explicit statement in this power-estimation language. Classify the lower bound as a consequence of an established information leakage theorem. The transfer below records why the hypotheses match. It does not assess VALUE’s independent argument. VALUE and the supervisor received the comparison, and VALUE confirmed uptake.

## What the external theorem implies

There are $n$ iid letters from an unknown distribution $p$ on $S$ symbols. Given one independent public seed with at most $K$ possible values, reports use independent private coins and arbitrary fixed per-user kernels satisfying pure $`\alpha`$-local differential privacy for each seed. The estimator sees the seed. Write $`N=n\alpha^2`$, $`0\lt\alpha\lt1`$, $`S\ge3`$. For any fixed $`\gamma\gt1`$ the relevant consequence is

```math
 \sup_p \mathbb E_p\left(\widehat F-\sum_z p_z^\gamma\right)^2
 \gtrsim_\gamma
 \min\left\{1,\left(\frac{\log(S-1)}{K N^2}\right)^{\gamma/2}\right\}.
 \qquad (1)
```

[Definition 2, pp. 7–8](https://arxiv.org/pdf/1607.07516v1#page=7) maximizes the mutual information between the input pair and the referee’s view over **all input priors**, including dependent ones. Private-coin simultaneous messages are allowed. Theorem 2 requires leakage $`\Omega(\sqrt{d})`$ for equality of two $d$-bit strings at fixed worst-case error at most $`1/4`$. Its logarithmic subtractions are negligible for large $d$. For bounded positive $d$, use the prior with two equiprobable input pairs giving opposite answers. The information in a decision with error at most $`1/4`$ is then at least $`1-H_2(1/4)`$ bits, with $`H_2`$ binary entropy. The theorem charges information even when message lengths are unrestricted.

**Input and loss.** Use $`d=\lfloor\log_2(S-1)\rfloor`$, label the strings by distinct nonzero symbols, and reserve symbol zero. For $`0\lt t\le1`$ put $`p_x=(1-t)\delta_0+t\delta_x`$, with $`\delta_x`$ point mass. On the mixture $`(p_x+p_y)/2`$, equality and inequality of the two inputs give power sums separated by $`g=(1-2^{1-\gamma})t^\gamma`$. At $`t=1`$ this is a point versus a uniform pair. At smaller $t$ both have a common background. Risk less than $`g^2/64`$ gives worst-pair error at most $`1/16`$ by the midpoint decision. No prior on the letters depends on the realized seed.

**Accounting for the public seed.** One must remove the coin shared by both senders before invoking the theorem. Write the seed law as a uniform square table of side $`m=\lceil\sqrt{32K}\rceil`$ up to TV at most $`1/32`$. Indeed, round the probabilities times $`m^2`$ to integer counts summing to $`m^2`$, each within one. Independent uniform row and column indices select the approximating law at their intersection.

For this comparison the first sender’s message consists of its row index and independent blocks of all $n$ reports under $`p_x`$, one per row entry using that entry’s seed. The second sender’s message uses its column and $`p_y`$ in the same way. The indices are independent of the inputs. From the intersection blocks the referee takes one of the two reports at each user position by an independent fair choice. The resulting joint law conditional on the indices is exactly the product of that seed’s kernels on iid samples from $`(p_x+p_y)/2`$. This uses noninteraction. A single selector for the whole block would instead give a mixture of two products. The table approximation adds at most $`1/32`$ to the error.

**Leakage and arbitrary spaces.** At any user and seed write $`Q_z`$ for the output law at symbol $z$. Pure privacy gives $`|dQ_x/dQ_0-1|\le e^\alpha-1`$ almost surely. Thus the divergence in bits of a message coordinate from the common reference obeys

```math
 D_{\mathrm{KL}}\big((1-t)Q_0+tQ_x\ \Vert\ Q_0\big)
 \le t^2(e^\alpha-1)^2/\log 2
 \lesssim t^2\alpha^2 ,
```

where $`D_{\mathrm{KL}}`$ denotes ordinary KL with base-two logarithms. This follows by bounding natural-log KL by chi-square divergence. Condition on the row and column. Use the product reference with symbol zero throughout both messages. Independence given inputs and indices makes the divergences add over all $`2mn`$ coordinates. Average divergence to a common reference upper bounds mutual information for every input prior. The two indices and referee coins are independent of the inputs. Hence leakage is $`O(mNt^2)`$, including **all** unused blocks. Approximate privacy with a positive additive slack does not supply this density-ratio bound.

For general measurable reports one may first restrict the decision to finite partitions. Under the sum of the finitely many input-pair laws of the two messages, the acceptance probability function can be approximated in mean absolute error below $`1/32`$ by a $`[0,1]`$-valued function constant on a finite rectangular partition. This follows by simple-function approximation and density in measure of the rectangle algebra in the product sigma algebra. It holds simultaneously for each input pair because each law is dominated by the sum. Refining the finitely many sides separately gives finite messages with no increase in information and total error below $`1/4`$. Finite random choices may also be approximated to arbitrary extra accuracy within the strict slack.

**Comparison.** Theorem 2 now requires $`\sqrt{\log(S-1)}\lesssim\sqrt K\,Nt^2`$. Take

```math
 t=\eta\min\left\{1,\left(\frac{\log(S-1)}{KN^2}\right)^{1/4}\right\}
```

with a sufficiently small universal $`\eta\gt0`$ to contradict that requirement. The risk must be at least $`g^2/64`$, giving (1). Thus the square root loss in the number of seed values is already enough in the prior theorem’s information metric. The corresponding seed length for a fixed bit budget $b$ enters through $`K\le2^b`$.

## What the estimation and testing references cover

- [Issartel v1, Section 1.1, Remark 1 and (2)](https://arxiv.org/pdf/2611.25063v1#page=3) requires independent reports conditional on the sample vector, with arbitrary measurable spaces and no seed shared across users. This is the $`K=1`$ comparison. [Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=14) asks about improving logarithmic factors in two regimes. The first line of [(18)](https://arxiv.org/pdf/2611.25063v1#page=13) also requires $`n\gtrsim\log S`$. For fixed privacy and $`\log S\asymp N^2`$ that hypothesis fails. [Corollary F.2](https://arxiv.org/pdf/2611.25063v1#page=33) gives a decaying lower expression there for $`1\lt\gamma\lt2`$. The constant obstruction from (1) at fixed $K$ concerns this very large alphabet range.
- [Butucea and Issartel v2, Theorem 2.4](https://arxiv.org/pdf/2107.03940v2#page=9) give dimension-independent quadratic risk bounds at fixed $`\gamma\gt1`$ with **sequential interaction**. The second group can use the first group’s outputs. [Their discussion, pp. 11–12](https://arxiv.org/pdf/2107.03940v2#page=11) asks about the gap from noninteractive procedures. Independent public randomness cannot carry those earlier outputs.
- [Bravo-Hermsdorff et al. v1, Algorithm 5, Theorem 6.1 and Section 6.1](https://arxiv.org/pdf/2305.07751v1#page=9) use a server-supplied common random function with a separate label per pair of users and private randomized response. With one returned bit, their stated high-probability Gini estimate concerns $`1-F_2`$, hence additive estimation of $`F_2`$ with sample scale $`\widetilde O(1/(\alpha^4\varepsilon^2))`$. Collision entropy itself is $`-\log F_2`$ and has a different guarantee. The random function is sampled across users. One response bit does not limit the shared function to one bit or one choice. [Busa-Fekete and Syed, Section 4.3, note 2](https://arxiv.org/pdf/2504.13804v1#page=5) explain the earlier sample-complexity correction.
- [Busa-Fekete and Syed v1, Mechanism 1, Theorems 1–3 and Corollary 1](https://arxiv.org/pdf/2504.13804v1#page=4) broadcast group assignments and a common random hash, with independent private salts and one returned sign per user. Their estimation theorem has Poisson group sizes, approximate $`(\alpha,\beta)`$ privacy for the transcript, and high-probability relative or translated additive error at exponent two. The private salt range is not the support size of the shared hash. The pure-privacy lower theorem concerns absolute error and the dependence on privacy and accuracy. It has no seed tradeoff. The later sequential tests ask a different question.
- [Acharya et al. v1, Theorem 4.6](https://arxiv.org/pdf/1907.08743v1#page=17) and [Theorems 5.7–5.8](https://arxiv.org/pdf/1907.08743v1#page=24) price limited public bits for distributed goodness-of-fit under communication or privacy constraints. The private problem tests proximity to a specified distribution in TV, with uniformity as a lower-bound case. An arbitrary alternative far from uniform need not produce a constant power gap. For example the uniform law on half the letters has TV $`1/2`$ from uniform for even $S$, yet the difference of power sums is $`(2^{\gamma-1}-1)S^{1-\gamma}`$. These testing bounds alone do not give (1).

## Remaining scope

[VALUE’s shared-randomness upper bound](j20-value-private-powers.md) at `904284410` for $`1\lt\gamma\lt2`$ is a separate input to the stated separation. It uses $`O(\log S\log N)`$ public bits and $`O(N^{3/4})`$ report bits to claim risk $`O_\gamma((N\log^3 N)^{1-\gamma})`$ in the large-alphabet regime. Its [independent check](j20-check-private-powers.md) is separate. The equality theorem gives no such upper bound and no complete answer to Section 5.4. The necessity of many possible seeds follows from (1) wherever the claimed vanishing rate is required.

I searched private and public randomness in collision estimation, Gini entropy, frequency moments, limited shared randomness for testing, and simultaneous equality information leakage, including `python3.13 -B graph/search_archive.py '"equality" "information leakage" "SMP"' --source note --limit 4`. I stopped at direct external entailment of the lower bound. Priority for an explicit statistical formulation or this particular transfer remains open. This is an external status record with a hand comparison of hypotheses and resources. It supplies no verification of the internal proof or new estimator.
