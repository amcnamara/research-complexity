# Many neighbors must each support large shattering

**HOST · family · candidate necessary condition.** Keep the [exact seed, prices and promises](exterior.md#model). Fix $`0\lt\xi\lt 1/2`$. At every prescribed weight and all sufficiently large lengths, a polynomial cover needs a term with the following property, even granting free arbitrary pair relations. Form a directed graph by putting

```math
 i\to j\quad\Longleftrightarrow\quad
 \mathrm{VC}(\text{rows on }i\text{ against words on }j)
       \ \ge m^{1/2-\xi}.
 \qquad (1)
```

Here the entry says that all the clauses on this one pair pass. The two orientations measure different dimensions. $G$ is the number of regions, $`G=\Theta(\lambda^5)`$, with maximum size $b$ and $`Gb=O(m)`$.

* Even after deleting a sufficiently small constant fraction of the positions in whole regions and a sufficiently small constant times $G$ further arcs, the graph has a strongly connected component occupying $`\Omega(m)`$ positions.
* In **every** vertex order, regions occupying $`\Omega(m)`$ positions each have $`\Omega(\lambda)`$ distinct **later** neighbors in this graph in the outgoing direction. In particular there are $`\Omega(G\lambda)`$ ordered pairs meeting (1). Repeated low-outdegree deletion must leave an induced subgraph on $`\Omega(G)`$ regions with minimum outdegree $`\Omega(\lambda)`$.

All constants can depend on $`\xi`$ and the fixed model constants. Thus a sparse set of pairs with very complicated predicates surrounded by a complete graph of simpler ones need not suffice. For example, the conclusion excludes any such cover if in each term the high-dimension graph can be ordered with $`o(\lambda)`$ later outgoing neighbors per vertex. The bound on $G$ is essential to the rate proved here.

## Which entries need to be hard?

Use the [exterior draw](exterior.md#winner-and-reserve) with its mask bias changed to $`\theta=\lambda^{-3}`$. Write $`\mathcal C`$ for **any** class of winners of mass at least $`n^{-A}`$ under this law conditioned on success, with its own prescribed partition. Use the rows and columns occurring in this class. For a pair take its projection from the class, so that the two words must occur together.

Either some required loser fits **all** the pair projections of $`\mathcal C`$, or the graph (1) on just these projections satisfies both conclusions. This loser may change several regions together. It never requires more than one losing word. There is a different [single-region alternative](shattering.md) with bound $`\Omega(k)`$ on the tagged dimension aggregating all neighbors under a different law.

In a correct cover take as $`\mathcal C`$ any dense subclass accepted by a single term. Such a term exists by averaging, using even just the bound on the number of terms. For each ordered pair use **any** table between its projection and the predicate that every clause of the term on this pair passes. One may minimize dimension separately on each ordered pair. Any single word from the regional domains fitting one such orientation for each pair would pass every unary and pair clause. Thus even this graph of minimum dimensions satisfies both conclusions. The full tables of the term satisfy them by restriction of rows and columns.

## The draw and a cut

Use the independent polynomial image $S$, padding $C$, background $B$ off $C$ of bias $`\beta=(p-k)/(m-k)`$ and independent mask $M$ of the modified bias. Take $`P=B\cup C\cup M`$, then $`K\subseteq S\setminus P`$ minimal making $`P\cup K`$ true, and a witness $`W\subseteq P\cup K`$ by fixed rules of $`P,S`$. Require a valid image, pool distance greater than $`k/16`$ from every witness, $`|B|=p-k`$ and $`W\cap P\subseteq B`$. As in [the original draw](exterior.md#winner-and-reserve), write $`C'`$ for the first $`k-|K|`$ points of the ordered padding and $`X=B\cup C'\cup K`$. The success probability is at least $`2^{-o(L)}`$. Indeed, after paying at most $`m+1`$ at the mode of the background size, $P$ is uniform given its size and typically has size at most $`p+2m\theta`$. Conditional on this pool and $S$, the uniform background inside it contains the at most $k$ specified points at cost $`\exp(O(k\theta+ k^2/m))=2^{o(L)}`$. The distance and validity estimates are unchanged. The key interpolation estimate $`\Pr[T\subseteq S]\le(k/m)^{|T|}`$ for $`|T|\le c`$ always precedes conditioning.

Put $`\tau=1/256`$, $`\gamma=\xi/2`$, and choose $`\eta\in(0,1/128)`$ so small that

```math
 k(H_2(\eta)+6\eta)\le\gamma\tau c\lambda/8 .
 \qquad (2)
```

We prove that unless there is a loser as above, some $`X\in\mathcal C`$ with its draw satisfies the following **simultaneously**. Take arbitrary disjoint unions $`U,E`$ of regions such that

```math
 \tau c\le t=|K\cap U|\le2\tau c,\qquad
 |W\cap U|\le a,\qquad
 |K\cap(U\cup E)|\le\eta k ,
 \qquad (3)
```

where $`a=\lceil2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ is the permitted deficit. Then there is an arc of (1) from $U$ to the complement of $`U\cup E`$. The bound on $E$ here is on its **planted part**, with no size condition. The exponent in (2) will pay for mixing it into the observed background.

Except with probability $`2^{-\omega(L)}`$ we may assume every such $U$ has $`d=|U|\ge m/\lambda^2`$. Indeed the probability for a smaller union to contain $`j=\lceil\tau c\rceil`$ image points is at most $`(\mathrm e k/(\lambda^2 j))^j`$. Similarly each individual region has fewer than $`\tau c`$ image points, since $`b=o(m/\lambda^2)`$. There are only $`2^{O(G)}`$ unions. For the larger $U$ write

```math
 T=K\cap U,\quad D=((P\setminus C)\cap U)\cup T,\quad
 h=|D|,\quad s=|B\cap U|+t .
```

With the same error allowance $`h=\Theta(d)`$ and $`1-s/h=\Theta(\theta)`$ simultaneously. Conditional on $C$, the fresh positions in the mask outside $`C\cup B`$ are independent indicators of probability $`(1-\beta)\theta`$ off $C$. Use binomial concentration for them and for $B$ and note $`d\theta\gg k`$.

## Simultaneous resampling

Fix $`U,E`$ and suppose that every crossing pair from $U$ to the complement of $`U\cup E`$ falls below (1). Call these the remaining pairs. Use the reference distribution $`\sigma`$ uniform on $s$-subsets of $D$, adjoining the fixed $`C'\cap U`$. For the moment hold $`S,P,C`$ and the background outside $U$ fixed. Conditional also on $`|B|=p-k`$, the inside word has exactly this distribution conditioned on containing $T$, before requiring $`W\cap P\subseteq B`$. Indeed the conditional background is uniform on the prescribed number of positions of $`(P\setminus C)\cap U`$. The comparison factor is

```math
 \sigma[T\subseteq x]^{-1}=
 \prod_{j=0}^{t-1}\frac{h-j}{s-j}
 \le \exp(O(t\theta))=2^{o(L)}.
 \qquad (4)
```

The condition on $W$ is dropped for the upper bounds on failure probabilities. The choice of $`K,W`$ uses only $`P,S`$, as required for this step.

Take $`e=2^{-(3A+5)L}`$. For each remaining ordered pair $`i,j`$ use [the random label and decoder](shattering.md#short-labels-under-a-given-inside-distribution) for its table with error $e$ on the marginal of $`\sigma`$ on $i$, for **each fixed** column on $j$. Include regional domain bits and use the zero extension outside those domains. The whole vector costs at most

```math
 O_A\big(G^2 L(1+m^{1/2-\xi})+G\big)=o(m^{1-\gamma})
```

bits. Add one bit requiring every unary domain in $U$, every internal pair projection, and every projection from $U$ to $E$ with the **actual** word on $E$. This last bit can be arbitrarily expensive to compute. The map, including this bit, can be sampled in advance for each $`C,|K|,D,s,X\cap E`$. It sees neither the split of $D$ nor the other exterior values. All tables of the class itself are fixed in advance.

Resample the entire inside independently under $`\sigma`$ conditional on its full label. Under $`\sigma`$ this gives two inside words with the same marginal for each fixed map. For a remaining pair with its fixed outside column, the answers on the two words disagree with probability at most $2e$ averaged over maps. Either the first prediction or the second one must be wrong since the two predictions agree. Refining the label by the single extra bit preserves this argument, even if it makes an individual label very rare. Summing over pairs and using (4) gives error at most $`2^{o(L)} 2G^2 e`$ for a change in any remaining answer, including the cost of returning to the actual inside law.

For $`X\in\mathcal C`$, a resample preserving all remaining answers and missing one point of $T$ suffices. Its weight is unchanged and its support stays in $`P\cup K`$. It is false by minimality and misses at most $a$ points of $W$. Every unchanged pair was already present, the one bit treats all internal and exposed pairs, and all remaining answers still pass. For projection tables this gives one loser fitting all the projections. For the intermediate tables in a sound term this gives the forbidden acceptance. Thus in the absence of the indicated loser, except for probability at most $2m$ times the error above, the resample contains **all** of $T$ with probability greater than $`1-1/(2m)`$. This last deduction uses Markov on the conditional disagreement probability at the actual word and map.

## The label cannot nearly force the planted positions

Let $`r=\lceil m^{1-\gamma}\rceil`$. There are at most $`2^r`$ labels. Under $`\sigma`$ the total probability of labels of mass below $`2^{-2r}`$ is at most $`2^{-r}`$. For each other label $z$, let $`F_z`$ be the points of $D$ whose individual inclusion probabilities conditional on this label exceed $`1-1/(2m)`$. All of $`F_z`$ are then present with probability at least $`1/2`$ conditional on the label. Hence

```math
 2^{-2r-1}\le \sigma[F_z\subseteq x]
 \le (s/h)^{|F_z|},\qquad |F_z|\le O(r/\theta).
 \qquad (5)
```

In particular high probability of keeping all of $T$ requires $`T\subseteq F_z`$ for such a label. We bound this event without paying separately for each label.

Fix $C$, guess $`|K|,s`$ and charge (4). The observed background on $`E\setminus C`$ is $`Y=(B\cap E)\cup(K\cap E)`$. Use as reference independent Bernoulli laws for $D$ on $`U\setminus C`$ with bias $`\beta+(1-\beta)\theta`$ and for $Y$ on $`E\setminus C`$ with bias $`\beta`$. For fixed $S$ and fixed observed $`D,Y`$, the original records were obtained by removing $`K\cap(U\cup E)`$ from these two sets. The original sets $`((P\setminus C)\cap U,B\cap E)`$ have exactly the independent reference laws before these additions. For each possible removal the mass is at most the reference mass times $63$ per removed position. All removals are subsets of $S$ of size at most $`\eta k`$. Their combined factor is at most

```math
 \sum_{j\le\eta k}\binom kj63^j
 \le 2^{k(H_2(\eta)+6\eta)} .
 \qquad (6)
```

To detail the order of the comparison, first condition as for (4), bounding the probability of the required size by one. For each light label or label with $`T\subseteq F_z`$, use (4) times its reference probability $`\sigma(z)`$. This leaves no inside background word to charge. Drop other requirements on the unseen parts of $`P,B,M`$. In the retained-label test relax $`T\subseteq F_z`$ to $`|S\cap F_z|\ge\lceil\tau c\rceil`$ **before** summing the possible removals. Now $`F_z`$ and $`\sigma(z)`$ are functions only of the observed records, numerical guesses and map coins. In particular $`X\cap E=Y\cup(C'\cap E)`$ is fixed. Thus after (6) we can average over the unconditioned image, without making an independence assertion about the original split.

For $`j=\lceil\tau c\rceil`$ the interpolation bound gives

```math
 \Pr[|S\cap F_z|\ge j]
 \le\left(\frac{\mathrm e k\, O(r/\theta)}{m j}\right)^j
 \le 2^{-(\gamma-o(1))\tau c\lambda}.
 \qquad (7)
```

Sum this with weights $`\sigma(z)`$, add $`2^{-r}`$ for light labels and average over the reference records. Equations (2), (4) and (6) leave $`2^{-\Omega(k)}`$ even allowing polynomially many numerical guesses in $m$. The separate disagreement error, the exceptional probabilities, and the $`3^G`$ choices of cuts together cost $`o(n^{-A})`$ even after conditioning on success. The no-loser hypothesis and (3) do not depend on the random maps. Therefore some draw in the class satisfies the asserted cut property simultaneously.

## From cuts to many hard pairs

Use [the small-set estimate](exterior.md#components-after-deletion) to impose, for some fixed $`\delta\gt0`$, fewer than $`\eta k/8`$ image points in **every** union of size at most $`2\delta m`$. This costs $`2^{-\Omega(c)}`$ in error by counting $c$-sets, which fits the preceding margin. Let $`F\ge1`$ satisfy $`Gb\le Fm`$. Call a region good if

```math
 |W\cap H_i|\le (16/\eta)|K\cap H_i|.
```

All other regions together contain at most $`\eta k/16`$ pivots. A collection of good regions with at least $`\tau c`$ pivots contains a subcollection with between $`\tau c`$ and $`2\tau c`$, by stopping at the first crossing. Such a subcollection $U$ has $`|W\cap U|\le 32\tau c/\eta\le a`$ eventually since $`a/c\to\infty`$.

**Strong connectivity.** Delete regions of total size at most $`\delta m`$ and up to $`\delta G/F`$ arcs. The deleted regions together with all heads of the removed arcs occupy at most $`2\delta m`$ positions. If every remaining strongly connected component had size at most $`\delta m`$, process them in reverse topological order, sinks first. Stop with the first prefix containing $`\tau c`$ good pivots or more. There are enough since $`|K|\gt k/16`$. The prefix contains at most $`\tau c+\eta k/16+\eta k/8`$ pivots in total, using the small-set estimate for the last component. Take $U$ from the good regions of this prefix as above. Put in $E$ the rest of the prefix, the deleted regions and any removed arc heads outside $U$. Then (3) holds, but no arc from $U$ leads outside $`U\cup E`$, a contradiction.

**Many later neighbors.** Take any order. Stop a prefix when it contains at least $`\eta k/4`$ good pivots. It has at most $`\eta k/4+\tau c+\eta k/16`$ pivots in all. If the good regions in this prefix with fewer than $`\alpha\lambda`$ later outgoing neighbors contained at least $`\eta k/8`$ pivots, sort just these regions by decreasing pivot count. We reach $`\tau c`$ pivots using at most

```math
 \left\lceil\frac{8\tau c G}{\eta k}\right\rceil
 \le C_0 G/\lambda
```

regions by averaging, for some fixed $`C_0`$. Stop there at the first crossing to get $U$. Cover the rest of the original prefix by $E$ and add to it all targets outside the prefix of arcs from $U$. Those extra targets occupy at most $`C_0 G\alpha b\le\delta m`$ positions if $`\alpha`$ is sufficiently small. Again (3) holds with no remaining outgoing arc. Thus regions with at least $`\alpha\lambda`$ later outgoing neighbors carry at least $`\eta k/8`$ good pivots. By the small-set estimate these regions occupy more than $`2\delta m`$ positions. This proves the order assertion. For the minimum outdegree consequence, peel vertices with fewer than $`\alpha\lambda`$ outgoing neighbors in the current graph. Append all survivors to the removal order arbitrarily and apply the assertion.

This proof combines the small-exterior calculation with distributional labels. Bounding just the number of arrows on satisfied clauses would not control (1). Conversely (1) measures a table of possibilities across words, with no assertion that a designated clause is pivotal on the original word. Even a single disjointness relation on a string of length $`m^{1/2-\xi}`$ rounded up has this VC dimension and uses only one negative literal pair per bit. The [cyclic control](cycles.md#which-projections-are-enforced) realizes many such pairs simultaneously on a different relation.

## Verification

[Expansion.lean](Expansion.lean) verifies the finite union bound for nearly forced positions, the half-mass deduction in (5) and the cut contradiction for the prefix with its additional targets. The three axiom reports at trust zero use at most `propext` and `Quot.sound`. [The finite check](expansion.py) compares 2,640 refinements with 15,933 cells, 4,160 exposure preimages and 375,000 vertex orders on 3,125 digraphs. The distributional, asymptotic, dimension and graph estimates remain hand arguments. No independent verdict or priority claim.
