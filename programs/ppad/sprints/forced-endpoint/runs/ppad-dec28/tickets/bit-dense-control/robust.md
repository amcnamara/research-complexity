# When constant error is allowed on a face

The [exact controls](families.md) admit a very accurate constant prediction under fair data. Here there is a different answer for **approximate** width. Keep the [same locality, prints and measure](density.md). In this file only, all free positions must be **truth entries**. Either or both maps may have free entries. The wiring may vary between faces. On each face require the entire Boolean cube to be promised.

Call a face robust if every real function within root mean square error $1/3$ of its answer under the uniform law on its $r$ free entries has tree width at least $`2^{r/960}-1`$ in those coordinates. The width uses exact matrix ranks of the approximating function. Let $U$ be the fraction of promised prints in the union of all such faces at dimension $r$, and $T$ the minimum fraction of promised prints hitting them all.

Take growing multiples $r$ of 24 up to $m/100$. Then

| Data count | Both $T$ and $U$ |
|---|---|
| $`r=o(m/\log m)`$ | $`2^{-\gamma m+o(m)}`$ |
| $`r=\Omega(m/\log m)`$ | $`2^{-\gamma m-\Theta(r\log m)+o(m)}`$ |

For $U$ the same rates hold separately within each colour. In particular, for linear $r$ these faces occupy just $`2^{-\Theta(m\log m)}`$, versus $`2^{-\Theta(m)}`$ for exact width. The upper bound is structural. The lower bound uses one polynomial-size uniform family on a disjoint union. No claim here applies to arbitrary changes of basis, sign-only tests or a measure on semantic maps.

## Two possible ways to return a bit

For each coordinate $i$ write $`A_i,B_i`$ for the sets of names in $`S_i,P_i`$, respectively. Count a row $i$ in $F$ if

```math
i\in B_i \quad\text{or}\quad \exists j\in B_i,\ i\in A_j.
```

Immaterial names count too. If $i$ is outside this set, fixing a word $u$ gives a strong constraint. Put $v=S(u)$. The bit $`v_i`$ is a single table entry. In contrast, $`P_i(S(v))`$ is independent of **the whole table** of $`S_i`$. Indeed it looks at $`S_j(v)`$ for $`j\in B_i`$, none of which is row $i$. Each address there uses $`v_k=S_k(u)`$ only for $`k\ne i`$. If $`v_i`$ is free, the two values of this entry cannot both allow the second mutual step out of $v$ with everything else fixed. [Feedback.lean](Feedback.lean) proves this implication.

**Partition lemma.** On every such promised truth-entry face, there exists a Boolean table with mean square error below $1/9$ and rank at most $`2^{8F+341}`$ on **every** cut.

We exhibit a partition into subcubes. Its existence involves no cost constraint on computing the partition. An exposed entry is just a further pin, so the remaining entries are independent fair bits on each cell. First split on all free successor entries in rows counted by $F$, at most $8F$ bits. Each cell starts at the source. Maintain a vertex $u$ known to be on the source path throughout that cell. Consecutive steps fixed across the cell can be skipped without extra pins. Their number is finite since the source has no incoming edge and every vertex has at most one predecessor.

* If $v=S(u)$ is fixed on the cell, the test $P(v)=u$ is a conjunction of literals or constants. A known failure makes $u$ the sink. If the whole step is fixed and mutual, move to $v$. Otherwise split on one undetermined literal. Half the cell immediately has sink $u$. Keep the other half for further splits at $u$.
* Otherwise choose a free entry $`v_i`$, necessarily outside the counted rows. Expose the value of $`P_i(S(v))`$ by pinning at most nine entries for the needed $`v_k`$, then at most three for $`S_j(v)`$, then one predecessor entry. These at most thirteen pins avoid $`v_i`$. Split on that entry too. On the half with equality keep $u$ for further splits. On the other half $v$ cannot continue. Thus the sink is either $u$ or $v$, according as $P(v)=u$ fails or holds. A failure at the source is ruled out by promise.

At most half the mass continues at each split of these two kinds. Stop after six such rounds, assigning arbitrary answers on the still undecided cells of total mass at most $`2^{-6}`$. This count excludes cells already reduced to the final choice between $u$ and $v$.

For that choice, $P(v)=u$ is a CNF of width at most **four**, even with variable predecessor entries. For each row and each possible address, reaching that address implies that the corresponding entry equals the required bit. Its antecedent fixes at most three bits of $v$ and hence at most three truth entries. On an unresolved cell choose a nonconstant clause, discarding tautologies. Pin its remaining variables. At least $1/16$ of the cell now fails. After 64 such rounds at most $`(15/16)^{64}`$ of the entering mass is unresolved. These final choices are on disjoint cells. One more pin suffices for the colour of $v$.

The total error is at most $`2^{-6}+(15/16)^{64}\lt1/9`$. The depth is at most $`8F+6\cdot14+64\cdot4+1`$. Add the indicators of the leaves labelled one, each a product of literals of rank at most one at every cut. This proves the lemma. In particular robust faces need $`F\ge l=\lfloor r/16000\rfloor`$ for sufficiently large $r$, by comparing the exponents. This argument permits arbitrarily long stretches of fixed edges. It supplies no uniform running time for finding those stretches.

## Price the wiring even after conditioning on two edges

