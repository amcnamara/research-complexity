# Exact projections can hide a partition into narrow clusters

Write $`m=\lceil(\log_2 n)^3\rceil`$, $`k=\lceil m/\log_2 m\rceil`$. All statements below are for sufficiently large $n$ and use binary logarithms. These examples work for **every** such alphabet, including when no useful divisor is available.

## Two support scales

There exist two kinds of **sets** of Alice rows in $`[m]^n`$.

| Projection law through order $k$ under a uniform row | Bits of row index up to rounding |
|---|---:|
| Exactly uniform with multiplicities | $`\Theta(k\log n)`$ |
| Every pattern on $j$ positions has mass $`(1\pm o(1))m^{-j}`$ | $`m+o(m)`$ |

Each size is optimal in the displayed sense. Each set partitions into $`2^{o(m)}`$ comparable clusters. On the first $`h=\lceil m\log m\rceil`$ coordinates **each cluster uses only** $`O(m/\log m)`$ **addresses per coordinate**. Every cluster separately preserves a lower bound of $`2^{\Omega(m)}`$ physical vertices for every Boolean CNF clause search of subcube width at least $`\gamma n`$ for fixed $`\gamma\gt0`$, even after any eighth of its rows are deleted. Bob has all $nm$ bits, every false clause occurrence is allowed, and the rectangle graph can overlap, enlarge and merge. This is an existence assertion. The partition shows why a particular proof strategy fails even on a hard example.

**Lower bounds on support.** For exact uniformity this is the Rao dimension argument. Choose an orthonormal basis of functions on one letter for the uniform measure starting with the constant one. Products using at most $`\lfloor k/2\rfloor`$ nonconstant factors are orthonormal on the row set, since their pairwise products read at most $k$ positions. Therefore

```math
|A|\ge \sum_{i=0}^{\lfloor k/2\rfloor}\binom ni(m-1)^i,\qquad
\log|A|\ge (1/2-o(1))k\log n.
```

Even just an upper bound $`C m^{-k}`$ for a constant $C$ forces $`|A|\ge m^k/C`$ by taking a supported pattern. Thus the logarithmic cost in the exact case is asymptotically larger than $m$.

## Make the restricted coordinates

