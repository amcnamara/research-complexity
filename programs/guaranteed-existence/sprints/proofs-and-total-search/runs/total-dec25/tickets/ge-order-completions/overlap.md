# What overlapping row tests can certify

This is a converse about a method of finding a large triangle refinement. It also identifies a regime where [the random-set estimate](random.md) at `31d55e77fa74cc15b8e757126ab571983eb52e69` has the best possible leading constant for that method.

Use $Y$ and the [canonical covered marginals](deficit.md) as before. Consider all products

```math
G=C F(S)
```

where $C$ is **any** subcube on comparisons incident to a set $T$ of at most $k-2$ labels. The set $S$ may overlap $T$ and any leaves, and the signs and degrees of comparisons in $C$ are unrestricted. Recall $F(S)$ indicates that $S$ is nonempty and has no winner. Each $Y(G)$ is fixed by the given marginals after source deletion. In fact the expansion (3) of $F$ needs at most one extra row.

A certificate of peak at least $\delta$ is an evaluation $`|Y(G)|\ge\delta A`$ together with an exact expansion of $G$ on **all tournaments** by triangle refinements of absolute coefficient sum $A\gt0$. This implies $\Delta\ge\delta$. We give bounds even when the triangle representation of the **whole product** is chosen optimally. For weighted combinations of products this also applies if the costs are added with absolute weights. It does not limit cancellations in a fresh joint expansion of different products.

## The surviving candidates

Suppose $Y(G)\ne0$. The arrows required by $C$ form an acyclic graph. Indeed at each fixed placement every term of (3) multiplied by $C$ is evaluated under some transitive marked law on the block with a transitive tail, by the retained row marginals. Each term would vanish on a cyclic specification. Use reachability in $C$ as a strict partial order. Let $K\subseteq S$ consist of the labels with no preceding member of $S$ under reachability, allowing paths through labels outside $S$. Let $`R=|K|`$.

Two facts allow us to price this smaller set.

1. $Y(C F(S))=Y(C F(K))$. In every total order satisfying $C$, the first member of $S$ lies in $K$ and is first there. Apply this fact **separately** to each potential winner term in (3) using a common marking for its two versions, covering $C$ and the winner's row. Other winner terms vanish. The same argument works if the winner is in the tail. It does not require an overall transitive law for $Y$.
2. Any exact triangle expansion of $C F(S)$ restricts to a triangle expansion of $F(K)$ without increased cost. Indeed $K$ is an antichain. Its strict predecessors form a down-set disjoint from $S$. Put those predecessors first in a compatible order, put all of $K$ next, and put the remaining labels in a compatible order last. Every comparison outside $K$ or across these parts is fixed accordingly. No comparison within $K$ is required by $C$. Hence $C$ is one for every tournament on $K$, and $F(S)=F(K)$ since $K$ beats $S\setminus K$. Only triangles in $K$ survive. Restrict each term and merge if desired.

In particular $R\ge3$. The second fact needs equality on all inputs and triangle refinements. Conditional identities on a promise or substitution of source columns could require a different argument.

## A placement estimate for arbitrary signs

Put $p=m/n\le1/2$, $`t=|T|`$, and $`B_u=b_{u+1}+1`$. We claim

```math
|Y(G)|\le (1+R) 2^k k!
\sum_{u=0}^{t}\binom tu p^u
  \min\left(1,\binom R{B_u}(2p)^{B_u}\right).
\qquad (15)
```

Fix $A=T\cap\mathcal B$, where $\mathcal B$ is the selected block, and $`u=|A|`$. If $K$ misses the block, $F(K)=0$. Otherwise the test reduces to $F(K\cap\mathcal B)$ with some rows fixed by $C$.

**At least $`B_u`$ unmarked candidates must enter.** If there are $`h\le b_{u+1}`$ internal candidates outside $A$, all their winner terms in (3) can be evaluated under $`\lambda_A`$ instead of the law with the winner additionally marked. To check this for one such candidate, fix the marked ranks of $A$ and the gaps of all other labels. This fixes $C$ and all comparisons against $A$. Inside the candidate's gap it must precede at most $h-1$ other candidates. The placement count at its rank has degree at most $h-1$, by choosing the slots of these candidates to its right and permuting the remaining labels. The insertion rule (1) forgets this marking. Candidates in $A$ already use $`\lambda_A`$. The common law is transitive, so the deficit vanishes. This also handles $h=0$.

Let $J$ be the labels outside $T$ required by $C$ to beat some member of $A$, and $`j=|J|`$. All of $J$ must enter. Given any compatible placement the absolute value is bounded by

```math
(1+R) 2^k k!\, 2^j .
\qquad (16)
```

