# Posterior disagreement and reports under feedback

Apply the [sprint diagnostic](../../../../observation-loss.md) to the same independent addresses, one thinned count per row and adaptive stopping as in the [proof](proof.md). The row comparison there already grants the decoder every observation. Here is a direct bound on simultaneous success and a separate comparison at fixed report length.

## A subcritical budget forces large disagreement

Let $J$ be the requested column. Use the first column for early measurement and a uniform independent choice among all $b$ columns for blind measurement. Write $W$ for its true string of $k$ bits. Let $Z$ be the complete acquisition record with coins, $`A=(Z,J)`$ and $`a=1`$ for early measurement or $`a=b`$ for blind measurement. The partition specifies the column in this family. The law of $W$ given $J$ is uniform. By (1) and the independence of the columns,

```math
 I(W;Z\mid J)\le \frac{C_\theta\,\mathbb E N}{a}.
```

In the blind experiment this conditional information is the **average** over columns of their individual information with the same $Z$. This is where the timing assumption enters.

Put $`c=\ln 2-H_2(2\varepsilon)\gt0`$ with entropy in nats. For an independent posterior pair, let $`D_A(t)`$ denote the probability their answer lists differ by more than $t$ on some union. For any joint decoder,

```math
 \max\{1-D_A(2\varepsilon),\ \Pr(\text{simultaneous success})\}
 \le \frac{C_\theta\,\mathbb E N/a+\ln 2}{k c}. \qquad (6)
```

To prove it, generate an independent posterior string given $A$, or decoder answers given $A$. Compare to an experiment in which only the true string is replaced by independent uniform bits. The KL to this reference equals $`I(W;Z\mid J)`$, since the two experiments use the same conditional kernel for the generated output. Under the reference, closeness of the two strings requires at most $`2\varepsilon k`$ Hamming differences. For arbitrary decoded numbers, the set of successful true strings also has diameter at most $`2\varepsilon k`$ by the triangle inequality on all unions. When nonempty it lies inside such a ball around any member.

Each ball has at most $`\exp(kH_2(2\varepsilon))`$ strings. Under independent flips of probability $`2\varepsilon`$ from its center, each string inside has probability at least the reciprocal of this bound. Thus either reference event has probability at most $`e^{-kc}`$. Projecting the divergence to its event indicator gives at least the actual event probability times $`kc`$ minus $`\ln 2`$. This proves (6), including arbitrary randomized decoders.

Consequently $`\mathbb E N=o(ka)`$ implies disagreement tending to one at **twice** the required tolerance and simultaneous success tending to zero. Average failure on this prior obstructs a uniform guarantee. In particular a blind budget of order $k$ is insufficient even with the entire record and arbitrary computation. With the matching row budgets in the proof, increasing their constant factors gives failure as small as any fixed positive target at half tolerance. A union bound using one answer list for both posterior draws then makes $`D_A(\varepsilon)`$ small.

For squared error let $`v_i=\Pr(W_i=1\mid A)`$. Conditional Bayes risk for the cell masses is $`2\sum_i v_i(1-v_i)/k^2\le1/(2k)`$, even with no rows. This diagnostic alone misses the failure in (6).

## Separate accounting for reports

For this comparison suppose the decoder knows the partition and independent coins. All data-dependent information available to it passes through a fixed-length report. The row and bit orders below hold at the same time for the parameters of the proof.

| Partition disclosed | Worst expected rows | Report bits |
|---|---|---|
| Before acquisition | $`\Theta(k)`$ | $`\Theta(k)`$ |
| After stopping, before encoding | $`\Theta(k\ln k)`$ | $`\Theta(k)`$ |
| After encoding | $`\Theta(k\ln k)`$ | $`\Theta(k\ln k)`$ |

For the first two bit lower bounds fix the first column. For the last bound use the same report for every possible column in the individual information bounds. An $L$-bit report with independent shared tape conveys at most $`L\ln2`$ nats about all the addresses together. The proof's column entropy lower bounds thus apply to reports regardless of how many rows were used.

For early disclosure, send the $`2k`$ integer totals over the $R$ repetitions of each cell. They sum to at most $`Rk`$ and have at most $`\binom{Rk+2k}{2k}`$ possible tuples. This costs $`O(k)`$ bits for fixed $R$. For both blind cases freeze the **same** measurement design and support estimate from the proof. A known partition permits sending the estimated cell counts, which sum to $k$. Otherwise the estimated support takes at most $`\lceil\log_2\binom{k^2}{k}\rceil`$ bits. All three upper bounds have deterministic measurement lengths. The converse gives the full stopped record to the observer, so no fixed-length coding of an unbounded stopping time is assumed.

As a calibrated direct control on the same addresses, reveal all true site masses exactly. Acquisition disagreement is zero. Compressing this observation to a constant makes the posterior strings independent uniform given the column. The disagreement at twice tolerance becomes $`\Pr(\mathrm{Bin}(k,1/2)\gt 2\varepsilon k)`$, and the squared risk increases from zero to $`1/(2k)`$. Retaining the support makes both increases zero. This control isolates encoding loss outside the thinned channel.

A mass vector answers any specified union by summing its entries on the requested cells. The guarantee is simultaneous. Materializing the full list would have $`2^{2k}`$ entries. These are statistical and coding bounds with unrestricted computation.
