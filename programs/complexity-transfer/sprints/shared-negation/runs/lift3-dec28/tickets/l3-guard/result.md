# Guarding exceptional prefixes with one continuation

**GUARD · reuse · candidate, pending independent review.** One monotone circuit can correct the early guesses without copying the rest of the source. The price depends on reversing the order on specific pairs of positives and negatives. Even a single such correction can cost exponentially many gates on a correct separator of the fixed host.

Use the [brief](../../../../SPRINT.md) and [counting test](../../../../CONTROL.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The host, first-core singleton charge, upper and lower closures and zero error stay fixed. Write $`\ell=\log_2 P`$, $`s\le P^8`$ for physical size and $k$ for the number of unary NOTs, including input complements. All auxiliary gates are binary AND or OR. Let $`0\le j\le k`$. Early labels are the first $j$ actual NOT **inputs** in a fixed topological order. Nothing charges for reporting a label to an outside observer.

## What the guard buys

| Available information | Number of physical gates sufficient with $`k-j`$ NOTs |
|---|---|
| One fixed prefix on positives | $s$ by the old fixed comparison |
| $B_+$ distinct positive labels and one joint test circuit of cost $T$ accepting each class against all higher negatives | $`s+T+(B_++2)j`$ by [equation (7)](guard.md#sparse-exceptional-outcomes) |
| Staged positive tests of cost $T$ on the actual producer bits, correcting a zero on positives and a one on negatives | $`s+T+3j`$ by [equations (11)–(13)](staged.md) |
| Tests of cost $T$ at the branching nodes of a clipped interval | $`s+T+E`$ with exact selector and sweep overhead $E$ in [equation (5)](guard.md#the-physical-guard-and-an-interval-price) |

The source binary gates and the continuation are evaluated once. At the first noncomplementary pair the backward sweep overwrites every later error. Negatives can leave the prefix early. The [information criterion](guard.md#what-information-suffices) is exact for the specified positive features and replacement interface. A positive at zero against a negative at one with ordered features already defeats it, with no suffix. The minimum staged correction cost and the minimum positive replacement cost in this interface differ by at most $`\max(0,6j-8)`$. These statements concern deletion in a supplied implementation.

## Measuring exceptions by costly pairs

Fix the [one-product experiment](bands.md#products-and-budget) with $m$ independent hard blocks. For each pair of early labels $`a\lt b`$, consider the minimum positive circuit size to accept all product positives at $a$ and reject all required negatives at $b$. Write $`\tau(U)`$ for the largest number of such pairs with cost above $U$ and pairwise disjoint sets of integer boundaries $`(a,b]`$.

Two directions locate the cost of guards on consecutive ranges.

* If $r$ ranges each have a positive replacement strategy costing at most $L$ with [the exterior behavior](matches.md#a-general-descent-on-matched-inputs), then $`\tau(L+j)\le r-1`$. For a pair inside a range use the [one-split converse](guard.md#what-information-suffices) at its first difference. Earlier constant producer readings need at most $j$ sweep gates. Thus every more expensive pair crosses a cut between ranges. Disjoint sets need distinct cuts.
* Conversely, $`r=1+\tau(U)`$ ranges suffice at the following joint price. Cut at the least right endpoint of any remaining expensive pair, then discard all pairs spanning that cut. The chosen boundary intervals are disjoint, and all expensive pairs are hit, so the number chosen is exactly $`\tau(U)`$. In each range of $n'$ labels, combining tests at their first differences costs at most $`\binom{n'}{2}(U+1)-(n'-1)`$. Use (5) on that range. Only the pass for the proposed range is needed in a comparison.

This also handles an exceptional set of $e$ labels meeting every expensive pair. At most two disjoint boundary intervals can have the same label as an endpoint, one on each side. Thus $`\tau(U)\le2e`$, or $`\tau(U)\le e`$ if only the positive endpoints are exceptional.

**The scale matters.** For $`k\le\lceil\ell\rceil`$, $`U=P^8`$ and single-block monotone cost above $`4P^{10}`$, all the range prices fit, even on $`2P`$ labels. [Equation (9)](bands.md#when-only-a-few-early-splits-are-expensive) gives

```math
 2^k\ge\frac{(m+1)2^j}{1+\tau(P^8)} .
```

The host cap stays at eight. The stronger hardness is available for $`m=\Theta(P/\ell)`$ by enlarging the constant in the logarithmic piece size under the [three Lift2 premises](bands.md#the-exact-host-input-and-scale). The displayed test would improve the coefficient to $`\beta\lt1`$ if, for every candidate circuit under attack, one could supply that many blocks on one product with $`1+\tau(P^8)=O(2^j/\ell^{1-\beta})`$. Hardness only above $`P^8`$ does not cover all those extra gates.

**Actual words also work.** Use [the two comparisons](matches.md#a-general-descent-on-matched-inputs) without the hit when no extra spacing is sought. The fixed cut at the maximum negative forces a strictly lower positive. If none exists in a lower interval, all positives lie in the current one. The merged comparison forces a matched positive below a matched negative there. Strict decrease already gives a unit gap. Pay $`s+T+E+j`$ for that comparison. On the resulting $m+1$ actual distinct positives, at most $r$ entries are arbitrary. All other saves in each interval share a single actual early label. Give the indicator of those at most $r$ labels weight one. For $`r\lt m+1`$ this gives

```math
 W\le r2^{-j},\qquad
 \alpha\ge 1-\frac{r}{m+1},\qquad
 \frac{\alpha(m+1)}{W}\ge\frac{(m+1-r)2^j}{r}.
```

The choice of positives is allowed to differ from the CONTROL minima. The separate count using modified suffixes above avoids losing the entry words.

## Why the missing premise is substantive

* On the [full width-four circuit](selector.md) within $`P^8`$ the first repair costs $`2^{\Omega(P)}`$ under the lower premises. At logarithmic piece size one product attains full simultaneous load in [equation (10)](bands.md#an-unconditional-consequence-of-single-block-hardness). Counting separate block and split demands as distinct physical costs would need a new argument.
* On that circuit, even choosing the product **after** the circuit does not suffice. For any fixed positive $`\eta\le1`$, all products with $`m\ge\eta P/\ell`$ and blocks hard above $`4P^{10}`$ have $`\tau(P^8)=\Omega_\eta(2^j)`$ when $`2^{k-j}\ge\ell`$ and $`2^j\ge144/\eta`$. For hardness just above $`P^8`$, the same holds with pair threshold $`P^8/w^2`$ for a fixed integer $`w\ge144/\eta`$. The [proof](matches.md#many-individually-expensive-nearby-pairs) even uses pairs less than $w$ labels apart.

Thus the uniform small-exception input fails on an exact separator saving sixteen. A distinct next test is to condition on a **growing** saving and seek a product with small packing of expensive pairs, or to refute that conditional implication. The obstruction does not settle the optimum under unrestricted redesign. No bound on $K_8$ changes here.

## Prior work, pins and verification

[The Lift2 fixed comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md), [controlled scalar decision](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/scalar.md) and [single-negation comparison](../../../../../../../nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/sources.md) at the brief's pin precede this work. So do the [projection tests](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md), which weaken one side of the full promise. The proposed additions are the reverse pair requirements, simultaneous clipped or staged deletion price, matched descent and the hard-pair obstruction for the full continuation.

* [Ying Xie, section 9, Lemma 17, page 11](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=11), after [Cruz TR26-361](https://eccc.weizmann.ac.il/report/2026/361/), freezes a prescribed word and uses a backwards comparison for an OR of independent copies. [Kevin Fathi, Lemmas 7 and 8 and Theorem 9, pages 8–10](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) gives the exact size bound on individual cuts, clips the rank overlap and adds widths for quota voting on endpoint-preserving ballots. Each cut receives its own budget. The fixed comparison, clipping idea and basic count of words carry no priority claim here.
* [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) constructs monotone tests on consecutive Hamming weights with width-dependent polynomial degree. The [Cslib signed transcript development](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SignedTranscript.html) is a related positive decomposition. The resource sought here is a physical circuit for simultaneous corrections on the original promise.
* [PREFIX](../l3-prefix/prefix.md) and the [change of selection](../l3-prefix/switch.md) at `86776e03576e6c0ac760925189493f018671a5f0` supply the nearby rank coverage argument and a warning about arbitrary strict saves. See also [PRODUCT](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a` and [SPREAD](../l3-spread/spread.md) at `832998e5be7cc736ec4e835b4f3d9bde3e58fa16` for overlapping spacing results. The [fixed-menu obstruction](../l3-prefix/menu.md) at `ddaa00813d6ea76f65071e01ae413d937232889c` chooses a circuit after the products. Our use of the hit in (14) forces both spacing and an actual match on one circuit given before the product.
* I searched program history and semantic and academic indexes for fixed cuts, limited negations, reuse and inversion complexity, including preprint, DOI and concept records. Coverage includes S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July, arXiv through 25 December and selected OpenAlex updates on 26 December. Some vectors were stale and citation matches for recent records were sparse. I checked the Xie and Fathi texts against the [indexed editions](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv) at the brief's pin. Direct live retrieval was incomplete, including the Cruz endpoint. The Cruz attribution follows Xie. Priority and possible newer editions remain open.

The five linked mathematical notes distinguish hand arguments, assumptions, Python controls and Lean coverage. Four Lean files check 13 lemmas at trust zero. None formalizes the whole host or lower transfer. The finite controls exercise physical gates, spoiled readings, exterior signs, the two sweeps and the rank padding construction. No independent verdict on these results is claimed.
