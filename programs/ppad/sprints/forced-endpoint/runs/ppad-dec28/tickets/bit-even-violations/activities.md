# Removing the cost of parity tests on all activity layers

Use [the linear moment calculation](linear.md) at the smaller chain parameter $N$ in place of $n$. Here $`N\ge2^{24}`$, $`M'=2^{\lceil\log_2(8N)\rceil}`$, $`D=\lfloor N/(64\cdot4097)\rfloor`$, $`q=\lfloor D/8\rfloor`$. Each of the $N$ independent signed activity words has $2N$ bits and parameter $`N+\delta`$, with $`\delta=2^{-i}`$ at layer $i$.

**Lemma.** There is one normalized signed law $`\lambda`$ on raw assignments respecting all switches, with the following guarantee. Let $F$ be a product of wire literals and signs, with at most $q$ observations per link. Include in that allowance any tested activity literals, assigned to their incoming links. Let $`\chi`$ be **any** parity sign of activities, with no size or distribution restriction. Then

```math
|\lambda(F\chi)|\le4,\qquad
|\lambda(F\chi)|\le4\cdot2^{-90D}
\quad\text{if }F\text{ fixes a failed comparison}. \qquad (7)
```

Products with constant factors of modulus at most one are harmless. Contradictory literals give zero. Merge repetitions or absorb a sign fixed by a literal. The comparison hypothesis uses both actual and intended bits, with constants simplified. This lemma will handle an arbitrarily large number of exterior wire readings after a substitution.

## Modify just the signed activity weights

On an activity word replace its real-slice form by the form keeping all sign moments of weight at most $`L=\lfloor N/2\rfloor`$ and assigning zero to the others. This determines a signed law by the Walsh basis. Use the independent modified forms with the same routing and truncated kernels as before. No-observation normalization remains exact for every fixed set of activities. Every sampled switch copies or permutes its inputs, so every switch violation still has weight zero pointwise on the support. No positivity of the modified form is asserted.

Let $`m_j`$ denote a sign moment of weight $j$ in one original activity form. It depends only on $j$. By the slice identity for multiplication by the coordinate sum, valid through degree $`2N-1`$,

```math
(2N-j)m_{j+1}=-2\delta m_j-jm_{j-1}\quad(1\le j\lt2N).
```

Indeed the sum of all single signs has formal value $`-2\delta`$. Multiplication by a sign in the chosen set removes it and one outside adds it. We have $`m_0=1`$, $`m_1=-\delta/N`$. Since $`(j+1)/(2N-j)\le1/2`$ through $`j\le L`$, each new absolute value there is at most half the maximum of the last two. Hence

```math
|m_j|\le2^{-\lfloor j/2\rfloor}\qquad(0\le j\le L). \qquad (8)
```

## Three ranges of activity frequencies

After averaging the permutations as in [the first split](linear.md#cut-after-the-first-permutation), the integrand is $`f\chi\prod_i G_i`$, with $`G_i`$ the contribution of link $i$ truncated through degree $D$. Here $f$ uses just the independent first permutation. Conditional on that permutation the total degree in each activity word outside $`\chi`$ is at most $`g=2(D+q)`$ since only two incident links see that layer.

* If the multiplier has weight greater than $`L+g`$ on even one layer, the modified expectation is zero. In each monomial of the Walsh expansion, translation by that multiplier leaves weight greater than $L$ there.
* Call a layer low when the multiplier has weight at most $`L-g`$. On low layers all required moments are unchanged. If every layer is low, put the entire multiplier in the odd group of the preceding Cauchy calculation. This is permitted since the product's degree per layer before squaring is at most $`L-g+D+q\le N-1`$. The multiplier squares to one as a Boolean function, so the squared norm does not change. The proof of (2) now gives (7).
* In the remaining case take all layers with weights in $`(L-g,L+g]`$. Let their number be $p$, with $`p\ge1`$. Each surviving moment in one of these layers has weight between $`L-2g`$ and $L$ and hence magnitude at most $`2^{-N/5}`$ by (8). It remains to control the cost of expanding the incident factors.

## Expansion cost is local to the transition range

Expand just the links touching the $p$ indicated layers in Walsh characters on their incident activities. There are at most $2p$ such links, including a possible terminal link. For each one,

```math
\sum_a |\widehat G_i(a)|\le 2^{80D}. \qquad (9)
```

To see this, use the uniform Boolean cube on the incident variables only for computing coefficients. At the physical parameter in every link, the harmonic numerator at level $j$ is at most $`\binom{M'}j`$ and the denominator $`\alpha_j\ge64^{-j}`$ for $`j\le D`$ by the [original kernel estimates](https://github.com/amcnamara/research-complexity/blob/53d980c6d62e991edf32a5d1515cb1360507409f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/transfer.md#norms-in-main-and-terminal-links). Each factor in the paired falling numerator has product at least $`(N/2)(M'/2)`$ and the corresponding denominator is at most $`(M')^2`$. Thus on arbitrary words the absolute bound is $`(D+1)(64eM'/D)^D\le2^{33D}`$. The total degree is at most $`g\le3D`$ in at most $4N$ variables. At most $`(3D+1)(4eN/(3D))^{3D}\le2^{68D}`$ coefficients are possible, using $`N/D\lt2^{20}`$. Apply Parseval and Cauchy. These bounds for the first link hold uniformly for fixed first permutation.

In each summand the $p$ layers now factor out, contributing at most $`2^{-pN/5}`$. The other layers are low, and the new signs from the expanded links fit in the same degree allowance. Indeed on any low layer, the sum of the degrees from expanded and unexpanded incident links is still at most $g$. Put the extra signs together with the low multipliers on one side of Cauchy. They square to one. The remaining product has absolute expectation at most four by the norm argument for (2), with missing link factors replaced by one. If the first link was expanded, perform this calculation conditional on the first permutation and use $`|f|\le1`$. Otherwise the expanded coefficients are independent of that permutation, so its original placement on the two sides of Cauchy is unchanged.

The absolute sum is at most $`4\cdot2^{p(160D-N/5)}\le4\cdot2^{-90D}`$, even without a mismatch. This completes (7). In particular the multiplier may join sites from many different layers. A bound requiring a small total number of activity factors would not suffice.
