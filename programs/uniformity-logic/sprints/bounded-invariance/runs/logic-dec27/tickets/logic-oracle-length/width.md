# A sharp condition on the output widths

The strengthening to [unary prefix simulation](summaries.md#two-unary-simulations) has an exact boundary. Let $`1\le w(k)\le k+1`$ be any total computable integer function. Write $`r(k)=(k+1)^2`$ and
```math
W(m)=\sum_{0\le k\lt m}w(k).
```
The following are equivalent.

1. $`\liminf_{m\to\infty} W(m)/m^2=0`$.
2. There is a recursive oracle with the [two lower bounds](length.md#statement) which also gives the following simulation. For **every** fixed deterministic space $`2^{O(r(k))}`$ transducer on $`1^k`$ returning a finite binary string, its output truncated after $w(k)$ bits can be computed in deterministic time $`2^{O(r(k))}`$ on $`1^k`$. All computations use that oracle and pay for the queries.

The [construction](length.md) proves sufficiency. Here is the converse at any oracle $A$, even without recursiveness. If the lower limit is positive, prefix simulation implies **both** full linear-width simulation at the quadratic exponent and unary Boolean simulation at the linear exponent. Either implication contradicts the corresponding lower bound.

## Obtaining the widths

The prefix guarantee itself makes $w(k)$ available in time $`2^{O(r(k))}`$ with $A$. Apply it to the fixed machine writing $k+1$ ones, then take the length of the result. Fix the resulting algorithm once. This is why the statement uses truncated results. If $w$ is already computable in deterministic $A$-space $`2^{O(r(k))}`$, a guarantee for complete results fitting the width suffices too. A space machine can then truncate its own output before applying that guarantee.

## Sending a list over an interval of lengths

Fix $`\delta\gt0`$ and $`m_0`$ with $`W(m)\ge\delta m^2`$ for all $`m\ge m_0`$. For any desired constant $B$ choose $s\ge1$ with $`C=2^s`$ satisfying $`\delta C^2\ge B+1`$. Since $`W(m)\le m^2`$, at every sufficiently large power of two $m$ we have
```math
\sum_{k=m}^{Cm-1} w(k)=W(Cm)-W(m)\ge Bm^2.
```

Suppose a list $`Z_m`$ of at most $`Bm^2`$ bits is computable in deterministic $A$-space $`2^{O(m^2)}`$ from $`1^m`$. For each residue $`i=0,\ldots,s-1`$ build one transducer. On input $`1^k`$ it finds the power $`m=2^z`$ with $`z\equiv i\pmod s`$ and $`m\le k\lt Cm`$, if any. For fixed $i$ these intervals are disjoint. Handle any initial gap by returning zeros. The machine computes $`Z_m`$, extends it by zeros and outputs the $w(k)$ bits starting at the zero-based offset
```math
\sum_{t=m}^{k-1}w(t).
```
The width computations through $k$ and the list computation take space $`2^{O(r(k))}`$, including all tapes. A finite number of exceptional small intervals can be handled separately. No transducer or exponent is chosen afresh with $m$.

Apply the prefix guarantee to these $s$ fixed machines. Given $m$, take the matching residue, run the resulting algorithm for each $`k\in[m,Cm)`$ and concatenate. This recovers the list up to its known length in time $`2^{O(m^2)}`$, since $C$ is constant. There is no assumption that the widths are monotone, or that any one position is wide.

## Two choices of list

* For any fixed deterministic $A$-space $`2^{O(r(h))}`$ unary transducer returning $`O(h+1)`$ bits, take the results for $`m\le h\lt 2m`$ with fixed slot sizes and an end marker, using two bits per symbol if necessary. The list has length at most $`Bm^2`$ for a constant $B$ and fits the required space. For a requested $h\ge1$ take the power of two $`m\le h\lt 2m`$ and recover its slot. This gives quadratic-exponent time. In particular the first word of any $`\mathrm{NE}^A`$ language with an absence flag fits. Enumerate all words in lexicographic order and all clocked branches on each word using only $`2^{O(h+1)}`$ space.
* For any unary deterministic $A$-space $`2^{O(h+1)}`$ Boolean computation take the $`3m^2`$ results on $`m^2\le h\lt 4m^2`$. The list again fits $`2^{O(m^2)}`$ space. Now $`2^{O(m^2)}`$ time for the recovered list is linear-exponent time in $h$. This covers every unary $`\mathrm{NE}^A`$ language by space simulation.

Each list is formed by sequential space computations with tape reuse. Its recovery uses only ordinary deterministic calls to the fixed simulated programs. Finitely many exceptions including $h=0$ can be hardwired.

The lower limit in the statement matters. For example, take $`m_j=2^{2^j}`$, use $`w(k)=k+1`$ on $`[m_j,2m_j)`$ for all $j$, and one elsewhere. The ratio stays bounded away from zero at $`2m_j`$, while at $`m_{j+1}=m_j^2`$ it tends to zero. Indeed the extras up to that point fit under the full-width sum through $`2m_j`$, plus the width-one background. The construction therefore still works with arbitrarily long intervals of full prefix output.
