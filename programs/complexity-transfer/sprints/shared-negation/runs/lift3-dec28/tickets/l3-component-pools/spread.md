# A stronger biased contact test by spread and independent trials

We need the matching comparison on matrices of polylogarithmic order, with a prescribed left leader retained and an increasing color bias. This section strengthens [the elementary compression](sunflower.md) for that use. It follows the blocking idea in [Cavalar et al., v2, Section 2](https://arxiv.org/pdf/2507.16105v2#page=4). We include the estimates so the dependence on the bias and the leader condition can be checked directly. The argument uses the second moment and does not require a sharp sunflower theorem.

Let $`d=\log_2 n`$, $`k=\lfloor n^{1/64}\rfloor`$, $`2\le H\le n^{1/64}`$, with $H$ growing. Use the [biased colors](factor.md#large-imbalance-at-small-probability-cost), with denominator $H$. Condition on at most $`4n/H`$ minority vertices, the first left vertex colored zero, and at least one right vertex colored zero. For all large $n$, every positive circuit accepting all perfect matchings and rejecting all such equal-color graphs has size above

```math
                            2^{k d/4}.
                            \qquad (10)
```

The conditioning event has probability bounded away from zero by Markov, $`1/H=o(1)`$ and $`(1-1/H)^n=o(1)`$. For a fixed matching term of at most $k$ edges, satisfaction before conditioning has probability at least $`H^{-k}`$. Given satisfaction, the first left vertex is zero with probability at least one half. When matched, its two common colors are equiprobable. Expose the term vertices and that left vertex. Their number $`2k+1=o(n/H)`$ allows the same Markov bound on the remainder up to $`o(1)`$, and the probability of no remaining right zero is at most $`(1-1/H)^{n-k}`$. Thus any one term holds on the conditioned test with probability at least $`H^{-k}/6`$ eventually.

## Compress a family by one partial matching

Take $`t=k^2`$, $`r=32kHt`$ and use the family bound

```math
                   B=1+\sum_{j=1}^k j^{2j}r^{2j}.
```

On exceeding this bound, for some $j$ the same auxiliary coloring into $j$ blocks produces more than $`r^{2j}`$ distinct vertex sets of size $`2j`$, each with both endpoints of exactly one edge in each block. Write $\mathcal F$ for that family. Choose a largest-cardinality set $K$ contained in at least $`|\mathcal F|r^{-|K|}`$ members. The empty set qualifies and $`|K|\lt2j`$ by distinctness. For a uniform member containing $K$, delete $K$ to get a random remainder $A$. For every nonempty $X$ disjoint from $K$,

```math
                     \Pr[X\subseteq A]\le r^{-|X|}.
```

Otherwise $`K\cup X`$ qualifies. Remove all the chosen terms containing $K$ from this colored subfamily and replace them by one term on the pairs inside $K$ (exactly those blocks with two vertices of $K$). There were at least two such terms. All contained this common partial matching, so only added acceptances are possible.

Before conditioning, fix the actual colors on $K$. If the new term is true, in each block prescribe the common core color if present and zero otherwise. Every outside vertex now has **one** prescribed color, the same in every remainder where it occurs. The set of outside vertices attaining their prescriptions has independent memberships of probabilities at least $`1/H`$. Containing any remainder suffices for one removed term to hold. This is a sufficient event even in a block with no core vertices.

Consider first a random subset of outside vertices with independent density $`p=1/(Ht)`$. Let $Y$ count remainders it contains, with the fixed common size $`s=2j-|K|`$. For independent uniform remainders $A,D$, expanding a product over the elements of $A$ gives

```math
 \frac{\mathbb E Y^2}{(\mathbb E Y)^2}
 =\mathbb E\, p^{-|A\cap D|}
 \le (1+(p^{-1}-1)/r)^s
 \le \exp(2k/(pr))=\exp(1/16).
```

Indeed given $A$ each subset $X$ of it contributes $`(p^{-1}-1)^{|X|}\Pr[X\subseteq D]`$. By Cauchy–Schwarz the probability $`Y\gt0`$ exceeds one half. The union of $t$ independent trials has independent vertex memberships of probability at most $`tp=1/H`$. It is stochastically dominated by the set attaining prescriptions, by coordinatewise coupling. Hence the probability of missing every remainder is at most $`2^{-t}`$. This estimate is uniform in the exposed core colors making the new term true. Conditioning the entire error event afterwards costs only a constant factor.

## Pay for all gates

Use exactly the [one-sided gate argument](sunflower.md#error-on-a-shared-dag). Here

```math
 \log_2 B\le 2k(\log_2 k+\log_2 r)+O(\log k)
       \le(10/64+o(1))kd .
```

Even with $`2^{kd/4}`$ gates the lost-acceptance bound on perfect matchings is $`o(1)`$, since $`1/4+20/64\lt1`$. The added-acceptance bound on the conditioned tests is $`2^{-k^2+O(kd)}=o(H^{-k})`$. This contradicts the probability of a nonempty final family and proves (10).

In particular the factor obstruction on the physical host can also use (10) with $`n=\lfloor P^{1/14}\rfloor`$ and $`H=w`$, giving $`2^{\Omega(P^{1/896}\ell)}`$ gates for a one-sided factor at most $`w/8`$, including exact cuts. This is a lower bound for reporting the indicated quantities, independently of any general signed decision.
