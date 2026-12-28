# How much arbitrary fractional weight is necessary alongside ordinary rectangles and blocks?

The [exception criterion](exceptions.md) and [the mixed representation](threshold.md) address different difficulties. Here is a test allowing the two tools together, even with partial contributions from both on the same pair.

Allow any one enlargement preserving disjoint question supports, as in [the protected example](protected.md). Choose a partition of the questions into blocks with pairwise intersecting supports in each block. Use ordinary rectangles, weighted rectangles confined to individual blocks and unrestricted weighted rectangles. Write $`M=m+F`$ for the number of ordinary rectangles plus the weight of block rectangles, and $R$ for the unrestricted weight. Every original incidence needs an ordinary rectangle or at least one unit of **combined** weight. Rectangles must be complete in the enlarged relation. We even waive demand on new incidences. The representation has no load cap.

**Tradeoff.** Fix any $`0\lt\eta\le1/2`$. There are tasks at $`W_2\le(1+\eta)w`$ with $`q_*=\Theta(w^{1/4})`$ such that for every sufficiently large fixed $C$,

```math
\min_{M\le Cw} R=\Theta_\eta(C^{-7} w). \qquad (7)
```

The constants are independent of $C$. How far out one must go in the sequence can depend on $C$. In particular **no** linear budget on the ordinary and blocked part permits sublinear unrestricted weight. This also rules out always getting $`L=o(w)`$ in the exception test at any fixed overlap threshold. Indeed its truncated blocks cost at most $`2w/\delta`$ and the exceptional subrelation costs $L$. The exponent in (7) describes the chosen sequence of scales.

## One size

