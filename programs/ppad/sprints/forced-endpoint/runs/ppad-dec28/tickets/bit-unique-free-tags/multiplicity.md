# Exact multiplicity, a cap, and no bound

The [three-pair tradeoff](three.md) extends to every fixed multiplicity. Its exponent for exact multiplicity can differ from that for a cap. This is a query statement. The primitive observation is one bit of a freely variable row of $N$ addresses.

Fix $`m\ge2`$. Use the same graphs, activating the opposite-colour right blocks on strictly increasing $(m+1)$-tuples of marked addresses. This costs $`O_m(n+1)`$ gates outside a constant number of copies of the predicate on $n$-bit addresses. Up to $m$ marks there are precisely as many actual common pairs as marks. Beyond $m$ the instance is doubly mixed. The empty row is disjoint. Write $L$ for the largest **prime power dividing** $m$, including primes as first powers.

| Required singleton totals | Parameter $s$ | Optimal passing count per pair in the query family |
|---|---|---|
| Exactly $m$ projected pairs | $L$ | $`\Theta_m((N/q)^{L-1})`$ |
| All positive counts through $m$ | $m$ | $`\Theta_m((N/q)^{m-1})`$ |

Here $q$ counts additional raw reads above a known mark. The table holds for $`s-1\le q\le(N-1)/(4m)`$. With fewer than $s-1$ there is no solution for $`N\ge 2m-1`$, whatever the number of tags. The lower bound already holds for the **mean** on the mixed slice of size $`1+\lfloor(N-1)/(2q)\rfloor`$, sampling a uniform mark in that row. The matching upper bound holds everywhere. Verifying the supplied word itself uses at most $O(m)$ additional reads on this family. Constants can depend on $m$.

## Which integer coefficients have to survive?

Let $F(A)$ be the total above the chosen-colour anchors in $A$, with $`F(\varnothing)=0`$. This quantity is defined even on a mixed input. Write its integer expansion

```math
c(J)=\sum_{I\subseteq J}(-1)^{\lvert J\rvert-\lvert I\rvert} F(I),
\qquad F(A)=\sum_{J\subseteq A}c(J).
```

The second identity follows by summing the alternating signs of all intermediate subsets. If all positive counts through $m$ are required, every $m$-set has coefficient $`(-1)^{m+1}`$. This gives order $s=m$ immediately.

For exact $m$ write $`L=\ell^a`$ for prime $`\ell`$ and take any $K=m+L-1$ addresses. Suppose all coefficients supported there of orders $L$ through $m$ vanish. Summing over their $m$-subsets would give

```math
\binom K m = \sum_{1\le\lvert J\rvert\lt L} c(J)\binom{K-\lvert J\rvert}{L-1},
```

where $J$ ranges over subsets of the chosen $K$ addresses. Modulo $`\ell`$ the left side is one and all the displayed coefficients multiplying $c(J)$ are zero. Indeed for $`0\le j\lt L`$ take the coefficient of $`X^{L-1}`$ in

```math
(1+X)^{K-j}\equiv (1+X^L)^{m/L}(1+X)^{L-1-j}\pmod{\ell}.
```

