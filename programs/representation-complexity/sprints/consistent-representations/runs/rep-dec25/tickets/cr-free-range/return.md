# Range-free bounds for compatible squares on Boolean trees

TIMING · `rep-dec25/cr-free-range` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · candidate

**Result.** At each fixed bond the exponent in the unrestricted upper bound can be reduced below a square root. There are also polynomial-size constructions with arbitrarily many widely separated scales. The general polynomial claim remains **open**. No exclusion of redesigned targets is claimed.

Take $`n\ge2`$ bits on the leaves of any full binary tree. Put a hidden index of dimension at most $r$ on each edge and nonnegative real entries, zeros allowed, at each vertex. Let $P$ sum the products of entries over hidden assignments. The target is one exact equality

```math
P(x)=\sum_{j=1}^J f_j(x)^2\qquad\text{for every }x .
```

Use signed real scalar amplitudes with smooth sums and compatible products on disjoint scopes, on one freely chosen binary tree. Charge the output length, all explicit self-products and final links. Sharing is allowed. The bounds pay even for separate compilations. The same vector has simultaneous joint ranks bounded by the indicated costs. No construction time, numerical precision, inference or learning result is intended. Single bits and one-dimensional bonds use literal roots.

## Quantitative change

Fix $`r\ge2`$. Write $`\phi=(1+\sqrt5)/2`$ and put

```math
\alpha=\frac{1}{2+\log_r\phi}.
```

