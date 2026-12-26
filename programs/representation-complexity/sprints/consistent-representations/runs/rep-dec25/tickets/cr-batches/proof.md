# Exact support from two batches of thinned counts

MIX · rep-dec25 · cr-batches · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Two batches cost order $`k\ln\ln k`$ rows.** This is a strict saving over one batch and a strict penalty relative to unrestricted feedback. The same two-batch order holds when each count is reduced to the single bit recording whether it is positive.

There are $k$ positives among $`n=2k`$ sites. In a binary mask covering $s$ positives, the only observation is $`Y\sim\mathrm{Bin}(s,\theta)`$. Each included positive is detected independently and afresh in each row, with known fixed $`0\lt\theta\lt1`$. Each observation costs one row. This is [Li, Sangwan, Li and Mazumdar v2, equation (3)](https://arxiv.org/pdf/2601.11797v2#page=5) with $`\theta=1-p`$. We retain the exact-support target, take constant success $`2/3`$ on every input in the dense regime, and allow two batches of arbitrary masks. All choices in batch one use independent coins only. All masks and the length of batch two may use the first record and coins. Neither batch can use outcomes within it to choose additional measurements. Computation and storage are unrestricted.

Let $`M_1,M_2`$ be the expected batch lengths under a uniform support, including the coins and channel noise. The lower bound holds for this average even under average success $`2/3`$. It therefore applies to worst expected total length and worst input success. The upper bound is uniform and also admits a hard cap.

## The second batch forces a short list after the first

Write $`N=k+1`$ and $`\gamma=\theta/(1-\theta)`$. For $`N\ge4096`$ the following budget inequality uses natural logarithms.

```math
 \sqrt N+\frac{12\gamma M_2}{\ln N}
 \ \ge\ \frac N4\exp(-2\gamma M_1/N). \qquad (1)
```

One way to read it is that even when the length of batch two can vary arbitrarily across first records, a linear first budget leaves an order $`k\ln k`$ second budget. Taking $`M_1\ge N\ln\ln N/(4\gamma)`$ already pays the asserted total order. Otherwise (1) gives $`M_2=\Omega_\theta(N\sqrt{\ln N})`$, enough for the same conclusion.

### Divergence available to one fixed batch

Choose a uniform $N$-set $B$ of the $n$ sites. Delete one uniform member indexed by $`J\in\{1,\ldots,N\}`$ in increasing site order. The resulting support is uniform. Use $B$ as side information in the lower bound, and include the whole independent tape $R$ when conditioning. In a comparison law restore the deleted site. This law has $N$ positives and needs no guarantee. The policy always keeps its original settings.

For any fixed mask hitting $s$ members of $B$, only deletions among those $s$ change the observation. For $`s\ge1`$ the density ratio against the restored law is

```math
 \frac{\Pr(\mathrm{Bin}(s-1,\theta)=y)}{\Pr(\mathrm{Bin}(s,\theta)=y)}
 =\frac{s-y}{s(1-\theta)},\qquad 0\le y\le s.
```

Its variance under the restored law is $`\gamma/s`$ and its mean is one. Relative entropy is at most this variance by $`\ln u\le u-1`$, using continuity at zero. An empty mask on $B$ contributes zero. Thus summing divergence over **all possible deletion indices**, with no posterior weights, costs at most $`\gamma`$ per row. For a fixed batch of $m$ masks let $`P_j`$ be the batch law under deletion $j$ and $Q$ the restored law. Fresh independent detections give

```math
 \sum_{j=1}^N D(P_j\Vert Q)\le\gamma m. \qquad (2)
```

This uses the [single-deletion calculation of SYNTH](../cr-channel/precision.md#two-lower-bounds) at `0641c08163052d3d96f398b89984d357979c4c19`. The reverse divergence may be infinite. Taking the full count as observation makes (2) valid for any subsequent reduction of that count by data processing.

### Histories at which a particular deletion can be recovered

Let $`H=(B,R,Y^{(1)})`$ include the first observations. Equation (2) for batch one and the information bound by average divergence to a common reference give

```math
 I(J;H)=I(J;Y^{(1)}\mid B,R)\le \gamma M_1/N . \qquad (3)
```

Indeed $J$ is independent of $`(B,R)`$. The excess of that average divergence over mutual information is the divergence of the mixture to the reference.

Fix $`H=h`$. All $`m_2(h)`$ second masks are now fixed. Use (2) on them with fresh randomness. For every candidate $j$ evaluate the chance $`p_j(h)`$ that the output names the exact support with deletion $j$, using the second law for deletion $j$. Define $`q_j(h)`$ as the chance of **that same output** under the restored second law. These are fresh experiments from a fixed first record. They can be defined even for a first record impossible under a particular candidate. Extend any undefined final decision arbitrarily. The output events are disjoint, so $`\sum_j q_j(h)\le1`$.

Form the mathematical list $`L(h)=\{j:p_j(h)\ge1/3\}`$. Since overall success is at least $`2/3`$, $`\Pr(J\in L(H))\ge1/2`$. At most $`\sqrt N`$ entries have $`q_j(h)\ge N^{-1/2}`$. For any other list entry, projecting divergence to its output event gives

```math
 D(P_j\Vert Q)\ge p_j(h)\ln(1/q_j(h))-\ln2
 \ge \tfrac16\ln N-\ln2\ge\tfrac1{12}\ln N .
```

It follows pointwise from (2) that

```math
 |L(h)|\le\sqrt N+\frac{12\gamma m_2(h)}{\ln N}. \qquad (4)
```

No hypothesis that the posterior remains uniform is involved. The charge in (4) is possible because the same second masks must work for every candidate under consideration at this history.

### The information needed to reach that list

Compare $`(J,H)`$ with independent variables of the same marginals. In the latter law the chance that $`J\in L(H)`$ is $`\mathbb E|L(H)|/N`$. Projecting the divergence to this event under the two laws gives

```math
 I(J;H)\ge \tfrac12\ln\frac{N}{\mathbb E|L(H)|}-\ln2 .
```

Combining this with (3) and the expectation of (4) proves (1). Both expected lengths are charged under the actual uniform support experiment. In particular there is no change of measure on a potentially expensive first record when pricing batch two.

The conclusion also has a vanishing-success form. If total expected rows are $`o(k\ln\ln k)`$ and success stays above any constant $`\delta\gt0`$ on a subsequence, replace $`1/3`$ in the list definition by $`\delta/2`$. Its coverage is at least $`\delta/2`$, and (4) still holds with a constant depending on $`\delta`$ for large $N$. Then $`\mathbb E|L|/N=O_\delta(N^{-1/2}+\gamma M_2/(N\ln N))`$. The list requires $`\Omega_\delta(\ln\ln N)`$ nats, contradicting (3).

## Matching upper budget using only positive-count bits

For any nonnegative integer $t$, take $t$ singleton rows at each site in batch one. A site observed at least once is certainly positive. Let $r$ be $k$ minus the number certified. This remaining count is known, and $`\mathbb E r=k(1-\theta)^t`$ on every support. Exclude all certified sites from future masks.

For $`r\ge1`$, there exists a single randomized batch of $`\lceil C_\theta r\ln(2k)\rceil`$ rows with error at most $`1/6`$ uniformly over the remaining support, using only $`\mathbf 1_{\{Y\gt0\}}`$. To see this, take independent mask entries of probability $`1/(2r)`$ on unresolved sites. Compare two possible remaining supports differing by $h$ exchanges. The chance a row includes exactly one member of their symmetric difference and none of the remaining union is

```math
 \frac{h}{r}\left(1-\frac1{2r}\right)^{r+h-1}\ge \frac{h}{er}.
```

This uses $`h\le r`$ and $`\ln(1-x)\ge -x/(1-x)`$. On such a mask the two bit laws have affinity $`\sqrt{1-\theta}`$, since one bit is identically zero. Affinity is the sum of square roots of products of corresponding masses. For the joint law of mask and bit it is at most $`\exp(-c_\theta h/r)`$ with $`c_\theta=(1-\sqrt{1-\theta})/e`$. It multiplies over independent rows. On the event a rival has likelihood at least that of the truth, the true mass is at most the geometric mean of the two. There are at most $`(2k)^{2h}`$ rivals at this distance. Taking $`C_\theta\ge 6/c_\theta`$ makes the sum of these error bounds over $h$ less than $`1/6`$. This is an existence argument with unrestricted decisions. If $`r=0`$ no second measurement is needed.

The resulting expected budget on **every** input satisfies

```math
 M_1=2kt,\qquad M_2\le 1+C_\theta k(1-\theta)^t\ln(2k). \qquad (5)
```

Choose $`t=\lceil\ln\ln(2k)/(-\ln(1-\theta))\rceil`$ for large $k$. The second budget is $`O_\theta(k)`$ in expectation. A hard cap of six times its displayed bound loses at most another $`1/6`$ by Markov, by choosing an arbitrary answer on overrun. This choice uses only the first record. Thus even a linear second budget suffices after the optimal-order first batch.

The coarsened observation is the OR of **independently detected** positives. Its zero probability when $s$ positives are included is $`(1-\theta)^s`$. A single false-negative coin applied to the noiseless OR of the entire pool gives a different law already at $`s=2`$.
