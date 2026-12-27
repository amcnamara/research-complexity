# A matching price for NO on genuine circuit tables

SYNTH · Candidate for ONLINE · All logarithms binary

## Claim

Use $`M=2^m`$ and either $`s=m^2`$ or $`s=\lfloor M^\nu\rfloor`$ for fixed $`0\lt\nu\lt1`$. A YES is a truth table in increasing binary address order computed by at most $s$ gates. Binary AND and OR and unary NOT each cost one, with inputs, constants, fan-out and the output wire free. Put $`K=|Y_m(s)|`$ for the true YES count and $`L=s\log s`$. This is the convention of [the split comparison](../tape-synth-split/split.md#statement-and-scope) at `4c6461f711cbfba32c0c569660e43146856f762e`.

Partition the $M$ positions between two parties in any fixed way. A rectangle is a product of sets of their partial words. For a nonempty set $E$ of NO entries write $`P_0(E)`$ for the negative logarithm of the largest possible minimum hit probability on $E$ under a distribution on **all-NO** rectangles. The default is all NO entries. Rectangles may cover other NO entries, but can never touch a YES. Equivalently this is the log of the fractional cover weight by normalization, as in [Karchmer, Kushilevitz and Nisan, Section 2.1](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=3).

Let $`\rho`$ be the smaller fraction of positions. Uniformly over these splits, for all sufficiently large $m$,

```math
\rho L-O\!\left(s\sqrt{\log s\log\log s}\right)
\le P_0\le \min\{\rho M,\tfrac12\log K+4\}
\le \tfrac12 L+O(s). \qquad (1)
```

On **every balanced split**, including the leading address bit, the price is $`(1/2+o(1))L`$. In particular it exceeds every fixed multiple of $`\log M`$ on both schedules. On the leading split alone the same lower bound holds on a subfamily with both halves of **one identical minimum cost** $i$, where

```math
i=s/2+\Theta\!\left(s\log\log s/\log s\right). \qquad (2)
```

There is no modification to the catalogue, to any completion count or to any local test. The proof exhibits actual YES words inside every rectangle too large to be safe on a particular product of row and column families. The true status of the other words is handled by counting. It is unnecessary to decide which exceptional words have smaller circuits.

## Upper bounds and lower bound strategy

For each partial word on the smaller side take it times all its NO partners. For the second upper bound use [ONLINE's sparse reply estimate](../tape-online-sparse/replay.md#sparse-and-common-replies) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67`. With $`u=\lceil\sqrt K\rceil`$, half the time take one uniformly chosen row of YES degree at least $u$ with its NO partners, using the empty set if necessary. Otherwise sample columns independently at rate $`1/(2u)`$ and include all light rows avoiding YES on these columns. Every NO has hit probability at least $`1/(8u)`$. The [tree count](../tape-synth-split/split.md#genuine-upper-bounds) gives

```math
\log|Y_k(v)|\le (v+1)\log(k+v+2)+O(v+1)\le v\log s+O(s)
\qquad(k\le m,\ 0\le v\le 2s). \qquad (3)
```

In a pruned circuit, one parent pin per nonoutput gate forms a rooted ordered tree. Its shape and gate types use $`O(v)`$ bits. At most $`v+1`$ other pins name an input, constant or gate. Sum through size $v$ and include wires.

We place slightly more than $L$ independent bits at selected addresses and zero elsewhere. By (3), almost all such tables are NO. Group the bits into blocks of just over $`\log s`$ bits. Prepare a small dictionary of block patterns hitting every sufficiently large local product. A circuit can share the dictionary across many rows. If even a vanishing fraction of blocks hit it, saving a small number of bits on each such block suffices for size $s$. Thus any NO rectangle avoids simultaneous hits in many coordinates. This applies **even when each party correlates all of its blocks**.

## The dictionary and the rectangle bound

For integers $`B\gt d\gt0`$ with $B$ large there is a single set $`\mathcal D\subseteq\{0,1\}^B`$ of size at most $`2^d`$ with the following property for every partition of the block into $a$ and $`B-a`$ bits. Any product missing the dictionary has size at most

```math
8\cdot 2^{B-d+\max(a,B-a)} . \qquad (4)
```

Draw $`2^d`$ uniform strings with replacement. For a fixed partition put $`u=2^a`$ and $`v=2^{B-a}`$. A product of size exceeding the bound is missed with probability at most $`\exp(-4(u+v))`$, since its relative size times the draw count exceeds $`8\max(u,v)`$. There are at most $`2^{u+v}`$ products. Sum over them and all $`2^B`$ partitions, using $`u+v\ge 2^{1+B/2}`$. The failure probability is below one. Discard repetitions. We only use existence of hardwired Boolean patterns.

Suppose $N$ such blocks are partitioned in possibly different ways, with $`a_j`$ bits on one side in block $j$. Let $`X\times Y`$ be a nonempty rectangle of the resulting words, in which every pair hits $`\mathcal D`$ in fewer than $T$ blocks. Put $`u_j=\min(a_j,B-a_j)`$. Then

```math
\log\frac{|X||Y|}{2^{NB}}\le
-\sum_{j=1}^N u_j+N\bigl(B-d+3+2\log(B+1)\bigr)+TB . \qquad (5)
```

To prove this, fix blocks successively. In the current first-side set of suffixes, sort possible next symbols by decreasing number of continuations $`c_1,\ldots,c_q`$, with $`q\le2^B`$. For some $r$,

```math
r c_r\ge \frac{\sum_i c_i}{B+1}
```

because $`\sum_{i=1}^q 1/i\le1+\ln q\le B+1`$. Offer the top $r$ symbols. Do the same on the other side with $t$ symbols. If an offered pair hits, choose one. Otherwise choose any offered pair. Continue inside these two fibers. Whichever pair is chosen, the product of current sizes is at most $`rt(B+1)^2`$ times the product of the two new sizes. For a miss, (4) bounds $`rt`$ by $`2^{B-u_j+B-d+3}`$. For a hit the trivial bound is $`2^B`$. The completed word belongs to the rectangle, so there were fewer than $T$ hits. The final suffix sets are singletons. Multiplying the bounds gives (5).

## Paying for the dictionary and all remaining bits

Take integer parameters

```math
\begin{aligned}
h&=\lfloor\log s\rfloor,\qquad \ell=\lceil\log(h+1)\rceil,\qquad J=6\lceil\sqrt{h\ell}\rceil,\\[0pt]
B&=2\lceil(h+J)/2\rceil,\qquad d=h-30\ell,\\[0pt]
R&=2^{h-3\ell},\qquad G=\left\lceil\frac{s(h+\ell)}{RB}\right\rceil,\qquad N=RG,\\[0pt]
U&=NB,\qquad T=\lceil 40s\ell/J\rceil .
\end{aligned}
\qquad (6)
```

Eventually $`R=\Theta(s/h^3)`$, $`G=\Theta(h^3)`$, $`N\sim s`$, $`T=o(s)`$ and

```math
s(h+\ell)\le U\lt s(h+\ell)+RB=s(h+\ell)+O(s/h^2). \qquad (7)
```

Use $R$ rows of $G$ consecutive blocks, with $B$ distinct columns per block. Use $`\log R`$ row bits and $`\lceil\log(GB)\rceil`$ column bits. This takes $`k=\log s+O(\log\log s)\lt m`$ bits eventually. Ignore unused column strings by giving them value zero. For now set all unused address coordinates to zero on the support and require zero output elsewhere. Below we permit an affine injection of these $k$ address bits.

**Circuit assertion.** Every word on this support hitting $`\mathcal D`$ at least $T$ times belongs to $`Y_m(s)`$.

First prepare row and column equality tests with $`O(h(R+GB))`$ gates. There are two kinds of column indicators, shared by every row.

1. For each block index in a row, prepare one indicator for each dictionary word, by OR of the column tests at its ones. It is zero off that block.
2. Prepare every binary pattern on up to $d$ consecutive columns within one block, and on a suffix of one block followed by a prefix of **any later block** with total length at most $d$. Such an indicator is zero elsewhere, including on any intervening blocks. There are $`O(G^2B^2)`$ choices of the support interval or two pieces. Each has at most $`2^d`$ patterns, each costing at most $B$ gates using the column tests.

The two libraries together cost $`O(G^2B^3 2^d)=O(s/h^{21})`$. The zero indicator can use a free constant. Allow $`O(mh)`$ more gates for addressing and a final support test. The sum of these overheads including the equality tests is $`O(s/h^2)`$ on both schedules.

In a row with $w$ hits, take one indicator of the first kind for each hit. Concatenate the **unhit** blocks in their existing order, split into strings of length $d$ with a possible shorter last one, and use one indicator of the second kind per string. Since $`d\lt B`$, a string meets at most two unhit blocks. The library allows arbitrary gaps between them. All choices of indicators are fixed wires in the circuit for this word. There is no sorting circuit, variable dictionary address or input describing the hit positions.

OR the chosen indicators in that row, mask by its row test, then OR the rows. The number of indicators used in the row is

```math
w+\left\lceil(B(G-w))/d\right\rceil\le (BG-w(B-d))/d+1 .
```

The gates beyond the libraries and addressing therefore number at most $`(U-T(B-d))/d+3R`$. By (6) and (7),

```math
U-T(B-d)\le s(h-39\ell)+O(s/h^2)
= sd-9s\ell+O(s/h^2).
```

Thus the savings pay for all overheads with room to spare. This proves the circuit assertion with the exact threshold, using only unit gates.

## Physical partitions

The selected addresses form a product family of partial words on **any** split. The other addresses are fixed to zero. For the leading-bit split, use that bit as the first column bit, and assign $`B/2`$ columns per block on each side, in corresponding order. There is no cost to choosing the names of the column tests. Each block has $`u_j=B/2`$. The construction works after any permutation of the address bits.

For an arbitrary subset of $`\rho M`$ addresses, take a random affine map over the binary field from the $k$ address bits into $m$ bits. Its matrix and translation have independent fair entries. Images of distinct inputs are pairwise independent uniform addresses. For each block the count $`a_j`$ on that side has mean $`\rho B`$ and variance at most $`B/4`$. Consequently

```math
\mathbb E\sum_j|a_j-\rho B|\le N\sqrt B/2 .
```

The probability that the linear part has a nonzero kernel vector is at most $`(2^k-1)/2^m=o(1)`$ by a union bound. Choose an injection with the sum at most $`N\sqrt B`$ by Markov's inequality. Then $`\sum_j u_j\ge\rho U-N\sqrt B`$, since the minimum with the complementary count is a function of slope magnitude at most one. The circuit recovers the $k$ bits by fixed linear combinations of $k$ independent output coordinates after removing the translation, and checks all $m$ equations for membership in the image. Each XOR takes at most four gates. This costs $`O(mh)`$ including masking the final output. The circuit still computes a function in the original physical order.

## Counting the NO words

There are $`2^U`$ different full tables in each product. By (3) and (7) at most a $`2^{-s\ell+O(s)}`$ fraction are YES. Every actual all-NO rectangle intersects the product in a rectangle. By the circuit assertion it has fewer than $T$ hits on every pair. Applying (5), and using $`N(B-d+\log B)+TB+N\sqrt B=O(sJ)`$, its fraction of the full product is at most

```math
2^{-\rho U+O(sJ)} .
```

Under the uniform distribution on the NO words of this product the same upper bound holds with a factor at most two. Average over any distribution on safe rectangles. Some NO word has hit probability at most this bound, which gives (1). In fact for each such distribution the fraction of these NO words with hit probability greater than $`2^{-\rho U+O(sJ)+v}`$ is at most $`2^{-v}`$ for $`v\ge0`$, by Markov with a fixed choice of the error bound.

## The same exact cost on both sides

Return to the leading-bit support. Each half independently ranges over the **same** set of $`2^{U/2}`$ functions on $`m-1`$ bits. Each has cost at most

```math
U/(2d)+O(s/h^2)\le s/2+20s\ell/h
```

eventually. Indeed use ordinary consecutive pieces of length at most $d$ along the $`GB/2`$ columns of each row, precomputing all indicators on each such piece by the same bound. No hit is needed for a half. By (3) the fraction of these halves with cost at most $`s/2+s\ell/(4h)`$ is at most $`2^{-s\ell/4+O(s)}`$. Choose a most frequent exact cost $i$ among the other halves. Retain that set on both sides. It has density at least $`1/(2(s+1))`$ on either side, so (2) holds.

The retained product still has NO fraction $`1-o(1)`$, and restricting the rectangle estimate costs at most a factor $`4(s+1)^2`$. This proves the same leading price there. The product also contains genuine YES words, including every duplicate. Every YES witness there must retain at least $`2i-s`$ original gates on **both** restrictions, by the [overlap bound](../tape-synth-split/shared.md#gates-shared-across-a-split) at `14afb66eb6c69f74548a5d992f6fd82b61d891d3`. That is a statement about gate identities after pruning. The two residual functions of a surviving gate may differ. No claim about circuit recognition time follows from the cover bound.
