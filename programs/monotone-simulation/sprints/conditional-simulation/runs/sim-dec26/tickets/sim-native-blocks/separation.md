# Incompatible partitions at the logarithmic deficit scale

There are conserved increasing vectors for which almost every word of $E$ admits short certificates in a partition chosen for that word, but each fixed partition covers only an exponentially small fraction of $E$. Here $E$ is the [simultaneous pivotal event](exposure.md). More precisely, put $`R=P/k`$. The following all hold.

* $`D(E)=\Theta(R\ln k)`$.
* Conditional on $E$, with probability tending to one, at least $`P/16`$ distinct pivotal labels have certificates on **one part** each of some common partition of that word into parts of size at most $k$.
* For any fixed positive $\rho$, any constant $C$ and fixed number $h$ of parts per certificate, each partition into parts of size at most $`Ck`$ covers $`\rho P`$ such pivotal deletions with conditional probability at most $`\exp(-\Omega_\rho(R\ln k))`$ for sufficiently large sizes.

This is a relative loss **inside** $E$. It implies a list size lower bound even when the list and all predictors know the whole vector in advance. [A smaller auxiliary pool](#no-partition-even-for-one-word) can also make short block certificates unavailable on every word, including when the partition is chosen separately for each word. These examples have the critical deficit order. Neither disproves the strict little-oh implication.

## The incidence pattern

Use $`s=2^\ell\to\infty`$, $`L=2^{14}`$, $`A=2^{22}`$, $`b=A s^2`$ and $`k=2b`$. A row $`e=(p,j)`$ consists of a left block index $`1\le p\le b`$ and a rank index $`0\le j\lt s`$. There are $s$ columns each with $`Lb`$ chunks. In each column independently for each rank choose a uniform injection from the $b$ indices to the chunks there. Each row uses its assigned chunk from each column, a set $`N_e`$ of size $s$. A chunk is used at most once per rank.

Fix choices with both properties below.

1. Different rows have at most seven chunks in common.
2. For every set of rows choosing at most one rank per left block, at most $`b/64`$ of its rows have more than $`s/4`$ chunks shared with other chosen rows.

For the first property use a union bound of $`(bs)^2\binom s8(Lb)^{-8}=o(1)`$. Rows of the same rank share nothing. For the second fix the choices of rows. In any one column expose the chosen rows in a fixed order. Conditional on previous assignments the probability of hitting a chunk used earlier in this column is at most $`b/(Lb-b)=1/(L-1)`$. The same holds with earlier columns known. If there are at least $`q=\lceil bs/1024\rceil`$ such repeats over the columns, a union bound over their locations costs at most

```math
\binom{bs}q (L-1)^{-q}\le(1024\mathrm e/(L-1))^q.
```

Even summed over $`(s+1)^b`$ row selections this tends to zero. A chunk hit $a$ times, $`a\ge2`$, accounts for $a$ shared occurrences and $`a-1`$ repeats. Thus fewer than $q$ repeats give at most $`bs/512`$ shared occurrences, sufficient for property 2. A deterministic choice exists for large sizes.

## A single vector

Use $b$ left blocks of length $b$, $`8s`$ bits per chunk and $\ell$ additional private bits per row. All inputs are disjoint. Then

```math
P=b^2+8Lbs^2+bs\ell,\qquad
\lambda_s=P/(4b^2)\longrightarrow (1+8L/A)/4 .
```

Sort every left block and every chunk to all its threshold wires. Row $`e=(p,j)`$ uses rank $`r_j=b/2+j`$ of block $p$, the threshold at $`6s+j+1`$ in each of its chunks, and the private bits of $e$. Let $`T_e`$ be the threshold requiring at least $`s/2`$ of those chunk wires. The required output is

```math
g_e=[\text{count in }p\ge r_j]\ \lor\ T_e
       \ \lor\ \bigvee_{a=1}^\ell x_{e,a}. \qquad (4)
```

Realize the threshold $`T_e`$ by sorting those $s$ wires. Store all other ranks. Form the OR by binary comparisons, keeping every AND output. Keep the final OR and every unused wire, then duplicate the vector. Require just one copy of each $`g_e`$ in one conjunction. No sorted rank is consumed twice. All outputs are increasing and have support at most $`b+8s^2+\ell\le k`$. Every sort and comparison preserves mass, so the full vector has $`2P`$ nonconstant outputs of total mass $`2|x|`$ on **all** words. Prefix threshold tables and comparisons use at most

```math
2\left(b^3+Lbs(8s)^2+bs\left(s^2+\ell+1\right)\right)=O(k^3)
```

binary positive gates, with free wires and fan-out. Neither the partition nor the input changes the representation.

At a high word a left block contributes pivotal labels only if its count is some $`r_j`$ and both other terms of (4) vanish at that row. In that case all its present labels are pivotal at this one row and we call the block active. Given all non-left inputs the only possible index of an active block is the **highest** index where the last two terms vanish. A higher such index would contradict acceptance.

## What a fixed partition can handle

At deletion of a pivotal left label only its unique active row breaks. A zero certificate for the conjunction must force this row low. To force $`T_e=0`$ it must force more than $`s/2`$ chunk wires low, since the chunks of the row are disjoint. Each such wire needs at least $s$ zeros in its chunk, by its rank and the length $`8s`$.

Fix any partition with part size at most $`Ck`$. Call a row eligible if the zeros required in its chunks could be supplied from at most $h$ parts, ignoring their values. Then one of those parts contains at least $`s/h`$ labels in each of at least $`s/(2h)`$ chunks incident with this row. This follows by assigning each forced chunk to a part contributing at least $`s/h`$ of its zeros and using the largest class.

For a part $B$ write $`Q_B`$ for the chunks where it contains at least $`s/h`$ labels. Then $`|Q_B|\le 2Cbh/s=O_{C,h}(s)`$. Only a bounded number of rows can meet $`Q_B`$ in at least $`s/(2h)`$ chunks. Indeed, for $m$ such rows, let $`d_q`$ count incidences with chunk $q$ among them. Put $`T=\sum_{q\in Q_B} d_q`$. Double counting ordered pairs gives

```math
\frac{m^2 s^2}{4h^2}\le T^2
\le |Q_B|\sum_{q\in Q_B}d_q^2
\le |Q_B|\bigl(ms+7m^2\bigr).
```

This bounds $m$ by a constant once $s$ is sufficiently large. Only parts with $`|Q_B|\ge s/(2h)`$ can contribute, and $`\sum_B|Q_B|\le 8hLbs`$ because each chunk contributes to at most $`8h`$ sets. Consequently there are only $`O_{C,h}(b)`$ eligible rows over the whole partition. No union bound over choices of the partition was used.

## Mass of the pivotal event

Call a chunk bad if it has more than $`5s`$ ones. Its probability is at most $`e^{-s/4}`$ by a binomial tail. With no bad chunks every $`T_e`$ is low. No chunk bit can be pivotal unless its chunk is bad. If at least $`b^2/s^{1/4}`$ chunk labels are pivotal, at least $`b^2/(8s^{5/4})`$ chunks are bad. By independence and a union bound over all chunk subsets the probability is at most

```math
2^{Lbs}\exp(-b^2/(32s^{1/4}))=\exp(-\omega(b\ln s)).
```

Private bits total $`bs\ell=o(b^2)`$. Outside this exception, membership in $E$ requires at least $`(\lambda_s-o(1))b`$ active left blocks, since each provides at most $`b/2+s`$ pivots. Given the non-left inputs, their counts have to hit specified ranks independently. Each hit costs at most $`C_1/s`$ by the maximum binomial mass. A union bound over at most $`2^b`$ subsets gives

```math
U(E)\le s^{-(\lambda_s-o(1))b}.
```

Conversely take no bad chunks, which costs a factor tending to one. On the first $`\lceil\lambda_s b\rceil`$ left blocks require exactly one row per block with all private bits zero and require the left count to equal its rank. The probability of exactly one such row per specified block is $`(1-1/s)^{s-1}`$. Each possible layer has mass at least $`c_1/s`$ by the central binomial estimate, since $`s=O(\sqrt b)`$. On other blocks require no row with all private bits zero, at constant probability per block. These independent conditions ensure acceptance and at least $`P/8`$ pivots. Hence

```math
D(E)=(\lambda_s+o(1))b\ln s=(1/4+o(1)) R\ln k. \qquad (5)
```

## Word-dependent partitions and their price

Given $E$, outside conditional probability $`o(1)`$ there are at least $`(\lambda_s-o(1))b`$ active blocks. Moreover, among the active rows at most $`b/64`$ have more than $`s/8`$ bad chunks. Indeed otherwise, since each chunk occurs at most $s$ times, at least $`b/512`$ distinct chunks are bad. To see the conditional bound choose $`m=\lceil b/512\rceil`$ chunks to be bad and use

```math
\binom{Lbs}{m}e^{-sm/4}
\le (512\mathrm e Ls)^m e^{-sm/4}
=\exp(-\omega(b\ln s)).
```

Use property 2 to discard at most $`b/64`$ additional rows. Each retained row has at least $`5s/8`$ good chunks used by no other active row. Group its left block and private inputs together with $`s/2+1`$ such chunks. These groups are disjoint and each fits in $k$ labels. Partition the remainder arbitrarily within that cap. All the pivotal deletions in the retained rows have one-part certificates, using the zeros in the left block after deletion, the private zeros and the zeros forcing the selected chunk wires low. Their number is at least $`(\lambda_s-1/32-o(1))b^2/2\ge P/16`$ eventually.

For a **fixed** partition to cover at least $`\rho P`$ labels at $E$, outside the same negligible chunk-pivot exception it must have at least $`\rho b`$ eligible active rows for all large $s$. This follows from the bound $`b/2+s`$ per left block and the negligible private contribution. Each needs all its private bits zero. Among $`O_{C,h}(b)`$ eligible rows the probability of so many such defects is at most $`2^{O_{C,h}(b)} s^{-\rho b}`$. Conditional on all non-left inputs the left count bound still applies. Multiply and divide by (5) in probability form to get

```math
U(\text{good for this partition}\mid E)
\le s^{-(\rho-o(1))b}. \qquad (6)
```

This requires at least $`s^{(\rho-o(1))b}`$ partitions to capture a fixed positive fraction. Conversely, listing a partition for each possible selection of active rows suffices on almost all of $E$ if one discards any rows with bad chunks among the predetermined private chunk choices. More explicitly, pick $`\lceil 3s/4\rceil`$ unshared chunks per retained row using property 2 without checking their values. Even after $`s/8`$ bad chunks there are enough good chunks among them. Take the whole chosen chunk sets into the groups. This gives at most $`(s+1)^b`$ partitions. Thus the logarithm of the necessary list size for coverage at $`\rho=1/16`$ has order $`R\ln k`$.

Exposing the auxiliary labels first would also identify the only possible active rank per block. In fact the independent layer bound already proves (5). This example distinguishes the cost of specifying one fixed partition from that of using earlier observations in an exposure proof.

## No partition even for one word

In a second family take $s$ tending to infinity over odd primes, $`b=s^2`$, $`k=9b`$, $`P=b^2+8bs`$. Use $b$ left blocks of length $b$ and just $b$ chunks of size $`8s`$, indexed by pairs over the field of order $s$. Index the left blocks by affine functions $`x\mapsto ax+c`$ over that field. Use one row per function, incident with the $s$ chunks on its graph. Two rows share at most one chunk. Each chunk belongs to $s$ rows, so assign distinct ranks $`6s+1,\ldots,7s`$ there. Require just the OR of the left threshold at $`\lceil b/2\rceil`$ and the threshold at $`\lceil s/2\rceil`$ on the chunk wires. Omit private bits. The support bound here is $`b+s(8s)=9b`$ since a row meets $s$ whole chunks. This corrects the smaller cap inherited from the first family in the initial checkpoint. The same sort and comparison construction still obeys all vector requirements and costs at most $`2(b^3+b(8s)^2+b(s^2+1))`$ positive gates.

All estimates in [the fixed-partition count](#what-a-fixed-partition-can-handle) go through with intersection bound one and $`|Q_B|\le 9Cbh/s=O_{C,h}(s)`$. The sum of $`|Q_B|`$ is now at most $`8hb`$, so only $`O_{C,h}(b/s)`$ parts can contribute. This gives at most $`O_{C,h}(b/s)`$ eligible rows. Even counting every chunk label, at **every word and for every partition** only

```math
O_{C,h}(b^2/s)+8bs=o(P)
```

pivotal labels can have the stipulated certificates. This holds for each fixed $C,h$ and large enough sizes independent of the partition.

Yet a constant fraction of the left blocks can be active. All chunks are good with probability tending to one. Setting every left count exactly at its central rank then suffices. In the other direction at least $`\Omega(b)`$ left ranks must be met exactly at $E$ since the entire pool has $`o(P)`$ labels. The same binomial estimates give $`D(E)=\Theta(R\ln k)`$. Exposing the pool first also makes all surviving conditions on single left blocks. There is no implication that failure of this particular certificate mechanism forces a small deficit.
