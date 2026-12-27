# A polynomial transmission budget uniform in all channel probabilities

**Candidate theorem.** Take $N\ge K\ge1$, $L\ge3$ in the [binary problem](fibers.md). Put $M=64(K+L+\lceil\log_2 N\rceil)$. If

```math
N\ge4096 L^2 M^2, \qquad (1)
```

then $T\ge R$ conditional on **every** count profile under independent uniform masks of the prescribed sizes. In particular this holds for arbitrary independent reception probabilities in $[0,1]$, even if they depend on $N$. The unconditional inequality is strict exactly when $N\gt K$, every $p_i\gt0$ and at least two receivers can miss.

A simpler sufficient hypothesis is $N\ge 2^{32} L^2(K+L)^2$. In fact $\sqrt N/(K+L+1+\log_2 N)$ increases in this range by differentiation. At the stated lower endpoint $K+L+1+\log_2 N\le16(K+L)$, since $\log_2 L\le\log_2(K+L)\le K+L$ and $K+L\ge4$. This gives (1). The constants provide a uniform regime, with no claim of optimality. For probabilities bounded away from zero, the [earlier bound](tails.md) is often smaller.

## Reductions

All comparisons below average transmitter row values. First condition only on counts. Any count below $K$ gives zero. Drop receivers of count $N$ as long as one other receiver remains. Their success is automatic given success of another in the actual law. The common set is unchanged, and dropping a test can only increase the redraw success. With at most two remaining receivers, all shared occurrences are common, and the comparison follows. With all counts $N$ it is equality. Dimension one follows directly by sharing each noncommon row with its recipients, which can only help when all tests are for at least one nonzero bit.

Thus use $L$ for the remaining number, at least three. Condition (1) still holds with the smaller number and the resulting $M$. Assume $K\ge2$ and order the counts

```math
K\le a=m_1\le b=m_2\le c=m_3\le\cdots\le m_L\lt N.
```

Write $S=2^K-1$, $s(m,d)$ for the span probability with $m$ independent uniform rows in dimension $d$, and $A_i$ for the independently sampled subsets. Fix the masks temporarily and put $\mu=\lvert\bigcap_i A_i\rvert$. If $\mu=a$ both tests are decided by the common rows.