Indeed mark $A$ and the winner if needed in each term of (3). At fixed marked order every other label has a zero-one interval of compatible gaps. Its vector of first differences, including the initial value, has absolute sum at most two, and at most one unless that label has an outgoing requirement to a marked label. Such a requirement can only come from $C$ and the label must belong to $J$. The extra winner comparisons are all outgoing **from** the winner. Expand each profile as a sum of step functions. For each choice of those steps the expectation at a fixed order is a coefficient $`d_i`$ from [equation (2)](deficit.md#moments-of-disjoint-stars), bounded by $`2^i`$. Summing over the orders and at most $1+R$ terms gives (16).

For this $A$ the probability of the necessary inclusions is at most $`p^{u+j}`$. With the factor $`2^j`$ this costs at most $`p^u`$. Also choose $`B_u`$ candidates from $K\setminus T$ required to enter. For each such choice $H$, with $`|H|=B_u`$, the weighted inclusion cost is bounded by

```math
2^j p^{u+|H\cup J|}\le p^u(2p)^{B_u}.
```

In fact $`2^j\le 2^{|H\cup J|}`$ and $2p\le1$. Summing over at most $`\binom R{B_u}`$ choices, taking the better bound and summing over $A$ proves (15).

## At the wider widths near the square root

Let $`x=\log_2 R`$, $`z=\log_2(n/m)`$ and $`L=\log_2 n`$. Assume first $`m=\Theta(2^k b_k)`$ and $`2 b_k\ge z`$. Then

```math
\log_2 |Y(G)|\le -z(L-x)+O(L\log L).
\qquad (17)
```

Indeed $`B_u\ge 2 b_k`$ and $`B_u\ge c m/2^u`$ for an absolute positive constant depending only on the comparison of $m$ with $`2^k b_k`$. The minimum in (15) is at most
```math
\min(1,(2e Rp/B_u)^{B_u})
\le 2^{-z\max(0,L-u-x-O(1))}.
```
Together with $`p^u`$ this gives (17), absorbing all row factors.

Now take $k=(1/2+o(1))L$, $`k\le b_k\le L^{O(1)}`$, $`m=\Theta(2^k b_k)`$, so $z=(1/2+o(1))L$. In particular this covers the [exact exposure parameters](../ge-order-peak/exact.md) at `23815365fee47d73d610e1388f72c4366eb44aac`.

**Using a whole-product expansion.** For every such certificate with triangle cost $A$ we have

```math
-\log_2\frac{|Y(G)|}{A}
\ \ge\ \frac14 L^2+\frac14(L-x)^2-o(L^2).
\qquad (18)
```

The [independent quarter lower bound](../ge-check-seven/review.md) at `15c281545b822697ed307b41e2dfbbfcd765b87c` applies to the restricted expansion on $K$ after adding $R$ source stars. Thus $`\log_2 A\ge x^2/4-o(L^2)`$ uniformly. For large $x$ the explicit lower bound dominates the $R$ added terms and the error is $`O(L^{3/2}\log L)`$. For bounded $x$ use $A\ge1$ by evaluating on a winner-free tournament on $K$. Adding (17) in the reciprocal cost gives (18).

**Using the balanced list before multiplying.** If one charges the [reviewed balanced expansion](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` on $S$ before restriction or cancellation, its logarithmic price is at least $`x^2/2-O(L)`$ by the exact count there and $`|S|\ge R`$. Thus the analogous lower bound is
```math
z(L-x)+x^2/2-O(L\log L)
=z L-z^2/2+(x-z)^2/2-O(L\log L).
\qquad (19)
```

The minimum leading exponent for this way of pricing the product tests is exactly $3/8$. The lower estimate follows from (19), and (11) with $t=k-2$ gives a test achieving this leading term. Indeed $`B=b_{k-1}+1\ge z`$, $`t=\log_2 m-O(\log L)`$, and the positive average in (12) divided by the mean price is at most the best ratio of the individual products. This statement concerns only the indicated list and cost convention.

## An equivalence for these tests

Under the same wider parameters, along any such sequence, the following statements imply each other.

* A product certificate as above, with any exact triangle expansion of the product, achieves ratio at least $`2^{-L^2/4-o(L^2)}`$.
* There exist real pointwise ordering identities on all $n$-label tournaments with absolute coefficient sum at most $`2^{L^2/4+o(L^2)}`$, using both kinds of violation refinements at arbitrary degree.

For the forward direction, (18) forces $x=L-o(L)$. The product cost itself is at most $`2^{L^2/4+o(L^2)}`$ by (17). Restrict its expansion to obtain the triangle expansion of $F(K)$ from the second fact above. It also gives the same cost bound for $F$ on every smaller nonempty set by appending a transitive losing tail and restricting. To reach $n$ use [the balanced split (2)](../ge-primal/proof.md#one-correction-shared-across-insertions) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` only until the subproblem sizes are at most $R$. Each step uses $O(n)$ guarded copies on sizes at most half the current size plus two. Iterating gives size at most $`n/2^h+4`$ after $h$ steps. Thus $L-x+O(1)=o(L)$ levels suffice, adding $`o(L^2)`$ to the logarithmic price. Add the $n$ full stars.

For the reverse direction, take $C=1$ and $S$ the full set. Multiply the ordering identity by $F(S)$. Every source term vanishes. A triangle term contributes itself minus its intersections with the $n$ full stars, still triangle refinements or zero. This costs at most $n+1$ per unit of original mass. Since $Y$ has mass one and is supported on source-free tournaments, $Y(F(S))=1$.

This explains a limitation in passing from the near-threshold theorem (7) to the wider rank marginals. Even optimally rewriting one product, a quarter result by this approach would already supply a quarter upper proof for the ordinary real coefficient problem on the same sequence. This does **not** establish such a proof or rule out a different obstruction to completions. In particular a combination of products with cancellations in the final expansion could escape (18).
