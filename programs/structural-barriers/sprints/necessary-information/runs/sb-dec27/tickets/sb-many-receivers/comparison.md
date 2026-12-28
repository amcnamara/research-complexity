# An absolute length suffices, even conditional on all counts

**Candidate theorem.** There exists an absolute $N_0$ such that for every $N\ge N_0$, $1\le K\le N$, every finite $L\ge1$ and every vector of counts from zero through $N$, actual simultaneous spanning is at least as likely as the common-row redraw. Each receiver independently chooses a uniform subset of its specified size. The $N$ transmitted rows are independent uniform vectors in $\mathbb F_2^K$, independent of these subsets. The redraw retains each row heard by all, drawing a private independent uniform vector for every other received occurrence.

This is a hand proof using uniform estimates and subsequences. It does not give a numerical $N_0$.

## Reduction to a negative sequence

A count below $K$ gives two zeros, and all full sets give equality. Otherwise remove all full sets. In the actual experiment a successful remaining receiver implies success for every full set. Removal preserves the common rows and can only increase the redraw probability. Thus any negative example gives a negative example with nonfull counts only. One or two remaining receivers give equality.

Use three [parent results](../sb-erasure-mean/result.md) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. The [fixed-pattern comparison](../sb-erasure-mean/five.md) covers $L\le5$. The [small-dimension comparison](../sb-erasure-mean/promotion.md) covers $K\le3$ and the [count comparison](../sb-erasure-mean/responses.md) covers $D=N-K\le3$. The last two hold for arbitrary independent uniform subsets with the prescribed counts.

Suppose there is a sequence of negative examples with $N\to\infty$. By the reductions we may take $L\ge6$, $4\le K\le N-4$ and order the counts

```math
K\le a=m_1\le b=m_2\le c=m_3\le\cdots\le m_L\lt N,\qquad d_i=N-m_i.
```

