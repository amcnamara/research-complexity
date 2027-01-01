# Checks on the refined order bound

The [hand proof](order.md) is pinned at `73f31f4dfa139370a07ddc454445ca644e714b5d`. This is author evidence. I had prior exposure as the author of the [weak diagram test](../cv-cost/diagrams.md) and was given the separate-rank flag test. The question here is whether **one order embedding** can survive refinement above the earlier scale. Both the unrestricted and polytopal fan charges have the old order. This is a negative result for these charges only.

## Verification coverage

[Variation.lean](Variation.lean) checks the counting step of section 5. Use zero-based ranks. For each adjacent gap place the upper integral log loss in `upper`. For an exact endpoint a lower bound of upper minus one is still safe. The saturated interval touching zero cannot occur along a varying comparison, so its assigned integer is immaterial. The start rank is the first prefix of sufficient height on the ordered carrier of the larger cone. It is monotone and may be extended constantly past the last position.

* `narrow` bounds an upper suffix sum strictly below the next threshold whenever its interval crosses the current threshold.
* `unique` shows that a given rank crosses for at most one position.
* `masked` proves that if a union of other names covers each mismatched name, the number of mismatches is at most the number of ranks available for variation. It assumes incomparable names, a monotone start and that a change in a possible letter requires a rank crossing. In the application a different letter requires a different selected prefix, so some rank changes selection. A whole blank gives no bits.

The axiom reports for all three are `propext`, `Classical.choice` and `Quot.sound`. The actual log intervals from the fan, height and pattern arguments, probabilistic existence of separated letters, convexity, cost axioms and asymptotics remain hand proofs.

[mesh.py](mesh.py) checks the two-dimensional simplex and cube with fixed names. The color order uses all strict comparisons with each other and zero. The small case uses distinct names of the indexed faces at every position, so it does not test the local lemma. In two dimensions possible changes within an ordered sector occur only at the grid endpoints. The first eligible rank is fixed in its interior and a rank after it can change membership only at a mesh equality. Thus endpoints and one interior sum suffice. Comparisons use integers, including at ties and zero. The test checks both implications for every ordered pair of cones.

| Fan after both subdivisions | Cones | Ordered pairs | Failures |
|---|---:|---:|---:|
| Triangle | 337 | 113,569 | 0 |
| Square | 449 | 201,601 | 0 |

For ranks two and three the script also checks the last rank in 8,752 boxes with every strictly increasing positive height list ending at most at five and every adjacent interval, including the tail. Of these, 1,372 allow variation and none permits two varying positions. These synthetic height lists need not all arise from a fan. The adverse controls reproduce the false inclusion of section 2 and a failure of the variation bound if threshold spacing drops to one. In the latter case the two losses lie in $`[0,1]`$ and $`[1,2]`$, the first rank remains eligible, and the final rank can vary at both thresholds one and two.

Run from the repository root with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order
python3 -B "$d/mesh.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Variation.lean"
)
node graph/github_math.cjs "$d/order.md" "$d/verification.md"
node --test graph/test_markdown_math.cjs
```

## Dependencies and attribution

* [FKPT v2, Theorem 2.12, p. 10](https://arxiv.org/pdf/1111.0444v2#page=10) covers positive dimension, including a segment. [Gouveia, Parrilo and Thomas, Theorem 4.11](https://arxiv.org/pdf/1111.3164#page=15) has the corresponding Boolean factorization characterization. This use of an embedding requires reflection of order. No preservation of meets is assumed. [FKPT Proposition 3.2, p. 12](https://arxiv.org/pdf/1111.0444v2#page=12) gives $`O(k^2\log n)`$ for a fixed polytope of $n$ vertices with at most $k$ on a facet. On the polar of a simple realization of the flag fan it gives $`O(d^2\log n)`$ with $n$ the number of flag-fan rays. This estimate alone does not give section 5.
* [Kaibel and Weltge, v6, section 2](https://arxiv.org/pdf/1307.3543v6#page=3) supplies the disjoint-pair bound. The symmetric matrix version of the correlation hull has the same faces under diagonal and upper triangular coordinates. The old [reverse-incidence result](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-minima/intervals.md#4-reverse-incidence-gives-an-exact-characterization) already makes this fixed-body comparison. Its hypothesis on the labels of actual faces cannot simply be imposed on an arbitrary refinement.
* The only sorting input is the existence of $`O(d\log(d+1))`$ Boolean coordinates for the weak-order pattern, via [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) with the [AKS bound](https://doi.org/10.1145/800061.808726) as stated there. The binary flag bound uses [the published volume estimate](../cv-cost/counts.md#flag-counts-and-the-prism-operation) at `b92657a4b6147bbcee4cfbf11e228b07f680a345`. The local lemma argument in section 3 is included with its dependency calculation. Its independent letters prove existence of one simultaneous deterministic label map. There is no randomness or error per price.
* For the unit identity see [Pukhlikov and Khovanskii, Theorem 2, English pp. 343–344](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=7) and the [normalization proof](../cv-cost/diagrams.md#from-euler-convolution-to-a-real-fan). The [COST source audit](../cv-cost/audit.md) at `95482d6ebca0bc31fb494527bb781a6088c23276` separates [FLTZ v2, Main Theorem](https://arxiv.org/pdf/1007.0053v2#page=1) on a proper toric variety from [Basu v6, Theorem 4.5](https://arxiv.org/pdf/1309.5905v6#page=55) on hypercohomology in the specified hierarchy. Neither theorem prices arbitrary real refinements in original inequalities. The order proof requires neither. The [odd-component example, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) is a comparison only. Its virtual and ordinary costs differ widely, consistent with the binary ceiling.

The [sprint review](../../../../LITERATURE.md) and [search log](../../../../SEARCH.md) were read at `46f410d2da7d42ae02c1ec061b5af690c6a906f2`. Searches included Boolean embedding, 2-dimension, rectangle covers, simplicial face posets and barycentric subdivision. The semantic programs search recovered the reverse-incidence note and the [earlier permutahedron comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-certificates/evidence.md) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3`. The local historical index flagged staleness. Academic snapshots were arXiv 316 through 29 December 2026, S2AG CS through 10 November and Crossref links through July 2026. I sampled both link directions for arXiv 1111.0444, 1111.3164 and 1307.3543 and their [FKPT](https://doi.org/10.1016/j.disc.2012.09.015), [GPT](https://doi.org/10.1287/moor.1120.0575) and [KW](https://doi.org/10.1007/s00454-014-9655-9) journal identifiers, plus [Goemans](https://doi.org/10.1007/s10107-014-0757-1) and AKS by DOI. Outgoing coverage is sparse, including empty S2 reference lists. The theorem locators refer to the linked PDF editions. No complete edition comparison or priority claim follows.

The missing step for a stronger lower bound is a condition imposed by the same paid rows under every redesign that these order labels need not satisfy. A comparison on the original face lattice alone cannot close that gap.
