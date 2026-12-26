# Weight switches and proofs in the lower branch

Take $`G=[|x|\ge k]`$ with $`1\le k\le n`$. We use [the same normal form](restriction.md). Here we inspect the internal gates of $B$. No constraint is imposed on how often a gate can be used. We only need the value of $B$ to equal $F$ on the low side. The high branch $A$ must agree above the switch and satisfy $`A\le F`$ everywhere.

## Charging a repeated label once

A proof in a positive DAG starts at its output, takes one child at an OR and both at an AND, and ends at true inputs or ones. Count occurrences in the unfolding even when a gate feeds two consumers. The **support** $P$ is the set of distinct input labels at the leaves. The set $R$ of repeated labels consists of those occurring at least twice. For a fixed subset $T$ of inputs, give a proof cost

```math
|T|+\sum_{i\notin T} m_i,\qquad
m_i=\text{number of leaves labelled }i. \qquad (10)
```

Each label inside $T$ is prepaid, regardless of its multiplicity or even its occurrence. The cost dominates $`|P|`$. If the cost is less than $k$, then $`B(P)=1`$ below the switch. Thus $`F(P)=1`$, and every input enabling this proof is true for $F$.

For $`|T|\lt k`$, compute all predicates of a proof with remaining leaf cost (the sum in (10)) at most $j$, for $`0\le j\le k-1-|T|`$. At an input use the bit itself if it fits the budget and zero otherwise. A one costs zero and a zero never passes. At an OR take the OR of the two corresponding predicates. At an AND take the OR over $`0\le i\le j`$ of the two child predicates at budgets $i$ and $`j-i`$ conjoined. This computes precisely the test by induction. Compute each gate and budget pair just once. Two uses of a shared gate may take different proofs. Both are enabled on the same input. This costs $`O((s+1)k^2)`$ binary gates per $T$, even if the unfolded proof is exponentially long.

Take the OR over a family of sets $T$, and also OR with $A$. The resulting circuit $L$ always satisfies $`L\le F`$. It computes $F$ if every low true **minterm** of $F$ has an enabled proof for $B$ passing one budget. Indeed every low true word contains such a minterm. On a low minterm the support of every enabled proof is that entire minterm.

* If each low minterm has a proof repeating at most $r$ distinct labels, use every $T$ of size at most $r$. Taking $`T=R`$ makes (10) equal to $`|P|`$. The gate bound is $`O((s+1)k^2\sum_{j=0}^r\binom n j)`$. This is polynomial for fixed $r$.
* With slack one can allow a growing number of repeated labels. Suppose every low minterm has $`|P|\le k-1-\Delta`$ and a proof with $`|R|\le r\le\Delta/2`$, where $`1\le\Delta\le n`$. A uniform $`\Delta`$-subset $T$ containing $R$ suffices by (10). Its chance of containing $R$ is at least $`(\Delta/(2n))^r`$, by exposing the required labels one at a time. By a union bound over at most $`2^n`$ minterms a single list of $`O(n(2n/\Delta)^r)`$ sets suffices. If $`\Delta=\Omega(n)`$ and $`r=O(\log n)`$ this gives polynomial size, nonuniformly. Random sampling constructs a list with high probability. The bounded-$`r`$ enumeration needs no advice.

The count of repeated labels is a different parameter from maximum multiplicity or from the number of negated variables in a proof. This application of positive minimum-cost evaluation confines the test to one side of a weight cutoff. See [related work](checks.md).

## Lower bound for all cheap rewrites

Use the hard family with majority switch from [the size comparison](price.md), with bit length $`n=4m`$, source cap $`O(K)`$, $`n=K^{o(1)}`$ and $`M(F)\ge K^{2-o(1)}`$. Take the **fixed** set $X$ of minimal true inputs from the dual of (9). Except on a fraction $`K^{-1+o(1)}`$ these inputs are low, since the original high branch is a small positive lower approximation accepting every high true word.

Now allow any positive circuit $`B'`$ of size at most $`K^{1+o(1)}`$ that agrees with $F$ below the switch. Its values everywhere else are unrestricted. Keep the original $A$ and use (10) on $`B'`$. For fixed $`0\lt\delta\lt1`$ take

```math
r=\left\lfloor(1-\delta)\frac{\log K}{\log(n+1)}\right\rfloor.
```

The enumerated lower approximation has size at most $`K^{2-\delta+o(1)}`$. Here the number of subsets is at most $`(n+1)^r`$ by padding sorted lists, and $`k^2=K^{o(1)}`$. Thus by (9), for each such rewrite, all but a $`K^{-\delta+o(1)}`$ fraction of $X$ are low minterms on which **every proof** in $`B'`$ must repeat more than $r$ distinct labels. This is a statement about every inexpensive implementation of the promise on the low side, even those redesigned independently of the old circuit. It uses the same external lower bound as (1). The analogous high-side result follows by duality, with the complemented threshold $`n-k+1`$.

More generally one can trade the size of a collection of lower circuits against their allowed repetition counts. Apply the construction to each and OR the results. If the sum of their simulation costs is at most $`K^{2-\delta+o(1)}`$, the same small fraction bounds the union of their successes. The quantifiers allow the exceptional words to depend on the collection.

## Why even arbitrary nonnegative prices can fail on a supplied DAG

Here is an independent elementary control. A price vector $`w\ge0`$ charges each occurrence of label $i$ by $`w_i`$. To certify a low support by weight alone require

```math
\sum_i m_i w_i\ \lt\ \min_{|S|=k}\sum_{i\in S}w_i. \qquad (11)
```

This includes (10) with weights zero on $T$ and one elsewhere. The vector and test implementation can depend on the supplied circuit. We bound how many such certificates must be provided, irrespective of the encoding or cost of evaluating a test.

Use $`d\ge1`$ independent three-by-three boards of edge bits. Require all $`3d-2`$ additional bits. There are $`n=12d-2`$ inputs and the majority threshold is $`k=6d-1`$. Let $B$ be the AND of the additional bits and the nonempty row and column tests on every board. Use the literal AND of ORs as the supplied DAG. Let $C$ require that two specified rows on the first board admit choices in distinct columns, a positive test given by six conjunctions. Set $`A=G\land B\land C`$.

Below majority every $`B`$-true input consists precisely of the additional bits and one permutation per board. Indeed at least three edges are needed on each board and equality forces a permutation. Such inputs all satisfy $C$. Therefore $`F=B\land C`$ is increasing with a linear-size positive implementation. The switch does affect the supplied branches. For instance let the two specified rows occupy just the first column and the third row occupy the other two columns, with permutations on the remaining boards and all additional bits present. This has weight $k$ and is rejected although $B$ accepts.

Each of the $`6^d`$ permutation words has weight $`k-1`$. At this input every enabled proof in $B$ uses each present edge twice and each additional bit once. Write $P$ for the full support and $E$ for its edges. Testing (11) against $`P\cup\{j\}`$ for any absent edge $j$ shows

```math
\sum_{i\in E}w_i\lt w_j.
```

Thus every present edge has smaller price than every absent edge. A fixed vector can certify only one permutation word. All $`6^d`$ vectors are needed if low acceptance must be justified by some test (11), even with arbitrary sharing of calculations. The zero-one vectors that prepay exactly a single permutation's edges achieve this count. This is a limit of additive certification on the given DAG. The direct rewrite $`B\land C`$ escapes it.
