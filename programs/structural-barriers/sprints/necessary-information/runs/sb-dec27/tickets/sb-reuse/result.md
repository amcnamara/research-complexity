# The marginal cost of a second late demand

**REUSE · candidate handback.** Take one arbitrary table, one supplier word and an exact deterministic report at a fixed first budget. The observer sees both row addresses before reporting. Only the reader knows the corresponding supplier entries and chooses the position and bit afterward. Costs are worst-case fixed lengths with public codes and free local work. Full model and finite proofs are in [pairs.md](pairs.md). Write $`Q_j`$ for the minimum report length for $j$ rows over all partitions into at most $`2^p`$ supplier cells, with all ordered pairs allowed for two rows.

| Test | Finding |
|---|---|
| Within one cell | The extra required table information is $`b\lvert S_v\setminus S_u\rvert`$ bits for row projections $`S_u,S_v`$. One witness word per index suffices. |
| Across cells | For maximum within-cell union $D$, $bD$ is necessary and $`bD+\lceil\log_2(1+h\ln(1+2^b))\rceil`$ suffices. A single decoder may need extra bits. |
| Equal or disjoint | Equal rows cost exactly the one-row price. In the balanced disjoint-alphabet control at integral block budgets the second row doubles it, even after repartitioning. |
| Correlated | With $`t=h=6,b=1,p=15`$, two partitions with identical union families have one-row cost two and two-row costs three and four. The optimized pair of costs is $`(2,3)`$. |
| Full domain, $t=bh$ | At one supplier bit per row, the optimized marginal is about $`0.217706\,bh`$ to leading order. Retaining a one-row optimal partition raises the least marginal to $`0.25\,bh`$. |

The [simultaneous tradeoff](tradeoff.md) gives matching limits for every finite limiting supplier rate. Below, one control quantifies the error in combining impossible demands across cells. A second bound handles a growing number of supplier bits per row, where vanishing fractions of the table can still mean large absolute costs.

## The cost of combining different cells

Fix any full-domain partition. Let $`D_{\rm all}`$ maximize the size of the union of **any** two row projections, even from different cells. Set $`\rho=2^{-p/t}`$. Then

```math
D_{\rm all}\ge h(2\rho-\rho^2).
```

Indeed, some projection $S$ has size at least $`\rho h`$ by the largest-cell product bound. If its complement is empty the conclusion holds. Otherwise restrict to words drawn entirely from that complement. The same product bound gives a projection in the restricted partition of size at least $`\rho(h-|S|)`$. Its original projection therefore adds at least that many elements to $S$. These projections need never be available together.