Only $j=0$ gives one. Thus every such set contains a nonzero coefficient of order $d$ with $`L\le d\le m`$. Lower layers can be assigned arbitrary integers. The degree obstruction itself is also a special case of [Srinivasan and Venkitesh, Theorem 1.5](https://arxiv.org/pdf/2111.05445#page=3), applied to degree $L-1$, layer $m$ and dimension $K$ over the field of order $`\ell`$. Their single-layer closure contains weight zero because $m$ is divisible by $L$. The counting argument below needs the obstruction on **every restriction** and prices the accepting leaves that witness it.

## From coefficients to accepted tags

For $`q\ge1`$ set $`B=\lfloor(N-1)/(2q)\rfloor`$. Let $p$ be the mean passing count on the stated mixed slice. For each order $`d\le m`$ let $`\eta_d`$ be the fraction of $d$-sets with nonzero coefficient. The previous step gives

```math
1\le\sum_{d=s}^{m}\binom K d\eta_d,
```

by averaging over the $K$ addresses. In the capped case take $K=m$. No distributional hypothesis on the verifier is used.

For a set $J$ of size $d$, expand $c(J)$ as the sum, over $`i\in J`$, of the order $d-1$ alternating differences above anchor $i$ on coordinates $`J\setminus\{i\}`$. A nonzero difference at a leaf requires it to read all those $d-1$ addresses, since otherwise toggling a missing bit pairs up equal values with opposite coefficients. Moreover all its positive queries must be among those addresses, as it must pass at some subset of them. This proves the impossibility for $`q\lt s-1`$.

If the leaf has $h$ positives, it can serve at most $`q^{d-1-h}`$ sets at its anchor. On the uniform $B$-subset of other addresses its probability is at least $`1/(2(4q)^h)`$. For the last positive, $`B-h+1\ge(N-1)/(4q)`$ by $`N-1\ge4mq`$. Conditional on all positives, the union bound for negatives is again at most one half. Hence the number of sets charged to this leaf is at most $`2(4q)^{d-1}`$ times its probability. As in [the three-pair proof](three.md), summing yields

```math
\eta_d\binom N d\le 2N(4q)^{d-1}p.
```

Since $`\binom N d\ge (N/2)^d/d!`$ in this range, the two inequalities imply $`1\le C_m p(q/N)^{s-1}`$ with $`C_m=\sum_{d=s}^m \binom K d 2^{d+1}4^{d-1}d!`$. This is a bound on passing multiplicity. It survives arbitrary choices of signed totals everywhere else.

## Matching construction with integer slots

For all counts through $m$, take $`a_j=(-1)^{j+1}`$ for $`1\le j\le m`$. For exact $m$, choose integers $`a_1,\ldots,a_L`$ with

```math
\sum_{j=1}^L a_j\binom mj=1.
```

These exist by Bézout's identity. Any common prime divisor would divide $`\binom m1=m`$. If $v$ is the highest power of that prime dividing $m$, then $`v\le L`$ and the coefficient of $`X^v`$ in $`(1+X)^m`$ is $m/v$ modulo that prime, nonzero by the same power identity. For example at $m=6$ one can use $6+15-20=1$. The exponent is two for exact six and five for a cap of six. For exact two one needs a linear cost, and for either exact three or a cap of three it is quadratic.

Count a selected $j$-subset above its greatest marked address $i$. In addition to the anchor, it needs $j-1$ earlier marks. Partition addresses into blocks of length at most $`\lfloor q/(s-1)\rfloor`$, clipping to the part before $i$. Specify those earlier marks by a strictly increasing list of block-index and within-block rank pairs, ordered lexicographically. A rank refers only to one of the **first** $m$ marks in that part. Check the named blocks by reading them completely, at cost at most $q$. For $j=1$ use the empty list. With the number of marks at most $m$, every wanted subset has exactly one encoding even if several chosen marks occupy one block.

Retain each distinguished sign and cancel it with one separate opposite tag. For each valid subset add $`\lvert a_j\rvert`$ slots of its prescribed sign, using separate canonical indices. Leave the other colour unchanged on mixed rows. The total over the chosen colour on a row of required size $r$ is $`\sum_{j=1}^s a_j\binom rj=1`$. The number of blocks is $`O_m(N/q)`$, and the rank bound holds even on dense rows. So all passing counts per anchor are $`O_m((N/q)^{s-1})`$. The tag uses $`O_m(\log N)`$ bits. Testing costs polynomial time in $q$ and the address length for fixed $m$.

## Unbounded multiplicity

Use the left graph from [the family](three.md) but leave only the root block active on the right for **all** rows. The empty input is disjoint, so it has no projections. Every nonempty row is a singleton intersection with precisely one pair per mark. Thus $F$ is one off the empty row and zero there. The alternating difference on the entire row has value $`(-1)^{N+1}`$. As above, some accepting leaf must read all $N-1$ addresses besides its anchor. Even an unbounded number of tags cannot lower this maximum. Conversely, $N-1$ additional reads suffice to decide if this is the first mark. One can then correct to its target zero or one with at most two extra signs. The query threshold here is exact.

This last family is a direct OR-degree test. It makes no claim that reading a succinct printed predicate takes that many steps. In particular, a printed truth table admits a scan polynomial in its own length.
