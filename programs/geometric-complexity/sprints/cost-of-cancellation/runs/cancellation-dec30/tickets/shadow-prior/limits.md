# What the numerical face bounds can exclude

There are three different tests. Optimizing the two dimensions separately can lose the constant even in the plane. Coupling them helps, but **even adding every flag constraint in the two cyclic comparisons cannot force a smaller leading exponent** when the image dimension grows sublinearly. Finally, allowing image dimension proportional to the budget breaks the proposed rate for actual shadows.

## Where earlier bounds stop

For a given matrix factorization, [Gillis and Glineur, journal version, Theorem 5, Corollary 4 and Remark 1](https://orbi.umons.ac.be/bitstream/20.500.12907/41838/1/07%20On%20the%20Geometric%20Interpretation%20of%20the%20Nonnegative%20Rank.pdf#page=16) ([2012](https://doi.org/10.1016/j.laa.2012.06.038)) retain one factor's rank in the section count before maximizing. Corollary 4 takes the smaller of two face counts of **one ambient polytope**. [Gillis, 2011 thesis, pp. 60–61, Corollaries 3.27–3.29](https://perso.uclouvain.be/francois.glineur/files/theses/Gillis-PhD-thesis-2011.pdf#page=72) treats the transpose explicitly. For $`M=UV`$, both the vertex and facet tests there use the same section in dimension $`\mathrm{rank}(U)-1`$ before taking the outer maximum. The second test is not indexed by $`\mathrm{rank}(V)-1`$. Compare [Vandaele, Gillis and Glineur, v2, p. 3](https://arxiv.org/pdf/1505.08031v2#page=3) and [Dewez, Gillis and Glineur, Theorem 4.3](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=12). To obtain the paired test, one must retain the factorization when transposing and control the **two** ranks together.

[Dewez et al., Lemmas 3.13–3.14](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=10) minimize separately for $P$ and $`P^\circ`$. So do the [flag constraints of Lemma 6.6](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=15) and [Dewez's 2022 thesis, Lemmas 2.32–2.33](https://research.dial.uclouvain.be/server/api/core/bitstreams/09b94877-7daa-4f0c-bec5-ba6ac2b5c15b/content#page=50) and [2.41](https://research.dial.uclouvain.be/server/api/core/bitstreams/09b94877-7daa-4f0c-bec5-ba6ac2b5c15b/content#page=61). The common budget remains, but a dimension used in one minimization places no restriction on the other.

For a polygon with $n$ vertices the two proper face numbers are both $n$, with $`2n`$ vertex-edge incidences. A simple $h$-polytope with $v$ vertices has $`hv/2`$ edges and $`hv`$ such incidences. Thus even the flag tests on both sides admit $`n=50`$ numerically at ten facets and $`h=6`$. [The paired bound](polygon.md#two-discriminating-budgets) gives 42. The same observation at the unrestricted maximizing dimension explains the golden-ratio rate of the separate tests.

## An adverse family for paired counts

This test concerns exactly the **numerical inequalities** comparing all proper face and flag counts of a polytope and its polar with the two simple dual cyclic comparators. It does not assume a converse to those inequalities.

Take $`k\ge2`$ with $`k=o(a)`$ as $`a\to\infty`$. Restrict to $`a+k-1`$ even, and put

```math
h=(a+k-1)/2,\quad v=V(a,h),\quad m=\left\lfloor v/2^{k+1}\right\rfloor.
```

Choose **both** comparison dimensions equal to $h$, satisfying the sum constraint exactly. Let $C$ be the dual cyclic comparator of dimension $h$ with $a$ facets. For $`0\le i\le k-1`$,

```math
f_i(C)\binom{a-h+i}{i}\ge v\binom hi,\qquad f_i(C)\ge v. \qquad (1)
```

Indeed, on the simplicial side each of the $v$ facets contains $`\binom hi`$ faces with $`h-i`$ vertices. Each such face belongs to at most $`\binom{a-h+i}{i}`$ facets by choosing the remaining vertices. Now $`a-h+i\le h`$.

The dual cyclic vertex formula and Stirling give $`\log_2 v=\gamma a+o(a)`$ since the binomial arguments divided by $a$ approach $`3/4`$ and $`1/4`$. Here $`\gamma=\log_2(27/4)/4`$. In particular $`m\ge3`$ eventually. Take $P$ to be a regular $m$-gon times a simplex of dimension $`k-2`$. Products give

```math
N(P)=(2m+1)(2^{k-1}-1)\le v,\qquad
\log_2 f_0(P)=\log_2(m(k-1))=\gamma a+o(a).
```

The face count includes the whole polytope. Both $P$ and its polar pass every proper face constraint by (1).

**Flags.** Let a nonempty set of proper dimensions start at $i$ and end at $j$. Set $`q=j-i`$. Multiply each flag count by the product of factorials of successive dimension gaps. Write $`(b)_q=b!/(b-q)!`$. In a simple polytope the faces above the smallest face form a Boolean interval. In a simplicial polytope the faces below the largest proper face do as well. Counting nested subsets therefore gives the following scaled flag counts.

| Polytope | Scaled count |
|---|---|
| Simple $P$ | $`f_i(P)(k-i)_q`$ |
| Simplicial $`P^\circ`$ | $`f_{k-1-j}(P)(j+1)_q`$ |
| Simple comparator $C$ | $`f_i(C)(h-i)_q`$ |

For large $a$, $`h\ge2k-1`$, hence $`h-i\ge\max(k-i,j+1)`$. The comparator dominates both rows for every chain. The empty flag contributes one in each case. This checks the constraints as written, independently of any proof that flag counts are monotone.

Thus these paired numerical comparisons alone cannot lower $`\gamma`$ by a fixed positive amount, even with growing output dimension. **No extension of size $a$ is claimed for this family.** A stronger test must use additional information such as which faces can survive a common projection.

## Linear output dimension changes the answer

Take the dual of a cyclic $`22t`$-polytope with $`40t`$ vertices. Multiply by a segment and project the segment away. This is a genuine dimension drop with $`a=40t+2`$ facets upstairs and $`k=22t`$ downstairs. By [the cyclic formulas](https://arxiv.org/pdf/1004.2605v2#page=9) the output has $`\tfrac{40}{29}\binom{29t}{11t}`$ vertices. Stirling gives

```math
\lim_{t\to\infty}\frac{\log_2 f_0(P)}{a}
=\frac1{40}\log_2\!\left(\frac{29^{29}}{11^{11}18^{18}}\right)
=0.694226\ldots\ \gt\gamma.
```

For total faces even a $k$-cube with $`2k`$ facets has $`3^k`$ nonempty faces. These are counterexamples to dropping the dimensional term. They do not contradict the [dimension-sensitive bound](images.md#which-faces-to-count).

[Exact checks](counts.py) reproduce the two polygon capacity tables for budgets three through sixteen, check the strict exponential comparison by integer powers and test the paired numerical constraints through $`(a,k)=(4096,65)`$ on six members of the product family.
