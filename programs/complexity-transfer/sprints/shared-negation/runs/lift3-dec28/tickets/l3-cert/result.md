# What a common positive certificate costs

CERT · circuit · candidate handback

**The worst-case loss is real.** On the [fixed experiment](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` use the original ordered split graph, matching and first-core singleton charge, both full closures, zero error, constants and uncomplemented wires for the substitution, and the physical $`P^8`$ gate cap. Put $`P=16v`$ and $`\ell=\log_2 P`$. A product here includes all-ones among the positives of each factor, has one map valid for all required completions and requires more than $`P^8`$ monotone gates per factor. The obstruction applies even if the map is chosen after the entire circuit. No recourse to a shallowness assumption is needed.

* [Equations (5)–(8)](fixing.md) give the exact minimum number of whole factors that must be fixed. Fix non-top values once and hit every remaining possible downward change by a common set of top pins. The price uses the union across all first differences. For $M$ starting factors and a length-$j$ prefix one always retains at least $`\lfloor M/2^j\rfloor`$. Nested nonadaptive thresholds of the same count leave at least $`\lfloor M/(j+1)\rfloor`$. An adaptive shared counter attains the smaller guarantee as a prefix network.
* [Equations (1)–(4)](rank.md) give a correct complete implementation saving sixteen NOTs for which a common prefix leaves only $`O(P/(2^j\ell))`$ hard factors. Near a fixed top, a small family of affine witnesses covers all positives with small rank loss. Otherwise a hard factor forces a logarithmic fall in the rank selector. The [weighted test](../../../../CONTROL.md) on **minimizing** positives has $`\alpha(m+1)/W=O(P/\ell+2^j)`$ through depth $j$ with arbitrary ties.
* [Equations (9)–(11)](shift.md) go beyond this one selector. **Any** separator with $`1\le k\le\lceil\ell\rceil`$ can be redesigned to impose these two obstructions with one additional NOT. If grouping by signs leaves a fixed positive fraction of prefix slots unused, the same NOT count suffices. The price adds $`(k+1)u+O(P^2)`$ or less with $u$ distinct binary gates on paths between NOTs. Require (9) to fit for a same-cap result. At saturation the general guarantee uses $`O(P^8\ell)`$ gates. For common-prefix fixing alone one may transform just the leading portion, charging copies only there.

The [PRODUCT installation](../l3-product/product.md) supplies $`M=\Omega(P/\ell)`$ subject to the induced packing, fixed-alphabet Index lifting and rational connected Tseitin degree premises identified there. Thus the two bounds on common-prefix survival agree in order up to integer rounding. PRODUCT, PREFIX and SPREAD also derive the rank obstruction. These are overlapping arguments for one phenomenon. The [linked review](../l3-review-scores/review.md) concerns PREFIX's specified selector. It does not check this ticket's redesign or certificate formulas.

## Scattered pins on that same product

Here is the exact cost corresponding to [PRODUCT's socket guarantee](../l3-product/pins.md). Use the total permission blocks, its parameters $`T,T_0,\lambda,B_P`$ and threshold

```math
 Q_T=\left\lceil\min\{\lambda T/3,(\lambda T-B_P)/2\}\right\rceil .
```

A positive is a feasible permission word in every block. Fixing any permission bits is allowed if there is such a completion. A socket counts once whenever one or more of its bits are pinned. For socket set $J$ write $`J_i`$ for its part in block $i$ and charge

```math
 c(J)=\#\{i: |J_i|\ge Q_T\}.
```

Use (5) at socket granularity, with $`S(x)`$ now the sockets not wholly one. In $`{\cal H}_B(x)`$ use only **feasible** alternatives agreeing on $`S(x)`$. The edge is the set of changed sockets. For forcing at most $B$ consecutive prefixes of length $j$ on **all feasible completions**, the minimum charge is

```math
 L^{\rm sock}_B=
 \min_{x,\ J\text{ hits }{\cal H}_B(x)} c(S(x)\cup J).
 \qquad (12)
```

This does not require socket independence. A successful partial pinning has a greatest feasible completion $x$ by filling every unpinned bit with one, since adding permissions preserves feasibility. Its touched set contains $`S(x)`$ and hits all edges, or an alternative would survive. Conversely, pin the complete socket words of $x$ on $`S(x)\cup J`$. Every surviving positive is below $x$, so the transversal forces the required interval. The charge is exact for the quoted recovery rule. There could be a different way to rescue heavily touched blocks.

Using that rule on an attaining set gives $`m\ge M-L^{\rm sock}_B`$ retained hard blocks with all required completions still mapped correctly. PREFIX can take $`W=B/2^j`$, $`\alpha=1`$ on their actual selected sequence. Conversely for the rank implementation with gap $b$ of (1), for **every** feasible $x$ and **every** maximal matching of inclusion-minimal edges of $`{\cal H}_B(x)`$, let $J$ be its union. Maximality makes $J$ a transversal. Equations (1) and (12) force

```math
 |S(x)\cup J|\ge Q_T c(S(x)\cup J)
 \ge Q_T\max\left\{0,M-\left\lfloor\frac{B2^{k-j}-1}{b}\right\rfloor\right\}.
 \qquad (13)
```

For $`T=2T_0`$, $`2^j/B\to\infty`$ and $x$ all ones, this is $`\Omega(P)`$ **distinct sockets**. If all minimal edges have size at most $d$, every maximal matching has $`\Omega(P/d)`$ members. These are separate feasible changes. Their union need not itself be a feasible change. The estimate counts no path multiplicities or repeated gates.

## Verification, prior work and remaining decision

Sources for relative links to sibling results above and below are pinned at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c`. [The earlier halving proof](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#eliminate-one-shared-not-on-half-the-blocks) already gives the single-prefix floor guarantee. The exact union charge, interval variant and inverse condition refine this test. [Li and Zhang v2, Lemma 2.1](https://arxiv.org/pdf/2610.17100v2#page=5) record the standard sensitive-block transversal identity. [Bishnoi et al., §3](https://doi.org/10.1112/jlms.12938) use random binary affine blocking. [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) give the adaptive query interpretation. [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) compares distributions along an OR composition. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives fixed savings with a varying polynomial price. The new application combines the [ordered segments](../../reports/2026-12-28-ordered-signs.md) with Lift2's asymmetric comparison and uses different final pivots for a prefix that can leave an arbitrary suffix. Its weight charge controls concentration simultaneously for all products.

I checked program and cumulative searches, vectors and academic titles for certificate complexity, monotone queries, affine blocking and negation bounds. I queried both citation directions for the five linked comparisons by arXiv and DOI identifiers including identifier aliases. S2AG CS v2 was dated 2026-11-10, with citing years from 2020 and abstracts from 2018, arXiv metadata through 2026-12-25 and Crossref associations through 2026-07. Historical and DOI search had stale data. Recent coverage was incomplete, and the local S2AG match for `2608.07611` showed a different title, so I used the primary preprint. Priority remains open.

Follow [the first two replays](fixing.md#verification) and [the redesign checks](shift.md#checks). Add `python3 -B sockets.py` in this directory. [The socket check](sockets.py) compares the face and transversal minima on 49 feasible words with 3,136 compatible partial pinnings, 14,240 candidate certificates and 4,172 maximal unions over several tests. This finite control does not prove the installation premise. Lean covers the finite lemmas identified in those notes. The circuit realizations, (12)–(13) and asymptotic deductions are hand proofs.

**Next decision.** The obstruction concerns common positive fixing and the specified minimizing sequence. [A different positive selection](../l3-prefix/switch.md) can behave differently on the same selector. Test whether every purported growing-saving circuit admits a product **chosen after the circuit** with many short certified drops under that different rule. Neither an unrestricted improvement in $`K_8(P)`$ nor its impossibility follows from this ticket.
