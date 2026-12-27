# A test with several planted collisions

Let $`m=2^w`$ with $`w\ge3`$. Use a common independent seed, possibly shared with the decoder. An output test reads at most $q$ bits of the same encoded string, adaptively, then returns a number in $`[-1,1]`$. Its choice and its rule may depend on the seed. Composing with the separate parity trees gives depth at most $`r=qd`$ in affine parity queries.

## A family of valid input laws

Divide the slots into $`M=m/8`$ blocks. Give each of the four pairs in each block its own fixed prefix of length $`2w-3`$. There are enough prefixes since $`2^{2w-3}\ge m/2`$. For the pair indexed by $`a\in\{000,001,010,100\}`$ give one word suffix $a$ and the other suffix $z$ common to this block. A block has one collision for $`|z|\le1`$ and none otherwise. Here $`|z|`$ is Hamming weight.

A switch string $x$ of length $M$ specifies which blocks collide. Independently in each block choose $z$ uniformly from the four suffixes of the prescribed type. The encoding of the list in the suffix variables is affine. Write $`P_j`$ for the law using a uniformly random $j$-element set of switches. It has exactly $j$ collisions and no others. In particular $`P_0`$ is supported on distinct lists. These distributions are fixed before any seed is chosen.

For a function $f$ of the list define
```math
\Delta_t(f)=\sum_{j=0}^t(-1)^j\binom tj\,\mathbb E_{P_j}f,\qquad 1\le t\le M .
```

## From parity queries to switch reads

We use the sampling idea of [Byramji and Impagliazzo, APPROX/RANDOM 2025, Proposition 15 and Remark 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol353-approx-random2025/LIPIcs.APPROX-RANDOM.2025.55/LIPIcs.APPROX-RANDOM.2025.55.pdf#page=12). The following direct version gives the tail needed here.

For any fixed switch vector, every parity algorithm of depth $r$ can be simulated on the prescribed random suffixes by a randomized switch algorithm. After $c$ switch reads its probability of still needing another read is at most $`2^r(3/4)^c`$.

Maintain affine queries in as yet unused blocks. Answer constant queries immediately. Otherwise choose a block with a nonzero mask in the current query. Read its switch. On either four-point set the mask takes both values because each set affinely spans all three bits. Designate two points giving opposite answers. With a fresh fair coin choose the designated pair or the other two points.

* For the other two, choose one uniformly, substitute it in all queries and continue with the current query if necessary.
* For the designated pair, the current answer is fair independently of every remaining block. Choose it now. The selected point of the designated pair is then an affine function of the remaining variables, since its choice is the answer plus the remaining affine expression. Substitute it throughout the chosen subtree.

This is sampling from the correct conditional law at each step. Unused blocks retain their independent prescribed laws. Each switch is read at most once. A designated-pair coin advances at least one level, including when later substitutions create constant queries. Supply spare independent coins up to $c$ if the simulation stops early. If $H$ counts the designated outcomes, needing more reads implies $`H\lt r`$. The bound follows from $`\mathbb E\,2^{-H}=(3/4)^c`$. No simultaneous simulation of all encoded bits is asserted.

## Cancellation over several switches

Consider a deterministic algorithm of at most $`c\le M`$ switch reads. Suppress repeats and pad with unused switches. Under the uniform weight-$j$ law, its successive answers have the law of the first $c$ entries of a uniform weight-$j$ string. Conditional on past answers the unseen entries are exchangeable. The algorithm therefore has the same expectations as a function of the first $c$ entries, simultaneously for every $j$.

Draw a uniform $t$-set $T$ of positions. The alternating sum of this function on indicators of all $`U\subseteq T`$, with sign $`(-1)^{|U|}`$, averages to $`\Delta_t`$. If $T$ meets the complement of the first $c$ positions, toggle one such position. Terms cancel in pairs. Otherwise the absolute sum is at most $`2^t`$ for a test bounded by one. The exceptional probability is $`\binom ct/\binom Mt\le(c/M)^t`$, including zero when $`c\lt t`$. This also works for random algorithms by conditioning on their coins.

Stop the parity simulation after $c$ reads and output zero on truncation. Each expectation changes by at most the tail probability. Thus
```math
|\Delta_t(f)|\ \le\ 2^t\left((c/M)^t+2^{qd}(3/4)^c\right). \qquad (1)
```
The same estimate holds for any affine parity test of depth $qd$ in place of the composed test. The proof uses the sampling distribution of transcripts. A worst-case query lower bound for OR alone would leave this step open.

## A quantitative criterion for the whole encoder

For each seed suppose a nonnegative score $S$ on encoded strings is a real linear combination of such $q$-read tests, with absolute coefficient sum at most $`B\ge1`$. Require $`S=0`$ on all accepted images and $`S\ge1`$ on every image of a distinct list. The score is only an analysis tool. There is no charge for evaluating it in the reduction.

Every $`P_j`$ with $`j\ge1`$ has expected score at most $`B\varepsilon`$ averaged over the seed, since a miss has probability at most $`\varepsilon`$ on each list. At $`P_0`$ the expected score is at least one. Apply (1) for each seed and use the triangle inequality. For every admissible $`c,t`$,
```math
1\ \le\ (2^t-1) B\varepsilon+
     B\,2^t\left((c/M)^t+2^{qd}(3/4)^c\right). \qquad (2)
```
There is no conditioning on a seed being good simultaneously on all the planted inputs.

For example let $`t=\lceil\log_2(8B)\rceil`$, take $`M\ge256t`$ and $`\varepsilon\le1/(64 B^2)`$. If $`qd\le M/128`$, use $`c=\lfloor M/8\rfloor`$. Then $`2^{qd}(3/4)^c\le 2^{-M/32}`$ since $`(3/4)^5\lt1/4`$ and $`M\ge768`$. The second term in (2) is at most $`B\,2^t(2^{-3t}+2^{-8t})`$, while the first is at most $`1/4`$. Their sum is strictly below one. Consequently
```math
 qd\gt M/128=m/1024 . \qquad (3)
```

One may tune $t$ and $c$ in (2) instead. In particular for any fixed $`\gamma\gt0`$, a polynomial bound $`B=m^{O(1)}`$ and $`B\varepsilon\le m^{-\gamma}`$ give $`qd=\Omega_\gamma(m)`$ with the constant also depending on the polynomial exponent. Take $t$ about $`(\gamma/2)w`$, $c$ a sufficiently small constant fraction of $M$ and $`qd\le c/4`$ for a contradiction.