Every robust face contains a continuing print because the first truth bit would otherwise be exact. Count source-valid continuing prints having at least $l$ counted rows. Pick $l$ of them, indexed by $J$. As in [the omitted-equation bound](families.md#the-upper-bounds-already-allow-overlap), drop both sets of edge equations on $J$ except $P(0)=0$. We can charge the following **additional** factor before summing over witnesses.

Fix every successor row, and let $`d_i`$ count successor rows naming $i$. On $J$ the predecessor rows have no constraints apart from their zero output at zero and the required return wiring. That zero leaves the names unbiased. Row $i$ needs to name something in a set of size at most $`1+d_i`$. The probability of all the required hits, conditional on these zeros, is at most

```math
\prod_{i\in J}\frac{3(1+d_i)}{m}
\le \left(\frac{12}{l}\right)^l ,
```

by independence and $`\sum_i d_i\le3m`$. This is uniform in the fixed successor list, so we may average it even in the relaxed edge count. By the same sum over projected word pairs and types, the number of source-valid continuing prints with this much return wiring is at most

```math
A_m(m+1)^3 4^{-m}{m\choose l}(96/l)^l.
```

A print belongs to at most $`{16m\choose r}`$ truth-entry faces of the specified dimension, since each of $2m$ rows has eight slots. Multiply the last display by this binomial and $`2^r`$ to bound the entire union. Dividing by either [promised denominator](density.md) gives

```math
\log_2 U \le -\gamma m -l\log_2 l + O(r\log_2(m/r)+\log m)+o(m).
```

The same upper bound applies to $T$ because deleting the union suffices. At $`r=\Omega(m/\log m)`$ one has $`\log(m/r)=O(\log\log m)`$, giving a strictly positive additional cost of order $`r\log m`$ in the exponent. Below that scale use the [general sublinear upper bound](families.md).

## A matching order of loss from a product

Use the [promoted path](../bit-optional-statistic/maps.md#making-the-excursion-mandatory) and [its graph inner product](../bit-optional-statistic/barrier.md#one-input-cube-against-every-tree) at `6a20926a8440bfc40285a8d1322b3b36aa9b92a5`. Fix a simple graph on $r$ sites of degree at most 40 joining every two disjoint quarter sets. Existence also follows from [the layout count](families.md#a-disjoint-family). Take one input per site, one product per edge and a binary XOR reduction. This needs $`g\le41r`$ gates, hence $q=2g+4$ path coordinates. The answer on the sole path is the graph inner product, with one raw truth entry per free bit. Put these $q$ coordinates first so that the colour is unchanged.

For clarity, at a balanced tree cut the binary cross adjacency has rank $`s\ge r/480`$. At least $r/12$ rows meet the other side and a basis of columns covers at most $40s$ nonzero rows. Up to row and column signs, the sign of the answer is the matrix of a bilinear character of rank $s$ over the binary field. Its $`2^s`$ distinct rows are orthogonal with equal multiplicity. Thus squared operator norm is $`2^{r-s}`$ while squared Frobenius norm is $`2^r`$. An approximation to the bit of rank $R$ gives one of rank at most $R+1$ to the sign. Projection onto its column space can capture at most $`(R+1)2^{r-s}`$ squared norm, and mean square bit error $1/9$ requires capturing at least $`(5/9)2^r`$. Hence $`R+1\ge(5/9)2^{r/480}`$, enough for robustness. Both colours have mass greater than $1/9$ on each such face, since either constant otherwise works.

Independently take $n=m-h-q$ background coordinates, where $h$ is the [guard allowance](density.md#preserving-the-exponent-under-the-full-promise). For large $m$, $n\ge m/10$. Require $S(0)=P(0)=0$ on this background alone, a fraction $`4^{-n}`$ of its syntax. The one-tail guard argument works with $t=0$ here. The conditioned successor law is invariant under all input permutations and fixed tails at each weight still have expected count at most one. Thus at least half the backgrounds admit extensions whose only mutual edge is a loop at zero. Use one per such print.

Take the coordinatewise product of path and extended background, renaming wires in the full width. Mutuality holds exactly when it holds in both projections. The product therefore contains precisely the path edges with blank background and no other edges. The predecessor fixes zero and the source is valid. The extended background can be recovered from the fixed rows of each print. Different backgrounds give disjoint faces. Their number is at least

```math
\tfrac12 A_n4^{-n}\ \ge\ A_m 4^{-m}2^{-O((r+h)\log m)} .
```

Indeed $`\log_2(A_m/A_n)=O((r+h)\log m)`$ on this range. Charging even the entire fixed path and the guards loses at most this much. Each face needs its own hit, yielding the two lower rates after division by the promised count since $`h\log m=o(m)`$. Both colours give the same bounds for the union.

A single uniform circuit family suffices on this packing **and** on the exact packing. Unroll at most $m$ mutual steps from zero, retaining the current word on a failed mutuality test. The two path lengths are bounded by $g+3$ and two, respectively. The [printed evaluation cost](families.md#a-disjoint-family) gives $`O(m^3)`$ gates and polynomial-time generation at fixed length. This requires no graph advice. Only the indicated controls carry this correctness guarantee.

A set containing one point per packed face breaks completeness. On each face with at most $1/9$ of its data deleted, however, any Boolean completion still correct on the rest has mean square error at most $1/9$ relative to the original answer. The same width lower bound follows. This last argument requires a bounded completion on the holes. Arbitrarily large real entries there are outside its scope.
