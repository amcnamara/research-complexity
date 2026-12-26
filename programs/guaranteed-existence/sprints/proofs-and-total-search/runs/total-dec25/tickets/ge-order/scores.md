# Which symmetry loses mass?

**Answer for the ordering dual.** The full vertex permutation group, hence any of its subgroups, permits a strict signed improvement exactly when $n\ge5$. Even weights constant on each sorted outdegree sequence suffice for strict improvement throughout that range. But the latter restriction costs **exactly** $2/19$ at five labels. A single split of the score class `11233` recovers the full optimum. The unrestricted value 27 was already reported in [Potechin and Zhang §4.2](https://arxiv.org/pdf/2205.03577v1#page=15).

Use the model and first-size proof of [five.md](five.md) at `5294939459ddc1c0453618bc17067dd8928477c3`. The variable on a score class is the weight **per labeled tournament**. Any real dual can be averaged over vertex relabelings without loss because they permute the permitted faces. Score classes can contain multiple orbits. The argument for averaging does not extend to arbitrary permutations within a score class.

## An eight-face upper bound

Use labels $0,1,2,3,4$. The first three columns below use the star at zero. Column $S$ is bare, $U$ additionally requires label one to beat the other three remaining labels, and $V$ makes it lose to all three. The other five columns start with the triangle $0\to1\to2\to0$. Column $T$ is bare, $I$ adds $0\to3$, $J$ adds both $0\to3$ and $0\to4$, $K$ adds $0\to3$ and $1\to4$, and $L$ requires all six edges from the triangle to outsiders.

For each score string the table gives its size, a candidate numerator $w$ over 456, then its number of labeled members on each face. The last row gives integer multipliers for the faces.

| Scores | Size | $w$ | $S$ | $U$ | $V$ | $T$ | $I$ | $J$ | $K$ | $L$ |
|---|---|---|---|---|---|---|---|---|---|---|
| `01234` | 120 | 76 | 24 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| `01333` | 40 | 228 | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 |
| `02224` | 40 | 0 | 8 | 0 | 2 | 2 | 1 | 0 | 0 | 0 |
| `02233` | 120 | $-57$ | 0 | 0 | 0 | 12 | 9 | 6 | 6 | 0 |
| `11134` | 40 | 0 | 8 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| `11224` | 120 | $-57$ | 24 | 0 | 0 | 12 | 3 | 0 | 0 | 0 |
| `11233` | 240 | 18 | 0 | 0 | 0 | 36 | 18 | 14 | 8 | 0 |
| `12223` | 280 | 9 | 0 | 0 | 0 | 56 | 28 | 10 | 14 | 0 |
| `22222` | 24 | 36 | 0 | 0 | 0 | 6 | 3 | 0 | 2 | 0 |
| Multiplier | | | 83 | 32 | 16 | 16 | 32 | 168 | 132 | 32 |

The weighted sum of counts in each row is 19 times the row size. Multiply by the common signed weight in that row and sum. The result equals 19 times the objective. Each face has mass at most one, and the nonnegative multipliers sum to 511. This proves the upper bound $511/19$ on the score-restricted objective. The row equalities are aggregate identities within score classes. They do not give a pointwise primal.

The indicated numerators attain all eight upper constraints. For every anchored star the full list of 729 integer sums has range $[-342,456]$, and the same extrema hold for the 2,187 sums per oriented triangle. The objective is $12264/456=511/19$. Run `python3 -B` on [scores.py](scores.py) to reconstruct all row counts from the ten-bit masks, verify the multiplier identity and check every refinement with the [integer binning proof](five.md#exhaustion-of-refinements). These checks are finite exact arithmetic. They use no LP output.

**Specific failed projection.** Average the value-27 witness from [five.md](five.md) within each score class. Both `11233` orbits then have per-point weight $1/12$. On $J$ the two private completions contribute one, the six `02233` members contribute minus one and the 14 members of `11233` contribute $7/6$. All other contributions vanish. This is already a failure at two added literals.

## Strict gain at all larger sizes

Let $C_n=2\binom n3$ and $M_n=n+C_n$. For $n\ge5$ average a five-label witness of mass $A$ on a uniform leading five-set, beating a uniform transitive tail, and scale by $n/5$. As in [the block argument](block.md), a refinement restricts to a face or the empty set at each placement. A star must have its center in the block, so its absolute bound is preserved. A given cycle must have all three vertices there, so its refined absolute bound is at most

```math
\lambda=\frac n5\frac{20}{C_n}=\frac{12}{(n-1)(n-2)}\le1 .
```

For each oriented cycle add $1-\lambda$ uniformly on tournaments with that leading cycle and a transitive tail. None has a minimum or any other cycle. This fills the remaining cycle budget without overshooting on any refinement. The new objective is

```math
\frac n5 A+(1-\lambda)C_n=M_n+\frac n5(A-25).
```

The transitive tail can be recognized and peeled by scores as in [block.md](block.md), so score dependence is preserved. Taking $A=511/19$ gives excess $36n/95$ with scores alone. Taking $A=27$ gives $2n/5$ with full orbit information. From twelve labels the separate no-minimum construction also gives excess $289 C_n/56320$ with scores alone. One can take the larger applicable bound. These are lower bounds only beyond five labels.

## Scope and next decision

The obstruction is to collapsing all orbits at fixed scores while retaining the five-label optimum. It permits a persistent cubic gain with scores alone. The monotone ratio for the no-minimum model in [block.md](block.md) suggests a stronger test. Seek a family of leading blocks with **unbounded** ratio to the number of cycles, or a uniform bound for that ratio under a structural restriction. Replicating a fixed block with the displayed scaling only preserves its ratio. A superpolynomial lower bound for [ICALP 2024 §4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) would require more. No simulation, circuit or complexity-class conclusion follows.

Priority remains open. The starting program index, local semantic and lexical searches, the [December 25 citation ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv) for the ICALP DOI, academic index searches under that DOI and arXiv:2205.03577, and public searches for ordering, unary Nullstellensatz and coefficient bounds led to the cited authors' paper. The local arXiv metadata ran through December 23, 2026, with partial S2AG CS and Crossref coverage. The reported LP values are prior evidence. The eight-face comparison and block bounds here are separate derivations. No independent verification of these new statements is claimed.
