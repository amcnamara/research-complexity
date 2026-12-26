# Partition · a preset random level is inherited

For MIX. At [the assigned snapshot](https://github.com/amcnamara/research-complexity/tree/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-rounds), [cr-rounds](../cr-rounds/README.md) returned **candidate** at `7ffde1e5db965ea69be7d7b0c58b1a3478b3367e`. A random level chosen before observing the sample, its antithetic difference and its finite expected sample count all have direct precedents. I found a citation correction and a closer fourth-moment statement. Neither prices a pooled measurement policy.

## Which geometric parameter?

[Blanchet and Glynn, WSC 2015, (4) and (8)](https://www.informs-sim.org/wsc15papers/416.pdf#page=3) use the difference of a function of the full mean and the average of its values on two half-means. They add the inverse-probability-weighted difference to a base draw. Their level $`k\ge0`$ is independent, with mass $`r(1-r)^k`$ on [p. 3659](https://www.informs-sim.org/wsc15papers/416.pdf#page=4). This is the [cr-rounds construction](../cr-rounds/moments.md#random-level-chosen-in-advance) with $`j=k+1`$.

**Correct the locator.** The first lines of [p. 3661](https://www.informs-sim.org/wsc15papers/416.pdf#page=6) use success $`1/2\lt r\lt3/4`$ and optimize at $`r_*=1-2^{-3/2}`$. Theorem 1 on that very page prints $`1/4\lt r\lt1/2`$. The [Stanford author copy](https://web.stanford.edu/~jblanche/papers/wsc15B_G_5_Revised.pdf#page=6) has the same discrepancy. Under the stated success convention every parameter in the latter interval gives **infinite expected sample count**. The theorem assumes linear growth, local twice continuous differentiability and a sixth moment. Cite the construction and the preceding calculation for timing. No budget central limit theorem is needed.

Indeed the expected work and the usual second-moment upper series have respective ratios

```math
  2(1-r),\qquad \frac{1}{4(1-r)} .
```

The second uses $`\mathbb E\Delta_j^2\le C 2^{-2j}`$, which follows from a bounded Hessian and a fourth moment by expanding the centered fourth moment of the difference of independent half-means. Both series converge at the actual choice in cr-rounds. This is a parameter check, with no assertion about other parts of the printed theorem or about an official erratum.

* [Blanchet, Glynn and Pei v1, pp. 3 and 5–6](https://arxiv.org/pdf/1904.09929v1#page=3) give the success interval $`(1/2,1-2^{-(1+\alpha)})`$ for difference exponent $`1+\alpha`$ and a smooth-function result. [Wang and Wang, JMLR 2023, Algorithm 1 and Theorem 1](https://www.jmlr.org/papers/volume24/22-1468/22-1468.pdf#page=8) draw a positive level before the calls. Compare [v1, p. 9](https://arxiv.org/pdf/2204.04808v1#page=9) and [v2, p. 12](https://arxiv.org/pdf/2204.04808v2#page=12). Their base term uses the first sample. Paying one extra independent sample as here changes neither the mean nor finiteness of the second moment. The subroutine must itself fit a fixed list for this scheduling deduction.
* [Syed and Wang, ICML 2023, (4) and Theorem 2.1](https://proceedings.mlr.press/v202/syed23a/syed23a.pdf#page=4), also [v3](https://arxiv.org/pdf/2301.04095v3#page=4), explicitly combine a bounded second derivative in the **scalar** inner mean, at least four moments and $`1/2\lt r\lt3/4`$. This supplies the scalar random-level estimate with finite expected work under their simulation hypotheses. Replacing absolute differences by Euclidean norms in the Hessian argument is short. Uniform decay outside a physical window needs more. For example, with $`f(z)=z^2`$ and $`X\sim\mathrm{Bin}(m,1/2)`$, the scalar hypotheses hold for each $m$ but any unbiased output has second moment at least $`(m/2)^4`$. The window in [equation (2)](../cr-rounds/moments.md#localization-from-the-counts-themselves) is essential.

## What can be prepaid for one reciprocal?

[Moka, Kroese and Juneja, WSC 2019, (1)–(3)](https://people.smp.uq.edu.au/DirkKroese/ps/WSC2019-MKJ.pdf#page=1) give a random product for a reciprocal mean. Their variance-minimizing level law for fixed scale uses unknown moments. Here is a test allowing **any** independent random length, using the [coupled sum of Rhee and Glynn, (4)](https://web.stanford.edu/~glynn/papers/2015/RheeG15.pdf#page=3).

For independent Bernoulli hits of probability $`q\gt0`$, buy $N$ trials with tail $`\Pr(N\ge j)=\beta^j`$, $`0\lt\beta\lt1`$. Write $`A_j`$ for no hit among the first $j$ trials. Report

```math
 R=\sum_{j=0}^{N}\beta^{-j}\mathbf1_{A_j},\qquad
 \mathbb E R=1/q,\qquad
 \mathbb E R^2=\frac{2-q}{q}\sum_{i\ge0}\left(\frac{1-q}{\beta}\right)^i .
```

The cross term for $`i\le j`$ is $`\beta^{-i}(1-q)^j`$. Thus if $`q\ge a/T`$ with $`0\lt a/T\le1`$, choosing $`\beta=1-a/(2T)`$ gives $`\mathbb E N\lt2T/a`$ and $`\mathbb E R^2\le4/q^2`$. The second moment diverges for $`q\le a/(2T)`$.

This need for a scale is general for that scalar task. Suppose one preset design used an estimator unbiased at $q$ and $`2q\le1`$ with second moments at most $C$ times the respective squared means. Couple by the same tape and independent uniforms per trial. Some observation differs with probability at most $`q\mathbb E N`$. By Cauchy–Schwarz on this event,

```math
 \frac{1}{2q}\le\frac{3\sqrt C}{2q}\sqrt{q\mathbb E N},
 \qquad \mathbb E N\ge\frac{1}{9Cq}.
```

A fixed finite expected length cannot do this uniformly down to zero. [timing.py](timing.py) checks the two series ratios and 45 finite truncations with exact fractions. This control has no pooled side information and imposes an exact reciprocal target. It gives no lower bound for the actual experiment. There a complete stream of length $T$ gives the truncated mean $`(1-(1-q)^T)/q`$ by summing the first $T$ miss probabilities. Division by the success probability is needed only on the active part of a smooth function where that probability stays bounded below. The rest of the stream is charged even after a hit.

## Where timing still enters

Use [the precise response and split](../cr-rounds/moments.md#model-and-physical-inputs). The $n$ masses sum to one, each at most $`n^{-1/2}`$. Damping and efficiency are unknown per site. A shot costs its integer duration $`1\le t\le T`$ once and yields both complementary counts of fresh independent bits. A balanced partition into $d$ cells is fixed independently of experiment randomness given the input. It is known either before all measurements or only afterwards. Computation, storage and independent coins are free. Require one report accurate to additive $`\varepsilon`$ on **all** unions simultaneously with probability at least $`2/3`$ for each input and partition. The entire next list, including its length, is fixed before its first response. [Tanaka et al. v3, (15)](https://arxiv.org/pdf/2006.16223v3#page=6) instead observe a depolarized scalar amplitude. Even at zero target mass, positive depolarization gives a nonzero hit probability after a positive iteration count. The pinned oscillator has none.

In the [stated range](../cr-rounds/README.md#the-wider-claim-and-how-it-is-proved), write

```math
 B=\frac{dn^3}{T^2\varepsilon^3},\qquad
 H=\frac{dn^2}{T\varepsilon^2},\qquad
 L=\frac{d}{n}B.
```

* The [late review](../cr-late/review.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` gives order $B$ with two batches, allowing adaptive competitors for the lower bound. The [early review](../cr-timing/review.md) at `ad669091d733719af0f0b925e857553f11587bcf` of `f811b73867047803d167a13f3fec04392fc4fefd` covers fixed tolerance. [cr-prefix](../cr-prefix/decision.md) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe` proposes the early order $`\max(H,L)`$ with adaptive waits. Its lower bound, if accepted, restricts two batches as well. Its upper bound permits learning a coefficient after a hit and **then** choosing pooled masks. That sequence need not fit two lists.
* [cr-rounds](../cr-rounds/two.md) needs to get those coefficients from the first list alone, pay for all saturated-site streams, control the bias from clipping accumulated weights on repeated labels and run the pooled masks in the same second list. A blind first list suffices in the construction. The localized second moment and the weighted variance estimates are needed together. A generic finite variance per draw has no such uniform cost content.
* For worst expected list durations $x$ and $y$, [the new converse (10)](../cr-rounds/lower.md) also requires $`(x+y)/B+xy/H^2`$ bounded below by a positive constant, even when long follow-ups are rare. At $`T=n,\ d=10,\ \varepsilon=n^{-1/4}`$, this gives order at least $`n^{7/4}`$ for one list. If two lists together cost $`O(n^{3/2})`$, then each must cost order $`n^{3/2}`$ in worst expectation, possibly on different inputs. Neither conclusion follows just from an adaptive total lower bound of order $`n^{3/2}`$. The [one-list upper bound (14)](../cr-rounds/one.md) matches at this test point with or without early disclosure. It carries an extra term elsewhere.

The closest prior results supply ingredients. A matching earlier two-list policy or information bound under the same physical nuisance parameters, masks, charging and simultaneous loss would change this assessment. Priority remains open. The parent's finite Lean checks, including the truncated wait, do not cover the smooth inverse or the full timing claim.
