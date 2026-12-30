# A complementary count including all tied negative faces

Use the [negative lift notation](polarity.md#finite-statement) with $k$ the dimension of its bounded image $P$, $`k\ge1`$. After capping if needed we have $s$ facets, lift dimension $d$, and a polar extension with at most $s$ facets of dimension $`d'=s+k-d-1`$. Write $`r=k-1`$, $`H_k=\sum_{j=1}^k 1/j`$ and $`N(P)`$ for the number of nonempty faces including $P$.

**Claim.** The following estimate counts all exposed negative faces, with no uniqueness requirement.

```math
 (N(P)-1)^2
 \ \le\ V(s,d)V(s,d')\,\binom{s+r}{r}\frac{2H_k}{k+1}.             \qquad (16)
```

Indeed let $`0\le i\le r`$, $`j=r-i`$. Apply [Dewez, Gillis and Glineur, Lemma 3.1](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) twice, using $`f_i(P)=f_j(P^\circ)`$ and translating to an interior origin. Counting the incident vertices on the dual cyclic comparators as in [the vertex proof](polarity.md#counting-the-two-images) gives

```math
 f_i(P)\le\min\left\{
 V(s,d)\frac{\binom di}{i+1},
 V(s,d')\frac{\binom{d'}j}{j+1}
 \right\}.
```

Take geometric means and sum. By Cauchy–Schwarz the square of the sum after removing the vertex factors is at most

```math
 \left(\sum_{i=0}^r\binom di\binom{d'}{r-i}\right)
 \left(\sum_{i=0}^r\frac1{(i+1)(k-i)}\right).
```

The first sum counts choices of $r$ elements from a disjoint union of sizes $d$ and $`d'`$. Their sum is $`s+r`$. In the other sum split each term as $`(1/(i+1)+1/(k-i))/(k+1)`$. This proves (16).

With $`k\le D`$, $`s\le a+1`$ and $`\gamma=\tfrac14\log_2(27/4)`$, the binomial estimates from [equation (2)](polarity.md#finite-statement) now give

```math
 \log_2 N(P)\le\gamma a+\tfrac D2\log_2(1+a/D)+O(D).
```

This includes $k=0$ directly. Take $P=Q$ to bound every tied negative face over all prices together. For a prescribed wall one can also take $`P=\mathrm{proj}_{W_e}Q`$. Every price in $`W_e`$ selects the **entire** inverse image in $Q$ of the corresponding maximizing face in $P$. Distinct winning faces in $Q$ at such prices therefore give distinct faces in $P$. No choice of a point in a tied fiber is required. This strengthens [the one-sided low-face estimate](../count-prior/lifts.md) at `fd18fb0ad494b1e28d647c5bd72ee58fbcee4774` in the regime $`a/D\to\infty`$.

## A smaller correction for one wall

On one wall with $`k=\dim\mathrm{proj}_{W_e}Q\ge1`$, suppose each facet of this projected polytope contains at most $B$ of the $`J_e`$ visible vertices. Count incidences between the visible vertices and **all** facets. Each vertex is incident to at least $k$ facets, so

```math
 J_e\le\min\{V(s,d),(B/k)V(s,d')\}.
```

In particular $`B/k\le 2^{O(D)}`$ removes the binomial loss from (2). The same argument works on $Q$ itself with its own dimension and a single choice of a vertex representative per visible projected winner. It suffices that **one** such choice meets the facet condition. Vertices of a projected polytope have vertex preimages, and representatives of distinct projected points differ. A simplicial $Q$ suffices with $B=k$ in this latter version.

With $`2^{O(D)}`$ positive basis cones per witness on that edge the resulting inequality is

```math
 b\ge\Omega\left(D^2 2^{-2\gamma a/D}\right).
```

This saves the factor $`1+a/D`$ in [equation (5)](polarity.md#consequence-on-one-correlation-wall). In particular $`b=\omega(D\log D)`$ if $`a\le(2\gamma)^{-1}D\log(D/\log D)-\omega(D)`$, using binary logarithms. One can impose the same incidence hypothesis only on the projected winning face at a [local price](local.md) and use its own row budget.

This extra condition is compatible with [every vertex winning on every wall](shadows.md#restoring-full-dimension). Inside the open set of maps in that construction require the rank on each lift face direction space, after projection onto each $`W_e`$, to be the minimum of the two dimensions. Each condition is open dense by a nonzero minor, and there are finitely many. Every facet of an image of dimension $`k=D-1`$ then pulls back to a lift face of dimension exactly $`k-1`$. Each face of the triangular cube fixes one bound at each of some coordinates. The remaining coordinates range in intervals of positive length, so a face of dimension $`k-1`$ has $`2^{k-1}`$ vertices. This bounds $B$ although the whole image on every wall has $`2^m`$ vertices. The example concerns the counting hypothesis alone. It provides no low-cost positive lift.
