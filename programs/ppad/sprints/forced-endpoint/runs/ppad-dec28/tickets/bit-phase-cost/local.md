# Short lists of wiring phases certify few matching rows

**WIDTH · sharing · candidate.** Take [the one-permutation restriction](matching.md#one-permutation-for-unrestricted-length) on an even number $k$ of rows. On an appropriate positive print, even giving the complete data to the verifier, **any** $q$ wiring phases of **any** accepting path typically certify only $`O(q)`$ occupied rows when $`q\le k^{1-\delta}`$ and $`\delta\gt0`$ is fixed. This is an obstruction to checking separate batches. It applies with arbitrary interleaving, length and reuse. It puts a condition on a hypothetical optimal witness. It leaves open the possibility of certifying rows jointly over a long sequence.

## What the verifier is given

Write $`D_k^*=\bigwedge_i(\neg X_i\lor\neg Y_{\pi(i)})`$ with a single permutation $`\pi`$. Pin the raw polarity for this test as in [the print reduction](matching.md#from-a-matching-to-actual-prints). Consider any acyclic literal program of $S$ vertices correct on every legal permutation and all data, including both output values. No restriction on the path chosen at each positive is imposed. In particular all opposite inputs used below have forced answers.

For a wiring phase between two specific vertices retain its **endpoints**. They determine the predicate on permutations that some passing path using wiring and constants goes between these vertices. The collection of possible predicates, over every input and path, has size at most $`S^2`$. For any selected wiring phases on a passing path let $B$ be the permutations satisfying all their predicates. The actual permutation belongs to $B$. With all data fixed, say this list certifies an occupied row $i$ if $`X_i=1`$ and $`Y_{\sigma(i)}=0`$ for every $`\sigma\in B`$. A local proof may use all information implied by the selected states and the entire sets of wiring paths between them. It may not assume the unobserved phases still pass. Recording all interior literal outcomes would give more information.

The list of **all** wiring phases certifies every occupied row. For otherwise use the offending permutation, reuse the original data paths and concatenate the passing wiring paths between the specified endpoints. That would accept a false input. This reasoning also permits zero-length or constant subpaths along the way.

## A simultaneous estimate

The argument holds for any fixed library of $s$ predicates on permutations, regardless of the cost or manner of computing a predicate. Take $`s=\max(2,S^2)`$ for the application. Draw $`\pi`$ uniformly, and independently choose a uniform set $Z$ of $`k/2`$ columns. Use $Y$ equal to the indicator of its complement and $X$ the indicator of $`\pi^{-1}Z`$. All these inputs are positive. For $`q\ge1`$ put

```math
 h_q=\lceil q\log_2 s+4\log_2 k\rceil,\qquad
 r_q=\left\lceil\frac{h_q}{\log_2(k/(2h_q))}\right\rceil .
 \qquad (1)
```

Use $`r_q`$ only for $`h_q\le k/4`$. With probability at least $`1-2/k^2`$ simultaneously for every such $q$ and every conjunction of $q$ library predicates satisfied by $`\pi`$, fewer than $`r_q`$ occupied rows are certified.

To prove this, fix a conjunction with permutation set $B$. Put $`J_i=\{\sigma(i):\sigma\in B\}`$. Certification of an occupied row entails $`J_i\subseteq Z`$. For every $i$ with $`|J_i|\gt h_q`$ this has probability at most $`2^{-h_q}`$, by drawing the fixed-size set without replacement. We may thus discard probability at most $`k\,2^{-h_q}`$ for this conjunction.

The rows with $`|J_i|\le h_q`$ are fixed by the conjunction alone. If there are at least $`r_q`$ of them, take the first $`r_q`$ in numerical order. To have $`\pi\in B`$ all their images must lie in their respective sets. Expose those images in sequence. As $`r_q\le h_q\le k/4`$ the probability is at most

```math
 \left(\frac{2h_q}{k}\right)^{r_q}\le 2^{-h_q}.
```

The argument also covers an empty $B$, which cannot be satisfied. Union bound over at most $`s^q`$ lists and at most $k$ choices of $q$ gives the stated estimate. There is no union bound over full accepting paths.

## Consequences for every design

Assume $`S\le k^c`$ for fixed $c$. At every sufficiently large even $k$ there is one positive on which all these statements hold for all accepting paths.

* For any fixed $`\delta\gt0`$ and $`1\le q\le k^{1-\delta}`$, any $q$ selected wiring phases certify at most $`C_{c,\delta}q`$ occupied rows. Indeed $`h_q=O_c(q\log k)`$ while the denominator in (1) is at least $`(\delta/2)\log_2 k`$. In particular if every occupied row can be certified by some single phase, then $`\Omega_c(k)`$ wiring phases are necessary. Each phase could process arbitrarily many address bits in isolation.
* More generally if an accepting path with $p$ wiring phases can be covered by a list of groups, each containing at most $`k^{1-\delta}`$ wiring phases, and every occupied row is certified by some group, the sum of the group sizes is $`\Omega_{c,\delta}(k)`$. This counts overlaps with multiplicity. The groups may be arbitrary and data dependent. With $`p=O(k/\log k)`$ this forces mean multiplicity $`\Omega(\log k)`$ over those phases.
* There is even a constant $`\eta\gt0`$ depending on $c$ and the proposed phase coefficient $C$ such that on a path with $`p\le Ck/\log_2 k`$, at least $`k/4`$ occupied rows each **require a span of more than $`\lfloor\eta k/\log_2 k\rfloor`$ consecutive wiring phases** to certify. The span of a list is the length of the shortest interval in the wiring-phase sequence containing it. Thus almost all of the work cannot be certified by independent short time windows, even after supplying the complete data.

For the last claim put $`L=\lfloor\eta k/\log_2 k\rfloor`$. Cover intervals of length at most $L$ by windows consisting of two consecutive blocks of length $L$, starting at block boundaries, truncating the last window as necessary. Every such interval lies in one window. Certification persists under adding phases. There are at most $`p/L+1`$ windows. Put $`C_0=\max(1,2c)`$. For large $k$ the value of $`h_{2L}`$ is at most $`3C_0\eta k`$. Choose $`\eta`$ small enough that this is below $`k/4`$. By (1), the number of occupied rows certified in any of the windows together is at most

```math
 (2C/\eta+1)
 \left(1+\frac{3C_0\eta k}{\log_2(1/(6C_0\eta))}\right).
```

The coefficient of $k$ tends to zero with $`\eta`$. Choose it below $`1/5`$, then take $k$ large enough to bound the display by $`k/4`$. There are $`k/2`$ occupied rows. This proves the claim, and the fraction of exceptional short-span rows can be made arbitrarily small by reducing $`\eta`$.

Via the literal projection in [the matching construction](matching.md#from-a-matching-to-actual-prints), the same obstruction applies to any program on the varying-order prints. One can retain the original wiring phase boundaries after substitution. Any fixed bits in those phases can be assigned to wiring. A list with no nonconstant wiring tests conveys only the always-true predicate along an accepted path. No assumption of a deterministic schedule or a budget on revisits enters the argument.

## Why this does not sum automatically

The union of rows certified by individual predicates can be much smaller than the set certified by their conjunction. For example, take the balanced data with $`X=Z`$ a half-set invariant under some transposition inside it, and $`k\ge4`$. Let $E$ be the set of permutations mapping $X$ onto $Z$. Take two predicates accepting $E$ together with, respectively, all even permutations and all odd permutations. Each one alone permits every image of every row because both parity classes act transitively. Their intersection is exactly $E$. With the data fixed this certifies every occupied row. This example uses a fixed choice of data to design the predicates and gives no common small library for arbitrary data. It shows why a general proof must also price joint deductions.
