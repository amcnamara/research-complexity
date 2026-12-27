# A free orbit forces inverse square root error

Write $N=2^{u^2}$ for the number of labelled digraphs with loops allowed, $M$ for the number of equally likely suffixes, and $r=M/N$. Use at most two fixed nonadaptive queries per labelling, zero outside paths starting `1,2`. The test can depend on the source only through its answer bits. Let $p$ be the fraction of these suffixes that change the output when exchanging the first two labels. The swapped mate is always zero.

Assume $p=0$ whenever the full table is invariant. For every other table suppose $`|p-\Delta|\le\epsilon\Delta`$, where $\Delta$ compares a uniform graph with a uniformly random relabelling. For $u\ge4$, $r\ge1$ and $`t=u!\ge48r+4`$, necessarily

```math
\epsilon\ge \frac{1}{48\sqrt r}. \qquad (1)
```

It suffices to test singletons and exactly balanced sets on one free orbit, together with their whole-table complements. This is a worst-case bound at each size. Every table used in the proof can be hardwired at that size into a clocked source. There is no assertion that one fixed efficient source must attain all the worst cases.

## From suffixes to cuts

As in [the earlier density argument](../logic-path-density/necessity.md#tests-as-oriented-comparisons) at `c19951696a22f903c88b2ed672190cfbea6974ee`, every suffix must reject on every invariant table. Unless its queries are two distinct entries in the same orbit, all possible answer patterns occur on invariant tables. A remaining test can accept `10` or `01` or both. Give its unordered edge weight equal to the number of accepted patterns, adding contributions on repeated edges. The resulting weighted degrees are integers.

Use the orbit of the spanning directed path, of size $t$ because the path is rigid. For $S$ of size $s$ in this orbit, use its indicator and that indicator's complement on the **whole** table. Both have $`\Delta=2s(t-s)/(Nt)`$. Summing their acceptance counts gives the weighted cut $W(S)$, whence

```math
\left|W(S)-4rs(t-s)/t\right|\le\epsilon\cdot 4rs(t-s)/t. \qquad (2)
```

If $w_{xy}$ is the total weight on one pair, the two singleton cuts minus the pair cut equal $2w_{xy}$. Thus $`|w_{xy}-4r/t|\le(8-12/t)r\epsilon`$. For example, a nonzero edge already gives $`\epsilon\ge(1-4r/t)/(8r)`$ when $t\gt4r$. The pair test alone misses the stronger order in (1).

## Isolating edges by pairing the two halves

We may suppose $\epsilon\lt1/2$. Singletons in (2) give weighted degree between $`2r(t-1)/t`$ and $6r$. Hence each vertex has at most $6r$ distinct neighbours and total edge weight is at least $r(t-1)$.

Put the vertices in uniform random order. Split the order into halves and pair consecutive vertices within each half, possible since $4\mid t$. Write the left pairs as $(x_i,x'_i)$ and the right ones as $(y_j,y'_j)$. For their interactions set

```math
C_{ij}=w_{x_i y_j}-w_{x_i y'_j}-w_{x'_i y_j}+w_{x'_i y'_j}.
```

An edge crosses the halves with probability $`t/(2(t-1))`$. Conditional on this event and the two endpoint positions, the partners are drawn uniformly without replacement from the other $t-2$ vertices. Each of the other three possible edges in the same two-by-two block has probability at most $`6r/(t-3)`$ of being present. For the edge between the partners expose one partner first. By the union bound the original crossing edge is alone in its block with probability at least $1/2$ conditional on crossing. Its entire weight then contributes to $`|C_{ij}|`$. These isolated contributions occupy separate blocks, so some pairing has

```math
\sum_{i,j}|C_{ij}|\ge r(t-1)\frac{t}{2(t-1)}\frac12 = rt/4. \qquad (3)
```

## Two balanced cuts

Each row has at most $12r$ nonzero entries by the two degree bounds. Give the right pairs independent uniform signs $b_j$, and let $Z_i=\sum_j C_{ij}b_j$. Put $`V_i=\sum_j C_{ij}^2`$. Expanding moments gives $`\mathbb E Z_i^2=V_i`$ and $`\mathbb E Z_i^4=3V_i^2-2\sum_j C_{ij}^4\le3V_i^2`$. Hölder applied to $`|Z_i|^{2/3}|Z_i|^{4/3}`$ gives $`V_i^3\le(\mathbb E|Z_i|)^2\mathbb E Z_i^4`$. For a nonzero row this yields

```math
\mathbb E|Z_i|\ge \sqrt{V_i/3}\ge\frac{\sum_j|C_{ij}|}{6\sqrt r},
```

by Cauchy–Schwarz. The bound also holds for a zero row. Choose signs attaining at least the sum of the expectations and give left pair $i$ the sign $a_i$ of $Z_i$, breaking ties arbitrarily. The two vertices in each pair take opposite signs in the listed order. Form the cut of positive vertices, then negate the entire left half and take the new positive cut. Both have size $t/2$. Within-half edges are unaffected. On an edge between halves the change in the crossing indicator equals the product of its original endpoint signs. Hence the increase in cut weight is

```math
\sum_{i,j} a_i C_{ij} b_j = \sum_i |Z_i| \ge t\sqrt r/24 .
```

By (2) the two cut weights are within $\epsilon rt$ of $rt$. This proves (1). At $v=k+3$ we have $`k+1\le r\lt k(k+1)`$ since $k$ is least with $k!\ge N$. As $k\le u^2+u$, the free-orbit hypothesis holds eventually. At $v=k+2$, [the prior factorial lemma](../logic-path/rounding.md#lemma-on-factorial-thresholds) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1` gives arbitrarily large sizes with $r\to 2$ along a subsequence. Thus even convergence with no specified rate fails at that shorter length.

## Literature and checks

This is cut approximation of a scaled complete graph on an individual orbit. The inverse square root scale is standard in sparsification. [Chen, Shi and Trevisan, v3, introduction and Theorem 2](https://arxiv.org/pdf/2008.05648v3#page=2) discuss the clique lower bound and give a random regular construction in a different parameter regime. [Andoni et al., Theorem 3.2](https://arxiv.org/pdf/1511.06099#page=10) states a lower bound for some graph at each permitted size and error. That quantifier alone would not specify our clique. The argument above directly handles integer weights, directional acceptance, a growing degree bound and the restricted family of witnesses.

* `python3 -B cuts.py` checks the polarization identity on 4,096 oriented plans on four abstract points. [The free-orbit control](cuts.py) uses all 120 orders of a directed path on five points, with two comparisons per graph at cyclic offsets 1 and 17 on the orbit. This tests $r=2$ independently of factorial rounding. Singleton weighted degrees are all 8. Two-point relative errors are $1/59$ and $14/59$. The seeded balanced test gives a cut weight difference of 136 and one relative error of $3/10$. Separately, the numerical hypothesis at $k+3$ holds for sizes 8 through 32 in a scan from 4 through 32.
* From `lean/` run `lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-fidelity/Paired.lean` with pinned Lean 4.19.0. [Paired.lean](Paired.lean) checks `Fidelity.complement`, `two_sets`, `flip_side` and `paired_balance`. All four report only `propext` and `Quot.sound`. Pairing probabilities, the moment bound and their application are hand proofs.
