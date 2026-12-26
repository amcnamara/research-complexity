# A weighted profile forces linear size beyond all event tests

DEPEND · `cr-weighted-hull` · [reuse](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC. Candidate hand proof with partial formal checks. Independent review and priority remain open.

## Decision

**Every admissible list for the assigned target at whole-word TV $`1/156`$ needs $`\Omega(n)`$ labels. The minimum is $`\Theta(n)`$.** Permuting its cell masses can reduce the minimum to $`\Theta(\sqrt n)`$, with both profiles passing every event test and every separate projection and restriction test described below.

Use four disjoint blocks of $n$ signs and take the parity of the number of negative signs in each block. The target is uniform within cells. One prechosen list with arbitrary fixed probabilities selects a normalized exponential of a real quadratic on the visible signs, or a limit. Every field and pair interaction may change with the label, including across blocks. There are no auxiliary sites, observations or unpriced choices. The cost is representation size. The two address lengths differ by $`(\log_2 n)/2+O(1)`$ bits, counting fixed-length addresses. The claims do not price sampling time, parameter precision or computation of the list.

Here are the profiles as multiples of $`1/208`$ in binary label order from 0 to 15. The first is the [assigned profile](../cr-flat-hierarchy/weighted.md) at `f0ce0099565280a6b4a324c84df3924dd70f8dda`.

```math
 \begin{aligned}
 208p&=(24,12,12,16,\ 8,12,12,16,\ 8,12,12,16,\ 8,12,12,16),\\[0pt]
 208q&=(24,8,8,16,\ 8,16,16,16,\ 12,12,12,12,\ 12,12,12,12).
 \end{aligned}
```

Both are plane mixtures. Every proper quotient separately admits an exact lift to a three-dimensional affine mixture. The conditional profile on each affine hyperplane is a plane mixture. For each event its probability is at most the highest probability given by a uniform three-flat law. Those witnesses may depend on the test. The distance $`D_3`$ to the convex hull of uniform three-flat laws is $`1/104`$ for $p$ and zero for $q$.

## Why the weighted test decides the cost

The [weighted converse](bound.md) uses a score $U$ with values $`8,0,4,2`$ respectively at zero, the three other multiples of four, the four cells congruent to three modulo four and the remaining eight cells. Its largest three-flat average is three. Any subsequence with $`K=o(n)`$ at whole-word TV $`\epsilon`$ must satisfy

```math
 \limsup U\cdot p\le 3+\frac{23}{2}\epsilon .
```

At $`1/156`$, the actual score $`3+1/13`$ exceeds this bound by $`1/312`$. The old general estimate $`D_3\le7\epsilon/3`$ would permit the profile. The old five-point theorem has no event witness here.

The main change is to allow **different costs for clipping at different pair differences**. For four differences use the quarter cutoff. For eight others restrict a half test to a plane in the quotient. For the remaining three differences, each with **three** positive pairs, use the full nonnegative plane score. This last step charges extra mass on pairs with heavy words. The [finite expansion](bound.md#proof-of-the-criterion) expresses the resulting loss as a sum over cells. At a possible violation each coefficient is at most two, paid by the loss remaining after equal-label collisions. This excludes the short list even though the stronger signed comparison in every quotient was never assumed.

The [criterion (2)–(3)](bound.md#a-sufficient-criterion-using-different-comparisons-in-different-directions) is sufficient for arbitrary nonnegative scores meeting those conditions. It applies here to every affine relabeling and any profile exceeding its weighted threshold. The list argument uses only the overlap of the actual word laws. The missing overlap and excess over the cap are both controlled by the same TV. The coefficient $`23/2`$ includes the cost of these two estimates.

## Range and control

In the [matched family](profiles.md) vary the contrast with uniform by setting

```math
 p_\lambda=(1-13\lambda)\,\mathrm{Unif}+13\lambda p,\qquad
 q_\lambda=(1-13\lambda)\,\mathrm{Unif}+13\lambda q .
```

For $`1/15\lt\lambda\le1/13`$ and $`0\lt23\epsilon\lt15\lambda-1`$, the same two orders hold. The rearranged law has nonnegative nonconstant character expectations summing to $`11\lambda`$. It is a three-flat mixture. Its single-block bias forces the lower order even for a freely redesigned list. Uniform count tuples for the flat generators give both upper bounds with one paid label for the flat and tuple together.

The exact distance of $`p_\lambda`$ is $`\Delta=(15\lambda-1)/16`$. At $`\epsilon=\Delta`$ the [verified repair](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` gives strictly sublinear size. The present lower test alone leaves $`(15\lambda-1)/23\le\epsilon\lt\Delta`$ open. In particular this settles the addressed comparison without proving the exact hull criterion for arbitrary error or arbitrary profiles.

## Evidence and verification

Run `python3 -B -W error check.py` in this directory. The [exact checks](check.py) passed with Python 3.14.0. They include 210 quotient planes, 13,440 instances of the finite expansion, 131,072 event checks over the two profiles, 30 quotient checks and 60 affine restrictions. The profile tests use the endpoint $`\lambda=1/13`$. The extension in $`\lambda`$ is a hand proof.

[Weighted.lean](Weighted.lean) proves the ordered pair and finite-sum expansion inequalities, scalar bounds on the loss, the absorption step and the strict numerical margin. In a Lean 4.19.0 project with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/Weighted.lean`. The nine `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`. The inputs from quadratic laws, projection and cut estimates, verification of the score table against the cutoffs, asymptotic supremum, TV transfer and family constructions remain hand arguments.

## Reuse and attribution

The [parent example](../cr-flat-hierarchy/weighted.md) at `f0ce0099565280a6b4a324c84df3924dd70f8dda` supplies the profile, separating score and failure of the individual tests to detect it. The new [bound](bound.md) first appeared here at `fdbcd779ac251363c1ee8d445df57f7e81781534`. It combines different quotient comparisons in one estimate and pays for the mass clipped on pairs with three simultaneous positive contributions in a direction. The [fixed-product plane calculation](../cr-flat-hierarchy/linear.md#base-case-for-products-at-the-plane-scale) at `7a033418bea28cc4a434c747ff2d822e7412fe94` matters for this step. The [independent plane review](../cr-plane-review/review.md) at `8f44801e0f811d5208af04e7176dbccebe5d20b0` confirms the plane distance statement on at least four equal blocks. Its verdict does not cover the three-bit product comparison used here. The [independent dyadic proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca` covers the cutoff inputs.

[Chayes, Machta and Redner, (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) give the doubled energy. Only its algebraic cancellation across the cut is used. [Huczynska, Rakhmonov and Yip, Theorem 4.9, (4.4)](https://arxiv.org/pdf/2609.07855v1#page=13) imply the earlier unequal-weight match estimate as in [the attribution check](../cr-attribution/reuse.md) at `d5c741c816f9dbd2360e23fa925f605baac21a9f`. Rearranging the score itself can change the answer here. [Montúfar, Kybernetika 2013, Lemma 4](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [the preprint](https://arxiv.org/pdf/1008.0204v4#page=6) relate covering to exact family inclusion. Here both individual targets have full support and a positive whole-word error budget.

I checked the program and historical indexes, public sources on parity profiles, affine mixtures and quadratic laws, and the cited statements. Citation searches included S2AG CS of 10 November 2026, July Crossref to arXiv data, arXiv updates through 25 December and selected OpenAlex records on 26 December. The latter gave two citing records for the rearrangement, seven for the covering preprint and 54 for the matched [journal record](https://doi.org/10.1023/B:JOSS.0000026726.43558.80) of the doubled energy. Coverage was partial, including missing references, edition matches and stale semantic entries. I found no matching whole-word theorem in these sources. Priority remains open.

**Next decision.** Independently test the three-bit fixed-product input, projection with cap rescaling and absorption in (3)–(5). For the uncovered error interval, a failure of the finite sufficient criterion would only invalidate that estimate. A competing upper bound would need one cheaper list meeting the same whole-word TV guarantee.