* **All weights unrestricted.** The [successive edge cuts](edges.md) give $`2^{O_r(n^\alpha)}`$ total expanded edges. For internal vertices forming a path replace $`\phi`$ by two. At bond two the respective powers are below $0.372$ and equal to $`1/3`$. The earlier [single level of cuts](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md#a-general-subexponential-upper-bound) at `c2bc923ad874277db32fc9a3329ed97e755e965a` gives a square-root exponent for fixed bond. The new bound still grows faster than a polynomial.
* **Any marked subset.** Give $d$ arbitrarily placed vertices unrestricted entries. Elsewhere require the positive-entry ratio within a vertex to be at most $`2^B`$, comparing separately at each observed letter. The bound becomes $`[n(1+B)]^{O_r(1)}2^{O_r(d^\alpha)}`$. For polynomial $B$ this is polynomial even with $`d=O_r((\log n)^{2+\log_r\phi})`$. The same path improvement applies.
* **All local ranges unrestricted, with an output estimate.** One unambiguous nonnegative weighted tree of width $w$ on the source tree, estimating $P$ within factors $`2^{\pm B}`$ pointwise with the same zeros, suffices for $`w^{O(1)}[nr(1+B)]^{O(r^2)}`$ edges. Unambiguous means at most one positive complete hidden assignment per word. In particular polynomial log range of the **output alone** suffices at fixed bond. A deterministic subset computation finds support. Scale it by the smallest positive output, using the zero vector for an identically zero table.
* **Overlapping alternatives.** Apply this last test separately inside disjoint blocks with multiple alternatives per block. Arbitrarily many branching joins are permitted if their outer multilinear combination has one small compatible square circuit on formal pairs as specified in [the substitution rule](lift.md#statement). A product of sums with $`O(\log n)`$ alternatives per block always passes. A common estimate of their sum can be exponentially expensive.

The last distinction is witnessed by [the coupled arms](arms.md). Each link independently takes a copy or a positive full-rank interaction. An unbounded number of arms with arbitrarily strong opposing fields share a center sign. One pin inside each arm, in addition to that center, leaves constant-width estimates. The paired-input circuit uses quaternion multiplication after conditioning on the center. With $h$ graph-based arms and $`n=\Theta(h^2)`$, one unambiguous estimate needs $`2^{\Omega(h)}`$ states on **every** tree even with log distortion $`2^h`$. The polynomial square construction covers all switch settings. This is a separation from one estimate. The mixed differences of logarithms give no such conclusion for sums of overlapping estimates or arbitrary squares.

## How the proof fits together

| Main revision | Evidence | Role in the construction |
|---|---|---|
| `f765a88ac6f0485669a0ea1384e48245596dac93` | [Scalar estimate](gauge.md) | Divide each inside coordinate by the partial estimate and a state-dependent maximum. Splicing maximizing children bounds the normalized coefficients. A floor in the endpoint grid controls tiny internal entries. |
| `f51848f858f5e3d250e74930d5b25159afb0bf6c` | [Substitution](lift.md) | Tighten endpoint intervals. Write each alternative as a difference of two squares with a stronger difference certified by a list. Interpolate once, charging that longer list at just one block per term. |
| `441037b09eeb96bd12af0e11c4696b8141720aff` | [Arms](arms.md) | Force many local comparisons to be hard while retaining an exact outer computation. No target comparison between alternatives is required. |
| `65bc2c341de01cc1a3fd5d867a282cab70e1ddcb` | [First slicing bound](slice.md) | Compress unmarked support relations along chains, obtaining one estimate of width $`2^{O_r(1+b)}`$ for any piece with $b$ marks and fixed exterior labels. Listing all second-stage assignments gives the weaker exponent $`O_r(\sqrt{d/\log(d+2)})`$. |
| `a1c1927a8e0513698124eb76ee281985f847ca4b` | [Successive cuts](edges.md) | The quantity one plus log order adds at sums and takes a maximum at products. A balanced recursion of single-edge cuts replaces the second-stage list. This gives the stronger exponent above. |

For the last step let $`c=\log_{\phi}r`$ and $`b=\max(6,\lceil d^\alpha\rceil)`$. First fix the labels on cuts made with threshold $`T=\lfloor b^{1+1/c}\rfloor`$ marks. This costs at most $`r^{d/T}`$ choices. Each resulting piece has at most $`2T`$ marks. Inside each such piece, cut at individual edges until every terminal piece has at most $b$ marks. If the largest branch at a centroid for the mark counts is too small to balance both sides in one split, cut off the second branch on the remaining side. The maximum cut depth $D$ satisfies $`r^D=O_r(b)`$. Thus a terminal piece has only $`O_r(b)`$ settings of incident additional labels. For each initial assignment the outer matrix order is at most $`2^{2r^D}`$ by the sum and product rules.

Apply the substitution **once on the whole outer polynomial**, using the same cuts and terminal trees at every setting. Concatenate over initial assignments. This costs $`[n(1+B)]^{O_r(1)}2^{O_r(b+d/T)}`$. For the all-marked bound one can omit both estimates and substitution. At each terminal piece use the literal table root on at most $b$ vertices and a zero second entry. This isolates a short independent proof of the unrestricted bound.

## Decision on the protected test

I predicted a uniform polynomial construction from small conditional lists. The strongest adverse example was repeated independent full-rank mixing between opposing diagonal scales, fed through branching joins. **Keep** the conditional-list approach where the formal paired-input test passes. **Change** the proposed general step. Conditioning on one center and charging just one long correction is sufficient for the arms. A single unambiguous estimate of the result fails even there. Conditioning on all intermediate states of a long chain can cost exponentially many assignments. Successive cuts improve that cost without reducing it to polynomial size.

* The [reviewed first-power construction](../cr-joins/construction.md) at `c81ba0cdc223e095732b1c2371513354502855a9` controls all local positive ratios. Its separator method and list identities are reused. Here the global estimate and the normalized coefficients allow arbitrarily tiny internal coordinates. The reviewed statement is unchanged.
* [The deterministic comparison](../cr-range/return.md) at `a08ee7311aebf42f7897e7da1e90b6ee912e1f5c` separates sums of bottom-up deterministic estimates from a cubic exact square construction. The new estimate theorem permits many outgoing states per local input. [The optional full-rank test](../cr-switch/return.md) at `721eba39c431b928a955597dc9ffd08288148002` already excludes a single unambiguous estimate for one hard comparison. Here the positive construction handles a growing number of hard comparisons coupled through a common hidden state.
* [The product interpolation](../cr-multiply/product.md) at `5584ac068da3b0cd30c213928a4d6188a7e05ea6` is extended to a nonnegative multilinear polynomial of alternatives. [The scaled matrices](../cr-build/lift.md) at `920affd4871ad26e48b977431fb8a757bc85bc3e` supply uniform outer identities. Neither low bond alone nor a small list on the Boolean values has been shown to imply a polynomial paired-input identity.

**Next decision.** The structural fallback is met. Independently check the all-marked proof first, especially the cut depth near termination, the conditional label count and the shared product layout. A distinct next test is the sequence of many disjoint hard comparisons joined by the fixed positive full-rank matrix of `cr-switch`. Test an outer paired-input identity with only a final norm condition and unrestricted coefficient vectors. A lower bound restricted to transport on all incoming vectors would leave this test open. A failure even on formal pairs would still need a necessity argument to rule out redesigned Boolean amplitudes. No general simulation verdict or automatic follow-on is warranted.

## Prior work and verification boundary

[Loconte, Mengel and Vergari, Definitions 1–4 and Section 6, Open Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) ask about polynomial simulation in general. The [scoped reading of the published version and edge convention](../cr-scope/scope.md) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` applies. [Hanneforth, Maletti and Quernheim, Definition 4.1 and Proposition 4.2](https://arxiv.org/pdf/1702.00304v3#page=9) give weight pushing. [Colcombet and Lombardy, Theorem 2](https://arxiv.org/pdf/1910.02164#page=2) require both sides of a tropical separator problem, including a min-plus majorant. The scalar proof assumes the estimate and constructs an exact sum of ordinary real squares. [Sra's conditional composition results](https://hexagonmath.org/pdf/2611.01066v1#page=9) concern fixed numbers of formal factors and expressly leave the matching real upper bound open. No conditional tensor result is used here.

The local lexical and semantic screen and public checks covered compatible squares, weighted and tropical automata, composition identities and tree cuts. The local S2AG CS v2 snapshot is dated 10 November 2026, Crossref to arXiv July 2026, and arXiv metadata through 25 December. On 26 December, the [lead preprint](https://arxiv.org/abs/2408.11778) had 23 incoming and 59 outgoing S2AG entries. The dated OpenAlex views showed 33 incoming each for it and [the AAAI DOI](https://doi.org/10.1609/aaai.v39i18.34100). The latter did not resolve in local S2AG. For `1702.00304` and `1910.02164` the local records returned no S2AG neighbors. The [LMCS version](https://lmcs.episciences.org/4210/pdf#page=1) had the same gap and the [STACS DOI](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2020.32) did not resolve there. Coverage of recent and proceedings versions is incomplete. Priority remains open.

All five Python replays passed. Lean 4.19.0 checked 16 local lemmas with trust zero and warnings as errors. Axiom reports use a subset of `propext`, `Classical.choice` and `Quot.sound`. Commands appear in the linked notes. The global proofs, asymptotic costs and the estimator lower bound remain hand arguments pending review.

| Test | Scope |
|---|---|
| [Scalar Python](gauge.py) and [Lean](Gauge.lean) | 72 normalization checks, 12 accepted words of 16, 1,117 aligned slots per accepted word. Local inequalities and expansion. |
| [Substitution Python](lift.py) and [Lean](Lift.lean) | 36 coupled instances, 33,856 signed coordinates. Reserve certificates and distribution. |
| [Arm Python](arms.py) | 1,024 conditional cases including 256 conflicts, a coupled minor and 3,456 mixed differences. |
| [First slicing Python](slice.py) and [Lean](Slice.lean) | 540 shape and mark cases, 144 exact reconstructed outputs, 3,008 local estimates including 392 zeros. Estimate and count steps. |
| [Edge recursion Python](edges.py) and [Lean](Edges.lean) | 192 shape and parameter cases with numerical depth comparisons, 16 exact full Gram identities and 12,288 lifted coordinates. Local cut and matrix budget inequalities. |
