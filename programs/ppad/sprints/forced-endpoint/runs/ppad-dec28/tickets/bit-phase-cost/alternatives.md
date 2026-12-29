# Many distinct switch lists on the same data

**WIDTH · sharing · candidate.** The [swap estimate](swaps.md) leaves open whether two or a few different lists of wiring endpoints, chosen with full knowledge of the permutation, might suffice. Here is a stronger obstruction. For every fixed bound on the number of alternatives, the necessary phase count is $`k^{2-o(1)}`$, even on permutations arbitrarily close to the identity in the sense below. The packet-pair scan gives $`O(k^2/\log^2 k)`$ phases with one list per datum. With the proposed $`O(k/\log k)`$ phases, **some single datum requires $`\Omega(\log k)`$ distinct lists to cover its positive wirings**. A list counts only the vertex pairs delimiting the wiring phases. Nondeterminism inside the phases is free for this count.

The following proof works with a polynomial library of completely arbitrary predicates on permutations. It allows every intersection of at most $p$ predicates, with arbitrary sharing. The number of alternatives is measured **after** optimizing over which intersections to use. No rule for selecting an alternative has to be specified. The result does not bound how many alternatives a polynomial program can have.

## Restricted prints and the bound

Use the [literal projection](matching.md#from-a-matching-to-actual-prints) with a single permutation and pin the colours as there. Fix $`1\le d,T\le\log_2 k`$ integral, $`u=\lfloor k/d\rfloor`$, $`m=\binom{u}{2}`$. In each of $d$ disjoint fixed groups of $u$ rows, allow exactly one transposition, independently. Other rows stay fixed. The domain is a product of $d$ sets of $m$ pairs each. Take a uniform half-set $X$ and $`Y=\overline X`$. A tuple of pairs is positive just when every pair is **internal**, meaning that its two endpoints have equal membership bits. Call such a tuple internal too. All other tuples are negative, including those with just one crossing pair. No mixed inputs are needed.

Let $`s\ge2`$ bound the number of available predicates, polynomial in $k$, fixed in advance. Suppose that for this datum the positives are exactly the union of at most $T$ intersections, each of at most $`p\ge1`$ predicates. The choice of intersections may depend on the entire datum. A successful path in a branching program gives such an intersection using [wiring-only reachability](local.md#what-the-verifier-is-given) for each endpoint pair. For fixed data any permutation satisfying that intersection must still be accepted. We permit unrestricted length inside a wiring phase even if the original successful path had a separate length bound.

For fixed parameters, with probability tending to one over $X$, any such cover satisfies

```math
 (m/4)^d\ \le\ \big(C p\, 4^d (\log_2 k)^9\big)^{d+T-1},
 \qquad (1)
```

where $C$ depends only on the polynomial exponent for $s$. In particular take $`d=\lfloor\sqrt{\log_2 k}\rfloor`$ and any fixed $T$ to get $`p\ge k^{2-o(1)}`$. Or take $`d=\lfloor(\log_2 k)/16\rfloor`$ and $`T=\lfloor d/2\rfloor`$ for large $k$. This forces $`p\ge k^{29/24-o(1)}`$ since $`d/(d+T-1)\ge 2/3`$ and $`4^d\le k^{1/8}`$. Even at $`O(k)`$ phases this number of alternatives cannot suffice. These draws and the uniform-permutation draw in [the per-row bound](cost.md) are separate.

## Fixed families of tuples

Start with the whole product. Intersect with the failure sets of any list of up to $T$ library predicates. Also fix any subset of coordinates to specified pairs. Ignore the fixed coordinates when counting dimensions, leaving $r$ free coordinates. These operations give the families $A$ used below. At most $`(m+1)^d (2s)^{T+1}`$ choices suffice, independently of $X$. A fixed coordinate matters in the induction only when the pair assigned to it is internal.

An atom here specifies **one** of the free coordinates and **one** pair in that coordinate. Given a scale $`Q\ge 1`$, repeatedly remove all tuples of the current family on an atom containing more than a $`1/Q`$ fraction of it. Break ties in a fixed order. At most

```math
 H(Q)=\lceil Q(1+d\ln m)\rceil
```

atoms are removed since the initial size is at most $`m^d`$ and each step reduces the remaining size by a factor at most $`\exp(-1/Q)`$. On the remaining family $D$, each atom contains at most $`|D|/Q`$ tuples. All these choices are independent of $X$.

Take the following two scales.

```math
 \begin{aligned}
 W &=(m+1)^{2d}(2s)^{T+1}, &
 L &=\left\lceil40\cdot 2^d\log_2(16W k^4)\right\rceil,\\[0pt]
 R &=8d(L+1)^2, &
 R' &=16 p H(R).
 \end{aligned}
```

For every original family $A$ use the procedure separately with $`Q=R`$ and $`Q=R'`$. With probability tending to one **every** resulting nonempty $D$ with $`r\ge1`$ has at least $`2^{-r}|D|/4`$ tuples internal on its free coordinates, and at least $`|D|/8`$ failing this condition.

To prove this, form disjoint batches of $L$ tuples of $D$, so that within each batch the edges in each coordinate form a forest of $L$ distinct edges. Greedily continue making batches until they cover at least half of $D$. Indeed $`|D|\ge Q\ge R`$ since an atom through any tuple has size at least one. With fewer than $L$ edges already in a coordinate's forest, at most $`(L+1)^2`$ pairs have endpoints already connected. This follows by summing the numbers of pairs in nontrivial components of a forest with fewer than $L$ edges. Exclude these pairs, including repeated edges. Across all coordinates the excluded atoms contain at most $`d(L+1)^2|D|/R\le|D|/8`$ tuples. When starting a batch fewer than half of all tuples have been used, and the new batch consumes at most $`L\le |D|/8`$ more. There is always a choice. Fix these batches before drawing $X$.

First give all rows independent fair bits. Within a batch, every equal-colour indicator on every forest edge is independent, by [rooting the forests](swaps.md#proof) and using disjoint vertex groups. The $L$ indicators that a tuple is internal on its free coordinates are therefore independent, with mean $`2^{-r}`$. By the multiplicative binomial tail bound the probability of either internal or external count falling below half its mean is at most $`2\exp(-L2^{-d}/8)`$. There are at most $`2W`$ batches across all families and both scales. Union bound and multiply by at most $`k+1`$ to condition on a balanced half-set. This gives failure probability tending to zero even with growing $`d,T`$ in the stated ranges. Within the batches covering half of each family, at least a $`2^{-r}/2`$ fraction are internal and at least a quarter external. This proves the simultaneous assertion.

## Induction on the alternatives and the coordinates

Fix a draw with this assertion. Call a family eligible with $t$ alternatives when its fixed coordinates are internal and, on that family, at most $t$ intersections of at most $p$ predicates each accept precisely the internal tuples. The number of failure sets used in defining the family must be at most $`T-t`$. For $`0\le t\le T`$ and $`0\le r\le d`$, let $`I_t(r)`$ be the maximum number of internal tuples in any such family of dimension $r$, taking zero for an empty collection. Then $`I_0(r)=0`$ and $`I_t(0)\le1`$.

Suppose $`r,t\ge1`$ and take an eligible family $A$ with a nonempty cover. Each predicate of the first intersection defines a subfamily of $A$ where it fails. In that subfamily the other $`t-1`$ alternatives cover every internal tuple and reject every external tuple. This uses just one further failure set. Remove heavy atoms at scale $R$ from this subfamily. Its remainder has at most $`4\cdot 2^r I_{t-1}(r)`$ tuples by the internal fraction bound.

Every external tuple of $A$ fails some predicate of the first intersection. Hence **all external tuples** lie on at most $`p H(R)`$ atoms or in an exceptional set of size at most $`4p\,2^r I_{t-1}(r)`$. These atoms may depend arbitrarily on the choice of cover.

Now use the precomputed removal at scale $`R'`$ on $A$ itself. The remainder $D$ has at least $`|D|/8`$ external tuples if nonempty. The selected $`p H(R)`$ atoms can cover at most $`|D|/16`$ of them, by the choice of $`R'`$. Thus $`|D|\le64p\,2^r I_{t-1}(r)`$. Each of the at most $`H(R')`$ removed atoms, applied to the **original** family $A$, either fixes a crossing edge and gives no internal tuples or gives an eligible family in dimension $`r-1`$ with the same alternatives. Overcounting intersections is harmless. This yields

```math
 I_t(r)\le H(R') I_t(r-1)+64p\,2^r I_{t-1}(r).
 \qquad (2)
```

Put $`K=\max(H(R'),64p\,2^d)`$. The boundary cases and (2) give $`I_t(r)\le (2K)^{r+t-1}`$ for $`t\ge1`$. There are at least $`m/4`$ internal edges in every group for $`u\ge4`$, just by minimizing the sum of the two within-colour pair counts. Thus the full family, if eligible, contributes at least $`(m/4)^d`$. As $`\log_2 W=O((\log k)^2)`$, $`R=O(4^d(\log k)^5)`$ and $`K=O(p\,4^d(\log k)^9)`$, proving (1).

## Why alternatives cannot be charged as copies

Here is a common small program attaining both targets on the very family used above. Check in a data phase that $`Y=\overline X`$ bit by bit. Check in a wiring phase that each group has one transposition and the other rows are fixed. A scan can remember the first moved index and its image until verifying the second, and reject any additional move in that group. Reset all this information between groups. Both format checks merge at a common state on success.

For each group guess just **one bit**, the common colour of its moved pair. Read data in packets of at most $`\lfloor\log_2 k\rfloor`$ indices within that group. After each packet, check on wiring that every member whose colour differs from the guess is fixed. Keep the guess through that group. Passing implies both moved sites have the guessed colour. Conversely all internal tuples admit the correct guesses. The guessed bits can be chosen on constant arcs at the beginning of each group's data segment. The wiring endpoint list is determined by the data and the $d$ bits. There are at most $`2^d`$ lists per datum on this branch. They need no simultaneous copies of the remaining groups. A stage, counters, a packet, the current colour and a constant number of full names take $`O(\log k)`$ bits, so the unrolled acyclic graph has polynomially many vertices and arcs. The branch uses $`O(k/\log k+d)`$ phases and $`O(k\log k)`$ length. The usual scan can coexist to cover all other matching inputs. This is a restricted upper bound on the single-array problem. It makes no speed claim on arbitrary permutations or on both arrays.

The lower bound counts distinct switch lists needed across legal inputs with the same data. Shared suffixes, including the merges after each group here, allow the number of such lists to greatly exceed the number of distinct vertices. Even a bound on alternatives large enough to exclude every fixed constant leaves this reuse available.
