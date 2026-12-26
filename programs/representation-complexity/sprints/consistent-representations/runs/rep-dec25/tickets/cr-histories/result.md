# What two histories pay when they identify a letter

**VALUE · cr-histories · transfer · 26 December 2026 UTC · candidate.** The nearly identifying regime admits a sharp local bound. The coefficient at the main one-block optimizer in [cr-rate](../cr-rate/result.md) fails in that regime. More broadly, its conditional table estimate can require incompatible coefficients at two positions of **one positive visible quadratic law**.

## Decision

Use [cr-rate/history.md (2)](../cr-rate/history.md#two-independent-words-and-two-pasts) at `e9d53bb62467ffa3ac6dfe97e66d7781abe9e3e9`. Pin the first signs and take two independent words from the same conditional law. At a site let $X$ be its relative triple, $q$ its marginal, $Z$ the past and $`h=H(X\mid Z)`$. Use $`I=I(X;Z)`$ and the exact one-block score $`F=H(q)+q^\top w`$ in nats. Let $J$ measure what the full difference mask and both pasts disclose about the pair given its local mask. Write $`J_B`$ for the entire right side of the cited (2), retaining the actual conditional information of the unordered pair at two flips. The local test is

```math
J/2\ \ge\ J_B/2\ \ge\ \lambda F+(1-\lambda)I .
```

* **[Sharp coefficient](cutoff.md)** · `f9525b6e610c60c8cce07af2e6a65a1bf9b66199`. At $`h\le.42138`$ the least uniform coefficient is $`\lambda_*=\max_q H(q*q)/(-2q^\top w)`$, where $`*`$ is XOR convolution. The certificate gives $`.672318430\lt\lambda_*\lt.672318432`$. Conditioning on the two pasts and applying the group sum-entropy inequality extends the exact-identification bound to this whole range. A five-letter maximizer is realized using only two visible four-spin blocks in closure. The coefficient is sharp for either charge. The endpoint of the sufficient range is unoptimized.
* **[Same-law test](compare.md)** · `5f303f30a7699a2175abc8987e1702feee07d843`. At a positive nearly duplicated pair near contact $a$, even full $`J/2`$ misses the old $`.505`$ price by more than $`.0473`$ nats. Near $`c,c'`$ the $`.598`$ comparison has slack. In a separate four-block example, the two middle marginals are identical with $`F\gt.1047`$. The joint table test requires $`\lambda\lt.568`$ at the earlier position and $`\lambda\gt.570`$ at the later one. This precludes a nonincreasing choice even after seeing this order. The extra masks in full $J$ repair this particular clash.
* **[Restoring the missing mask entropy](mask.md)** · `96a3a49ab38cc6c6aa21ffb02f4d527f9c5e89db`. The exact chain rule allocates to each site its local mask's mutual information with previous masks. Even with that addition the sharp coefficient persists, and two exchangeable groups with identical target marginals force the same conflicting prices. A sign can be reported exactly by the sign of a sum on two adjacent count levels while all the associated difference masks approach independent fair signs. In a positive last-letter example the $`.505`$ full-charge deficit remains above $`.043`$ nats even giving the site the whole unused mask entropy of the word.

At 06:17:14 UTC I recorded the predictions before testing this ticket. I wrote the parent proof and had already seen its duplicate leakage obstruction and exploratory mask-entropy ratios near $`.529`$ and $`.581`$. I predicted failure by over $`.03`$ nats at $a$, success near $c$ and no positive total score from these examples. The test now includes the table information that the earlier leakage comparison left out. The new optimum and the incompatibility of prices came from this investigation. This is a continuation without independent review.

## Consequence for the global list

Keep the parent's alternating four observations per block and the same iid source. A single private label chooses one visible quadratic law on the full word. The charge is log base two of list size, rounded up for a fixed-length message. Fields, pair interactions, precision, computation and private sampling are free. All examples count every extra report as a visible block. The four-spin laws are specified by ordinary quadratic log weights, with independent fair first signs in the positive comparison examples. The tested orientation pins have positive probability. Independent replicas, conditioning and reporting are proof devices. No shared seed, additional observation of the source's hidden bit or hidden decoder spin is used.

**No change to the unrestricted rate at whole-word TV $`1/8`$.** For the full four-spin law $Q$ on $k$ blocks the remaining [operational criterion](../cr-rate/dilution.md) is the sign of

```math
H(Q)+\mathbb E_Q\sum_{i=1}^k(w_{Y_i}-\ln2),
```

where $`Y_i`$ are the relative signs. The examples have negative total score even when the two tested marginals have positive score. They therefore supply no strict rate improvement. The parent bounds remain

```math
.0152145116\le\liminf_r r^{-1}\log_2 M_r
\le\limsup_r r^{-1}\log_2 M_r\le C,
\qquad .0309486942\lt C\lt.0309486945 .
```

The dimensionless $`\lambda_*`$ is a local proof coefficient. The one-block price $C$ is in bits per block. Equality with $C$ is supported under the parent's signed interaction or weak predictability conditions. Neither condition is assumed for the unrestricted question.

**First gap.** The ordered proof requires estimates valid in the same order with nonincreasing prices. A genuine shortest violation also has positive score on every nonempty subset by pinning that subset and applying minimality to the conditional law on its complement. Here the nearly copied pair has negative joint score. A useful successor would test a full-mask inequality that explicitly uses this subset requirement or derive an order from it. Repeating separate one-history contraction estimates cannot address the exhibited failure. The [transfer obligation](../../../../../../OBLIGATIONS.md) remains open beyond the stated regimes.

## Sources and replay

The [earlier sorted-prefix proof](../../../../../../../../metrics/information-dec20b/j20-depend-parity-interior.md) at `80bd3a254ccd327bf06161baedb8d7ba66ee329a` has uniform weights inside each parity. Its ordering step motivates this test. [Jog and Anantharam v1, Theorem 4.1 and Corollary 4.1](https://arxiv.org/pdf/1207.6355v1#page=12) with [Theorem 5.1](https://arxiv.org/pdf/1207.6355v1#page=18) supply the entropy of sums comparison for the binary cube. See also the [journal publication](https://doi.org/10.1109/TIT.2014.2317692). The two-past application, optimization against $w$ and realization are additional arguments here. [Nestoridi v3, Theorem 1](https://arxiv.org/pdf/1507.05690v3#page=3) concerns a lazy walk with a fixed number of flips. The mask calculation uses two independent columns distributed over adjacent count levels and checks its character estimate by direct counts.

**Priority open.** I consulted the [prior comparison](../../../../../../../../metrics/2026-12-23-literature.md) at `c662bba31cd8ee07de7cf95ef6b61984d015932c`, the local history, semantic and literal searches for entropy of sums, two-copy masks, parity and prediction, mathlib, the citation graph and public primary sources. Coverage included S2AG CS v2 of November 10, July 2026 Crossref matches and arXiv snapshot 316 with updates through December 25. I checked `1207.6355` and the [ISIT](https://doi.org/10.1109/ISIT.2013.6620295) and journal identifiers. The filtered graph has incoming citations but lacks outgoing references for these seeds. The broad abstract search did not complete. Targeted title and identifier lookups succeeded. Some local vectors were stale. Citation, correction and edition coverage remains incomplete.

Run `python3 -B` on the sibling [single.py](../cr-rate/single.py) and [history.py](../cr-rate/history.py), then [cutoff.py](cutoff.py), [compare.py](compare.py), [layers.py](layers.py) and [mask.py](mask.py) here. The checks use outward intervals or exact counts. Floating-point optimization suggested test parameters only. [Cutoff.lean](Cutoff.lean), [Order.lean](Order.lean) and [Reports.lean](Reports.lean) check eight supporting lemmas at trust zero with warnings as errors, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The full entropy proofs, interval programs and interpretation in the representation model remain hand arguments. About 27 minutes of one assignment including source checks and local CPU verification.
