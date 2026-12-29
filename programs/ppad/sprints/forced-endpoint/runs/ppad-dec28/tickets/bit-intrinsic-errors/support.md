# When does a symmetric law need a quadratic set of probes?

There is a sharp obstruction for the stronger property used in the [same-length argument](cost.md). Suppose each promised print can be hit by some DAG of at most $`L=o(N)`$ gates. Suppose also that **each** such DAG hits at most $`2^{o(N)}`$ prints in total. For an equivariant binary gate law with exact terminals and NOT, a single set of rows supplying **all** nonlocal information to the operations must contain at least

```math
\binom{m-1}{2}
```

rows for all sufficiently large powers of two $m$. The [constructed law](law.md) meets both hypotheses and uses $`4m^2+18m+3`$ probes. Thus the order of this shared resource is optimal. The hypotheses concern generated local errors. They impose no bound on errors at arbitrary columns supplied from outside a circuit.

This is a bound on a common set of possible addresses. It need not lower-bound the number read in **one** invocation. The size transfer alone does not require the second hypothesis.

## A set of easy rows large enough for counting

For either $`b\in\{0,1\}`$, define $`F_b`$ as follows. At coordinates zero and one the successor has constant outputs $b$ and $`1-b`$ respectively. Both predecessor outputs are zero. At two and three all outputs are zero. For each $`4\le i\lt m`$, on each side independently, take the AND of two distinct ordered names from $`2,\ldots,i-1`$. These names are essential. All mutual tails are zero. Indeed $`v=P(S(v))`$ forces zero first on the four initial coordinates and then at each subsequent coordinate by induction. Conversely the origin is a tail with a nonzero head. There is exactly one edge, of forced answer $b$. The first successor truth bit works on both families together.

These are sets of distinct prints. On each side of the promise,

```math
|F_b|=\big((m-3)!(m-4)!\big)^2=2^{(1-o(1))N}.
```

The estimate follows by summing logarithms, with leading term $`4m\log_2 m`$. It even survives fixing one order of the two input slots at every AND, at a loss of $`O(m)`$ in the exponent. This count does not assert a large fraction of all promised prints.

## Compressing the possible location of a first error

Let a fixed set $B$ suffice, meaning the output of either binary operation at $x$ depends only on the two parent restrictions to $`B\cup\{x\}`$. The logic for combining them can depend arbitrarily on $x$. Bound total errors per DAG of size at most $L$ by $R$. For every set $F$ of rows each admitting such an error we have

```math
|F|\le 8\cdot 4^{|B|}\cdot R
           \sum_{j=0}^{\min(2L,N)}\binom Nj 2^j. \qquad (5)
```

For each $`x\in F`$ choose a witnessing DAG with an order, and stop at its first local error there. Save only

* the binary operation at that gate, its two parent columns restricted to $B$ and the two parent values at $x$,
* the partial assignment of $x$ on the raw inputs mentioned by the truncated DAG, at most $`2L`$ positions.

Fix a class with the same saved data. Run one representative's truncated DAG at any other member $y$. The operand restrictions to $B$ are those of this representative, since a DAG produces a single pair of columns simultaneously on all rows. They agree with the restrictions saved by $y$. If the representative has an earlier error at $y$, it already hits $y$. Otherwise all earlier values there are ordinary. The partial assignment makes its ordinary parent values the same as at $x$, where no earlier error occurred either. Thus it supplies the two local bits saved by $y$. The rule at $y$ must err, exactly as in the chosen witness for $y$. So one DAG hits the entire class, of size at most $R$. Counting the saved data gives (5). Neither formula unfolding nor a description of the DAG is charged in this count.

For $`L=o(N)`$ the logarithm of the sum is $`o(N)`$ by $`\binom Nj\le(eN/j)^j`$ for positive $j$. Taking $`F=F_b`$ and $`R=2^{o(N)}`$ gives $`|B|\ge(1/2-o(1))N`$. Conversely if $`|B|=O(m)`$, one small DAG hits $`2^{(1-o(1))N}`$ words even **within** the chosen easy family. This count of hits says nothing about a separator lower bound there.

## The orbit gap for the actual print

Discard inessential addresses. Retain $y$ exactly when some binary output at some $`x\ne y`$ can change by altering one operand at $y$ alone. This set $`B_*`$ lies in $B$ and still suffices by changing ignored operand bits one at a time on the finite domain. Equivariance makes $`B_*`$ invariant even if $B$ was specified asymmetrically. Apply (5) to $`B_*`$.

Put $`n=m-1`$. The union of **all** print orbits smaller than $`\binom n2`$ has only $`O(m)`$ words. To see this, let $G$ be the stabilizer of such a print in the symmetric group on the $n$ noncolour names.

1. Any invariant subset of size $`2\le a\le n-2`$ gives at least $`\binom na\ge\binom n2`$ images by moving that subset. The image is determined by the moved print because its original stabilizer preserves the subset. This is impossible. Thus $G$ is transitive on a set $U$ of size $n$ or $`n-1`$, fixing the possible remaining name. Otherwise the orbits would give such a subset, possibly by taking two singletons.
2. At each fixed output, including colour, every used slot names a fixed coordinate. On $U$ the arities and tables are constant by transitivity. If one used slot points from $i$ to a different member of $U$, that slot defines a $G$-equivariant self-map of $U$ without fixed points. Its image is transitive and hence all of $U$, so it is a permutation.
3. A permutation without fixed points on at least five elements has two directed edges with four distinct endpoints. After the first edge, exclude tails at its endpoints and tails whose heads are there. Move the two heads as an ordered pair arbitrarily inside $U$ while fixing both tails. The moved prints differ in the two slots. This gives at least $`(|U|-2)(|U|-3)\ge\binom n2`$ images for large $n$, a contradiction.
4. Therefore every moving row names only itself or fixed coordinates. Each of its slots makes the same type of choice across $U$. For each choice of the possible fixed exception there are only constantly many templates, since there are at most two fixed coordinates including colour, two maps and at most two names per record. Padding and the header are fixed. There are $`O(m)`$ prints in total of this form.

If $`|B_*|\lt\binom n2`$, the orbit gap forces $`|B_*|=O(m)=o(N)`$, contradicting (5). This proves the claim. The orbit step is specialized to ordered prints, with binary names changed as complete indices. It never assumes automorphisms of the physical witness.

## Distinguishing the claims

There are two ways this obstruction could be evaded while retaining size transfer. A rule could use different probes in different parts of the domain, or allow a cheap gate to spoil a large easy region while protecting enough hard restrictions. This argument only prices a common set with simultaneously sparse errors. The theorem is a hand proof. No assumption on the difficulty of the forced bit or on the priority of the counting methods enters it.
