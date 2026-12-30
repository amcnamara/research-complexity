# Prior result for the separated maximum

The alternative count in [paired-chains, Section 5](../paired-chains/reuse.md#5-a-priced-obstruction-to-separated-alternatives) in the assigned equal-size, single-pair case follows from **Cartwright and Chan, Proposition 1**. I checked [arXiv:0912.1411v1, Section 2, pp. 3–4](https://arxiv.org/pdf/0912.1411v1#page=4) and the [FPSAC statement, Proposition 1](https://dmtcs.episciences.org/articles/2865/download#page=4). The proposition bounds tropical rank relative to a prevariety by the chromatic number of a deficiency hypergraph. Its hypotheses in Section 2 allow arbitrary finite coordinates, despite the symmetric matrices in the paper's title.

## Direct application

Use the finite grid with one positive marker of height $`\delta`$ in each of the three groups. Take the Cartesian product of all marker locations, including incompatible choices. Make $`\delta\gt0`$ small enough for this grid to lie in the neighborhood of exactness. A compatible coordinate $r$ uses labels

```math
 ((\alpha,i),(\alpha,j),(s(\alpha),i,j)).
```

At it $`f_r=3\delta`$. Every incompatible coordinate has value at most $`2\delta`$, because a single mode and cell must collect all three markers to exceed that. Two different compatible coordinates $r,t$ yield incompatible coordinates $`r',t'`$ on swapping the first group if it differs, or the second otherwise. In the first case the other two groups determine the first. In the second they determine the second.

Put $`w=-f`$ on this finite grid to use the minimum convention. For each pair take the tropical polynomial in grid variables $z$ given by

```math
 \min(z_r+z_t,\ z_{r'}+z_{t'}).
```

Take the prevariety to be the intersection of the hypersurfaces of exactly these polynomials. All exponents are nonnegative. Each negated separated alternative lies in this set since the two sums coincide under the swap. Their coordinatewise minimum is $w$. At $w$ the first term is the unique minimum, since $`-6\delta\lt-4\delta`$. Its support gives edge $`\{r,t\}`$. The compatible coordinates therefore form a clique of size $`Mp^2`$. Proposition 1 gives the claimed number of alternatives. The singleton case just needs an attained value. The binary gate count uses the additional elementary observation that the root and two slots per maximum cover every reachable vertex.

This is an application of an earlier result. The specific grid, swaps and physical gate accounting are supplied here. No identification of the whole prevariety with the set of separated tables is needed. Signed combinations of intermediate maxima need not be a terminal maximum of this form.

## Other comparisons

* [Jukna, v2, Corollary 13 and its proof](https://arxiv.org/pdf/1406.3065v2#page=15) uses the same determination by two labels for the triangle polynomial. The cubic count there charges pure semiring computations. The grid test grants arbitrary within-group functions and charges only terminal binary maxima.
* [Develin, Santos and Sturmfels, v2, Proposition 2.1](https://arxiv.org/pdf/math/0312114v2#page=3) treats a two-index Barvinok factorization. A fixed flattening permits an unrestricted function of two groups together. The proof here can change the swapped group with the pair.
* For the two signed statements, [ordered residuals, (2)–(4)](../ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` records the related two-slot pairing. Here a fixed baseline supplies one gap row per gate. The relevant subspace contains the sums over the exceptional set on each probe. Individual exceptional rows can cancel. None of these comparisons is an additional mathematical premise for the independent proofs.

## Coverage

I searched the programs, cumulative local and public semantic indexes for switched adjoints, signed cut derivatives, terminal maxima, tropical rank, fooling sets and triangle circuits. I used offline academic title searches and both citation directions for the three preprints above and the published identifiers [Cartwright–Chan](https://doi.org/10.1007/s00493-012-2701-4), [FPSAC](https://doi.org/10.46298/dmtcs.2865), [Jukna](https://doi.org/10.1007/s00224-014-9574-4) and [Develin–Santos–Sturmfels](https://doi.org/10.1017/9781009701259.014).

The snapshots cover arXiv 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 with CS-to-CS citing years from 2020 and abstracts from 2018, and July 2026 Crossref-to-arXiv data with partial updates. The book chapter and FPSAC identifiers lacked S2AG matches. I used publisher metadata to resolve the Cartwright–Chan journal article and the Cambridge chapter. Additional extraction and citation requests were pending in the shared queue. Recent citations, non-CS material, equivalence of editions and priority of the particular applications remain open.