The minimum of this statistic divided by $h$ tends to $`2e^{-R}-e^{-2R}`$ when $`t=bh`$ and $`p\ln2/t\to R\lt\infty`$. For $R=0$ this follows by the trivial cap. Otherwise in the [list construction](tradeoff.md#construction-with-fixed-budgets) use $m=h$ and $`w_h=(p\ln2-\ln(1+t\ln h))/t`$. This is eventually positive with inclusion parameter bounded away from one. Every box uses the same library on the same alphabet. The union cap therefore holds even across boxes. But the optimized **actual** report fraction is strictly smaller for $`0\lt R\lt a`$, where $`e^a=1+2a`$ and $a$ is positive. In particular counting impossible cross-cell unions overprices the optimized report by about $`0.032294\,bh`$ at one bit per row. The cheaper code still uses a common decoder. This distinguishes a restriction on the permitted projections from a restriction on how answers are read.

## When few entries remain possible

Assume $`t=bh`$, $`k=h2^{-p/t}\ge1`$ and $`k/h\le1/64`$. Write

```math
r=4\sqrt{k/h},\quad H(r)=-r\ln r-(1-r)\ln(1-r),\quad
E=\frac{H(r)+r\ln4+(\ln 2)/t}{1-r},\quad
B=\left\lceil\frac{h}{\lfloor h/k\rfloor}\right\rceil .
```

Then the following bounds hold, with the two upper bounds achieved or improved by the same partition.

```math
b\lceil k\rceil\le Q_1\le bB,\qquad
2b\lceil k e^{-E}\rceil\le Q_2\le 2bB .
```

**Lower bound.** The first inequality follows from the usual projection product. For the pair bound consider any partition and its within-cell maximum $D$. If $`D\ge4k`$ the claim follows from $`2\lceil k\rceil\le4k`$. Otherwise choose a uniform word and let $`n_i`$ count its copies of index $i$. Counting equal ordered pairs gives

```math
\mathbb E\sum_i n_i^2=t+t(t-1)/h\le 2t^2/h .
```

At least half the words have sum of squares at most $`4t^2/h`$. Some cell contains at least $`k^t/2`$ such words. Fix its largest projection $S$ of size $s$. Every such word visits $S$ in at most $`2t\sqrt{s/h}\le rt`$ positions by Cauchy–Schwarz. Every row has at most $`v=\min\{s,D-s\}`$ options outside $S$ by taking its union with $S$. In particular $v\ge1$ since $`r\le1/2`$ and some such word occurs. Counting the positions inside $S$ and then the symbols gives

```math
k^t/2\le\sum_{j\le rt}\binom tj s^j v^{t-j}
\le \exp(tH(r))(4k)^{rt}v^{(1-r)t}.
```

For the binomial sum, a specific subset of at most $rt$ positions has probability at least $`\exp(-tH(r))`$ under independent inclusion with probability $r$. Also $`v\le s\lt4k`$. Rearranging gives $`v\ge k e^{-E}`$. Both $s$ and $D-s$ are integers at least $v$, proving the bound by the union converse.

**Upper bound.** Partition the alphabet into $`\lfloor h/k\rfloor`$ blocks of sizes at most $B$. The supplier's vector of block numbers has at most $`2^p`$ possible values, so encode it jointly. Send the selected blocks in address order, omitting a repeated block and padding. The reader infers the blocks and offsets from the actual indices. When $k\lt1$ the whole supplier word fits. Then $`Q_1=b,Q_2=2b`$ for $`h,t\ge2`$ by a word using two distinct indices.

**Consequences.** If $`k\to\infty`$ and $`k=o(h)`$, then $`E=o(1)`$ and $`B/k\to1`$. The optimized marginal is $`(1+o(1))bk`$, even with full overlap allowed. If $k$ tends to a fixed noninteger greater than one, both ceilings stabilize at its ceiling and the pair price is eventually exactly twice the single price. For $`k=2,h=2048,b=1,p=10t`$, the pre-ceiling lower value exceeds one and $B=2$, giving $`(Q_1,Q_2)=(2,4)`$. Integer boundaries without divisibility can still leave a gap. These conclusions concern the largest report, with no independence assumption on the two selected entries inside a cell.

## Replay and evidence status

Run `python3 -B pairs.py` and `python3 -B counts.py` in this directory. The first checks the two partitions and their common decoders. The second checks the degree sum, counts labeled matchings and balanced words, and tests the permanent inequality using integer powers on 3,187 projection systems up to row permutation. It tests the log-moment estimate numerically on 15,504 additional profiles, averages exact rational inclusion probabilities over 2,408 small word and list profiles, and checks the sparse example with integer arithmetic. The coverage check tests averaging over the chosen residual set. It does not certify the random library existence proof.

[Pairs.lean](Pairs.lean) checks the union converse and incidence sum. [Moments.lean](Moments.lean) additionally checks the key implication `TwoLateRows.log_moment`. For positive total omission and $`0\lt c\lt1`$ it proves

```math
c\sum_i -\ln(1-z_i)\le
\left(\sum_i z_i\right)(-\ln(1-c))
\quad\Longrightarrow\quad
\sum_i z_i^2\le c\sum_i z_i .
```

Substitute $`c=1-e^{-w}`$ in the [converse](tradeoff.md#converse-for-every-partition). The Lean proof compares logarithm series termwise via weighted Jensen for powers, with strictness from the quadratic term. Use the [pinned replay](tradeoff.md#scope-sources-and-formal-coverage) once per file, changing `file` to `"$PWD/Moments.lean"` for the second. All three axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. No formal proof of the entire tradeoff, sparse counting argument or finite separation is claimed. Independent review remains open.

## Prior comparisons and decision

The starting [one-row reduction](https://github.com/amcnamara/research-complexity/blob/669d03fcec2f568e6c873125e56768f20ea0e2e6/programs/structural-barriers/TRANSFER.md#one-codebook-for-all-first-messages), [literature controls](https://github.com/amcnamara/research-complexity/blob/669d03fcec2f568e6c873125e56768f20ea0e2e6/programs/structural-barriers/LITERATURE.md) and [support arguments](pairs.md#checks-and-overlap) identify known coloring and array tools. [Sharing requests at physical gates](https://github.com/amcnamara/research-complexity/blob/669d03fcec2f568e6c873125e56768f20ea0e2e6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-sharing/result.md) prices wires in a supplied implementation. Here neither wires nor the work to build the public codes are charged.

* [Harangi, Niu and Bai, v3, 18 August 2023, Theorems 2.10 and 2.15 and `3](https://arxiv.org/pdf/2208.14899v3#page=9) use coordinate inclusion probabilities, mean negative log and random boxes for set-system entropy. See also the [journal record](https://doi.org/10.1016/j.ejc.2023.103779). Their system is given and a fixed positive exceptional probability is allowed. Here the alphabet grows with word length, each box can change its permitted lists, **within** each box every pair must obey a union bound, and every word must be covered. A single common family with the same bound on arbitrary unions loses the amount proved above.
* The [permanent comparison](tradeoff.md#scope-sources-and-formal-coverage) already supplies the permutation counting method. The proposed change is using repeated columns, two moments of the column omissions and a matching cover under simultaneous cost bounds. The array reduction alone does not optimize the supplier partition.
* [Mackenzie and Saffidine, corrected v2, 14 April 2026, Theorem 2.7](https://arxiv.org/pdf/2411.19003v2#page=5) give unbounded additive savings per instance along a family of two-party total problems, with the number of copies also allowed to grow. The [revision record](https://arxiv.org/abs/2411.19003) reports a repaired argument. Their direct-sum theorem is not used here. A single table, correlated indices, fixed two positions and separate budgets are essential to this comparison.

The 27 December search used the programs index, local archive, paper vectors and [academic graph](../../../../../../../../graph/knowledge/README.md) for shared decoders, zero-error side information, variable strength arrays, box covers and permutation anticodes. The arXiv changes ran through 25 December. S2AG CS v2 was dated 10 November, with incoming and outgoing edges restricted to CS and citing years from 2020. Checks included arXiv and publication identifiers for the array, graph entropy, permutation, functional compression and direct-sum comparisons. Some versions had no indexed references. Local historical vectors were stale, paper vectors available. The shared queue indexed the full texts of Harangi et al. v3, Meng and Ramamoorthy v4 and Moura et al. v2. No priority conclusion follows.

**Recommendation.** Check the balanced-word converse and residual-set construction independently before further transfer. The decisive test is whether a single partition can beat the two-row limit while keeping its one-row optimum, with a common reader that sees the actual pair. The proof allows arbitrary correlations, including missing pairs. It does not cover early disclosure, noisy tables, small local computation budgets or arbitrary changes of access order. No class consequence or change to the endpoint obligation.
