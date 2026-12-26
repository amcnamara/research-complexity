# A quasipolynomial lower bound on real total coefficient size for ordering

**Candidate for independent review.** With $`L=\log_2 n`$, every pointwise real ordering identity on $n$ labels has

```math
\sum_W |c_W| \ge 2^{L^2/4-O(L^{3/2}\log L)}.
\qquad (1)
```

Here the identity is $`\sum_W c_W 1_W=1`$ on all tournaments. A column specifies a source beating everyone else or a directed triangle in one orientation, times arbitrary further comparison literals of either polarity. There are no restrictions on degree or on the number of terms. This implies the same lower bound on the minimum sum of the absolute coefficients of multiplier decompositions in [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, §4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). Evaluate a formal proof on Boolean inputs and expand its multipliers using minimizing twin-literal decompositions. Other Boolean and complement terms vanish.

The [reviewed signed integer upper comparison](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` gives $`2^{L^2/2+O(L)}`$. Thus the candidate would determine the order of the logarithm of the optimum with a factor of two left in the leading constant. The argument prices actual coefficient mass, including coefficients of arbitrarily small magnitude. It needs no support bound.

## Witness

Use the [gap lemma](gaps.md) at `ffb7bca10aa3c29627448797b188afc22fe01e07` and [block averaging lemma](averaging.md) at `681b2b18a61e2b466c3f20fbffa7505ff2708d45`. Set

```math
k=\left\lfloor L/2-4\sqrt L\right\rfloor,\quad
R=\lceil\sqrt k\rceil,\quad K=k+\lfloor k/R\rfloor,\quad
d=K+\lceil\log_2(2K+1)\rceil,\quad m=2^d .
```

All estimates are for sufficiently large $n$. In particular $k\ge2$, $`m^2=o(n)`$ and $`m=2^{L/2-O(\sqrt L)}`$ since $d=k+O(\sqrt k)$ and $K\le k+\sqrt k$. Write $`A_k`$ for the constant in the averaging lemma and $b=2(K+1)$.

On a uniform $m$-set $B$ of labels take the signed measure $`\mu_B`$ of the averaging lemma, with fixed global label and pair orders. Delete all tournaments with a source. Sources are disjoint and each star has zero signed mass, so the remaining measure $`\nu_B`$ has mass one. It vanishes on triangle columns covered by at most $k-1$ vertices, because each subtracted intersection with a source adds at most one covering vertex. Give the complement an independent uniform transitive order, with all edges from the block to its complement. Average to obtain $Y$ of mass one supported on source-free tournaments. Every nontrivial strongly connected component lies in $B$.

## The peak on actual columns

We prove for every column $W$ that

```math
|Y(W)|\le
\max\left\{2^{-n/16},\space
2(m+1)A_k b\left(\frac{8bm}{n}\right)^k\right\}.
\qquad (2)
```

Source columns and inconsistent columns vanish. For a consistent cycle refinement fix one maximal matching of size $q$ in its **entire** specified graph. The $2q$ endpoints $P$ cover that graph. This matching of specified comparisons is different from the greedy matching of character queries used to construct the measure.

For $q\ge n/8$ at least $q-m$ matching pairs are wholly in the tail for any block. Their orientations are independent fair comparisons. Each internal subcube has absolute mass under $`\nu_B`$ at most $`(m+1)m^{6m}`$ by property 2 of the block lemma and the star subtraction. Thus the column mass is bounded by $`(m+1)m^{6m}2^{m-q}\le2^{-n/16}`$ for large $n$.

Now suppose $q\lt n/8$. Condition on **exactly** $S=P\cap B$ with $`a=|S|`$. The conditional block is a uniform completion from outside $P$. If the triangle occurs, it is inside $B$. Its internal refinement is covered by $S$, so $a\lt k$ gives zero by the preceding cancellation. Assume $a\ge k$.

Draw the tail order by restricting an independent random permutation of all labels. At least $q-a$ matching edges have both endpoints in $P\setminus S$. The permutation meets these necessary comparisons with probability at most $`2^{a-q}`$. We bound the remaining conditional average uniformly **for each fixed permutation** satisfying them.

### Specifying the distinguished and forced labels

Expand $`\nu_B`$ as $`\mu_B`$ minus the restrictions of $`\mu_B`$ to the $m$ individual source events. For a subtracted term with center $v$, condition additionally on $v\in B$. Sum the resulting absolute bounds with factors $\Pr(v\in B\mid S)$, totaling $m$. This avoids selecting a center as a function of an unknown completion. Append the full outgoing star of $v$ to the requirements. On $v\in B$ this tests exactly its internal star since all cross edges go out of $B$. For the original term there is no additional center.

Let $`D_0`$ be $S$ together with the center if used, and $U$ the pool outside $P$ and outside the center. The labels of $P\setminus S$ are fixed in the tail. The pool has size at least $n-2q-1$ and its members have **no required comparisons to one another**. They are sampled uniformly to fill the block. For the fixed permutation, each $x\in U$ has two possible roles.

* If $x$ stays in the tail, comparisons to $`D_0`$ are determined by the cut, and comparisons to the fixed tail by the permutation. Call $x$ forced if this option violates a requirement. In particular any required arrow from $x$ into $`D_0`$ forces it.
* If $x$ enters the block, comparisons to the fixed tail are determined by the cut. Their compatibility gives an admission factor zero or one. For an unforced $x$ every internal requirement to $`D_0`$ goes from that set to $x$.

Requirements between labels of fixed status can only impose fixed internal comparisons or reject the term. Let $J$ be the forced set of size $j$. If these labels cannot all enter, the contribution is zero. Otherwise their joint inclusion has probability at most $`(2m/n)^j`$ by sampling without replacement. Conditional on their inclusion use $`D=D_0\cup J`$. All remaining selected labels are uniformly sampled from a pool of size at least $`n-2q-1-m\ge m^2`$. There are no new requirements from them to $J$. The hypotheses of property 3 of the averaging lemma now hold, including for an incoming edge to the original triangle. Each term is bounded in absolute value, after averaging, by

```math
(2m/n)^j A_k b^{a+1+j} \le A_k b^{a+1}.
```

Here $2bm/n\le1$. Individual blocks were never replaced by their absolute masses in this regime. The forced set may depend on the permutation.

### Summation

For each $S$ its exact selection probability is at most $`(m/n)^a`$. Including the star terms and the necessary tail comparisons yields

```math
|Y(W)|\le (m+1)A_k b
\sum_{a=k}^{2q}\binom{2q}{a}2^{a-q}\left(\frac{bm}{n}\right)^a.
```

Since $`\binom{2q}{a}4^{-a}\le(1+1/4)^{2q}\le 2^q`$, the series is bounded by $`2(8bm/n)^k`$ for large $n$. This proves (2) with no independence assumption between the forced set and the matching constraints.

## Cost

The base-two logarithm of the second term in (2) is

```math
-k(L-d)+O(k^{3/2}\log k+L)
=-L^2/4+O(L^{3/2}\log L).
```

Indeed $d=k+O(\sqrt k)$ and $k=L/2-O(\sqrt L)$. The first term is smaller for large $n$. Applying the same mass-one functional to the entire identity gives $`1\le\sum_W |c_W|\max_W|Y(W)|`$, proving (1).

The gap arrays are integral. Character averages over permutations have denominator dividing $m!$ and inverse sign expansion adds a factor $`2^{\binom m2}`$. Block and tail averaging give common denominator dividing $`n!2^{\binom m2}`$ before rescaling. The number of labeled summands before merging is at most $`\binom nm (n-m)!\,2^{\binom m2}`$. The proof gives a finite rational functional and makes no polynomial-time construction claim. A large pre-deletion sink mass is compatible with (2). The only use of a crude pre-deletion norm is when a linear number of independent tail comparisons is available.

The [earlier growth construction](../ge-order-growth/growth.md) at `121e1d8c9e3aa4d51ec03bffa0349758e22ef145` and the [supervisor row-cover calculation](../../reports/2026-12-26-050558-row-covers.md) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` motivated the method. Their lower bounds and any verdict on those arguments are separate from this hand proof. This argument uses neither a row-cover converse nor a support-to-mass conversion.