Use the quantities $`U=T/\prod_i s_{m_i}-1`$ and $`B=R/\prod_i s_{m_i}-1`$ from the [log lower bound](log.md#a-consequence-with-any-number-of-receivers) and [pair upper bound](thin.md). Write $`C(i,j)=C_{m_i m_j}`$ and $P=C(1,2)$. We have

```math
U\ge (1/2-o(1))\sum_{j=2}^L C(1,j), \qquad
B\le\sum_{i\lt j}\beta_{ij} C(i,j),\qquad
0\lt \delta\le C(i,j)\le C(1,j)\le P . \qquad (1)
```

The last inequalities for $i\lt j$ are the [pair count order](rank.md#pair-facts). Also with $S=2^K-1$,

```math
P\ge S2^{-a-b}ab/N,\qquad
C(i,j)\le 4 S2^{-m_j}\quad (i\lt j). \qquad (2)
```

Use $\mathbb E(2^I-1)\ge\mathbb E I=ab/N$ for the first estimate and $I\le m_i$ for the second.

If $L\gt N^3$, the upper bound divided by $P$ is at most $L^2\exp(-(L-2)/(6N))=o(1)$ by [single-step contraction](thin.md#four-consequences), contradicting (1). So $6\le L\le N^3$ eventually. Pass to a subsequence on which $a/N,b/N,c/N$ converge. All subsequent subsequences preserve the strict inequality $U\lt B$.

## Three or more sparse masks

First suppose $c/N\to0$. Uniformly in $j\ge2$,

```math
\sum_{i\lt j}\beta_{ij}=o(1).
```

In fact for $i\le3$ at least one of the first three remains outside the pair, at cost at most $(32/9)c/N$ by (3) of [the thinning proof](thin.md). For $i\ge4$ with $m_i\le N/8$, use receiver one at that same cost and receivers $2,\ldots,i-1$ at cost at most $4/9$ each. Summing the geometric bound gives $O(c/N)$. For the remaining $i$ both counts exceed $N/8$. Receiver one then gives an exponentially small bound by (4) of that proof. There are at most $N^3$ terms.

Thus $`B\le o(1)\sum_{j\ge2} C(1,j)`$, contradicting (1). This argument uses a sum over receivers and is independent of how many counts coincide.

## Exactly one or two sparse masks

Now $a/N\to0$ and $c/N$ has a positive limit. In particular $K=o(N)$. The coarse factor $1/2$ in (1) need not suffice here. Every pair has another nonfull receiver outside it, so

```math
\beta_{ij}\le e^{-1/(6N)}\le 1-1/(12N). \qquad (3)
```

We retain enough precision to use this small margin.

### Two sparse masks

Suppose $b/N\to0$. Use the exact joint success of the first two receivers. The probability of any failure among the others is at most $`L S 2^{-c}`$ by the union bound over nonzero missed directions. Since $s_as_b\ge(9/32)^2$ and removing the remaining factors from the normalizing denominator can only lower the ratio,

```math
U\ge P-O(L S 2^{-c}).
```

By (2) the sum of all redraw contributions other than that first pair is at most $`4L^2 S2^{-c}`$. Both errors are $o(P/N)$ since $a+b=o(N)$, $c$ grows linearly and $L\le N^3$. This contradicts (3) for the first pair.

### One sparse mask

Suppose the limit of $b/N$ is positive. Put $`u_j=1-s_{m_j}`$ and $`w=\sum_{j\ge2} u_j\le L S 2^{-b}=o(1)`$. Given success of receiver one, the failure probability of $j\ge2$ is precisely $`u_j-s_{m_j} C(1,j)`$. Hence $`s_{m_j} C(1,j)\le u_j`$. Put $`A=\sum_{j\ge2}C(1,j)\ge P`$. By a conditional union bound,

```math
T/s_a\ge1-w+\sum_{j\ge2}s_{m_j} C(1,j)\ge1-w+A-O(w^2).
```

Indeed $A=O(w)$ by the preceding estimate and the uniform lower bound on $`s_{m_j}`$. Since $`\prod_{j\ge2}s_{m_j}=1-w+O(w^2)`$, it follows that $U\ge A-O(w^2)$. By (2),

```math
w^2/P\le L^2 S2^{a-b} N/(ab)=o(1/N)
```

because $K\le a=o(N)$. Every redraw term for a pair excluding receiver one is exponentially small relative to $P$ by (4) of [the thinning proof](thin.md), applied with receiver one outside the pair. Summing and using (3) gives $B\le(1-1/(12N))A+o(P/N)$, a contradiction. In particular this case allows all other receivers to miss just one position each.

## No sparse masks

Finally let $a/N$ have a positive limit. Every pair then satisfies both bounds in (4) of [the thinning proof](thin.md), with common constants. If $L$ is unbounded, pass to a subsequence with $L\to\infty$. The second bound implies

```math
B/P\le L^2(e^{-\gamma(L-2)}+O(e^{-\gamma N}))=o(1)
```

for some $\gamma\gt0$. Thus we can take $L$ fixed. If $d_3$ is unbounded, pass to a subsequence with $d_3\to\infty$. Every pair leaves at least one receiver with at least $d_3$ omissions. The first bound then gives $B/P=o(1)$ again. Both conclusions contradict (1). It remains to treat bounded $d_3$.

### Two unbounded omission counts

Pass to a subsequence with $d_2\to\infty$ if possible. Every pair except $(1,2)$ now has $`\beta_{ij}=o(1)`$. For that pair use receiver three and $d_3\ge1$ to get $`\beta_{12}\le e^{-\gamma}+o(1)`$. We claim $U\ge P-o(P)$.

Use density $q=f_a f_b/(1+P)$, bounded by 16 and supported on $G$. For $j\ge3$, $`\mathbb E_q f_{m_j}\ge1`$. This is just the **three-receiver** pivot inequality. At fixed masks, fix all rows heard by both of the first two but missed by the third. On the common kernel of those rows, each of the first two uses a projection of the third receiver's matrix and independent private completion. Given the third matrix their probabilities are nonnegative and increase under inclusion of its image on that kernel. On conditioning the third matrix to be injective, this image becomes uniform of maximum dimension, whereas ordinarily it is uniform given its dimension. Couple by initial segments of a uniform ordered basis in the target. This can only raise the product. The third receiver's success probability is independent of the rows fixed at the outset. Average over them, then the independent masks, to get the claim. This is the same use of a common image as in [the parent pivot](../sb-erasure-mean/five.md#compare-on-the-common-part).

Apply (2) of [the log estimate](log.md#counts-near-the-full-set) since each $d_j$ for $j\ge3$ is bounded. We obtain

```math
\mathbb E_q\log f_{m_j}\ge
\log(1+\delta)-\frac{\delta}{1+\delta}-o(\delta)\ge-o(\delta).
```

Hence $`1+U=(1+P)\mathbb E_q\prod_{j\ge3} f_{m_j}\ge(1+P)(1-o(\delta))`$ by the log bound on a product, as $L$ is fixed. Since $\delta\le P$ and $1+P$ is bounded, the claim follows. This contradicts $`B/P\le e^{-\gamma}+o(1)`$.

### One unbounded omission count

We may now take $d_2$ bounded. If $d_1$ is unbounded, pass to a subsequence where it tends to infinity. All pairs excluding receiver one have $`\beta_{ij}=o(1)`$. For pairs including it, a further receiver with at least one omission gives $`\beta_{1j}\le e^{-\gamma}+o(1)`$. But $D\ge d_1\to\infty$, so $\delta\to0$. By [the stronger near-full log estimate](log.md#counts-near-the-full-set) at all $j\ge2$, with density $f_a$,

```math
U\ge (1-o(1))\sum_{j\ge2} C(1,j).
```

Again this contradicts the redraw bound.

### All omission counts bounded

By [the near-full variance bound](rank.md#a-count-missing-few-positions) and the pair order, $C(i,j)=(1+o(1))\delta$ uniformly. The last [thinning estimate](thin.md#four-consequences) and (1) give

```math
\frac B{(L-1)\delta}\le\frac L2 (4/7)^{L-2}+o(1),\qquad
\frac U{(L-1)\delta}\ge 1/2-o(1).
```

The first leading term is decreasing for $L\ge6$ and is at most $3(4/7)^4\lt1/2$. This is the final contradiction. There can be no unbounded sequence of transmission lengths with a negative comparison, which proves the asserted absolute threshold.
