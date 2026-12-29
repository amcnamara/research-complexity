# Hard ranks with the circuits replaced by local equations

This gives the source for a [lower bound on changes](lower.md). It concerns binary **full row rank on all subsets of columns**, not the original two closure decision. The latter is where the switches will be used. We give two versions to separate external dependencies. All constants are fixed before the orders grow.

Write $w$ for a growing integer and $`b=\lceil\log_2 w\rceil`$. In either version we need $p$ permission bits, $r$ free bits and the relation $`z=A^{\mathsf T}y`$ for an $`r\times p`$ binary matrix $A$. The following properties hold.

1. Every nonzero row combination has weight between $`p(1/2-1/\sqrt w)`$ and $`p(1/2+1/\sqrt w)`$. In particular $A$ has rank $r$ and any two nonzero row words have intersecting supports for large $w$, since disjoint ones would have a sum of excessive weight.
2. Exact full row rank of the enabled columns needs **more** than $`2^w`$ monotone binary gates.
3. The entire relation can be implemented on an induced socket expander of size $`\Theta(p)`$ with the locally installed equations, including distinct information positions and a constant number of permission blocks per terminal. The graph does not depend on the choice of the matrix.

| Version | Source for the gate estimate | $r$ | $p$ |
|---|---|---|---|
| Elementary | Moment argument below | $`\Theta(w^2 b^2)`$ | $`\Theta(w^5 b^3)`$ |
| Sharper | [Sheshadri v2, Lemma 14](https://arxiv.org/pdf/2608.07611v2#page=24) | $`\Theta(wb)`$ | $`\Theta(w^2 b)`$ |

The sharper gate argument is the one in [Lift2's rank source](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-rank-source/rank.md#a-full-rank-version-of-the-gate-argument) through `71465bd935efcdfcddaec5341b0a74065b52b81e`, with its [assigned review](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-rank/review.md) through `300a0398cf98a350af938fdb4f9e38706201ec56`. I use that argument with a new matrix distribution, not the charged encoder or a claim that the review covers the placement here. The elementary version is included to avoid using an additional lower-bound theorem for a weaker scale.

## Matrix choice

Let $M$ be a positive integer controlling the number of small terms, and $k$ the required order of independence. Use

* $`M=2^{25}w,\ k=404w`$ in the sharper case.
* $`t=100wb,\ M=2^{32}tw^2,\ k=2w(t+1)`$ in the elementary case.

Take $`r=100kb`$, $`p=2^{20}Mr`$. Draw the $`p\times r`$ map by [the local bilinear sampler](realization.md#sampling-on-the-routes), using disjoint input and output information positions. For any nonzero row combination of $A$ the $p$ bits are uniform, and for any nonzero column combination the $r$ bits are uniform. The elementary fair-bit exponential tail bounds the failure probability of item 1 by $`2^{r+1}\exp(-2p/w)`$. For example use $`\cosh x\le\exp(x^2/2)`$ for the centered signs and optimize the exponential moment. The probability that some nonempty set of at most $k$ columns sums to zero is at most $`p^{k+1}2^{-r}`$. Since $`\log_2 p\le 10b`$ eventually in either case, the sum of the failure bounds tends to zero. Freeze one good draw separately in each expander. Both the base copy and the sampler have room once the constant in the size of the piece is large enough. The [placement below](lower.md#placing-every-copy-and-the-two-controls) details the shared channels and terminals.

## Independent proof of a weaker layer bound

In this section use the elementary parameters. Let $Z$ be any random subset of the $p$ inputs with unbiased $k$-wise independent indicators. For a family $`\mathcal F`$ of $i$-sets, $`1\le i\le2w`$, a term means that all its positions are present. As in the tight-set selection of Sheshadri, choose a maximal subfamily $`\mathcal A`$ with at most $`M^{i-|C|}`$ members containing $C$, for each $`|C|\le i`$. Call $C$ tight at equality. Every original term contains a tight set, since this holds for the selected terms themselves and otherwise one more term could be added. At size $j$ there are at most $`\binom ij M^j`$ tight sets, by counting incidences with the at most $`M^i`$ selected terms.

Fix a tight $C$ and condition on its presence. For a uniform member of $`\mathcal A`$ containing $C$ let $W$ be its residual outside $C$. Every prescribed set of $s$ outside positions lies in $W$ with probability at most $`M^{-s}`$. Define

```math
 U=\mathbb E_W\,2^{|W|}[W\subseteq Z].
```

The conditional mean of $U$ is one. Its centered $t$-th moment agrees with that under independent remaining bits, since $`|C|+ti\le k`$. Expand using $t$ independent draws $`W_1,\ldots,W_t`$ of the residual. If the residuals are empty, $`U=1`$. Otherwise an isolated draw, disjoint from every other draw, makes the expectation of the centered product zero by independence. In every remaining tuple put

```math
 D=\sum_j |W_j|-\left|\bigcup_j W_j\right|.
```

Then $`D\ge t/2`$. Each draw participates in a repeated position, and a position of multiplicity $a\ge2$ contributes $`a-1\ge a/2`$. In expanding a centered product, each uncentered subproduct has expectation at most $`2^D`$, by counting the repeated positions of its subtuple. Thus the moment is bounded by $`2^t\mathbb E[2^D[D\ge t/2]]`$.

Expose the draws in order. The increment of $D$ is the overlap with the earlier union $J$ of size at most $`ti`$. For any $`a\ge1`$, expansion over subsets of $J$ gives conditional exponential moment at most $`(1+(a-1)/M)^{ti}`$. At $`a=2^{17}`$ this is at most two by the choice of $M$. Hence the centered moment is at most

```math
 2^t\,2^{-16t/2}\mathbb E[(2^{17})^D]\le 2^{-6t}.
```

Since $t$ is even this bounds the conditional probability of $`U=0`$. The number of all tight sets is at most $`(1+M)^{2w}\le 2^{12wb}`$ eventually. Union over them shows that replacing this entire layer by its tight sets only gains probability at most $`2^{-90w}`$ on $Z$. The count and error bounds in the sharper version are exactly the cited Lemma 14 with its own $k,M$.

## Common gate argument

Let $Y$ be a uniform $`8r`$-subset. Every hyperplane of row-coordinate space misses at least a quarter of the columns by item 1. Thus full rank fails with probability at most $`2^r(3/4)^{8r}\lt1/2`$. Any particular $j$-set occurs with probability at most $`(8r/p)^j`$. For $Z$ take the columns annihilated by a uniform $y$ including zero. The absence of short column sums makes the indicators unbiased and $k$-wise independent. Full rank occurs exactly at $`y=0`$.

Replace each monotone gate by a DNF of width less than $w$. Start with exact inputs and constants. Take the union of the two lists at OR and the pairwise unions of terms at AND. Retain an empty term if present. Replace each nonempty size layer by the preceding dominating family, then discard terms of size at least $w$. Per gate the probability of a local loss on $Y$ is bounded by

```math
 \sum_{i=1}^{2w}\sum_{j=w}^i\binom ij(8Mr/p)^j
 \le 2^{2w+1}2^{-17w}.
```

The probability of a local gain on $Z$ is at most $`2w\,2^{-90w}`$. Without such local errors the root approximant dominates the answer on $Y$ and is bounded above by the answer on $Z$, respectively, by induction over gates. Union bound once per gate. At $`2^w`$ gates the approximant would accept some $Y$, so has a term of width less than $w$. That term alone accepts $Z$ with probability at least $`2^{1-w}`$. But the output on $Z$ has probability at most $`2^{-r}+2^w\,2w\,2^{-90w}\lt2^{1-w}`$. This proves item 2 in both versions.
