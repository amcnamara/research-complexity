# Use lower bounds with every old coordinate read exactly four times

Use the [balanced controls](controls.md) and the [previous projection model](../bit-bounded-old-names/width.md#conditions-and-proof-idea) at `c30f4e5ade2d1ffea50403ae3de8a8334c8beb5e`. In particular fix $n$ and every printed target bit as a constant or signed copy of one old bit after seeing the fixed old truth vector but before seeing the old names. Use explicit two-name records with bounded overhead and fixed logarithmic headers. The successor and predecessor of the target are $`F,G`$. The whole directed graph must be an exact subdivision plus isolates, preserving zero and all embedded colours. Both requested normalisations give one common total $T$ of crossings on the tests. No fixed decoding, stretch or bound on the target's use of a vertex coordinate is needed.

## One or three edges suffice for the successor

At $`n=O(m)`$, $F$ contains all but $`O(\sqrt m\log^2m)`$ of the counted low digits, the $k$ low positions in both columns of both maps at ordinary indices. The major difference from [the earlier omission bound](../bit-bounded-old-names/width.md#1-how-many-fields-can-be-fixed) is that every change now requires a compensating printed change in the old input.

At one fixed digit level consider the $a$ positions absent from $F$. Join two positions when their old indices coincide or some $G$ record contains both. There cannot be four pairwise nonadjacent positions. If there were, put those positions into the [two exchange test](controls.md#two-exchanges-control-the-existence-of-a-path). On both equal settings of the two exchanges the only old edge is the blue source edge. Its replacement spends all $T$ crossings. All four settings have the same $F$. Every off-diagonal predecessor record agrees with its version from one of the diagonal prints, since it sees at most one of the four changed positions. Therefore along the common successor iterates from zero, through the shorter diagonal path, every bit returns correctly on the off-diagonal. The segment cannot repeat since zero has no predecessor and indegree is at most one. It too uses all $T$ crossings. The detached path must visit red and return to blue, which is impossible.

Write $`C=2\lceil\log_2n\rceil+O(1)`$ for a record length including permitted bounded padding. Among $`a^2`$ ordered pairs, at most $`4a+nC^2`$ are equal or joined. In four independent uniform draws at least one of six pairs is equal or joined. Thus

```math
                    a^2\le6(4a+nC^2).
```

This proves the claim on summing over $k$ levels. Also, at any one level no positions at two different indices can be absent from **both** full prints. Exchange them in one test with the other exchange held fixed. That would give identical target prints where one graph has a detached path and the other does not.

The ordinary region has $`m-O(s)`$ positions and $`k=\ell-O(\log\ell)`$ with $`\ell=\lceil\log_2 m\rceil`$ and $`s=\Theta(m/\ell^{1/4})`$. There are $`(4-o(1))m\ell`$ counted digits, and $F$ has only $`nC+O(\log n)`$ bits. Consequently

```math
                     n\ge (2-o(1))m .
```

For superlinear widths the inequality already holds. Equivalently we can restrict attention to $`n\le3m`$ when proving it. This lower bound counts the actual output records. It leaves the proposed strict gap over $`5/2`$ open.

## Both directions when many paths are allowed

For the larger domain with an arbitrary number of detached blue–red–blue paths, assume $`n=O(m)`$ and let $`L=4m\log_2m+O(m)`$ be the old length. All but $`O(L/\log\log m)`$ old positions occur in **both** target maps. We use [the earlier terminal argument](../bit-bounded-old-names/uses.md#a-bound-from-the-last-label) with full permutations replacing injections into a larger bank. Arbitrary injections would change which bank cells have spare uses. Recording these differences in the absorbing triples could change the predecessor and invalidate the argument.

Use $2s$ ordinary indices, a fixed map and column, and any oriented pairing, as in [the permutation test](controls.md#paired-permutations-and-many-paths). Exclude positions copied into headers. Among the low digits at the selected slots consider those absent from $G$ with nonempty support on at most $d$ records of $F$. Colour successor records left and right. Select a level of a pair if both digits are under consideration, the first supported entirely on the left and the second entirely on the right. Let $g$ be the total number of selected pair levels.

For any permutation on $s$ cells use the same permutation for both lists of paired addresses. Save the path's terminal word on this diagonal and the $`ks-g`$ unselected bits of the permutation. This encodes the permutation injectively.

Indeed, suppose two different permutations gave identical saved data. On both diagonals $G$ agrees since only selected bits vary. Starting at the common terminal, trace backwards with $G$ to zero through the shorter path. Along this segment either diagonal's successor returns the previous word of the backwards traversal. Take the left records of one successor and the right records of the other. The resulting exact print takes the first permutation on the first members of the pairs and the second on the second members. This uses the fixed orientation at **every** selected digit and equality at the others. The old reference counts, all balancing records and all copying decisions are unchanged. The segment survives and spends all $T$ crossings from zero. But the unequal permutations admit at least one witness, requiring more crossings on a different component.

It follows that

```math
                 2^{ks-2s}\le s!\le 2^{n+ks-g},\qquad g\le n+2s .
```

The lower bound follows by repeatedly applying $`(2a)!\ge a!\,a^a`$ from $`a=1`$ along powers of two. [Permutations.lean](Permutations.lean) proves the equivalent integer inequality and the bit quota assuming an injective encoding. The two reports use at most `propext`, `Classical.choice` and `Quot.sound`.

For disjoint supports of size at most $d$ a random independent colouring selects the level with probability at least $`4^{-d}`$. Sum the resulting bound $`4^d(n+2s)`$ on such levels over the $`2s-1`$ nonzero XOR shifts pairing the indices. Each pair occurs once. If $A$ counts the digits under consideration in the batch, let $`a_j`$ count them at level $j$ and $`l_i`$ in successor record $i$. Counting ordered pairs at a common level and using $`l_i\le C`$ and $`\sum_i l_i\le dA`$ gives

```math
 \begin{aligned}
  A^2 &\le k\sum_j a_j^2
   \le k\left(\sum_i l_i^2 +2(2s-1)4^d(n+2s)\right)\\[0pt]
   &\le k\left(CdA+4s\,4^d(n+2s)\right),\\[0pt]
  A &\le kCd+2^{d+1}\sqrt{ks(n+2s)} .
 \end{aligned}
```

The overlapping supports, including the diagonal, are charged to the squared record loads. See [the incidence lemmas](../bit-linear-subdivision/Mass.lean) at `dd920eac518286780f7b67a218f8b4541a422786`. Take $`d=\lfloor(\log_2 k)/4\rfloor`$ and cover the ordinary positions by $`O(m/s)`$ batches per column and direction, filling a final partial batch with other indices. The total from these estimates is $`O(\ell^{9/4}\log\ell+m\ell^{7/8})`$. Higher support costs at most $`nC/(d+1)`$ globally. Together with the successor omissions, header bits, auxiliary positions and high bits, the number missing from either map is $`O(L/\log\log m)`$ as claimed. The physical print must use at least $`2L-O(L/\log\log m)`$ copied positions before counting constants.

## One use per old printed bit

In a separate scale take $s$ a power of two of order $m$ with a sufficiently small constant that all supplies and $2s$ ordinary positions fit. The same tests give $`n=\Omega(m\log m)`$ when a position has at most one copy overall. We may assume $`n\le m\log_2m`$ and use one batch. The successor omission bound over the $k$ levels costs $`O(k\sqrt n\,C+k)=o(sk)`$. Everything else outside headers must have support one and no predecessor copy. Thus $`A=(2-o(1))sk`$ and the square bound with $`d=1`$ gives $`n+2s=\Omega(sk)`$.

The [two-copy construction](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5` works on the full capped domain and gives an author upper comparison at linear width. Paired with the last bound, maximum multiplicity two still suffices and is necessary at linear width on the full balanced domain. The two-direction and single-use results use the larger family. The whole-record rectangle limit in [the prior comparison](../bit-bounded-old-names/uses.md#why-the-larger-family-matters) continues to obstruct simply replacing many paths by one. The graph, splicing, counting interpretation and asymptotic conclusions here are by hand.
