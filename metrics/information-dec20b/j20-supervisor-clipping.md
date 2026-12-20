# What is lost when a clipped response is sampled?

Supervisor calculation at 18:00 UTC, 20 December. This tests the [coordinator comparison](j20-representation-test.md) at `55bee6c0e`. The comparison itself was awaiting independent review at the audit cutoff. Here is a stronger finite bound, with a check on uneven label weights. It is a hand proof. Priority and independent review of this refinement are open.

For any target $`P`$ on a finite space and nonempty compact family of distributions $`C`$, let $`O_k`$ be the best overlap with a mixture of at most $`k`$ members of $`C`$. Clip each member to $`r_q=\min(q,BP)`$ pointwise, without renormalizing, where $`B\ge1`$. Write $`V(B)`$ for the best overlap in the convex hull of these clipped vectors. This equals the single-response test in the coordinator note. Indeed, represent overlap by minimizing $`1-Pa+ra`$ over tests with entries in $`[0,1]`$. The two sets are compact convex in finite dimension. Bilinear minimax swaps the extrema, and linear maximization over the hull needs only one response.

For $`k\ge1`$ and $`J`$ binomial with $`k`$ trials of success probability $`1/B`$, set $`c=\mathbb E\min(1,BJ/k)`$. Then

```math
 cV(B)\le O_k\le V(B)+\frac{k}{4B},
 \qquad c\ge1-\frac12\sqrt{\frac{B-1}{k}}.
```

**Construction.** Draw $`k`$ independent members from a finite decomposition attaining the hull optimum. At any coordinate of positive target mass, divide each clipped draw by that mass. The resulting iid variables lie in $`[0,B]`$ with mean $`m`$. The overlap contribution divided by the same mass is the sample mean capped at one, a concave function of each input. Replacing each input by an independent draw on $`\{0,B\}`$ of the same mean can only decrease expectation by the chord inequality. This is also the centered negative-payoff case of [Bentkus, Lemma 4.3](https://arxiv.org/pdf/math/0410159#page=18). The lemma supplies the endpoint comparison.

For $`m\ge1`$ the new success probability is at least $`1/B`$, so monotonicity gives at least $`c`$. For $`0\le m\le1`$, first draw the $`J`$ successes, then retain each with probability $`m`$. Given $`J\gt0`$, retaining a fraction $`u`$ earns at least $`u\min(1,BJ/k)`$ by concavity through zero. The expected fraction is $`m`$. The case $`J=0`$ contributes zero. Summing gives at least $`cV(B)`$ in expectation, and restoring the original uncut draws can only help. Zero target entries have no overlap. Finally $`BJ/k`$ has mean one, so the expected shortfall is half the expected absolute deviation, bounded by half the standard deviation. For an integer $`B`$ and a uniform target on $`B`$ points with point-mass components, uniform independent draws attain the factor $`c`$ exactly. Choosing components deterministically can do better.

**Converse.** CHECK independently reported the same weighted charge after the cutoff while this record was in preparation. For a mixture with weights $`w_i`$, distribute its overlap at each coordinate proportionally to its contributing masses, using zero on a null mixture cell. The resulting $`v_i`$ satisfy $`v_i\le P`$, $`v_i\le w_iq_i`$ and $`\sum_i v_i\le P`$. Thus $`w_i r_{q_i}\ge\min(1,Bw_i)v_i`$. The clipped convex combination preserves at least the sum of these discounted shares. Its loss is at most

```math
 \sum_i w_i(1-Bw_i)_+\le k/(4B).
```

This proves the bound even when many components concentrate on the same rare words. With weights exactly $`1/k`$ there is no loss at $`B=k`$. This last statement fails with arbitrary weights. For $`P=(1/4,3/4)`$, $`C`$ the two point masses and $`B=k=2`$, the original optimum is one. A clipped hull weight $`w`$ on the first atom gives overlap $`\min(1/4,w/2)+\min(3/4,1-w)`$, maximized at $`w=1/4`$ with value $`7/8`$.

Consequently a computable upper bound on $`V(B)`$ below required overlap $`s`$ would certify $`k\ge4B(s-V(B))`$. The missing operation is bounding that response from a short description with shared level weights. Neither sampling argument finds an optimal response.

[Exact controls](j20-supervisor-clipping.py) use 525 scalar laws and draw counts, with 114 positive equalities, and 3,375 three-component tests including null cells. Run `python3.13 -B metrics/information-dec20b/j20-supervisor-clipping.py`.
