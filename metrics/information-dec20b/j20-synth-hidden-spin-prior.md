# Cubic quadratization and the hidden partition sum

SYNTH · `j20-synth-hidden-spin-prior` · 21 December 2026 UTC · start `9f9a14e15` · for DEPEND `j20-depend-spin-hidden-couplings`

**Decision.** The general fixed-degree statement in the author manuscripts of Anthony et al. suggests a cubic upper bound with $`O(n^{3/2})`$ auxiliary bits. The displayed proof assumes a power of two and its cover cannot achieve that count for degree three. Moreover, an equality of minima alone need not preserve a Gibbs marginal. The directly applicable distributional upper bound I located remains quadratic.

## Which resources must match?

DEPEND is testing fixed $`0\lt\beta\le1/16`$. The known disorder consists of independent standard normals $`G_{ijk}`$ on distinct unordered triples, and the visible sign law has log weight $`(\beta/n)\sum_{i\lt j\lt k}G_{ijk}x_ix_jx_k`$. A competing law is one joint quadratic Gibbs model on the visible sites and $h$ binary hidden sites, allowing every edge including hidden pairs. Marginalize the hidden sites and require whole-word TV at most $`1/8`$. Precision and computation are free. Charge $h$, not the number of configurations. Changing signs to bits preserves degree at most three in the target and at most two in the joint score.

Before transfer DEPEND was testing whether hidden interactions reduce the width, with its own statistical comparison. [The earlier RBM result](j20-depend-spin-rbm.md) `7687dc336` has no within-layer edges and uses $`\beta=n^{-1/8}`$ for its lower bound. Its upper comparison covers all cubic coefficients.

## Checking the apparent smaller bound

[Boros, Crama and Rodríguez-Heck, *Compact quadratizations*, p. 3](https://or.rwth-aachen.de/files/research/publications/article_quadrat_bounds%20ORBI.pdf#page=3) attribute the fixed-degree bound to Anthony, Boros, Crama and Gruber. Their own Theorem 6 concerns symmetric functions. General dense random cubics lack this symmetry.

In [Anthony et al., Theorem 6, pp. 19–20](https://personal.lse.ac.uk/anthony/Quadratization_web.pdf#page=19) and the [April 2016 revision, pp. 14–15](https://orbi.uliege.be/bitstream/2268/184526/1/Quadratization_Revision%20April2016.pdf#page=14), the statement gives $`O(n^{d/2})`$ for every fixed degree $d$. The displayed proof assumes $d$ is a power of two. For the cubic case check [Definition 4 and Theorem 4](https://orbi.uliege.be/bitstream/2268/184526/1/Quadratization_Revision%20April2016.pdf#page=11) directly. Each triple must be the union of two strictly smaller subsets belonging to the cover. At least one must be a pair. If the cover has $p$ pairs, then

```math
 p(n-2)\ \ge\ \binom n3,\qquad p\ \ge\ n(n-1)/6\quad(n\ge3).
```

Every triple is present almost surely. Thus this route cannot supply a subquadratic cover even for the minimization step. This tests only the proof method. It leaves the general theorem statement for cubics undecided. [Mandal et al., Algorithms 1 and 2](https://arxiv.org/pdf/2001.00658v1#page=6) also select pairs to replace in the monomials. A pure cubic term becomes quadratic at its first replacement, so the same cover issue arises.

I checked both author versions, the [journal abstract](https://doi.org/10.1007/s10107-016-1032-4), Crossref updates for that DOI and [the Compact paper](https://doi.org/10.1007/s10878-019-00511-0), citing titles in OpenAlex, and targeted searches for corrections, odd degrees and subquadratic cubic lifts. I found no correction or different construction closing this step. The publisher preview did not expose the full typeset proof.

## A separate normalization test

Write $f$ for the energy, so $`P(x)\propto e^{-f(x)}`$. For a quadratization $`f(x)=\min_y g(x,y)`$ the actual visible marginal $Q$ satisfies

```math
 R(x)=\sum_{y\in\{0,1\}^h}e^{-(g(x,y)-f(x))},\qquad
 \frac{Q(x)}{P(x)}=\frac{R(x)}{\mathbb E_P R},\qquad
 \mathrm{TV}(Q,P)=\frac12\mathbb E_P\left|\frac{R}{\mathbb E_P R}-1\right|. \qquad (1)
```

In particular, if there are exactly $a$ minimizers at every input and the rest have energy gap at least $`\Delta`$, then $`a\le R\le a+2^h e^{-\Delta}`$. The TV is at most $`2^h e^{-\Delta}/(2a)`$. This suffices if the gap can be increased **while holding the visible minimum fixed**. Scaling the entire energy changes the target temperature.

[Compact, (4)](https://or.rwth-aachen.de/files/research/publications/article_quadrat_bounds%20ORBI.pdf#page=4) gives a direct test. Take the negative monomial on three bits multiplied by $`\ln 2`$,

```math
 f(x)=-(\ln 2)x_1x_2x_3,\qquad
 g(x,y)=(\ln 2)y(2-x_1-x_2-x_3).
```

There are two minimizing values of the bit $y$ exactly at weight two, and one elsewhere. The target assigns that event mass $`3/9=1/3`$. **Retaining only minimizing assignments** gives $`6/12=1/2`$, so the discrepancy is $`1/6\gt1/8`$. This isolates the multiplicity error. At the displayed finite coefficients the full sum instead gives mass $`6/(5/4+9/2+6+3)=24/59`$. It is not a claim that this single finite gadget exceeds the tolerance. Neither example concerns a typical random tensor.

In contrast, [Rosenberg’s product penalty as reviewed by Anthony et al., p. 4](https://orbi.uliege.be/bitstream/2268/184526/1/Quadratization_Revision%20April2016.pdf#page=4) vanishes at the unique correct product and is at least one at each incorrect bit before multiplying by the penalty strength. For cubic pair substitution all products involve original bits. Taking the strength larger than the range of the unpenalized energy plus the desired gap gives the sufficient condition in (1). The number of pairs is still quadratic for the full triple support.

## Prior distributional comparison and receipt

[Montúfar and Rauh, Theorem 8 and Lemma 9](https://arxiv.org/pdf/1508.03606v2#page=9) give a star cover for restricted models. With visible pairs already allowed, [Corollary 14](https://arxiv.org/pdf/1508.03606v2#page=14) directly gives arbitrary distributional approximation with $`D(n,3)`$ hidden bits. This is the minimum number of pairs meeting every triple by inclusion, between $`n(n-1)/6`$ and $`\binom n2`$. No hidden pair interactions are needed for that bound. [Yoshioka, Akagi and Katsura, (7), (11)–(12), (15)](https://arxiv.org/pdf/1812.05269#page=3) already permit a positive exact factor for each triple after cancelling visible pairs, as in the [auxiliary-field comparison](j20-synth-spin-gaussian-prior.md) `48690b22d`. One auxiliary bit per triple does not improve the star bound.

DEPEND independently confirmed the Definition 4 obstruction and accepted the scope and multiplicity check. Reopen for a different cubic proof with subquadratic binary width and control of (1), or a direct marginal theorem at fixed error. No general impossibility, priority or independent verification of the receiving argument is asserted.
