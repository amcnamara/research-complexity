# Two uses of the last edge

Use the [line model and notation](converse.md). Call the allowed singleton in each block its anchor. With the edge to the next anchor, the noiseless measurements can include a single parity check. Without that edge the last site has only one incident read. In a finite line the last block always needs separate treatment.

## A stopped vote

For any one legal measurement repeat it until the difference of the two reply counts first has absolute value $h$, a positive integer. Take the majority. Starting fresh, its error probability is at most $`3^{-h}`$, its mean duration is at most $`2h`$, and its second moment is $`O(h^2)`$ for either truth.

Indeed, in a hypothetical continuing stream the sum of $r$ correctness signs has mean $`r/2`$. If the vote is unfinished at $`r\ge4h`$, the sum is below $h$, an event of probability at most $`e^{-r/32}`$ by Hoeffding. This gives the second moment. Each wrong terminal prefix has probability $`3^{-h}`$ times its probability under the opposite truth. Sum over these disjoint prefixes. Finally the signed score at stopping is at most $h$ and has expectation half the mean duration by summing the fresh signs multiplied by the indicators that the corresponding reads are reached. These bounds hold conditional on any history before starting the vote and a fixed word.

## With and without a second anchor

**Closed block.** For blocks one through $`n-1`$, if crossing is allowed, take the following $`k=B+2`$ votes in order. Read the block’s own anchor, each of the $`B-1`$ internal adjacent parities, the edge crossing to the next anchor, and that next anchor itself. Use

```math
h=\left\lceil L/2+\log_3(4k)\right\rceil,\qquad \delta=3^{-h},\qquad k\delta\le\sqrt{\eta}/4 .
```

The true vote labels have XOR zero. If the votes have XOR one, discard them and retry the entire block. Otherwise take prefix XORs of lengths one through $B$ as estimates for the sites of this block. The same anchor may be sampled again for the next block with fresh noise. Both uses are charged.

