# A bit for many pairs of distant predictions

**Candidate lemma for the [chain obligation](../../../../../../OBLIGATIONS.md).** In the [exact second cut](https://github.com/amcnamara/research-complexity/blob/e8437c472e6b0b5d53e2f2f47c2dff8dcd823b25/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md#one-bit-for-a-large-deletion), the supplier can discard a large sign class because it contains no true tile. Here a true tile may occasionally be on the wrong side. We keep an integer score for each tile and make one bit pay for many comparisons.

## Statement

Both parties know a finite table on $n\ge1$ rows. Each column $y'$ has active rows $`I(y')`$. Its active entries $`W_i(y')`$ are functions from a common finite probability space to $`\{-1,1\}`$. Write $`d(U,V)=\Pr[U\ne V]`$ for disagreement on one sample. Only the supplier knows the set $S$ of true rows. Suppose

```math
d(W_i(y'),W_j(y'))\le 6/100
\quad (y'\text{ arbitrary},\ i,j\in S\cap I(y')).
\qquad (1)
```

For $`1\le t\le n`$ one forward message of

```math
L=\left\lceil 26\,000\,000\, n/t\right\rceil
\qquad (2)
```

bits using independent public samples suffices for both parties to compute the same remaining set $J$ or declare failure. The message is chosen without knowing which column will be requested.

* Failure has probability at most $`10^{-5}`$. For **each fixed** $`i\in S`$, the probability of its removal is at most $`(4/5)^{64}\lt10^{-6}`$, including removals before failure.
* Without failure, in **every** column the active remaining rows have a publicly computable exceptional set of size less than $2t$ outside which all pairwise distances are below $1/4$. The exception rule needs the table and $J$ only.

The bound on removal is pointwise. It allows a different collection of true rows to be missing on each public tape.

## Protocol

Initially every score is 64. Retain rows with positive scores and freeze a score as soon as it becomes nonpositive. Fix all orders publicly. In each column form the graph on active retained rows with an edge at distance at least $1/4$. Take a greedy maximal matching in fixed order for each graph. Stop if every such matching has size less than $t$. Its endpoints are the exceptions in that column, since the unmatched vertices are independent.

Otherwise use the first column with at least $t$ matched pairs and the first $t$ pairs of its matching. Draw a fresh public sample **after** selecting the pairs. The supplier sends the value on this sample of the first true active entry in this column, chosen from $`S\cap I(y')`$ even if previously removed. If none exists send $+1$. In each pair whose sampled signs disagree, add one to the score of the row agreeing with the bit and subtract two from its partner. Leave other scores unchanged. All pairs use the **same** sample and bit.

After $L$ rounds test stopping once more and declare failure if another round would be needed. Unused bits are padded. The observer can reproduce every choice except the bit, which is supplied. The supplier can therefore write the whole message in advance.

## Two estimates on the same rounds

Condition on any past before a live round. Each of its $t$ pairs disagrees with probability at least $1/4$. Every disagreement reduces the sum of scores by one, and even frozen scores are at least $-1$. Padding does nothing. If $N$ is the number of live rounds through the cap, linearity and conditioning give

```math
(t/4)\mathbb E N\le 64n-(-n)=65n.
\qquad (3)
```

Failure needs $N=L$, proving the first estimate. No independence across pairs was used.

Fix one true row before drawing the samples. When paired, the probability $b$ that it loses two is at most $6/100$ by (1), since losing requires disagreeing with the sent bit. The probability $a$ that it gains one is at least $`1/4-b\ge19/100`$. These are probabilities before drawing the sample, without conditioning on disagreement. If its score is $h$, the conditional expected multiplier of $`(4/5)^h`$ is

```math
1-a/5+9b/16\le 1-19/500+54/1600\lt1.
\qquad (4)
```

In all other cases the multiplier is one. Iterating through the fixed cap bounds the final expectation by $`(4/5)^{64}`$. A row ever removed contributes at least one because its score stays frozen. This proves the removal estimate for an adaptively selected sequence of columns and pairs.

In particular, although a maximal matching may leave a different cluster in every column, the cost in (2) has no factor counting columns, rows per column or names per round.
