# Which measurements can produce the fixed calibrated bit?

TIMING · `j20-timing-readout-application` · 20 December 2026 UTC · start `de60d37ac`. External applicability check under the [measurement benchmarks at `0d02ecf6b`](../2026-12-20-external-benchmarks.md). I knew the full-word mitigation comparison before this search and predicted that the relevant distinction would be access to labeled bits at the instant of compression.

**Decision.** Among the protocols below, Bravyi et al. expose the raw data required to compute the bit. Their reported experiments do not establish the remaining source, calibration and loss premises. Bugu has an anonymous total with symmetric preparations, but in the independent dephasing model the total already carries all the statistical information in the outcomes. Islam et al. recover spin-count probabilities from a different, aggregate optical record. I found no documented experiment in this comparison to which the exponential sample saving transfers.

## Operational test

[VALUE `a3bd32317`, (1) and (9)](j20-value-fixed-readout.md) concerns independent repetitions. Each clean binary word $X$ is uniform given $`K=|X|`$, whose unknown distribution on $`0,\ldots,n`$ is arbitrary. Each site independently maps zero to one with probability $`a_i`$ and one to zero with probability $`b_i`$. Both rates are supplied before the measurement rule is fixed. For a fixed $`c\gt0`$ the condition is

```math
 d_i=1-a_i-b_i\gt0,\qquad D=\prod_i d_i\ge n^{-c}.
```

The device must see the **aligned noisy word** $Y$ before deletion. It returns $`T=|Y|`$ and a sign drawn with fresh private randomness, with plus probability $`(1+f(Y))/2`$. The calibrated $f$ stays fixed over shots. It may depend on which sites fired. A record processor receiving only $T$ cannot in general perform this operation. The loss is TV at most $`1/8`$ for the **whole clean count distribution**, with probability at least $`2/3`$. Shot count is polynomial under the stated criterion. Calibration, table selection and processing are uncharged. The proposed finite table search has no efficient design guarantee.

[The checked one-site separation `987f871e9`](j20-check-asymmetric.md) specializes to one exceptional receiver with $`a=0`$ and $`b=n/(n+\lfloor n/10\rfloor)`$, all others perfect. Here $`D\to1/11`$. The extra bit can simply be the output of that named receiver. Conditional on that bit and the total, the other outputs are uniform given their sum. Discarding the tag can cost exponentially many repetitions. This is a worst-case comparison on that device and the same preparation family. It does not give an exponential advantage for every device satisfying the product bound.

## Three primary protocols

### Site-resolved outcomes

[Bravyi et al., Section III, Lemma 1 and (2)–(5)](https://arxiv.org/pdf/2006.14044v2#page=3) use the observed bit string on every shot. Their independent tensor product model permits site-dependent asymmetric rates. At this point in the data path an encoder with the supplied rates could compute the noisy total and sample the specified sign before discarding the string. The bit saves retained information compared with the full string. It does not avoid the need for local access to the original aligned readout.

With the full string and exact independent channels, their lemma already applies to each bounded indicator of a clean count. Its inverse column norm is at most $`D^{-2}`$ by the site bound in VALUE. Thus the full-record reference allows polynomial sample recovery at the same histogram target under the product condition, even without exchangeability. For example, the coordinate standard deviations after $M$ shots bound the expected sum error by $`(n+1)D^{-2}/\sqrt M`$. Projecting to a nearest histogram in sum norm bounds TV by this sum error before projection.

[Section V, (19)–(20)](https://arxiv.org/pdf/2006.14044v2#page=5) estimates readout parameters from separate basis-state trials. [Section VI and Figures 2–3](https://arxiv.org/pdf/2006.14044v2#page=6) compare tensor product and correlated noise fits and report graph-state stabilizer and fidelity experiments. The TV comparison is between noise matrices over possible inputs. It does not certify TV error on a recovered clean histogram. The experiment supplies neither an exchangeability guarantee for each actual measured state and basis nor an exact independent calibration with the required scaling. Its native record already retains more information than the compressed pair.

### Anonymous outcomes with a common channel

[Bugu, Section 2, Figure 1 and (1)–(5)](https://link.springer.com/article/10.1007/s11128-026-05404-w#Sec2) uses a common transverse basis and retains only the number of plus outcomes. The coherent single-excitation state and the incoherent uniform single-excitation mixture are permutation invariant. Equal local measurements therefore give exchangeable ideal words. The independent phase-flip realization in (4) interchanges the transverse plus and minus outcomes at each affected site. On these data it acts as identical symmetric bit noise with $`a_i=b_i=\lambda`$. At fixed $`0\lt\lambda\lt1/2`$ the product $`(1-2\lambda)^n`$ decays exponentially.

Even when the flip rate decreases sufficiently for the product bound, the noisy words are still exchangeable. Given any observed total $t$, a receiver can generate a uniform word of weight $t$ and sample the sign from that word. Equivalently its conditional plus probability is

```math
 \frac{1}{\binom nt}\sum_{|y|=t}\frac{1+f(y)}{2}.
```

This kernel does not depend on the hypothesis or on any unknown clean count weights. Hence there is no statistical gain from that bit in this common-channel setting. The published protocol forbids access to labeled outcomes and measures binary discrimination by Chernoff information. It does not ask for uniform recovery of an arbitrary clean histogram. The observation argument concerns the independent phase-flip realization, without inferring an independent detector model from an effective coherence parameter alone.

### Aggregate fluorescence

[Islam et al., experimental setup, p. 2](https://site.physics.georgetown.edu/`jkf/publications/scale_ion_naturecommun_2011.pdf#page=2) use a photomultiplier tube for spin-dependent fluorescence. [Their detection analysis, pp. 5–6](https://site.physics.georgetown.edu/`jkf/publications/scale_ion_naturecommun_2011.pdf#page=6) fits probabilities of the number of bright ions using photon distributions, with fitted bright and dark means, background and beam fluctuations. This is a concrete use for a count distribution. The measured photon total is a different random variable from the number of ones in an aligned binary detector word. The documented apparatus offers no such word to a compressor at that step. A bit computed on the photon total alone is a postprocessing of the existing data. Neither the calibrated independent binary channels nor the uniform TV guarantee follows from this fit.

## Scope

I searched the project archive for anonymous histogram measurements and the literature for trapped-ion spin-count recovery, anonymous transverse measurements, collective fluorescence and readout mitigation. These are protocol comparisons, with no new proof check or hardware test. A deployment comparison would need a verified exchangeable source or a calibrated random permutation **before** heterogeneous noise, measured calibration uncertainty and correlations, and access to the aligned signals before retention is restricted. Shuffling the noisy outputs afterward cannot change which site corrupted which input. Any comparison would also need the same clean histogram loss and a matched budget for calibration and acquisition. This search stops at the specific mismatches above.
