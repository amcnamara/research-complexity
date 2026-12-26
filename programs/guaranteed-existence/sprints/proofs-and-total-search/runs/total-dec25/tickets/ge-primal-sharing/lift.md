# An exact obstruction even if the final labels vary

Averaging over all balanced trees might appear to remove the path restriction in [equation (19)](tree.md). The following counterexample applies to **any** signed combination of evaluations on the resulting branches, including every choice of the terminal tournament. It also applies to an adaptive choice of paths if all the tested tournaments have the form below.

Fix $`3\le K\le n`$. Consider all tournaments consisting of a transitive prefix, an arbitrary interval of at most $K$ labels and a transitive suffix. Every earlier part beats every later one. Allow every labeling, including empty prefix or suffix. Taking $`K=2M-1`$ covers every single branch at the leaves of every tree used in (19) for $`n\ge K`$.

**Claim.** On this domain there is one rational sum of triangle columns equal to $F$, of degree $n$ and absolute mass at most

```math
\frac{(2^K-2K)2^{K-3}n^K}{K!}. \qquad (20)
```

Every term is spanning with one directed triangle and a tree of outward edges attached at each triangle label, possibly empty. Every vertex has exactly one incoming literal. This makes the sum zero on **all** tournaments having a winner. Adding the $n$ bare stars gives one on the tested domain. Support and mass are polynomial for fixed $K$. For odd $`n\ge2K-1`$ the sum of triangle columns is zero instead of one on every regular tournament.

## First obstruction for a fixed partition

There is a simpler integer control if the terminal label sets are the leaves of one fixed partition. On each leaf take the [Appendix C recurrence](../ge-primal/proof.md) on its own labels. To each term add edges from one of its triangle vertices to every outside label. Sum over leaves. This costs $`\sum_Q(2^{|Q|}-2|Q|)`$ positive units for leaves $Q$ of size at least three. The full degree is $n$.

When a leaf forms the arbitrary interval and everything else is transitive around it, no other leaf has a triangle. With empty prefix the added comparisons all hold, giving the original leaf identity. With nonempty prefix the added comparisons fail, as required. The sum misses a unique leading triangle split across different leaves above a transitive remainder. Thus a single tree with bounded leaves can be matched on **all** its terminal evaluators by a linear-size list of integer terms, even though (18) is sharp under its path restriction.

## Lifting through deletion of a loser

For the stronger claim, describe a term by a fixed oriented graph on $t$ marked vertices, $`3\le t\le K`$, of the form above with one distinguished triangle vertex $c$. For a descriptor $P$, define $`[P]_n`$ by summing over **all injections** of its marked vertices into the $n$ labels. Each occurrence fixes all its marked edges and additionally requires $c$ to beat every unmarked label. It uses $`t+(n-t)=n`$ literals. Do not divide by the number of injections. Extend the brackets linearly.

Let $D$ on descriptors sum the results of deleting one marked leaf, meaning a vertex with no outgoing edges, together with its unique incoming edge. All choices count, even if several give the same shape. Never delete a triangle vertex. In particular $`D^{K-2}=0`$. When a specified label is set last, losing all comparisons, the resulting function on the other labels satisfies

```math
[P]_n\big|_{\rm last}=[(I+D)P]_{n-1}\quad(n\gt K). \qquad (21)
```

If the last label is unmarked, its required incoming comparison holds and the remaining injection is unrestricted. Otherwise only a marked leaf can map to it. Each injection of the reduced descriptor extends uniquely by putting that leaf last. This proves (21) at the level of literal lists, with all multiplicities.

Let $Z$ be the list from Appendix C on $K$ abstract vertices, marking one triangle vertex per term as $c$, with each occurrence weighted $`1/K!`$. The recurrence has $`2^K-2K`$ triangle terms. The triangle base and each outward attachment give exactly the required graph type. All injections at size $K$ are permutations, so $`[Z]_K=F`$ by summing the symmetrized identity. Define

```math
Z_n=(I+D)^{-(n-K)}Z
=\sum_{j=0}^{K-3}(-1)^j\binom{n-K+j-1}j D^j Z. \qquad (22)
```

The term for $`j=0`$ has multiplier one, including when $`n=K`$. This finite inverse follows from Pascal's identity and nilpotence, since multiplying by $`I+D`$ reduces $n$ by one for $`n\gt K`$. By (21) the sum $`[Z_n]_n`$ therefore reduces to the corresponding sum on one fewer label after setting any vertex last.

If the prefix is nonempty the winner rules out every occurrence. Otherwise the last $`n-K`$ labels can be removed successively as losers. This preserves $F$ and gives exactly the base identity at $K$. In contrast, every occurrence requires its center to have at most $`K-2`$ losses, since it beats all unmarked labels and at least one other marked label. On the cyclic regular tournament of odd size $n$, where each vertex beats the next $`(n-1)/2`$ labels cyclically, all vertices lose $`(n-1)/2\ge K-1`$ times. This proves the claimed failure outside the domain.

## Costs and consequence

Each step of $D$ removes one of at most the remaining nontriangle vertices. Thus there are at most $`(K-3)_j`$ ordered choices of $j$ deletions per base term, using falling factorials, and each remaining descriptor has $`(n)_{K-j}`$ injections. The sign alternates with $j$. Taking absolute values before merging gives

```math
\begin{aligned}
\lVert[Z_n]_n\rVert_1
&\le\frac{2^K-2K}{K!}
 \sum_{j=0}^{K-3}\binom{n-K+j-1}j(K-3)_j(n)_{K-j}\\[0pt]
&\le\frac{2^K-2K}{K!} n^K
 \sum_{j=0}^{K-3}\binom{K-3}j .
\end{aligned}
```

This is (20). The first inequality bounds the cost of a concrete list, with absolute mass after merging no larger. The second uses $`\binom{n-K+j-1}j\le n^j/j!`$. Coefficients have denominator dividing $`K!`$, so support is at most $`K!`$ times (20), and one may list a merged numerator and denominator with $`O(K\log n)`$ bits. Clearing denominators certifies the scaled target $`K!F`$ on this domain. No unscaled integer bound for arbitrary partitions follows from division.

Any linear test supported on these tournaments with value one on $F$ must consequently have absolute value at least the reciprocal of (20) on some individual triangle column from this list. For $`K=o(\log n)`$ this already rules out a positive constant times squared logarithm in the exponent of a mass bound obtained just by uniform column estimates on this domain. For fixed $K$ it rules out any superpolynomial bound there. Testing arbitrary label choices around a single bounded interval cannot distinguish this list from a global solution. A new test must either see a richer tournament or use further restrictions on the allowed list.

[Exact checks](lift.py) build the descriptors from the pinned implementation at `6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe`. They verify (22) under multiplication by $`I+D`$, verify deletion on the actual merged lists, check every top tournament up to $`K=5`$ with a fixed transitive tail by symmetry, and check the regular obstruction in range. At $`K=5`$ and $`n=8`$ the support is 17,136 and the mass scaled by $`5!`$ is 120,960.
