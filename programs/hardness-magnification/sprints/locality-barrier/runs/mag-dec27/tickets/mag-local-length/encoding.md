# One coordinate per collision flag

Use the [same parameters](result.md). Write $g$ for the number of groups. The construction needs separate resources for [computing the flags](gates.md) and writing the table.

## Fixed parity observations suffice for the upper bound

For $`2b\le d\le m/w^5`$, partition the slots into $`g=\lceil m/k\rceil`$ groups of size at most $`k=\lfloor d/(2b)\rfloor`$. Give each group a flag for a repetition within it. Give each unordered pair of different groups one flag indicating that their sets of values intersect. Each flag depends on at most $`2bk\le d`$ **fixed input bits**, which are allowed parities. For $`b\le d\lt2b`$, use one equality flag per unordered pair of slots, reading their $b$ coordinate differences.

In both cases all flags vanish exactly on $D$ and
```math
L\ =\ O\left(\frac{m^2b^2}{d^2}\right).
```
The first construction has $`L=g+\binom g2`$. For example, $`k=2^{\lfloor w/2\rfloor}`$ gives $`g=2^{\lceil w/2\rceil}`$, $`L=\Theta(m)`$ and depth $`2bk=O(w\sqrt m)`$. The free decoder just tests for zero. Both flags within a group and flags across groups are evaluated as specified even on lists with many repetitions.

## Projection to one exact decision table

The following observation concerns a nonempty set $Y$ of accepted strings of length $M$. There exist $`y\in Y`$ and a set $S$ of at most $`\lfloor\log_2|Y|\rfloor`$ coordinates on which $y$ is unique in $Y$. Indeed, while multiple strings survive, choose a coordinate taking both values and retain its smaller nonempty side. Record that coordinate. The surviving singleton is identified by the recorded positions. This is the [standard halving bound for a minimum teaching set](https://proceedings.mlr.press/v291/compton25a.html).

Whenever $`M\ge L+\lfloor\log_2|Y|\rfloor`$, embed the $L$ flags in distinct coordinates outside $S$. Start at $y$ and flip each assigned coordinate exactly when its flag is set. Membership in $Y$ is equivalent to all flags vanishing. The forward implication uses uniqueness on $S$ even when many flags change together. This is a projection using constants, flags and complements of flags. In particular it preserves per-bit query depth and the number of distinct nonaffine functions up to complement. The [Lean proof](Isolate.lean) treats isolation and the projection given the placement.

Apply this to $`M=2^n`$ and $Y$ the truth tables on $n$ variables computable by at most $`n^2`$ binary De Morgan gates with negations counted. This set contains the zero table. Listing a circuit in topological order with two source indices and a gate type for each gate plus an output index gives
```math
\log_2|Y|=O\big((n^2+1)\log_2(n+2)\big).
```
Choose $M$ as the next power of two at least $`L+w^4`$. Then $`n=O(w)`$ and $`\log_2|Y|\le w^4`$ for sufficiently large $w$. Throughout our depth range $L$ dominates $`w^4`$, so $`M=O(L)`$. At the displayed square-root grouping scale $`M=\Theta(m)`$. The chosen $y$, fixed positions, placement and signs are **nonuniform**. Once chosen, the extra gates are at most $L$ negations and constant cost for constants, with unrestricted fan-out. No decision circuit for the target is used in this map.

Conversely, any exact polynomial-length many-one map sending distinct lists to yes and other lists to no at this threshold has $`n=O(w)`$ and meets the same image bound eventually. Thus the [lower bounds](result.md) apply to the table map, including its repeated coordinates and arbitrary circuit sharing. The argument does not cover reversing the two answers, or maps with a preprocessing oracle.

## Why choosing the accepted table matters

For comparison impose the extra condition that every distinct list maps to the **zero** table. Then every rejected table must have weight $`\Omega(n\log n)`$. To see this, split the input variables into chunks of $`\lfloor\log_2 n\rfloor`$ bits, allowing a shorter last chunk. Build all minterms in each chunk by extending prefixes, for $`O(n^2/\log n)`$ gates in total. Each support point then takes $`O(n/\log n)`$ gates to assemble. OR together the resulting indicators. For a sufficiently small absolute $`c\gt0`$, weight at most $`cn\log n`$ therefore costs at most $`n^2`$ gates for all large $n$.

This multiplies the output **length** bound in [the planting proof](result.md) by $`\Omega(n\log n)`$, since each clean singleton collision must deviate on that many positions. Sum over all positions with multiplicity. For fixed observations the deterministic cover bound gains the same factor. Repeated copies cannot be charged this way for a gate lower bound.

At $`L=\Theta(m)`$ this copying overhead is attainable in order. Let $`t=\lceil Cw\log_2 w\rceil`$ for a sufficiently large constant $C$. Take $M$ the next power of two at least $2tL$ so $`n=w+O(\log w)`$. Give each flag a disjoint set of $t$ coordinates via a uniformly random permutation. Fill these positions with that flag and the rest with zeros. For any $j$ active flags their union is uniform of size $tj$. The probability that some nonempty flag pattern gives a yes table is at most
```math
\sum_{j=1}^L \binom Lj \frac{|Y|}{\binom M{tj}}
\ \le\ |Y|\sum_{j=1}^L
 \left(\frac{eL}{j}\right)^j
 \left(\frac{j}{2L}\right)^{tj}.
```
Use $`\log_2(eL/j)\le2\log_2(2L/j)`$ and $`j\log_2(2L/j)\ge\log_2(2L)`$ by concavity and the endpoints. The bound is at most $`L|Y|(2L)^{-(t-2)}\lt1`$ for large $w$ by the circuit count. Fix a successful permutation nonuniformly. This comparison uses the extra zero-image condition only. The main projection has no such requirement.
