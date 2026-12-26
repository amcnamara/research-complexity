# A five-label signed ordering witness

**Claim.** Vertex relabeling symmetry suffices for the first improvement. The real dual has value 27 on five labels, against 25 with nonnegative weights. This reproduces a published value. The evidence here is an explicit rational witness and finite proof of feasibility. The permutation average preserves every constraint because it permutes the family of refined violations. Replacing each orbit by a sorted outdegree sequence is an additional restriction.

## Model and comparison

An edge $i\to j$ says that $i$ is smaller. A column is an outgoing star or an oriented three-cycle, with any further edge literals. Inconsistent literals give zero. On every tournament the primal linear combination must equal one. The cost is the sum of absolute coefficients, with Boolean evaluation and both polarities allowed, without a degree restriction or extensions. A signed weight function whose sum on each column is in $[-1,1]$ gives a lower bound by weighting the identity and applying the triangle inequality. The same bound applies to integer coefficients.

The [control](../../../../../../../../metrics/2026-12-25-total-search/ordering.md) at revision `0973310e48aeda02d2b3d6c5df159930118f523f` counts $M=n+2\binom n3$ violations. A transitive order or a leading cycle followed by a transitive order realizes just the prescribed violation. Putting a unit on each such private point is feasible. Summing the bare-column inequalities bounds every nonnegative objective by $M$ since the violations cover all tournaments. For one and two labels the stars partition. For three and four labels $M$ equals the [Potechin–Zhang upper bound, Appendix C, Definition 30 and Theorem 32](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) (ICALP 2024, July 2, published). On five labels their pointwise identity has five stars and 22 cycle refinements of degree five, all coefficients one. Thus our lower bound also gives the integer optimum. Their [full version, §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) (2022 preprint) reports 27 and 52 for five and six labels by LP. We use the published upper bound only for optimality and minimality.

## Exact orbit totals

The score string sorts the five outdegrees increasingly. For `11233`, count how many vertices of score one the unique vertex of score two beats. This statistic separates the two orbits. Zero rows with the same score are grouped.

| Scores | Extra condition | Orbit sizes | Weight per point | Orbit totals |
|---|---|---|---|---|
| `01234` | | 120 | $1/6$ | 20 |
| `01333` | | 40 | $1/2$ | 20 |
| `02224` | | 40 | 0 | 0 |
| `02233` | | 120 | $-1/6$ | $-20$ |
| `11134` | | 40 | 0 | 0 |
| `11224` | | 120 | $-1/8$ | $-15$ |
| `11233` | beats one | 120 | $1/6$ | 20 |
| `11233` | beats two | 120 | 0 | 0 |
| `12223` | | 40, 120, 120 | 0 | 0, 0, 0 |
| `22222` | | 24 | $1/12$ | 2 |

The minimum-bearing rows contribute $20-15=5$. The others contribute $20-20+20+2=22$. In particular deleting the negative minimum-bearing tournaments while keeping the rest would overload the bare cycle. Each such cycle sees $3/2$ more mass after that deletion, since each of the negative star tournaments has two cycles and there are 20 oriented cycles.

## Exhaustion of refinements

Here is the finite proof with integer arithmetic, reproduced by `python3` on [five.py](five.py). Encode a tournament by the ten unordered pairs in lexicographic order. A set bit means the smaller **label** beats the larger. Partition all 1,024 masks by taking every permutation of the least unvisited mask. The images form its full orbit. Remove precisely those images and repeat. The resulting 12 rows before grouping give the multiplicities above.

For a fixed anchor let $B$ be the set of its required one-bits and $F$ the remaining free coordinates, excluding required zero-bits as well. For each $S\subseteq F$ initialize bins indexed by $R\subseteq S$. For each $X\subseteq F$ add $24y(B\cup X)$ to bin $X\cap S$. This counts every completion of the refinement with fixed ones $R$ and fixed zeros $S\setminus R$ exactly once. The submask loop uses the preceding binary submask and includes zero. All bins occur since $X=R$ suffices. Ranging over $S$ covers every consistent conjunction including the bare anchor and the singletons.

| Anchor | Anchors tested | Free bits | Bins per anchor | Minimum | Maximum | Bins at 24 per anchor |
|---|---|---|---|---|---|---|
| Star | 5 | 6 | 729 | $-18$ | 24 | 9 |
| Cycle | 20 | 7 | 2,187 | $-18$ | 24 | 40 |

The extrema in units of $1/24$ certify all 47,385 anchored constraints, counting overlaps with multiplicity. The check uses $2^{2f}$ bin additions per anchor with $f$ free bits. It needs no numerical tolerance or optimization. This is an exhaustive calculation and hand reduction, without independent review. A larger-label construction must still bound the star refinements when it replicates the triangle mass.
