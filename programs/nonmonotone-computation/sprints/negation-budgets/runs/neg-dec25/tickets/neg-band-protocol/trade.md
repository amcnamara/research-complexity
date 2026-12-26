# How many unsafe coordinates can a shared opening tolerate?

Use the [restart rule and hard pairs](threshold.md), with $`l=N/2`$, $`m=2k+1=\Theta(N)`$ and $`1\le r\le k`$. On the actual routes the edits must be genuine. At an opening on an arbitrary consistent pair, call an index *spurious* if it is forward for the reconstructed words and is not forward for the original words. Put a cap $b$ on the number of such indices throughout each opening rectangle, $`0\le b\le r`$. The number of **wrong outputs** must always be zero. In particular, allowing spurious indices does not authorize returning one.

Let $`s=\lfloor b/2\rfloor`$. The following bounds are on the number of opening rectangles, which is at most the node count times $`2^t`$ for local depth $t$. At triple iterated log width, the minimum is

```math
N^{\,r-s+o(1)}. \qquad (8)
```

This exponent concerns the openings themselves. On the test source, a [complete all-pairs protocol](routing.md) incurs only a polynomial factor for the other nodes and conversion. Even without any cap the answer for openings is $`N^{\lceil r/2\rceil+o(1)}`$ by (7) and the construction with $b=r$. With $b=0$ one must keep essentially all $r$ names in the exponent. Arbitrary target-specific protocols can instead output 0 immediately on this projection, so these bounds rely on the stipulated use of the supplied protocol.

## Many choices for both parties force a bad crossing

Fix a single opening transcript. Work with the incidence pairs assigned to it in (6). At a given intermediate support $Z$ let $`\mathcal L_Z`$ consist of the sets $`Z\setminus X`$ occurring there and $`\mathcal R_Z`$ of the sets $`Y\setminus Z`$. Each family has sets of size at most $r$. For fixed $Z$ the two sets determine the endpoints. Since $Z$ is determined separately by $X$ and by $Y$ at this transcript,

```math
\sum_Z|\mathcal L_Z|\le {m\choose k},\qquad \sum_Z|\mathcal R_Z|\le {m\choose k+r}\le{m\choose k}.
```

Take

```math
h=s+1,\qquad J=\left\lceil 2^h(4r+10)\log_2(2m)\right\rceil,\quad w=h(h+1)J,\quad B=(s+1)m^s(w+1)^r.
```

Any family with more than $B$ members has $`(h+1)J`$ pairwise disjoint sets of size $h$, each contained in a family member. Otherwise greedily pack such subsets until no more fit. Their union has size at most $w$. Every family member contains at most $s$ points outside this union. Those points can be selected in at most $`(s+1)m^s`$ ways and the remaining points in at most $`(w+1)^r`$ ways, by listing up to $r$ points with a padding symbol. This proves the packing claim.

Call $Z$ rich if **both** families have more than $B$ members. For every rich $Z$ fix a packing on each side. The fraction of all subsets of the $m$ live coordinates that are rich is at most $`(m+1)^{-r-2}`$. To see this, draw $Z,Z'$ independently by fair bits. For fixed rich $Z$, split its left packing into $h+1$ batches of size $J$. The probability some batch has no subset entirely outside $Z'$ is at most

```math
(h+1)(1-2^{-h})^J\le(h+1)(2m)^{-4r-10}.
```

For fixed rich $Z'$ the same estimate applies to its right packing and subsets entirely inside $Z$. If the claimed density bound failed, the probability of both being rich would exceed the sum of these error bounds. This argument uses independence **before** conditioning on both being rich.

We could then select disjoint $h$-sets $E,F$ inside $`Z\setminus Z'`$, with $E$ in a left member at $Z$ and $F$ in a right member at $Z'$. Indeed one choice of $E$ meets at most $h$ of the $h+1$ disjoint right candidates. Use Alice's endpoint $X$ belonging to that left member, and Bob's endpoint $Y'$ belonging to that right member. This crossed pair is a legal original pair at the same opening, since the transcript gives a rectangle. Alice reconstructs $Z$ on the live positions and Bob reconstructs $Z'$. All of $`E\cup F`$ is forward there. Alice originally lacks $E$ and Bob originally has $F$, so at least $`2h\gt b`$ indices are spurious, a contradiction. The crossed pair need never reach this opening.

## Count

At non-rich supports the sum of the products of the two family sizes is at most $`2B{m\choose k}`$. At each rich support the product is at most $`m^r`$ since the two set sizes sum to $r$. The rich contribution is at most $`2^m m^r/(m+1)^{r+2}\le {m\choose k}`$, using centrality of $k$. There are $`{m\choose k}{m-k\choose r}`$ incidence pairs in total. Thus

```math
M2^t\ \ge\ \frac{{m-k\choose r}}{2B+1}. \qquad (9)
```

The logarithmic loss beyond $`s\log_2 m`$ in the denominator, and beyond the leading power in the numerator, is $`O(r^2+r\log(2r)+r\log\log(2m))`$. At triple iterated log width this is $`o(\log N)`$. This proves the lower side of (8). The weaker (7) needs neither the cap nor the packing argument and is preferable for the polynomial threshold at larger widths.