Use the [protected relation](protected.md#a-relation-with-protected-pair-questions) with even square $`g\ge 8`$, $`H=d=g^2`$, $`n=g^{11/2}`$. For the principal suppliers and pair questions alone, all proposed representations still obey

```math
M+H R\ge g^6/512. \qquad (8)
```

The group and membership questions must remain present for the disjointness constraint. If $`m\ge Hd^2/512`$ this follows immediately. Otherwise use the [same small groups and simultaneous random restriction](protected.md#lower-bound-for-all-mixed-representations). At least half the groups are small and in expectation at least $`(3/4)\binom{H/2}{2}`$ pairs are successful. For each successful pair its two chosen incidences miss every ordinary rectangle. Any weighted term contributing at either one survives, which happens to a fixed term with probability at most $`2/d`$.

For a fixed restriction separate successful pairs by whether their two incidences receive a total unrestricted contribution of at least $`1/2`$.

* Those receiving at least that much number at most $`2(H-1)`$ times the surviving unrestricted weight. A term on one group can contribute at one endpoint for each of at most $`H-1`$ pairs. A term on two groups can contribute twice on just one pair.
* For each remaining pair both incidences need at least $`1/2`$ blocked weight. Within each block the number of distinct groups touched is at least the number of these pairs, by the star or triangle argument. Each such group needs at least $`1/2`$ surviving blocked weight using that group, and one term pays for at most two groups in its one block. Thus these pairs number at most four times the surviving blocked weight.

Taking expectations gives

```math
\frac{3H^2}{64}\le\frac34\binom{H/2}{2}
\le\frac{8F+4(H-1)R}{d},
```

which proves (8). The argument uses only weighted coverage and completeness on that slice. Additional questions in a block or additional suppliers in a term do not affect the charge.

Conversely the group and membership questions cost $`n+H`$ ordinary rectangles. For the pairs one can spend either $`O(g^6)`$ in blocks or $`O(g^4)`$ unrestricted weight, as in the protected construction. Use one block per group pair with all its omissions in the first case. For the second use one random set distribution per group. Both have inclusion probability $`1-1/(2d)`$ and cost at most $`4d`$ per distribution.

## Several sizes on one task

Choose a sufficiently large fixed even square $`g_0`$ that $`g^2+12g^5\le\eta g^{11/2}`$ for $`g\ge g_0`$. For $`1\le j\le s`$ put

```math
g_j=g_0\,16^j,\qquad n_j=g_j^{11/2},\qquad
T=2^{2s}n_s,\qquad N_j=\left\lfloor\frac{T2^{-j}}{n_j}\right\rfloor.
```

Take a disjoint sum with $`N_j`$ copies of size $`g_j`$. In each, allow every question with constant answer. Append [ordinary indexing](controls.md#load-one) with $h$ the largest even integer at most $`T^{1/4}`$ and $`h^3`$ rows. Use the observer tag to request the appropriate component. The question also identifies it. The tag match belongs to $Q$. Use the ordinary table answer for indexing. These rules give the required separate bit.

Weights add over disjoint components. The displayed covers give $`W_2\le(1+\eta)w`$ by the choice of $`g_0`$. We have $`T/2\le w\le3T`$ eventually since $`h^4\sim T`$ and $`\sum_j2^{-j}\le1`$. The observer sends the indexing table when requested and zeros otherwise, using $h$ bits with no first message. Restriction to indexing gives the matching lower bound $`h2^{-p/h^3}=\Omega(h)`$ at the actual $`p=\lfloor w^{3/4}\rfloor`$.

The supports of questions in distinct copies are originally disjoint, so no surviving nonempty rectangle touches questions in two copies even after enlargement. Thus (8) sums over all copies at scale $j$. Since $`N_j\ge T2^{-j}/(2n_j)`$, we get for the total costs

```math
M+g_j^2 R\ge T\sqrt{g_0}\,2^j/1024. \qquad (9)
```

For the lower bound in (7) take the least positive $j$ with $`\sqrt{g_0}\,2^j\ge8192 C`$. Eventually $`j\le s`$. For $`M\le Cw`$ we obtain $`g_j^2R\ge5CT`$ and $`g_j^2=O_\eta(C^8)`$, proving the bound.

For the reverse inequality keep indexing and all group and membership questions ordinary, at cost $`O(T)`$. Up through a cutoff $t$ use blocks on the pairs. This costs at most

```math
\sum_{j\le t} 4N_j g_j^6 \le 8 T\sqrt{g_0}\,2^t .
```

Above $t$ use unrestricted weight for the pairs, costing at most

```math
\sum_{j\gt t}4N_j g_j^4\le4T g_0^{-3/2}\sum_{j\gt t}2^{-7j}.
```

Take $`2^t`$ the largest power of two at most $`C/(64\sqrt{g_0})`$, for sufficiently large $C$ and $`s\ge t`$. This proves (7) without any enlargement.

## Imposing the obstruction on a hypothetical hard family

If the [unrestricted estimate with the price factor](reduction.md) fails, one can additionally require (7)'s **lower** bound for every fixed sufficiently large $C$ while keeping $`W_2/W\le1+\eta`$ and the normalized optimum divergent. Here the margin $`\eta`$ is arbitrarily small and fixed. We do not assert convergence to one in this stronger version.

Use the same reduction, adding a fourth auxiliary coordinate with the disjoint sum above, omitting its indexing. Take $`T=B/4`$ and $s$ largest with $`2^{2s}n_s\le T`$. Give this coordinate its own dummy as before. Its weight is at most $`(1+\eta)T`$, its excess at load two at most $`\eta T`$ and $`s\to\infty`$. The old total was at most $`(5/2+o(1))B`$ by the component formulas there. Thus $`B/2\le W\le4B`$ still holds and the old excess $`o(B)`$ plus $`\eta B/4`$ is at most $`\eta W`$ eventually. Freeze this coordinate at its dummy for the projection. The message accounting is unchanged. Restricting to this coordinate preserves (9), since disjointness between copies and the protective witnesses within each copy persist in the product. Now $`W\le16T`$, so replacing 8192 by 32768 in the choice of $j$ proves the lower bound.

The [arithmetic replay](tradeoff.py) checks (8)'s coefficients, the floors, the price cap and both sides of the budget calculation. This obstruction concerns the indicated decomposition. In particular a question-dependent split with separately chosen enlargements is outside it. The indexing example shows that even this joint failure is compatible with an optimal report at the requested scale.
