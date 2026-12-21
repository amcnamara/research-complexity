# Binary Shannon entropy with a subset requested after reporting

TIMING · `j20-timing-late-entropy` · 21 December 2026 UTC · start `d58ec6455`. **Direct consequence of private multinomial estimation.** I knew the [downlink comparison `0365f68c4`](j20-timing-hybrid-downlink.md) and predicted a rare-mass reduction to two distribution losses. [Duchi, Jordan and Wainwright v4, Proposition 6, (33)–(34)](https://arxiv.org/pdf/1302.3203v4#page=19) provides both required lower bounds for sequential interaction. Their randomized response provides the upper bounds. This settles the comparison at the level of a corollary. I found no identical entropy statement in the local notes or primary searches on locally private subset, linear and entropy queries. No independent priority claim.

## One transcript and two criteria

Let $`S=d+1`$, $`\alpha=1/2`$, $`N=n\alpha^2`$ and $`A_0S\le\log N\le B_0S`$ for fixed positive constants. Logs are natural. Each of $n$ fresh users has an independent draw from $p$ on $`\{0,\ldots,d\}`$ and returns one reply satisfying $`\alpha`$ local differential privacy at every public setting. The server can send arbitrary common instructions using earlier replies and independent coins. Reply lengths and computation are free. The whole reporting procedure is independent of the requested subset $A$, supplied only after the transcript $T$ is complete. The target is binary Shannon entropy $`h(p(A))`$, where $`h(u)=-u\log u-(1-u)\log(1-u)`$ with its continuous endpoint values.

Write $`D_A(T)=\widehat h_A(T)-h(p(A))`$. The infima run over one reporting procedure and a family of decoders on that same record. One can clip answers to $`[0,\log 2]`$ and remove extra decoder randomness by conditional averaging, by convexity for both losses. As $d$ grows,

```math
 \begin{aligned}
 \inf\sup_p\max_A \mathbb E_p D_A(T)^2
 &\asymp d\,\frac{\log^2 N}{N},\\[0pt]
 \inf\sup_p \mathbb E_p\max_A D_A(T)^2
 &\asymp d^2\,\frac{\log^2 N}{N}.
 \end{aligned}
 \qquad (1)
```

The first line permits a different hard subset for each law but fixes it before seeing the random record. The second measures the largest squared error over all partitions on each record. Neither criterion gives the users the question in advance.

## Same upper procedure for both

Use [§5.2.2 of the same paper](https://arxiv.org/pdf/1302.3203v4#page=19). Independently flip each bit of the one-hot input with probability $`b=1/(1+e^{\alpha/2})`$. Two letters differ in two positions, so the whole reply obeys privacy. Subtract $b$ from each reported coordinate, divide by $`1-2b`$ and average over users to get $V$ of mean $p$. Conditional noise is independent across coordinates with bounded variance at this fixed privacy level. The covariance of the clean one-hot sample is at most the identity. Thus $`\mathrm{Cov}(V)\preceq C I/N`$.

Use $`h(\widehat p_A)`$ where $`\widehat p_A`$ clips $`\sum_{i\in A}V_i`$ to the unit interval. For each fixed $A$ the mass mean squared error is at most $`CS/N`$. Simultaneously the maximum absolute mass error is at most $`\|V-p\|_1`$, with second moment at most $`S\mathbb E\|V-p\|_2^2\le CS^2/N`$. There is no need to project the whole vector before estimating a fixed mass.

For $`u,v\in[0,1]`$ clip each argument into $`[1/N,1-1/N]`$ for analysis. This changes its entropy by at most $`h(1/N)\le(1+\log N)/N`$ and bounds the derivative magnitude between the clipped arguments by $`\log N`$. Therefore

```math
 |h(u)-h(v)|\le (\log N)|u-v|+2(1+\log N)/N .
```

This proves both upper bounds without any downlink.

## Invert only on a rare part of the alphabet

Let $q$ be an unknown distribution on $`[d]`$ and $`\tau=N^{-1/4}`$. Feed a hypothetical late entropy protocol the law

```math
 p_0=1-\tau,\qquad p_i=\tau q_i\quad (1\le i\le d).
```

A user with sample $i$ from $q$ privately substitutes zero with probability $`1-\tau`$. The substitution coin is hidden. At a fixed history, let $`Q_i`$ denote the original reply law for letter $i$ and $`L_i=(1-\tau)Q_0+\tau Q_i`$. For every event $C$ and any two nonzero letters,

```math
 L_i(C)-L_j(C)
 \le \tau(e^\alpha-1)Q_j(C)
 \le \tau(e^\alpha-1)e^\alpha L_j(C).
```

Thus the induced protocol is sequentially private at level $`\alpha'=4\alpha\tau`$ for large $N$. Indeed $`(e^{1/2}-1)e^{1/2}\lt2`$ and $`1+x\le e^x`$. Independent server coins can be included in the first release, as the inequality holds conditional on them. Subsequent common instructions are functions of those coins and earlier releases. This fits [the sequential channel definition (1)](https://arxiv.org/pdf/1302.3203v4#page=2). No user knows the later question during this simulation.

For all $`A\subseteq[d]`$, project the entropy answers onto $`[0,h(\tau)]`$, apply the increasing inverse on $`[0,\tau]`$ and divide by $`\tau`$. Call the resulting mass estimates $`U_A`$. Since $`h'(\tau)=\log((1-\tau)/\tau)\gtrsim\log N`$ and the derivative is decreasing,

```math
 |U_A-q(A)|\le \frac{C |D_A(T)|}{\tau\log N}.
 \qquad (2)
```

No ambiguity between a set and its complement remains on this interval. Trivial subsets may be answered exactly.

### Fixed subset loss

For a uniform vector of independent signs $z$ let $`A_z=\{i:z_i=1\}`$. Given the record, form $`\widehat q_i=\mathbb E_z[z_i(2U_{A_z}-1)]`$ using the finite family of answers. The corresponding exact coefficient is $`q_i`$ since $`2q(A_z)-1=z^\top q`$. Orthogonality of the coordinate signs gives Bessel's inequality

```math
 \|\widehat q-q\|_2^2\le4\,\mathbb E_z (U_{A_z}-q(A_z))^2.
```

Projection to the simplex in Euclidean distance can only improve the left side. Taking transcript expectation on the right costs at most the maximum of the expected losses. This calculation requires no simultaneous error guarantee.

### Simultaneous loss

Choose a simplex point $`\widetilde q`$ minimizing $`\max_A|\widetilde q(A)-U_A|`$. The true $q$ is feasible at its own discrepancy. Consequently

```math
 \|\widetilde q-q\|_1
 =2\max_A|\widetilde q(A)-q(A)|
 \le4\max_A|U_A-q(A)|.
```

Use the expected absolute loss lower bound and then square by Jensen.

Indeed $`n(\alpha')^2=16\sqrt N\gg d^2`$. Equations (33) and (34) of [Proposition 6](https://arxiv.org/pdf/1302.3203v4#page=19) lower bound the respective worst-case squared Euclidean loss and expected absolute-sum loss by constant multiples of

```math
 \frac{d}{N\tau^2},\qquad \frac{d}{\sqrt N\,\tau}.
```

Multiplying the first and the square of the second by $`\tau^2\log^2 N`$ from (2) proves the two lower bounds in (1). All uses of several decoders are postprocessing of a single record. The proof would not apply if the protocol were tailored to each subset before the users replied.

This hand reduction stops at the prior implication. It assumes the cited multinomial bounds. Independent verification remains open.
