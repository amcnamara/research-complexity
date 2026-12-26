# Why the prescribed row marginals matter

The ticket frees the moments **above** the row budget, holding the marked rank laws fixed. The following control changes the marked laws themselves. It distinguishes this operation from changing uncovered moments. It is not a counterexample to the fixed-marginal ceiling.

Use $`m\ge2^k b_k-1`$, $`b_k\ge2`$, $`b_i=2^{k-i}b_k`$ and $m\ge5$. Put $`h=b_1`$, so $h\le(m+1)/2\le m-2$. There are alternative row laws with the same insertion widths, first-rank exclusion and normalized bounds, and a permutation-invariant completion for which **every marginal on at most $h$ labels is the uniform transitive law** after deleting sources and placing the block. Thus every triangle refinement on at most $h$ labels has zero mass. At the sharp threshold $`m=2^{k+1}-1`$ this covers $(m+1)/2$ labels.

## Modify the covered entries

Let $`Q_i^{\rm ord}`$ denote the [gap polynomial](deficit.md#block-and-observables) of uniform permutations, with all ordinary rank weights one. Its divided difference relations are exact, by splitting each available gap into every ordered pair of lengths with one slot removed. At each level $i$ keep all prescribed splits and use the following rule in place of the canonical zeros.

```math
[y^\alpha]Q_i=
\begin{cases}
[y^\alpha]Q_i^{\rm ord},& i+\sum_{\ell=1}^i\alpha_\ell\le h,\\[0pt]
0,&\text{otherwise}
\end{cases}
\quad\text{on the free entries only}.
\qquad (24)
```

This gives the uniform coefficient on the entire indicated range. Indeed either merge in the [normalized recurrence](../../reports/2026-12-26-053558-truncated-mass.md#normalized-coefficients) reduces $i$ by one while raising the noninitial degree by at most one. Consequently the claim follows by induction from $`Q_0`$. This also explains why specifying the free entries only once at an intermediate level can already change an observable.

The new free entries satisfy the first-gap support requirement since $`\alpha_0\ge m-h\ge h-1\ge b_i-1`$. Their normalized magnitudes are at most one by [the slot interpretation (2)](deficit.md#moments-of-disjoint-stars) for uniform orders. All other entries satisfy the same $`2^i`$ normalized bound by induction. Split compatibility uses the preceding congruences and is unchanged, as are insertion, common-row consistency and source exclusion.

For any fixed order of the $i$ marked labels, an observation on $a\le h$ labels including these marks has unrestricted profile on every other label. Expand each observed unmarked profile into step functions as in [the proof of (16)](overlap.md#a-placement-estimate-for-arbitrary-signs). Each unrestricted label contributes only to coordinate zero. Thus all required coefficients have $`i+\sum_{\ell=1}^i\alpha_\ell\le a`$. By (24) the observation has exactly its uniform moment. A graph on at most $h$ labels admitting a cover of size at most $k$ may always use a cover inside these labels.

## Complete and delete

Give every remaining character on at most $h$ incident labels the uniform transitive moment as well, and set all other uncovered moments to zero. Perform just [the source correction (22)](components.md#second-step--correct-source-intersections) at `632da74351e7925f2a7b8ea1c9bd2f199977b019`. It changes only spanning characters. For a character on at most $h$ labels, remove the comparisons incident to a possible source $v$ and evaluate them as fixed signs on the source. The remaining graph on $m-1$ labels has an isolated vertex since $h\le m-2$, hence no universal vertex. Equation (23) kills each intersection. Deletion therefore leaves the uniform transitive marginal on the given labels. For a uniformly placed block with uniform independent tail, every induced order on at most $h$ labels is again uniform, by relabeling invariance and transitivity.

## Finite distinction

In [the direct test](deficit.py) at $m=15$, $k=3$, $`b_3=2`$, take $t=1$, with four required wins on the first center and a disjoint five-label set $S$. The canonical expectation of $U F(S)$ is $1/5$. Change just the free coefficient of $`Q_2`$ at $(5,4,4)$ to the uniform value and rebuild the third level by splitting. This gives zero instead. The ten participating labels in this example exceed $h=8$. It is a separate one-entry modification, outside the prescription of (24). None of these constructions bounds the peak on unrestricted refinements of the altered laws.
