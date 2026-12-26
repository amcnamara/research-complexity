# Component threshold and verification record

Let $C_n=2\binom n3$. In the minimum-free ordering dual the quantity below is the maximum total weight divided by $C_n$. All cycle refinements, including unrestricted-degree conjunctions, must satisfy the absolute mass bound. The cap $k$ applies to every strongly connected component on the **negative** support. Positive support is unrestricted.

| Cap | Conclusion | Proof |
|---|---|---|
| $k\le4$ | Bounded between one and 8,749 for $n\ge3$ | [Two disjoint samples](four.md) at `776cb098157e80c8a62a5644d64f1afa02facd9b` |
| $k\ge5$ | At least $\Omega((\log n)^2)$, even with both signs capped at five | [Signed prefixes](five.md) at `dd8618aaea48d5c680d471dd3161036e5d238199` |
| Every fixed $k\ge3$ | At most $O_k(n^{k-2})$ | [Strong subsets and nested cuts](boundary.md) at `1d61a678586052fd2fa7397a4c2a6ac7db751883` |

The middle row also gives an unrestricted lower bound. The upper rows are restricted to the indicated negative support. The nested-cut estimate separately bounds weights when only the leading component is capped. It implies that matching the [reviewed quasipolynomial upper comparison](../../results/ge-check-two.json) at `56464b631f16faf61c752bee85b0ce4d15356ea7` requires leading components on negative inputs of size at least $(\log_2 n)/2-O(1)$. A superpolynomial lower bound remains open here.

## Two adverse controls for the approximation

Use the unscaled signed measure $Y$ of [the construction](five.md#5-the-same-measure-for-every-test), before multiplying by $C_n m^2/21$. For dyadic $m\ge2$, $Q_m(1)=1$ and $Q_m'(1)=3$. Indeed the map $4z(1-z)$ takes one to zero with derivative minus four, and at zero has derivative four. Hence $U_m'(1)=-m^2$, so $P_m(1)=0$ and $P_m'(1)=-1$. The bare triangle mass vanishes since the net cycle counts are ten for $X$ and two for every $D_j$.

* **A fixed outsider beats one specified triangle vertex.** Multiply masses by $C_n$. For a cyclic alignment the outsider occupies each special slot with probability $1/N$, where $N=n-3$. The residual profiles `17` and `37` give $5((1+1/3)+(1+2/3))/N=15/N$ for $X$. The two cycles of the four-block in $D_j$ give $(2j+1)/N$, and its initial triangle contributes zero. Thus the actual normalized result is $(15-5(2Q_m'(1)+Q_m(1)))/N=-20/N$.
* **A specified disjoint oriented triangle also occurs.** No template in $X$ has two disjoint cycles. Each positive template in $D_j$ has four ordered pairs of disjoint cycles and the subtracted template has none. Thus the result after multiplication by $C_n$ is $-20/C_{n-3}$.

The product approximation gives zero in both tests. Its error allowance is necessary. For a separate exact check take $m=2$ so $Q_m=z^3$, and use seven labels, the smallest size fitting these templates. This checks placements **outside** the asymptotic size guarantee. [controls.py](controls.py) enumerates all $7!$ labelings of each template. It finds normalized masses $0,-5,-5/2$ for the bare and two refined tests respectively.

The same replay compares all 4,096 conjunctions of edges directed out of a fixed triangle with the ordered sampling formula **without** replacement. For each outsider $i$ put $z_i=1$ if untested, zero otherwise, and let $b_i$ count compatible masks from 1 to 6 divided by three. For a uniform ordered sample $i,j,k,l$ of the four outsiders, the exact load after multiplication by $C_7$ is

```math
5\,\mathbb E[b_i z_j(1-z_k z_l)].
```

Indeed the signed table leaves one mixed and one preceding slot, while the four-block in the correction leaves one mixed and three preceding slots. There are no tests between outsiders in this comparison. The proof for arbitrary comparisons uses the insertion argument.

## Verification boundary

[Prefix.lean](Prefix.lean) and [Table.lean](Table.lean) are pinned at `d6ef955c2a09764ea1bee51c88df9b969f04e132`.

* `OrderingPrefix.insertion` conditions on a fixed order of the outsiders before deletion. It bounds the actual count between the proxy count and that count plus twice the single-label inclusion cap and the number of outsiders times the pair cap. The predicate on chosen slots is arbitrary. For a uniform injection the caps divided by sample size are $h/N$ and $h(h-1)/(N(N-1))$. The proof uses only the forward cut, its reverse exclusion and agreement on the tail.
* `rangeP`, `smallResidual` and `finalLoad` check the dyadic iteration, the small residual and the normalized absolute bound given the aggregate error. They use $4^r=m^2$.
* `OrderingTable.tables`, `cancellation` and `noMinima` use kernel reduction over ordered triangles of the five masks. The table keeps all alignments, sorts the two outsider masks and packs them into decimal digits. The cancellation theorem does not require choosing a canonical rotation.

The injection marginals, independent-sampling comparison, application to tournaments, general shifts, coefficient growth, size estimates, four-vertex argument and nested cuts remain hand proofs. The Python checks are finite controls. No end-to-end Lean formalization or independent verdict on this threshold is claimed.

Run from the repository root with Lean 4.19.0 and the sibling Mathlib tree at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-components
for f in four profiles controls cuts; do python3 -B "$d/$f.py" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Prefix Table; do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
```

The four prefix declarations report `propext`, `Classical.choice` and `Quot.sound`. The three table declarations report only `propext`.

## Comparison and next test

This extends [ge-order](../ge-order/block.md) at `94ce9877b6949f6ea80780128499609032b110fd`. The initial fixed-block method preserved a constant ratio. The new lower bound needs a growing set of positions, a finite cancellation of the visible triangle patterns and uniform error control on all refined faces. The initial idea of comparing partial and full wins on a sampled subset came from the supervisor's three-vertex control. Two disjoint subsets force two distinct mixed outsiders.

[Potechin and Zhang, arXiv:2205.03577v1 §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) report finite LP evidence. The published [ICALP 2024 paper, §4 question 2 and Appendix C](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) supplies the model and the small-set identity used for the quantitative cut bound. The threshold proof uses no experimental premise. The local program and historical searches, the [citation ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv), partial S2AG CS and Crossref records for the preprint and DOI, arXiv metadata through December 23, 2026, and public searches on ordering, tournament domination and unary coefficient bounds leave priority unresolved. Historical semantic vectors were stale on the component query. The claims are separate from questions of proof length, binary versus unary simulation and ordinary computational hardness.

A distinct next test would try to upper-bound the growth for cap five by exploiting the exact restrictions on moving the four-block. In the opposite direction a superpolynomial goal would require new leading components of unbounded size. Repeating the same bounded templates cannot achieve it.
