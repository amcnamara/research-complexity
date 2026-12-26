# The independent bond proxy can miss by a diverging price ratio

DEPEND · `cr-cycles`. Same cost and error as [the block theorem](blocks.md#claim), with [parallel paths](parallel.md) as in `3940cf8059be5d015232d4f3a114fbfc99df7386`. Hand proof.

For two sequences of sources we match the graph, marked sites, tilt, error, and even the **whole partition law on the marks** under independent opening with probabilities $`t_e=\tanh J_e`$. One sequence eventually needs just one label. The other needs a diverging number and diverging entropy. This refutes use of the independent partition as a sufficient predictor. It supports the prediction using the actual Edwards–Sokal marginal.

## A ring of parallel paths

Let $m$ tend to infinity through integers at least three. Use $`N=2\lceil (3/2)^m/2\rceil`$ hubs on a ring, all marked. Replace each link by $m$ paths of length two with distinct fresh unmarked internal vertices. This is a single block with cycle rank $`N(m-1)+1`$. At each link let $`\tau_i`$ denote the product of its two edge parameters along path $i$. Use $`t_e=\sqrt{\tau_i}`$ on both edges. Write

```math
 f=\prod_{i=1}^m(1-\tau_i)=(3/4)^m,\qquad
 g=\prod_{i=1}^m(1+\tau_i).
```

Use two choices, identical across links within a source.

* **Equal paths.** Set $`\tau_i=1/4`$ throughout, so $`g=(5/4)^m`$.
* **One strong path.** Set $`\tau_i=1/m^2`$ for $`i\gt1`$ and $`\tau_1=1-f/(1-1/m^2)^{m-1}`$. All parameters lie strictly between zero and one by $`1-1/m^2\gt3/4`$. Now $`g\to2`$.

Independent bonds give independent link failures of probability $f$ in both cases. The marks only see the resulting partition of the hubs. The true marginal instead starts with independent link failure probability

```math
 w=\frac{2f}{f+g}
```

by [bundle reduction](parallel.md#residual-marks-on-hubs), then doubles the weight of the intact ring and normalizes. No bonds or hub colors are observable inputs to the selected component.

## Exact count and prices

For independent link failures of probability $w$, an odd component runs clockwise for an odd number of hubs between successive failed links. For any fixed starting hub the probability of exactly $`2j+1`$ hubs starting there is $`w^2(1-w)^{2j}`$ for $`0\le j\lt N/2`$, as the two boundary links are distinct. The intact ring and a single failure both give odd count zero. Thus the actual expectation is

```math
 R=\frac{Nw^2\sum_{j=0}^{N/2-1}(1-w)^{2j}}{1+(1-w)^N}
 =\frac{Nw}{2-w}\frac{1-(1-w)^N}{1+(1-w)^N}. \qquad (14)
```

The common independent prediction substitutes $f$ for $w$ and omits the normalizing denominator $`1+(1-w)^N`$ in the first expression. It grows as $`(9/8)^m/2`$.

For equal paths $`w\sim2(3/5)^m`$, so $`Nw\to0`$ and $`R\to0`$. With probability tending to one $`F=0`$ and every cluster has even mark parity. Hence $`\chi=1`$ with probability tending to one under the reference $A$. The total variation from $A$ of its bounded normalized tilt tends to zero. Eventually $`K_\epsilon=1`$ and the minimum entropy is zero.

For one strong path $`w\sim f`$, so $`Nw\to\infty`$ and $`R\sim (9/8)^m/2`$. Equations (1) and (8) give, at every fixed $`0\lt\epsilon\lt\rho/2`$,

```math
 K_\epsilon=\Theta_{\rho,\epsilon}((9/8)^{m/2}),\qquad
 \inf H_2(L)=(\rho-2\epsilon)\frac{m}{2}\log_2(9/8)+O_{\rho,\epsilon}(1).
```

For an explicit prechosen statistic here, pair consecutive hubs disjointly and sum their differences with fixed signs chosen to minimize the second moment over sign choices. Each pair costs at most $`2w`$ since separation requires its own link to fail. Averaging over signs gives second moment at most $`Nw=O(R)`$. This uses one global list on **all** visible vertices. The lower bound likewise retains the internal vertices, since marginalizing a general proposal could destroy its quadratic form. Conditioning in the reference for the discrepancy proof is what allows arbitrary quadratic proposals on those vertices.

In this example the skeleton rank is just one and only hubs are marked. The general proof of (8) is stronger because it permits interior marks, including marks passed up from descendant blocks.
