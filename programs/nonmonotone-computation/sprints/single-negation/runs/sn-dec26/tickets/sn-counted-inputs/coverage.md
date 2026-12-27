# Coverage under imperfect comparisons

Fix any data word $x$ and any one deterministic positive vector $T$ on the $N$ raw coordinates of [the construction](projections.md). The word need not be a pivot for the following counting lemma. Use $`\ell\ge1280`$, $`N\ge\ell+2`$ and $`\rho\le1/2048`$ in (6).

For either sign, sample a uniform unordered pair, a uniform label of size $`\ell`$ outside the pair, and the corresponding projection. On a positive request mark endpoint $i$ when $`T_i(\lambda)=1`$. On a negative request mark it when $`T_i(\mu)=0`$. Coverage means at least one endpoint is marked. Let $`R_+,R_-`$ be the two coverage probabilities. Put

```math
b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)},\qquad
\tau=e^{-\ell/256}.
```

We prove

```math
\frac{R_++R_-}{2}\le b_N+\frac{N}{N-1}\tau .
\qquad (7)
```

This adapts [the count for exact conflicts](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/score.md). The raw projections can fail to be ordered even when both labels contain the required partner. Simply adding $`\rho`$ to the final error would consume the promised advantage. We use it to bound missing coverage at individual positions.

## A charge at one coordinate

Fix $i$. Write $`a_j`$ for its probability of a positive mark on $`\{i,j\}`$ and $`b_k^-`$ for its probability of a negative mark on $`\{i,k\}`$. The probabilities include the labels and projection choices. We prove two properties.

1. One of the signs has total weight at most $`N/32`$, summing its mark probabilities over all partners of $i$.
2. If the negative sign has total weight at most $`N/32`$, then for **every** set $V$ of at least $`N/4`$ partners,

```math
\sum_{k\ne i}b_k^-\le N\tau+\sum_{j\in V}(1-a_j).
\qquad (8)
```

The assertion with signs swapped also holds.

Take $`S=\{k\ne i:b_k^-\gt\tau\}`$ and $`s=|S|`$. The total negative weight is at most $`s+N\tau`$. For $`s=0`$ both properties follow since $`\tau\le e^{-4}\lt1/32`$.

For each $`k\in S`$, call $j$ witnessed by $k$ if there is **some** realized negative test on $`\{i,k\}`$ marking $i$ with $`j\in C`$. At most $`N/128`$ partners $j$ lack such a witness for that $k$, including $k$ itself. Otherwise every marking negative label would have to avoid more than $`N/128-1`$ available partners. Sampling without replacement, its probability would be bounded by

```math
\exp\left(-\ell\,\frac{N/128-1}{N-2}\right)
\le e^{-\ell/256}=\tau ,
```

contrary to membership in $S$. This step needs only the uniform label marginal.

Let $`g_j`$ count how many $`k\in S`$ witness $j$. Since $`\sum_{j\ne i}(s-g_j)\le sN/128`$, there are at most $`N/64`$ partners with $`g_j\lt s/2`$. For each remaining $j$, take any subset of its witnessing partners of size

```math
r_j=\min\left(g_j,\left\lceil\frac{8(N-2)}{\ell}\right\rceil\right),
\qquad u=\frac{\ell r_j}{N-2}.
\qquad (9)
```

For each selected $k$, fix a witnessing **entire** negative projection at the given data word. Its signal at $i$ is zero. Conditional on $`k\in X`$ in a fresh positive test on $`\{i,j\}`$, (6) gives probability at most $`\rho`$ that its word fails to lie below this fixed witness. By positivity this bounds the conditional probability of a positive mark at $i$. We never condition the fresh test on its mark.

The chance of missing all selected positions is at most $`e^{-u}`$. Each is included with probability $`\ell/(N-2)`$. Summing their conditional bounds yields

```math
a_j\le e^{-u}+u\rho,\qquad
1-a_j\ge \frac12\min(u,1).
\qquad (10)
```

Indeed $`u\le9`$ by (9), and $`1-e^{-u}\ge(1-e^{-1})\min(u,1)`$ by concavity and monotonicity. The loss $`u\rho`$ is at most $`(9/2048)\min(u,1)`$. This is the reason for taking a subset in (9) even when many witnesses are available.

If $`s\le N/64`$, the total negative weight is at most $`N/64+N\tau`$. This is below $`N/32`$ since $`\tau\le e^{-5}\lt1/64`$. If $`s\gt N/64`$, then $`u\ge8`$ on the partners under consideration. Thus $`a_j\le e^{-8}+9/2048\lt1/128`$ there, bounding the total positive weight by $`N/64+N/128\lt N/32`$. This proves property 1.

For property 2, at least $`15N/64`$ of the partners in $V$ have $`g_j\ge s/2`$. On them $`u\ge\min(\ell s/(2N),8)`$, so

```math
\sum_{j\in V}(1-a_j)
\ge\frac{15N}{128}\min\left(\frac{\ell s}{2N},1\right)
\ge\min(s,N/32).
```

As the negative total is at most both $`s+N\tau`$ and $`N/32`$, (8) follows. With signs exchanged fix a marking positive realization first. Its signal is one. The other direction of (6) bounds the conditional probability of a negative mark in exactly the same calculation.


## All pairs, with no excluded coordinates

At each position choose a sign of weight at most $`N/32`$ as its minority sign, and call the other sign preferred. Let $U$ prefer positive and $V$ prefer negative, with sizes $`u,v`$. Count one unit per signed pair with a preferring endpoint. This gives $`\binom N2+uv`$. On every cross pair, each sign has a unique preferring endpoint. Subtract the probability that it fails to mark. On same-part pairs, keep the whole unit on the preferred sign even when both endpoints miss. Finally add all minority weights. This is an upper bound on $`\binom N2(R_++R_-)`$ since any coverage lost in the count after subtraction requires a minority mark. The [Boolean charge calculation](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/Counts.lean) holds per realization, before taking expectations.

If $`u,v\ge N/4`$, use (8) in the appropriate orientation at each position, taking the opposite part for its partners. Total additions exceed total subtractions by at most $`N^2\tau`$. If either part is smaller than $`N/4`$, then $`uv\le3N^2/16`$ and the total minority weight is at most $`N^2/32`$. Their sum is at most $`\lfloor N^2/4\rfloor`$ for these lengths, even ignoring subtractions. Thus

```math
\binom N2(R_++R_-)
\le\binom N2+\lfloor N^2/4\rfloor+N^2\tau .
```

Dividing by $`2\binom N2`$ gives (7). Its leading term is the balanced probability at the actual input length $N$. The estimate allows a different preferred sign partition at each data word and each vector draw. The [extraction](deletion.md) never computes this partition.
