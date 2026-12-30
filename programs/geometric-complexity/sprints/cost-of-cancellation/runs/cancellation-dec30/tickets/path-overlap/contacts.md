# Short paths suffice at many actual correlation prices

The [two-price bound](paths.md) forces separate earlier gates if many independent ties coincide. Here are two limitations, both using the same $`n=2m\ge6`$ labels, dimension $`D=m(2m+1)`$ and $`N=m(m+1)`$.

1. A **fixed matching star** has exactly the target support and all winning words locally at the two nearly transverse prefix faces and a two-clique conflict. All $`N-1`$ prefix pivots coincide, and the $`m^2`$ obligatory earlier switches for the two prefixes can have just one edge to the shared chain.
2. With signed affine preprocessing, **one scalar graph** of $`O(D\log D)`$ physical binary maxima agrees on full-dimensional neighborhoods of **every balanced split**, with $`2^{\Theta(D\log\log n)}`$ order tuples per split, and every balanced two-clique conflict. Exactly the same chain of $`N-1`$ essential original maxima survives at every prefix center and inside the longer conflict chain. Only the final value is requested. The preprocessing has no supplied split, order or case bit.

The second graph is required to agree only on the stated tests. No convexity elsewhere is used. The clique case of the [conflict face](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` has all internal pairs forbidden on both sides. It retains the empty word, every singleton and every mixed pair. The hard internal graph from the row lower bound is outside these controls.

## 1. Two orientations with sharp upstream cost

At a word $v$ the edge price is the linear form $`w\cdot p(v)`$ in its singles and internal pairs. Use one edge per distinct listed word on a star with its center required to be matched. Its support is a maximum over this list. Both the geometry and the graph are fixed in advance.

First take only the two lists of $N$ prefix winners from [the corrected orders](paths.md#two-almost-transverse-prefix-faces). Exactly the $m$ diagonal pairs are common. A common word would have to contain just one label of each kind, forcing the first position in both orders. Thus the union has $`2N-m=D`$ vertices. Its affine dimension is $`D-1`$ by (2) there, since the faces intersect. It is a simplex.

Use the common diagonal pairs as the first $m$ slots. Pair up the remaining $`m^2`$ words of either list bijectively, one from each, and take their binary maximum in each slot. At each center the corresponding word wins its slot strictly. Fold the $N$ slot values by a left-associated maximum, starting with one diagonal. All $`N-1`$ comparisons in this chain tie at both centers. The earlier $`m^2`$ comparisons have opposite strict choices. The direct slot inputs skip all preceding chain gates. Each earlier maximum feeds its own chain comparison by **one edge**.

Each chain comparison is necessary. The score difference rows against the first slot are independent by affine independence, and removing either branch would lose a possible unique winner. Thus there are exactly $`N-1`$ pivot marks at both centers and every mark is shared. The $`D-1`$ maxima are globally optimal for this simplex by the rank argument at the zero price. The polygon depth lower bound in [chain.md](chain.md) is a separate test. Here balancing is possible.

### Keep the conflict and many more orders

In each orientation allow independent swaps of adjacent disjoint pairs in the tail of each order, starting from increasing tails. This includes the correction in the second orientation. There are $`2^{1+m\lfloor(m-1)/2\rfloor}`$ prefix tests. At a fixed row and length there are at most two possible words, since only the pair cut in half by the prefix matters. Keep both as alternatives in that slot.

Pair the slot of length $s$ in the first orientation with length $`\tau(s)`$ in the other for the same row, where $`\tau`$ exchanges zero and two and fixes all other lengths. Length one is still the common diagonal. The $`2m`$ slots of lengths zero and two now have one singleton each. Put one distinct off-diagonal mixed pair in each of the $`m^2-2m`$ slots of lengths at least three. The remaining $m$ off-diagonal pairs and the empty word occupy $`m+1`$ new slots appended at the end. Within each slot group the words by orientation first, then compare the two groups, then any additional mixed pair.

At a tested prefix exactly one candidate per original slot wins and the appended slots lose. At the conflict exactly one candidate per slot wins, including all appended slots. These claims follow directly from the complete winner descriptions, including the empty prefix. Ties among losers within a slot disappear on fixing its strictly better branch. In the resulting directional graph the first $`N-1`$ maximum IDs still coincide at all these centers. The full conflict has $`(m+1)^2-1`$ pivots by independence of its winning words in single and pair coordinates. For the projection keeping only mixed products, put the mixed-pair slots first within the original list, then the $`2m`$ singleton slots. The first singleton introduces the zero vector and later zero copies can be pruned. This retains $`m^2-m`$ common initial pivots and another $m$ projected conflict pivots.

The total number of listed words is

```math
D+2m\lfloor(m-1)/2\rfloor +m(m-1)+1 .
```

The star needs one weight nonnegativity inequality per word and a free sum equation. Its scalar implementation uses one fewer maximum than the number of words and $`O(D^2)`$ wires even with dense individual scores. The output is a support on every price. For each tested center it agrees with the true target on the open unit ball in the sum norm. An unlisted word loses by at least one at the center, and the difference of two binary coordinate vectors has infinity norm at most one. All winners and ties are preserved throughout that ball. This upper bound applies also to any generic prices exposing the same faces within those balls. Outside the tests, pricing every single positively and no pairs exposes the all-ones word, absent from these lists.

## 2. All balanced splits on one signed graph

Fix $`2\le b\le m`$. For each balanced selector set list the payload labels in increasing order, partitioned into consecutive blocks of $b$ with a possible shorter last block. For each selector independently permute the labels within each block. We claim the following simultaneous test bound.

```math
\begin{aligned}
k_{\mathrm{prefix}}
  &=\binom{2m}{m}\left((b!)^{\lfloor m/b\rfloor}(m\bmod b)!\right)^m,\\[0pt]
G &\le O\big(D(\log n+b)\big).
\end{aligned}
```

Every price within sum norm $`1/64`$ of one of these prefixes or of **any** balanced two-clique conflict has the correct scalar answer, using all the original coordinates. All choices entering the winning star are preserved, hence the local face as well. The construction also works on positive scalings of the neighborhoods. Taking $`b=\lceil\log_2 n\rceil`$ gives the first-page statement by the elementary factorial bounds. Taking $`b=m`$ permits every independent order at a larger $`O(n^3)`$ cost. The proof uses only routing of the specified competing linear forms and a required-center matching star.

### Strict choices of role

Use the same $`P=m^2+1`$ as in [the two-price proof](paths.md). Write

```math
s=\frac{\sum w_i}{m(P+1)},\quad
t=\frac{-m^4 s-\sum_e w_e}{m(m-1)},\quad z=s+t .
```

The prefix pair sum is $`-m^4`$. Thus $`(s,t)`$ equals $`(1,0)`$ or $`(0,1)`$ at the respective centers. With $`\delta=\lVert w-w^0\rVert_1\lt1/64`$ the changes in $s,t$ are bounded by $`\delta/(m(P+1))`$ and $`(m+1)\delta/(m(m-1))`$ respectively. In particular $`|z-1|\lt\delta`$ for positive $\delta$, and $`|s-t|\gt1/2`$.

Use a distinguished raw label $0$. Define the control for label $i$ by

```math
d_i=8(w_i-(P+1)s/2)+
\begin{cases}
t & i=0,\\[0pt]
-w_{\{0,i\}}-t/2 & i\ne0.
\end{cases}
```

At a prefix the single-price term of magnitude $`4(P-1)`$ dominates every pair correction, selecting exactly the selectors by positive sign. At a conflict the positives are the part containing zero. Either side can serve as selectors for that price. These controls change by at most $`12\delta`$ from margins at least $`1/2`$. Hence $`|d_i|\gt1/4`$.

To transmit $v$ only when $d$ is positive use the signed affine difference

```math
T(d,v)=[v+Md]_+-[Md]_+,\qquad M=(16n)^4 .
```

Both maxima are strict whenever $`|v|\lt M|d|`$. The result is then exactly $v$ or zero, including the derivative of $v$ on a neighborhood. All controls used below have absolute value above $`1/4`$. The values transmitted are zero, $z$, raw prices or word scores and increments involving at most $D$ prices of magnitude at most $`2P+1`$. Since $`D(2P+1)\lt M/4`$, these satisfy the strict inequality. No discontinuous switching operation is assumed.

### Reorder the entire input

Form a symmetric $`n\times n`$ price matrix with singles on the diagonal and pairs off it. Stably place positives first, negatives second, in both rows and columns. Here is an explicit bound for routing one list of $n$ vectors of length $n$. Do this separately for each sign and concatenate.

1. The chosen items have indicator $`T(\pm d_i,z)`$ equal to $z$, all others zero. Sum preceding indicators by affine prefix sums. This gives the scaled zero-based rank $R$ of each chosen item. Generate rank indicators for $`0\le j\lt m`$ by
```math
T(R-(j-1/2)z,z)-T(R-(j+1/2)z,z).
```
   Attach them to the item, masking the whole vector by the role control. Unchosen items are all zero. Pad to a power of two with all-zero items.
2. In each aligned block of length $L$ store chosen items in slots equal to their global rank modulo $L$. This is possible because their ranks in a block are consecutive. For $`L=1`$ it already holds. To merge two children, output slot $j$ has only two possible suppliers, the slots $`j\bmod(L/2)`$ of the children. In either candidate sum its rank indicators congruent to $j$ modulo $L$ and subtract $`z/2`$. Send its vector by $T$ with this control and add the two transmitted vectors. At most one is present and it is exactly the desired item.
3. At the root keep the first $m$ slots. Each level used $`O(n^2)`$ maxima, with the rank indicators counted as payload. Even the sums of rank indicators fit this wire count. Apply once to rows and again to columns with the same original role controls.

This costs $`O(D\log n)`$ maxima and wires. All comparisons are strict. In particular the entire operation locally equals a single permutation of raw coordinates. Following it by the fixed star in section 1 already covers all balanced splits with diagonal-first independent tail swaps and every balanced two-clique conflict.

### More orders on the same chain

After reordering, call the canonical selectors $`y_i`$ and payload labels $`x_j`$. Use $`\eta=T(t-s,z)`$, zero near prefixes and $z$ near conflicts. In each row compare the keys $`K_{ij}=w_{y_i x_j}-2j\eta`$ within each block. Near a prefix these are strictly descending in the prescribed order, since distinct central prices differ by at least two. Near a conflict they impose a strict fallback order. These tests never choose between competing target winners.

For selector $i$ and label $j$ in block $B$ define the increment

```math
L_{ij}=w_{x_j}+w_{y_i x_j}
 +\sum_{h\text{ in earlier blocks}}w_{x_hx_j}
 +\sum_{h\in B,\ h\ne j}T(K_{ih}-K_{ij},w_{x_hx_j}) .
```

At a prefix this is exactly the change in word score when $j$ enters. Each pair price is used at its later endpoint. Share the earlier-block sums over all selectors. Compute the scaled rank within $B$ as $`z+\sum_{h\in B,\ h\ne j}T(K_{ih}-K_{ij},z)`$. Use the same two-threshold difference as in step 1 with this rank, transmitting $`L_{ij}`$ in place of the final $z$ at each possible position. Exactly one increment is transmitted to each position. The total is $`O(m^2 b)`$ maxima and wires. Cumulative sums starting from $`w_{y_i}`$ give $N$ slot scores, one for every prefix including length zero.

In the first $N$ slots use $`T(s-t,\cdot)`$ to pass these scores when near a prefix and add $`T(t-s,\cdot)`$ applied to the following fixed alternative scores. The alternatives, in this order, are all $`m^2`$ mixed two-letter words and all $m$ selector singletons. Append all $m$ payload singleton scores and zero without switches. At a prefix these last slots lose strictly. At a conflict this is the full list of winners. Use a single left-associated maximum in this order for the star. All the words outside the appropriate central list lose at the center by at least one, so as before none can win in the specified ball.

Every comparison before the star is strict at the centers. All $`N-1`$ initial chain IDs are necessary at every prefix, and the entire chain is necessary at every conflict, on full ambient directions. Each is a pivot by the independence argument of section 1. On mixed directions alone the first $`m^2`$ comparisons suffice at a conflict after pruning duplicates of zero. Those IDs are also within the full prefix chain. If the *prefix* projection forgets selector singles as well, its empty prefixes all become the same zero vector. In the row-major prefix list at most $`m-1`$ of these first $`m^2`$ comparisons are lost to repeated empty prefixes. The nonempty projected prefixes remain independent by successive differences in each mixed row.

### Scope and cost

The depth in maxima is $`O(D+\log n)`$ including the chain, or $`O(\log n)`$ with a balanced final maximum. Affine sums are free in this depth. The same order $`O(D(\log n+b))`$ bounds physical maxima, bounded-fan-in affine gates and wires. A deterministic polynomial-time generator uses $`O(\log n)`$ bits per index or coefficient, with no price-dependent advice. The lists are tested on the original all-real score coordinates. This second graph is signed, with no global lift claimed. The signals $s,t,z$ always read the original prices.

**An exact failure elsewhere.** Give pair $`\{1,2\}`$ price $1$ and pair $`\{3,4\}`$ price $-1$, with every other price zero. The target is $1$. In this graph all $s,t,z,d_i$ are zero. Transmission at zero control is positive part, so the two role lists agree. All rank indicators vanish, every merge adds both nonnegative child vectors into both positions, and after both passes every matrix entry equals the sum of the original positive entries, namely two by symmetry. Every rank threshold difference in the increment step vanishes. The prefix slots therefore carry two. At the final case switch both positive parts survive, adding six from a mixed word, and the graph returns **eight**.

For a depth-only charge on these tests, the same physical chain can realize the full local rank on all of them. For any charging rule sound for graphs required to be correct just on the tested neighborhoods, the entire graph already caps the lower bound at $`O(D\log D)`$ for logarithmic block size. To improve on this, one must exploit additional prices, restrictions on the scalar outside these neighborhoods, or more costly simultaneous changes. The full hard conflict, arbitrary independent orders at the smaller budget and the identity on all prices remain open.

[Replays, sources and formal boundary](sources.md)