An orthogonal array here is a set of words whose uniform law has the indicated exact projections. [Kuperberg, Lovett and Peled, v3, Theorem 1.1](https://arxiv.org/pdf/1302.4295v3#page=4) gives strength $k$ on length $l$ and alphabet $q$ with at most $`(cql/k)^{ck}`$ words, for a universal $c$ and $`1\le k\le l`$. The theorem supplies sets. Its dependence on $l/k$ is useful below.

Set $`a=\lceil\log m\rceil`$, $`b=\lfloor m/a\rfloor`$ and $`r=m-ab`$. Partition the alphabet into $a$ blocks of size $b$ and one leftover part of size $r$. Take a strength $k$ array $`\mathcal C\subseteq[a]^h`$. It satisfies

```math
\log|\mathcal C|=O(k\log(ah/k))=O(k\log\log m)=o(m).
```

For each $`c\in\mathcal C`$ and $`u\in[m]^h`$ make a prefix $`f(c,u)`$. At position $i$, keep a leftover symbol of $u$ as it is. Otherwise take the symbol at the **same within-block offset** in block $`c_i`$. Thus for fixed $c$ the support on each of these coordinates has size at most $`b+r=O(m/\log m)`$.

For independent uniform $c,u$ each pattern on up to $k$ positions is uniform. At one position any leftover symbol has probability $`1/m`$. Any other output requires its block with probability $`1/a`$ and its offset with probability $`a/m`$. The required block labels are independent on every named subset through order $k$. The pairs $`(c,u)`$ can give repeated prefixes. The remaining coordinates implement exactly those multiplicities without repeating rows.

## Supply exact continuations

Write $`N=n-h`$. First recall the robust sample from [the sparse transfer](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/transfer.md) and [its erasure estimate](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/result.md) for $N$ variables with the same $m$ addresses. At capacity $`s=2^m`$ put

```math
B=s(Nm+5+2m),\qquad L=64(B+1).
```

For $L$ independent uniform suffixes, with probability at least $`1-2^{B-L/8}`$, every sublist retaining at least three quarters has the transfer property. Indeed none of the at most $`2^B`$ maximal row predicates of density at most one half contains that many list entries. Any small graph therefore extends to more than half the product. Covering the product by $`1+\lceil N\log m\rceil`$ translates then gives the full graph with that multiplicative loss on the node count plus one. Every translate of the list inherits the property by permuting the full tables.

For width $`\Omega(n)`$ on the $N$ remaining variables the full lower bound $`2^{\Omega(m)}`$ follows from [the full-product estimate](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md) since $`\log N=o(m)`$ and $`m=o(N)`$. The translate loss is $`2^{o(m)}`$. This application does not require the alphabet to equal the cubic logarithm of the shortened length exactly.

Take a strength $k$ array $`P\subseteq[m]^N`$ with $`\log|P|=O(k\log n)`$. In the group of coordinatewise shifts modulo $m$, add $P$ to each of the $L$ random suffixes. With probability tending to one these translates are disjoint, since the collision probability is at most $`L^2|P|^2/m^N`$. Fix disjoint translates and the sample property together. Their union $W$ is an exact strength $k$ array. Partitioning instead by the added element of $P$ expresses $W$ as disjoint translates of the robust sample. On retaining seven eighths of $W$, one of these lists retains at least seven eighths.

Choose pairwise disjoint translates $`W_{c,u}`$ of $W$ for all prefix labels. This is possible greedily, as each previous translate forbids at most $`|W|^2`$ shifts and $`|\mathcal C|m^h|W|^2\lt m^N`$. Indeed $`h\log m=o(k\log n)`$ and $`k\log n=o(N)`$. Use

```math
A=\bigcup_{c\in\mathcal C}\ \bigcup_{u\in[m]^h}\{f(c,u)\}\times W_{c,u}.
```

The clusters indexed by $c$ are disjoint and equal in size. The uniform law first picks uniform $`(c,u)`$ and then an independent uniform index in that suffix array. Conditional on **each** prefix label the suffix positions through order $k$ are uniform. This proves the joint assertion including mixed projections. The cardinality is $`|\mathcal C|m^h|W|`$, giving the claimed logarithmic cost. The sets are public and nonuniform. An explicit row list costs at most $`|A|n\lceil\log m\rceil`$ bits.

## Transfer all clause answers

For a CNF of width $w$ there is a setting of the first $h$ variables leaving width at least $`w-h`$. Otherwise query those variables in order and attach the corresponding restricted subcube derivations with those values fixed. Their maximum width would be below $w$. In the restricted formulas keep occurrence labels on surviving clauses. Every falsified original occurrence under the chosen setting corresponds to a surviving falsified restricted occurrence.

After erasures in a cluster choose one prefix label retaining at least seven eighths of its suffix array. Fix this Alice prefix. On Bob's side set the first $h$ whole tables to the chosen Boolean values. On the remaining coordinates use all tables. Pull back every rectangle by these separate maps. The root, all binary covers, all sharing and every possible answer are preserved at no cost. Since $`w-h=\Omega(n)`$, the suffix conclusion applies. This also proves the lower bound after erasures in the full union by averaging over clusters.

## Reach the smaller support with approximate projections

Independently for each $`c\in\mathcal C`$ draw $`L'=n^3m^k`$ new rows using independent uniform $u$ and independent uniform suffixes in the full suffix cube. Use one such list per cluster. Repeated suffixes anywhere have probability at most $`(|\mathcal C|L')^2/m^N=o(1)`$. For any named $j$-position pattern with $`j\le k`$, the mean count summed over all lists is $`|\mathcal C|L'm^{-j}\ge n^3`$, by the exact prefix calculation. The trials are independent, possibly with different means. A multiplicative Chernoff bound with relative error $`n^{-1/2}`$ fails with probability at most $`2\exp(-n^2/3)`$ per pattern, enough for all $`(1+m)^n`$ tests. The robust sample property on the suffixes holds simultaneously for all lists, since $`L'\ge L`$ eventually and $`|\mathcal C|2^{B-L'/8}=o(1)`$.

Here the prefixes within the retained list need not agree. The same restriction works by mapping each distinct suffix to its own full row and setting the first $h$ Bob tables constant. The separate maps preserve every rectangle. This gives all claims at $`\log(|\mathcal C|L')=m+o(m)`$. It sharpens the simultaneous projection order of the earlier chosen sample to the exact ceiling in this question.

## What the partition rules out

At the root split by cluster using fewer than $`|\mathcal C|`$ binary internal nodes. Such a prefix is allowed in the graph model. Each cluster has ambient row density $`2^{-o(m)}`$. Even if the entire allowed row loss $`2^{-\Omega(m)}`$ per vertex were available, it could not remove a cluster. After remembering $`O(m)`$ coordinates there remains at least one of the first $h$ positions. On each such position **every** supported row law in the cluster has an atom of size at least $`1/(b+r)`$. It cannot have spread parameter $`\Omega(m)`$ even at order one there. The columns fixing every accessible cell at one such coordinate to zero have density at least $`2^{-(b+r)}=2^{-o(m)}`$. They defeat even a singleton range request after the memory was chosen.

Thus cleanup requiring uniform large spread on every residual side outside $`O(m)`$ fixed coordinates fails throughout this partition. The partition by itself supplies no cheap graph. The suffix argument proves hardness on each piece.