For $a\gt3N/4$ one may work directly at fixed masks. Suppose $\mu\lt a$. If no pair shares outside the common set the two laws coincide. Otherwise retain an edge with the smallest sum of counts $m_i+m_j$ among such pairs. Its intersection has size $I_{ij}\gt N/2$. In [the conditional pair comparison, (2)–(4)](tails.md#pattern-and-rank-estimates), take the residual dimension $d_0=\max(1,K-\mu)$ for the positive term. Each remaining count $m_l-\mu$ is at least $d_0$, so the product off the pair is at least $4^{-(L-2)}$. Averaging the common rank gives a gain of at least

```math
2^{-2L-7}S\,2^{N/2-m_i-m_j}.
```

The error from those same estimates is at most $2L^2 S^2 2^{-m_i-m_j}$ by minimality of the count sum. The gain dominates by (1), which implies $N/2\gt2L+8+2\log_2 L+K$. Henceforth $a\le3N/4$.

## How a single shared row can lose

Start from the redraw and change one noncommon position at a time to the actual sharing. The order may depend on the masks. At a step fix all row values except those at the current position. If any nonrecipient fails, or a recipient cannot be completed, there is no difference. Otherwise each recipient already spans or needs the new row $y$ to satisfy $u\cdot y=1$ for a unique nonzero normal $u$.

For $j$ requirements, independent occurrences give probability $2^{-j}$. A consistent system on one row has probability at least that much, by rank. Inconsistency requires some odd subcollection of the normals to sum to zero. Indeed if every dependence has even size, the assignment of one to each normal extends to a linear functional on their span. A smallest odd dependence has every proper subfamily independent, since a proper even dependence could be removed. Its size $h$ is at least three and the normals are distinct. Its whole family has rank $h-1$.

Call a receiver small if $m_i\le M$. We upper-bound the expected **sum of negative parts** of all steps. At a negative step choose a smallest odd dependence. We distinguish whether it includes a user above the cutoff. No estimate below assumes independence among successes after conditioning on another success.

### A loss involving a large receiver

Retain any three distinct normals of that dependence, including one at a large receiver. Denote the three sorted counts by $u,v,w$, where $w\gt M$. Let $J$ be their triple intersection size. Each normal must vanish on all the other rows of its receiver. Their joint probability for fixed masks is at most

```math
2^{3-u-v-w+J}.
```

Every distinct pair of normals gives two independent conditions even on a shared row. The third can save at most one condition, only where all three share. Different positions are independent. This bound allows every order of sharing.

Shrink the first two masks uniformly to sizes $a,b$ and let $J'$ be the resulting intersection size with the third. Then $J-J'\le(u-a)+(v-b)$, so

```math
\mathbb E\,2^{-u-v-w+J}\le 2^{-a-b-w}\mathbb E\,2^{J'}\le 2^{-a-b}(7/8)^w .
```

Indeed $2^{J'}$ counts all subsets of the intersection. Given the third mask, each of its $j$-subsets belongs to the first shrunken mask with probability at most $(a/N)^j$. Ignore the second mask and sum to get $(1+a/N)^w$. Use $a\le3N/4$.

There are at most $N$ steps, $L^3$ triples and $S^3$ possible normal choices. Thus these losses cost at most

```math
8NL^3 S^3 2^{-a-b}(7/8)^M\le 4^{-L-3} N^{-5} S2^{-a-b}. \qquad (2)
```

For the last step use $(7/8)^8\lt1/2$ and $M/8\ge 9+2L+6\log_2 N+3\log_2 L+2K$.

### A loss involving only small receivers

Put $Z=\prod_{m_i\le M}s(m_i,K)$. There is nothing to bound here if $c\gt M$. Otherwise we compare with the scale

```math
B= Z\, S\,2^{-a-b}\frac{ab}{N}.
```

Fix a set $D$ of $h\ge3$ small receivers and a position. All of them see it with probability $\prod_{i\in D}(m_i/N)$. For an odd minimal dependence on them, at most $S^{h-1}$ ordered lists of normals are possible, since the last is determined. Let $J$ now count their common positions **other** than the current one. For fixed masks and normals the probability of the necessary vanishings elsewhere is at most

```math
2^{h-\sum_{i\in D}m_i+J}.
```

Indeed every proper subfamily is independent, so only a full meeting can save a condition. Conditional on all seeing the current position, the remaining masks are independent uniform subsets on $N-1$ positions of sizes at most $M-1$. The preceding subset argument gives $\mathbb E 2^J\le(1+(M-1)/(N-1))^{M-1}\le e^{M^2/N}\le2$.

We must retain the success costs of other small receivers to avoid an exponential loss in $L$. List them in a fixed order after $D$. Keep each whose set is disjoint from **all** earlier small sets, including $D$. At a negative step each kept receiver is a nonrecipient and must already succeed. For fixed masks these successes are independent of one another and of the prescribed vanishings by disjointness, in every order of sharing. Their probabilities are $s(m_i,K)$.

Conditional on all earlier small sets, the probability that the next set intersects any of them is at most $LM^2/N$ by the union bound. Average the product of kept success factors from last to first. Uniformly in the masks of $D$ it costs at most

```math
\prod_{i\notin D,\ m_i\le M}\left(s(m_i,K)+LM^2/N\right) \le e^{4L^2 M^2/N}\,4^h Z\le 2\cdot4^h Z .
```

Here $s(m_i,K)\ge1/4$. This averaging needs no independence from a mask-dependent choice of which row is shared first. The estimate before averaging was uniform over such choices.

Sum over positions and all candidate sets of receivers. Using $h$ now also for the sizes in the sum, these losses are at most

```math
4Z\sum_{D}8^h S^{h-1}N^{1-h}\prod_{i\in D}(m_i2^{-m_i}).
```

The first two factors in the product on sorting are at most $a2^{-a},b2^{-b}$, since $m2^{-m}$ is nonincreasing on positive integers. For each remaining factor use $S m_i2^{-m_i}\le M$. Relative to $B$ the bound is at most

```math
4\sum_{h=3}^{L}\binom Lh 8^h(M/N)^{h-2}\le\frac{2048 L^3 M}{6N(1-8LM/N)}\le\frac1{256}. \qquad (3)
```

Indeed $\binom Lh\le L^h/6$, $8LM/N\le1/2$, $N\ge4096 L^2 M^2$ and $M\ge64L$.

## A gain at the first shared position

It suffices to lower-bound the expected **positive part** at a single initial step. The loss estimates above include this step too. Given the masks, prefer a specified row seen by receivers one and two but missed by at least one other receiver, under the favorable conditions given below. Use any order on masks outside those conditions.

Assume $\mu\lt a$ and let $d=\max(1,K-\mu)$. Require the common rows to leave dimension $d$. By [the missed-form estimate (3)](tails.md#pattern-and-rank-estimates) this happens with probability at least $S2^{-\mu}/(4(2^d-1))$. In the quotient every other noncommon occurrence except the selected position is still private. Require each of the first two receivers to span exactly the same hyperplane on its remaining rows. There are $2^d-1$ choices. For each, their independent completions have joint probability at least

```math
\frac{2^{-(a-\mu-1)-(b-\mu-1)}}{16}.
```

Indeed the rows must lie inside the given hyperplane and span it there, with at least $d-1$ rows for each. Different hyperplanes give disjoint cases.

If all other receivers succeed without this position, the first step gains $1/2-1/4=1/4$ conditionally. In a line it is enough that the nonrecipients among the others succeed, since a nonzero bit guarantees success for every recipient. Thus if the remaining independent requirements have conditional probability at least $W$, the positive part averaged over the row values is at least

```math
\frac{W}{64} S2^{-a-b+\mu}. \qquad (4)
```

### The third count is above the cutoff

Require position one to be seen by receivers one and two and missed by receiver three. Also require position two to be seen by receiver one and missed by receiver two. These requirements have probability

```math
\frac{a(a-1)}{N(N-1)}\cdot\frac{b(N-b)}{N(N-1)}\cdot\frac{N-c}{N}\ge N^{-5}.
```

The second position ensures $\mu\lt a$. Take position one first. If $d\ge2$, every other count is at least $K+1$, so even after losing this position each has at least $d$ private rows in the quotient. In a line each nonrecipient has at least one private row. Take $W=4^{-(L-2)}$ in (4). The resulting positive contribution is at least $4^{-L-1}N^{-5}S2^{-a-b}$, greater than (2). There are no losses from (3).

### At least three counts are small

Require the first two masks to meet in exactly one position, which all other small receivers miss. This event has probability at least

```math
\frac{ab}N\left(1-\frac{(a-1)(b-1)}{N-1}\right)(1-LM/N)\ge\frac{ab}{2N}.
```

Sum over the unique meeting position and bound any second meeting by a union bound after conditioning on the first. There is no common row because a third small receiver misses the meeting. Share this position first. Each other small receiver succeeds with its usual probability. Each large one still has at least $m_l-1$ private rows, and their joint success probability on those rows is at least $1-LS2^{-M}\ge1/2$. Use $W=Z/2$. Since $\mu=0$ the common rank condition is certain. This improves (4) by a factor of four, giving at least $B/64$ after including the mask probability. By (3) the losses on small receivers cost at most $B/256$. By $Z\ge 4^{-L}$, (2) costs at most another $B/256$ under (1). This proves the strict comparison in this case as well.

## Averaging the counts

Every conditional difference is nonnegative. The trivial equality cases are those in [the small-dimension argument](ordered.md#strictness-and-equality). In the other cases choose two users who can miss, give them counts $N-1$ and everyone else count $N$. This has positive probability. If their missed positions differ then the $N-2$ common rows can have rank $K-1$ with positive probability. In the remaining line the two extra rows suffice for all when both are nonzero. Each full-set receiver in the redraw must independently succeed on its two private occurrences. The resulting gap is positive because $L\ge3$. This last comparison also holds with equality at common rank $K$ and with both sides zero below rank $K-1$. Coincident omissions give equality. Hence the stated unconditional strictness holds.

## Checks

[Loss.lean](Loss.lean) proves that a family of linear requirements with right hand side one over a finite field, if inconsistent, admits a dependence with coefficient sum nonzero and every proper subfamily independent. The odd-cardinality interpretation uses the binary field. [uniform.py](uniform.py) checks every set of distinct nonzero requirements through dimension four, the two intersection estimates through $N=15$, 2912 first-position gain estimates and thirty parameter choices for the constants. In dimension four it finds 203 minimal odd dependencies and 29887 inconsistent sets. The mask averaging, probabilistic estimates and the general threshold are hand proofs.
