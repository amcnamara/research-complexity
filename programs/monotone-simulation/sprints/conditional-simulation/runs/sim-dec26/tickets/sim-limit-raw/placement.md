# Where a same-weight discrepancy can survive

This uses the [provisional-label test](../sim-limit-advantage/hidden.md#a-necessary-test-for-departing-from-this-calibration) at `28671e5f1665534ec0cc6654c357d9a27845a4c8`. The [band implication](bands.md) applies to arbitrary positive continuations. Here we also locate the advantage inside a draw.

## Constant transcripts suffice for the discrepancy

Use the law and conventions of [the band theorem](bands.md#statement). Use the [paired placements](../sim-limit-advantage/hidden.md#force-both-labels-at-the-same-weight) with two changes. Take $`v=4\lfloor V^\beta/4\rfloor`$ for the fixed exponent in [(1)](anchor.md#parameters-and-comparison) and average over $p$ uniform on $`[5/32,3/16]`$. This fixed interval is inside both previous ranges. The integrated estimates in [the read experiment](reads.md) apply unchanged in order, since the only new factor is a constant reciprocal interval length.

Join the pool to a forced clique of size $`\lceil V/2\rceil-k`$ for $`k=v/4`$. With $m$ the number of initial edges inside $S$, fill these positions with $m$ edges containing a $k$-clique for $Y$ or with $m$ bipartite edges for $Z$. Use uniform vertex relabellings. Both words have the same total weight $W$ as the initial $X$. Call the embedding good if exterior pool vertices have at most $`v/5`$ neighbours in $S$, the exterior pool has no clique larger than $`v/32`$, and $`\binom k2\le m\le\lfloor v^2/4\rfloor`$. Otherwise use the same relabelled graph on $m$ edges for both. The previous Hoeffding and clique estimates still give failure $`o(1/N)`$ since $v$ grows as a fixed positive power. On good embeddings all words have central weight and the labels of $`Y,Z`$ are one and zero, respectively.

Let $`B_0`$ denote the event that $`T_S`$ is constant on the full data cube, and let $y$ denote the actual output. Then

```math
\mathbb E\left[[B_0]\,(y(Y)-y(Z))\right]\ge\gamma_N-o(1/N). \qquad (14)
```

Indeed the unrestricted mean has that lower bound by pointwise success. By [(9)–(10)](bands.md#remove-both-signs-of-a-literal) the mass of nonconstant transcripts with outputs needing two or more data positions is $`o(1/N)`$, including truncation. For every other nonconstant transcript the output depends on at most one edge. This classification uses only the draw, $S$ and the exterior. With these and $m$ fixed, that edge has probability $`m/n`$ in each replacement. Thus the omitted signed contribution vanishes up to the exceptional mass. The same reasoning removes any constant-transcript output which on the specified slice alone depends on at most one edge.

## One additional raw predicate

Suppose each transcript uses positive logic on weight thresholds, clipped single-weight answers and one unrestricted positive predicate $`R_t`$ of the raw edges. Include its size in the common mean bound. Write $`F_\sigma`$ for the output after supplying label $`\sigma`$ to each clipped answer. Concretely a clipped answer at $j$ becomes $`[W\gt j]`$ for label zero and $`[W\ge j]`$ for label one. For fixed $`t,W`$ the resulting Boolean maps $`h_{\sigma,t,W}`$ of the raw bit are constant zero, identity or constant one. They satisfy $`h_{0,t,W}\le h_{1,t,W}`$. Write $`I_{\sigma,t,W}`$ for the indicator of the identity case.

For each frozen transcript the provisional responses satisfy the order condition of [the product estimate (13)](../sim-limit-advantage/hidden.md#product-upper-bound-with-raw-arguments) with width one. Indeed increasing a word by at least one bit carries every provisional-one clipped answer into a provisional-zero one whenever the former was true, and cannot reduce the raw bit. Thus $`\mathbb E[F_1(X)-F_0(X)]=O((\log N)^{3/2}/N)`$. Restricting the density integral to our shorter interval costs only a constant since the integrand is nonnegative. Subtract it from the planted difference $`\mathbb E[F_1(Y)-F_0(Z)]\ge\gamma_N-o(1/N)`$.

We claim that, writing $t$ for the common transcript on $`B_0`$, the resulting necessary test is

```math
\begin{aligned}
\mathbb E\big[[B_0]\big(&I_{1,t,W}(R_t(Y)-R_t(X))\\[0pt]
                       &+I_{0,t,W}(R_t(X)-R_t(Z))\big)\big]
\ \ge\ \gamma_N-O((\log N)^{3/2}/N).
\end{aligned} \qquad (15)
```

In (15) the integrand is defined as zero off $`B_0`$. To see this, apply [the joint estimate (5)](reads.md#the-continuation-at-a-queried-edge) directly to the continuation $`C_t=R_t`$. It need only be positive and fit the size cap. Truncation loses $`O(V^{-10})`$. Transcripts depending on two or more positions cost $`o(1/N)`$ by (9). When $`T_S`$ depends only on edge $f$ and changes there, $`r_f=1`$. If either branch still has a varying raw answer with $f$ fixed, then $`A_f=1`$ for this application of (5). This costs at most $`J=o(1/N)`$. In particular charge a copy of a **different** edge even if the raw answer by itself uses just one edge.

For all remaining moving transcripts, the pair of transcript and raw answer is determined by $f$. At fixed $W$ each provisional response is therefore determined by $f$ as well. The event just described is determined by the draw, $S$ and exterior, since the two sides of the transcript and their variation are properties on the whole cube. We have used (5) only to bound its exception, without conditioning on the query history. Conditional also on $m$, the original $X$ is uniform on the slice and both replacements have the same one-edge marginals. The provisional differences $`F_1(Y)-F_1(X)`$ and $`F_0(X)-F_0(Z)`$ have zero conditional mean here. On constant transcripts only identity maps contribute, proving (15). One may again omit predicates depending on at most one position on this slice.

Hence a gain asymptotically larger than the single-layer scale needs a signed placement effect of the same order from an unrestricted predicate on **constant transcripts**, even after the label is fixed. Equation (15) does not by itself turn an arbitrary placement bias into pointwise success. The [exact band conclusion](bands.md#from-the-mean-to-a-fixed-positive-answer) uses the original pointwise premise on the whole embedding.

## Finite control

[placement.py](placement.py) compares a uniformly relabelled triangle, a uniform three-edge graph and a uniformly relabelled three-edge path on four vertices. The means of a particular adjacent pair being present are $`1/4`$, $`1/5`$ and $`1/6`$. A guard on one edge with a second-edge answer only on its true branch produces this effect. The script checks the two provisional differences separately for all ordered pairs of monotone unary maps per branch and all positive raw functions on three specified other edges. All 144 moving cases retained by the test give zero, while 8,944 of the 14,256 charged cases show a contrast. It also checks 240 constant cases. These controls and the [one-bit checks](Raw.lean) leave the asymptotic localization and averaging arguments as hand proofs.