A trial is rejected with probability at most $`k\delta`$. An accepted wrong estimate requires at least two wrong votes by cancellation, as in the [path check](https://github.com/amcnamara/research-complexity/blob/1f4d1f67605d8cc817076641e9b4fb6753084122/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbor-reads/NeighborReads.lean). The probability that two specified votes are both wrong in one attempt is at most $`\delta^2`$ by conditioning just before the later vote. Thus the eventual block error and mean total block duration are at most

```math
\frac{\binom{k}{2}\delta^2}{1-k\delta}\le\eta/24,\qquad U_c=\frac{2hk}{1-k\delta}. \qquad (9)
```

These follow by summing over the attempts reached, without assuming that trial duration and rejection are independent. The second moment is finite for fixed slack. For example, the duration of attempt $j$ multiplied by the event it is reached has second moment bounded by the fresh second moment times $`(k\delta)^{j-1}`$. Sum the square roots by the triangle inequality in $`L^2`$.

**Open block.** For the last block, or every block if crossing is forbidden, take one vote on the first anchor and one on each internal parity. Decode by the same prefix rule. Choose

```math
g=\lceil L+\log_3(24B)\rceil,\qquad B\,3^{-g}\le\eta/24,\qquad U_o=2gB. \qquad (10)
```

The union bound controls the error of the entire block and $`U_o`$ bounds the mean duration. In particular the very last bit is protected. Merely discarding the last block would not meet the pointwise requirement.

## One report and a hard cap

For a fixed word give each block independent fresh noise streams, including for repeated uses of a shared anchor. Let $`n_c=n-1`$ with crossing and $`n_c=0`$ without it. Define $`n_o=n-n_c`$. Couple to the uncapped runs and impose the global maximum

```math
T=\left\lceil n_c U_c+n_o U_o+m\right\rceil .
```

On hitting the cap with reads still needed, send a fixed valid index of the ordinary report length. At fixed slack the uncapped total has mean at most $`T-m`$ and variance $`O_\eta(m)`$, uniformly in the input by independence across blocks and finite second moments. Chebyshev gives timeout probability at most $`\eta/16`$ for all sufficiently large $m$. This pays for every path, including arbitrarily many rejections in the coupled experiment.

On success, use the following [post-acquisition symmetrization](https://github.com/amcnamara/research-complexity/blob/1f4d1f67605d8cc817076641e9b4fb6753084122/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbor-reads/proof.md#protecting-each-endpoint-in-compression). Set $`p=1/3-\eta/4`$ and $`j=\lfloor mp\rfloor`$. The binary cube can be covered by Hamming balls of radius $j$ with at most

```math
K=\left\lceil(m+1)2^m/\binom{m}{j}\right\rceil
```

centers. Independent uniform centers miss a point with probability at most $`e^{-(m+1)}`$, so some fixed list works for all points. The binomial estimate gives $`\log_2 K\le m(1-H_2(p))+O(\log m)`$. Since $`H_2'`$ is at most two from $p$ to $1/3$, $`\lceil\log_2 K\rceil\le q`$ eventually at fixed slack.

Apply a fresh public uniform cyclic shift and independent public uniform XOR mask to the **private estimate**. Send just the index of a covering center selected by a fixed rule. The reader undoes the mask and shift at its requested site. Conditional on the acquisition, the transformed estimate is uniform independently of the shifted index, which is also uniform. Thus each position has conditional compression error at most $p$. There is no relabelling of physical queries, no read from an unallowed singleton and no timing or control side channel. For each fixed word and index the final error is at most $`p+\eta/24+\eta/16\lt1/3`$ by (9), (10) and the timeout bound. Rounding the shift law to a dyadic distribution within total variation $`\eta/16`$ also works for bounded fair tapes.

## Limits

The optimal per-bit cost has a limit as $n$ grows at fixed slack. One may concatenate protocols on aligned segments and ignore their joining edge. The report floors fit in the joint budget, the maxima add, and the reader knows which substring to use. All sufficiently large block counts are feasible by the construction. Tile by any fixed feasible count leaving a remainder in a bounded interval of feasible counts, divide by length and take the infimum over tiles.

In the crossing model $`n_o=1`$, so its open block cost vanishes per site as $`n\to\infty`$. The two upper bounds on limiting reads per bit are

```math
\frac{U_c}{B}+1\le\frac{(1+2/B)(L+2\log_3(4(B+2))+2)}{1-\sqrt{\eta}/4}+1=3L+O(1),\qquad \frac{U_o}{B}+1=4L+O(1).
```

Here $`\sqrt{\eta} L`$ stays bounded and $`\log_3 B=L+O(\eta)`$. With [the converse](converse.md) these give coefficients **three with crossing** and **four without**.

## When the observer knows the index first

In either model the worst early question has optimal read cap $`2B\log_3 B+O(B)`$ as $B$ grows, provided a report bit fits. This is independent of the number of blocks.

For the upper bound use the left anchor and internal prefix ending at the question, at most $B$ votes with threshold $`h_0=\lceil\log_3(12B)\rceil`$. Their combined error is at most $1/12$. Truncate at $`2Bh_0+B`$ reads and send just the estimated answer or a default bit. The independent durations have total variance $`O(Bh_0^2)`$, so timeout probability is $`O(h_0^2/B)`$, sufficient for large $B$.

For the lower bound ask for the last site under a uniform word and give the decoder the full transcript, tapes, last anchor and all truths outside the last block. The $`s=B-1`$ internal parity bits in that block are still independent fair bits before reads, since they and the anchor parametrize the block. No other measurement depends on these parities. At each fixed leaf their posterior factors, since the observed choices and stopping are determined by the reply prefixes. Write $`V_i`$ for the signed score of parity $i$ and $`v_i=|V_i|`$, its observable vote margin. The absolute posterior bias of the last bit, given the extra information, is

```math
A=\prod_{i=1}^s\frac{1-3^{-v_i}}{1+3^{-v_i}} .
```

This follows by multiplying the conditional sign means. The best success probability is $`(1+\mathbb E A)/2`$, so $`\mathbb E A\ge1/3`$ and $`\Pr(A\ge1/6)\ge1/5`$. On this event $`\sum_i3^{-v_i}\le\ln6`$ by $`1-u\le e^{-u}`$. Hence $`\sum_i v_i\ge s\log_3(s/\ln6)`$ by Jensen.

The conditional expectation of $`v_i-V_i`$ is $`2v_i/(1+3^{v_i})\le1`$, by the posterior odds. Thus with probability at least $`19/20`$ the total correction is at most $`20s`$. If $N$ internal reads were used on the last block with total cap $T$, the difference $`\sum_iV_i-N/2`$ has second moment at most $T$. Its summands are centered fresh correctness signs times predictable indicators, with zeros after stopping, conditional on the word. Except on probability at most $`1/20`$ this difference is at most $`\sqrt{20T}`$. All three good events intersect. Therefore $`T/2+\sqrt{20T}+20s\ge s\log_3(s/\ln6)`$. For $`T\le 4B\log_3 B`$ the square root is $`O(B)`$, and larger $T$ already suffices for the lower bound. This argument uses the worst path, since a mere expectation of the absolute scores on the good event would lose a constant factor.
