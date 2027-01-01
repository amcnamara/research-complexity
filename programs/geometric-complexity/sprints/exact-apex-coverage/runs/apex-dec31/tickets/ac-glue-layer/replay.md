# Exact checks on the layer construction

[The proof](https://github.com/amcnamara/research-complexity/blob/f286be269ed6ee1455860692bfa39b4fbdd12119/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-layer/layer.md) gives the asymptotic separation. This replay tests the geometry of (5)–(11) in three small physical graphs. The finite marker family is specified directly. It does not use the random tables or claim the asymptotic incidence bound from a sample.

## Fixed prices and graphs

Use eight positions, with anchor $0$, free positions $1,2,3$, spares $4,5,6$ and last position $7$. The supplied graph compares the height separately with each of the 256 label forms, sharing the sum of the first two singleton coordinates in the forms containing both. Counting additions from zero as in [replay.py](replay.py), this uses 2,753 additions and 256 maxima. Its signed copy has 6,530 physical gates, including the additions in each physical comparison. For the free word $x$ take the three marker bits

```math
               z_x=(x_1,x_2,x_3\mathbin{\oplus}(x_1 x_2)).
```

Their signs are realized by the first two free singleton coordinates and the exclusive disjunction of the third sign with the sign of the minimum of the first two. Negation, minimum and maximum use (5). We check zero, one or all three markers against separate spare pair signs. All prices are scaled to integers. The replay tests both adjacent labels at each of the eight free words.

| Spare sign checks | Gates in $B$ | Zero lift | Sign errors | Guard boundary | Clipping boundary | Partial clipping | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8,330 | 32 | 0 | 16 | 16 | 16 | 80 |
| 1 | 8,368 | 32 | 16 | 16 | 16 | 16 | 96 |
| 3 | 8,444 | 32 | 112 | 16 | 16 | 16 | 192 |

The test records an ambient slope at each physical wire with a point face. A sum loses this property if either summand does. At a maximum with equal child values it is retained exactly when both slopes exist and coincide. The replay verifies all 368 cases using these rules.

* **Zero lift.** All pair magnitudes are $`3/(16k^2)`$. The gap between the adjacent forms has absolute values $`2^{-16}`$ and $`2^{-64}`$ in separate tests. Every copied terminal has identical child values and slopes. Every physical wire has a point face. In the projection to height and the three anchor pairs, exactly twelve physical wire slopes vary with the free word. They are precisely the outputs in (8) with a projected coordinate added. The replay checks (11) at every wire from the rows at the zero marker and three unit markers, including both last bits and both gap sizes.
* **Sign errors.** Flip each nonempty subset of the checked spare pair signs, keeping the prescribed simple wall. Every such case has $`D=0`$ and a genuine nonpoint face at the old label comparison in the copy.
* **Two boundaries.** Vary the absolute value $u$ of the first negative spare singleton. It is strictly smaller than all other entries defining $`d_*`$ in (6). Writing $`L'`$ for $`L_y`$ without $u$, the guard becomes $`[(A-1)u-AP-L']_+`$. At zero argument the physical guard comparison has a nonpoint face. At $`D=3/(16k^2)`$ the positive anchor-pair coordinate reaches its clipping boundary and the corresponding maximum has a nonpoint face.
* **Partial clipping.** With $`D=1`$ there are fifteen actual misses in each graph. The remaining case, the zero free word with last bit zero, has several simultaneous nonpoint copied terminals. In this case the height equals the anchor singleton, and all pair coordinates and the last singleton clip to zero. At all sampled misses, including the fifteen with partial clipping, the replay checks the strict choices distinguishing the label and both the value and the slope of the two identities in (10).

The finite test also checks all 56 triples for independent augmented marker rows by their minors. At either fixed third marker bit the four augmented rows have rank at most three, whereas the four projected normals $(1,-x)$ have rank four by an integer determinant of absolute value one. No linear map can align all four with nonzero multipliers. Consequently $`2\le C(B)\le3`$ for each of these examples, using the full-patch upper argument in [the proof](layer.md#all-missed-patches-including-transition-regions) with the explicit markers. This check leaves the asymptotic existence argument and the extension across all prices to the written proof.

## Comparison and verification status

The [supervisor's construction](https://github.com/amcnamara/research-complexity/blob/f044ec8afd9d722cf8995f0aa3e4a94c510ad43e/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/shared-layer.md) already separates small groups from one full layer. It pays for individual labels to control which patches remain. [BUILD's precision repair bound](https://github.com/amcnamara/research-complexity/blob/f044ec8afd9d722cf8995f0aa3e4a94c510ad43e/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-build/repairs.md#one-region-for-the-whole-middle-layer) has many different missed labels in one linear region. Here the supplied graph pays for the complement through (7). Its projected slopes are constant on the selected patches, and a single choice region can meet only one missed label. No hypothesis on the number of earlier witnesses or breaks is made.

The injective maps used for (4) in the proof is related to [Naor, Schulman and Srinivasan, *Splitters and Near-Optimal Derandomization*, FOCS 1995, splitter definition](https://users.cms.caltech.edu/~schulman/Papers/splitters.pdf#page=1). The range here can be quadratic in the size of the separated set. The union bound and table costs are given directly. [Ovchinnikov, *Max-Min Representation of Piecewise Linear Functions*, Theorem 4.1](https://arxiv.org/pdf/math/0009026#page=3) concerns representation by linear components. The proof here counts the actual signed-pair implementation and controls the projections of its intermediate wires. Neither external result is an input to the bound.

Comparison used the published program index, semantic paper search and the academic graph with arXiv 316 including changes through 2026-12-29, S2AG CS v2 of 2026-11-10 and Crossref to arXiv of July 2026. The [FOCS article](https://doi.org/10.1109/sfcs.1995.492475) had 127 citing records and no references in the filtered S2AG results. A linked preprint record was unresolved. The max-min preprint was matched by arXiv identifier without a linked S2AG article in the search. Graph coverage and edition matching are incomplete. Priority and independent review remain open.

The [sixteen Lean checks](layer.md#limits-and-verification) and these fixed examples are author checks. The result concerns one supplied presentation followed by one final layer. It leaves the size of an arbitrary exact cover open.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-layer
node graph/github_math.cjs "$ticket/replay.md"
python3 -B "$ticket/replay.py"
```
