# Counting the rectangles at one question

**Corollary of the [upper bound](https://github.com/amcnamara/research-complexity/blob/881928bc3204abc3d507159e4592929f552b5eec/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md).** Keep the two noisy first bits, one exact second bit, factored domain, fixed maximum lengths and pointwise error $1/3$. Take **any** finite fractional cover of $P$ by complete rectangles $`L_i\times R_i`$ with nonnegative weights $`\lambda_i`$. Define

```math
W=\sum_i\lambda_i,\qquad
\ell=\max_z\sum_{i:z\in R_i}\lambda_i .
```

Then $`1\le\ell\le W`$. There is a chain with both lengths

```math
O\left(\sqrt{W\log_2(1+\ell)}\right).
\qquad (1)
```

In particular a minimum cover with bounded weight at each question permits $`O(\sqrt w)`$. For fixed $z$ we count the weight of **all** right sides containing $z$, regardless of which supplier is present. A bound only on the total weight covering each legal pair would not give this statement.

This uses the observer's approximate membership test from the [supervisor's thin padding report](https://github.com/amcnamara/research-complexity/blob/4a12d2679c5ed5410d3bbbbe7fc2e2cc7a5631fb/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/thin_padding.md) at `4a12d2679c5ed5410d3bbbbe7fc2e2cc7a5631fb`, applied to the exception lists from the synchronized prediction table. The remaining issue is that sampling a fractional cover need not preserve any simultaneous bound on multiplicities.

## Sampling with both inequalities

Take $`n=\lceil8W\rceil`$ independent public draws. Approximate the normalized weights by a dyadic law within total variation $`1/(8W)`$. For example, round each probability down to a multiple of $`1/M`$ for a power of two $M$ at least $`8W`$ times the support size, then assign all the residual mass to one support point. Every event changes probability by at most the total rounding loss.

Each fixed legal pair is covered on one draw with probability at least $`7/(8W)`$, so the miss probability is at most $`e^{-7}`$. Let $`K_z`$ count sampled positions whose right side contains $z$, with repetitions. For every fixed question,

```math
\mathbb E K_z\le n(\ell/W+1/(8W))\le11\ell.
\qquad (2)
```

Both estimates are unconditional over the sampled list. A lower bound alone on each sampling probability would allow concentrating the entire rounding surplus on one question.

## Transmitting the exceptions

Fix $`1\le t\le n`$ in (4) of [the proof](proof.md#compiling-the-chain-and-optimizing-the-lengths). First use minimax, dyadic approximation and amplification there for each sampled list. Before compressing the reports this gives error at most $1/8$ on covered inputs with an absolute number $r$ of repetitions. Every constituent report consists of a default bit and at most $t$ exceptional positions in the sampled list. Empty lists are allowed even on failures. Complete the maps this way also on inputs outside the required set.

In each constituent report replace the positions by the following public random membership test. Use

```math
s=\lceil\log_2(192r\ell)\rceil,\qquad
b=2^{\lceil\log_2(2t)\rceil}
```

and $s$ independent uniform maps from $`[n]`$ to $`[b]`$, fresh after the original choices. Transmit the occupied buckets of the exception set as a $b$-bit vector for each map, along with the default. For each sampled position incident to $z$ the reader tests its bucket in every vector. Reverse the default if **some one position** passes all tests.

Every listed position passes. Conditional on all preexisting choices, any fixed unlisted position hits an occupied bucket with probability at most $`t/b\le1/2`$ per map. Its probability of passing all tests is at most $`2^{-s}`$. By a union bound, the conditional probability of changing any of the $r$ answers is at most $`r K_z2^{-s}`$. This estimate holds even when the exception sets depend on the sampled list. Average using (2), without conditioning on coverage or successful decoding. Total error is at most

```math
e^{-7}+1/8+11/192\lt1/3.
```

The supplier still pays $`O(\log_2(n+1)+n/t)`$. The observer pays $`r(1+bs)=O(1+t\log_2(1+\ell))`$ in every case. The reader's loop uses only $z$ and the public sample. Taking $`t=\lceil\sqrt{n/\log_2(1+\ell)}\rceil`$ proves (1). The logarithm of the sample size in the supplier cost is $`O(\sqrt n)`$.

## Which weight is attained in the example?

In the [thin family](https://github.com/amcnamara/research-complexity/blob/4a12d2679c5ed5410d3bbbbe7fc2e2cc7a5631fb/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/thin_padding.md) let $m$ be the column count, $h$ the row count, $`n=4hm`$ the number of points and $`k\le m`$ the question size cap. Use the point cover. Its total weight is $`w=n`$ and $`\ell=k`$. In fact **every** minimum cover has this same maximum weight at a question.

To see this, take the $n$ pairwise incompatible witnesses with singleton questions from the cyclic interval argument. At total weight $n$ each positive-weight rectangle must contain one of those pairs. Otherwise the sum of their coverage would be strictly below $n$. A rectangle containing the singleton question $`\{i\}`$ can have only suppliers selecting $i$ on its left side.

In fact no positive rectangle can contain two distinct singleton questions. If it did, order the points cyclically so that their starts are at distance at least $h$ in both directions, possible since $`2h\le n`$. Use the $h$-interval witnesses for this new ordering. No interval contains both points, so the rectangle contains none of these witnesses, contradicting saturation for that ordering.

Group the rectangles by their unique singleton $`\{i\}`$. Each group has total weight one, since it needs at least one and the total is $n$. Every supplier selecting $i$ belongs to every positive rectangle in that group. Otherwise its legal pair with the singleton would receive weight less than one.

Every question in such a rectangle contains $i$. Indeed if a question of size at most $k$ misses $i$, some $h$-set containing $i$ avoids the whole question since $`n-k\ge h`$, and it is realized by a supplier with empty padding. This contradicts completeness. Thus a question of size $j$ has incident weight at most $j$. Conversely for each of its points $i$ take an $h$-set meeting it only at $i$. Its pair with this question can use only the group for $i$, so the group contributes one. Hence the incident weight is exactly $j$.

The cited report's candidate lower bound scales as $`\sqrt{w\log_2 k}`$ for $`2\le k\le m`$ in its stated dimensions. It therefore matches (1) on those instances. The proof of (1) makes no use of that lower bound.

## Finite checks

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/load.py` from the repository root. The [integer and rational checks](load.py) cover 4,096 rounding events and 231,424 filter cases on three indices. They find 5,556 extra hits and no lost hit, with the union bound verified for each fixed pair of sets. In 936 size tests, pairwise disjoint supplier selections meet a question at its individual points.

On the reduced incidence relation of two-point selections and questions of size one or two on four points, 32 of 1,402 nonempty complete rectangles pass all cyclic witness tests. Every passing rectangle has exactly one singleton, the full supplier side for that point and only incident questions. The optimization and the assertion about all minimum covers at general sizes are hand arguments.
