# What fails if rounding respects relabeling

Consider the [same pointwise ordering model](integral.md). Merge all occurrences of a column, even if they were justified by different violations. A support is **closed** if every relabeling of every column present is present. A list is **invariant** if in addition the merged coefficients are constant on each orbit. We forget which violation justified a term when comparing lists. This allows more symmetry than retaining a designated source would allow. All proofs here are exact.

There are two different losses.

* Even over the reals a closed support on $N$ labels has at least $`\binom{N-1}{\lfloor N/3\rfloor}`$ terms.
* Invariant **integer** proofs require $`2^{\Omega(N\log N)}`$ support and hence mass, at unrestricted degree. In fact they require degree at least $`2p`$ for each prime $`5\le p\le N`$. Among integer proofs with a unique triangle per triangle column, the number of distinct relabelings of any proof is at least $`N!/2^{O(N)}`$, regardless of its mass.

These are obstructions to entire strategies of respecting symmetry. Real proofs can be averaged at no mass cost. The direct integer proof breaks symmetry, as does the single draw in the [degree reduction](integral.md).

## A necessary row in every proof

Let $`N\ge3`$, $`n=N-1`$ and $`k=\lfloor N/3\rfloor`$. At a vertex of a column partition its $n$ incident pairs into required wins, required losses and free pairs. **In every proof** there is a column and a vertex where at least one of the three part sizes belongs to $`[k,n-k]`$.

Suppose otherwise. At each vertex one part must have more than $`n-k`$ elements since $`3(k-1)\lt n`$. Call a column extreme if some vertex has more than $`n-k`$ forced wins or more than $`n-k`$ forced losses. These columns vanish on the central set of tournaments where every vertex has at least $k$ wins and at least $k$ losses. All star columns are extreme. Each remaining column forces a triangle and has at most $`k-1`$ fixed edges incident to each vertex.

Subtract one from the weighted sum of the remaining columns and expand it in multilinear monomials in one bit per pair. Each monomial has maximum graph degree at most $`k-1`$, since its edges are a subset of a column or it is constant. This polynomial vanishes on the central set, but equals minus one on every total order.

Take an inclusion-maximal edge set $E$ with nonzero monomial coefficient. In the complement of $E$ every vertex has degree at least $`n-k+1=N-k\ge2k`$. Orient these edges with indegree and outdegree differing by at most one. One construction joins all odd vertices to a dummy vertex, orients each component along a closed Euler tour and discards the dummy. Every assignment of the bits in $E$ now lies in the central set with these other edges fixed. On this face the coefficient of the full monomial on $E$ is the original nonzero one, by maximality. This contradicts vanishing. [Faces.lean](Faces.lean) proves the underlying detection statement for arbitrary finite sets of monomials admitting these faces, using sums over subsets.

Holding the designated vertex fixed and permuting the other labels realizes every subset of the indicated size as that part. This proves the closed-support bound. More generally a proof of support $J$ with $r$ distinct relabelings must satisfy

```math
rJ\ge \binom{N-1}{\lfloor N/3\rfloor}. \qquad (10)
```

Apply the bound to the union of the supports, or simply count images of that one column. If a proof has symmetry under all permutations of any particular $s$ labels, put those labels above a fixed transitive tail. This gives an invariant proof on $s$ with costs no larger. Thus the obstruction applies even when a subset of labels is individually distinguished in advance and the remainder is left interchangeable.

## A fixed assignment and a prime

A second argument uses the coefficient domain. Let a group of order a power of a prime $p$ preserve the merged list and fix an input assignment. At that assignment the **active** columns, those evaluating to one, are permuted. If the coefficients have common denominator $D$ with $`p\nmid D`$, some active column must be fixed by the group. Multiply by $D$. The integer contributions of all orbits of size greater than one are divisible by $p$, whereas the target $D$ is not. [Orbit.lean](Orbit.lean) verifies this signed fixed-point implication for a finite action of a $p$-group. A related orbit obstruction for symmetric linear IPS in characteristic two appears in [Dawar et al., Example 6](https://doi.org/10.4230/LIPIcs.MFCS.2025.40). Here an invariant **merged** column can fix many violations at once. It remains to bound the size and degree of such columns.

Suppose all permutations preserve the rational proof, and fix any prime $`5\le p\le N`$ with $`p\nmid D`$. Put $p$ leaders above a transitive tail and label them by residues modulo $p$. Make $i$ beat $j$ when $`j-i`$ lies in $`\{1,\ldots,(p-1)/2\}`$ modulo $p$. Translation fixes this tournament, which has no winner and has all its directed triangles among the leaders.

A translation-fixed active column therefore contains an internal directed triangle. Its internal edges are a union of differences, each giving $p$ edges. A single nonzero difference gives a directed cycle of length $p$ and cannot contain a triangle. Thus the column has at least $`2p`$ comparisons and at least $p$ directed triangles, since translation cannot preserve a set of three vertices. The one-cycle class has **no** such column.

Its internal graph has a nonempty proper difference set in the nonzero residues. By [Müller, Proposition 1](https://arxiv.org/pdf/math/0310200#page=1), every automorphism of this relation is affine. The sign convention for differences is immaterial since we can negate the set. There are at most $`p(p-1)`$ affine permutations. Permuting the leaders alone and looking at the internal graph gives the bounds

```math
J\ge (p-2)!,\qquad DM\ge J,\qquad d\ge 2p, \qquad (11)
```

where $M$ is mass and $d$ is degree. In particular the support bound is also a mass bound for integers. No positivity or bound on coefficient precision was assumed.

There is an elementary substitute for the group theorem if one only needs factorial growth. No transposition can be an automorphism. Its translates would supply all swaps along a connected cycle, generating the full symmetric group, which cannot preserve a nonempty oriented graph. Start with one vertex class containing all vertices. Repeatedly subdivide classes by directed incidence to each current singleton until stable. If two vertices in one class have different incidence to an outside witness distinct from those two, designate the witness individually. It belongs to a nonsingleton class. Splitting it off and distinguishing the two vertices increases the class count by at least two, even if all three were in one class. Automorphisms fixing the designated vertices preserve each new class setwise. If no such witness exists, any two vertices in the same class have identical external incidences. They must be joined by an oriented edge, else they can be swapped. A class of three or more is then impossible, since within any oriented triple with every pair joined, at least one vertex sees the others differently. Classes of two are fixed pointwise by their internal edge. At most $`(p-1)/2`$ designated images determine an automorphism, giving at least $`((p+1)/2)!`$ images of the graph.

## The cost of a random equivariant choice

For integer proofs with at most one directed triangle per column, let $G$ be the stabilizer of the merged list. If a prime $`p\ge5`$ divides $`|G|`$, Cauchy's theorem supplies an element of order $p$. Arrange its moved cycles as consecutive blocks above the fixed vertices. Order the blocks transitively, use the preceding cyclic tournament within each and a transitive tail for the fixed vertices. There is no winner. Every triangle lies in a moved block, so none is preserved by the element. A fixed active column would have to preserve its unique directed triangle, a contradiction. Hence $`|G|`$ divides the part of $`N!`$ supported on two and three, at most $`2^N3^{N/2}`$ by summing the valuations of factorials. In particular

```math
r=[S_N:G]\ge \frac{N!}{2^N3^{N/2}} . \qquad (12)
```

An equivariant algorithm on an invariant input gives an invariant law of outputs. Thus an output atom has probability at most the reciprocal of its orbit size. A deterministic equivariant rounding of arbitrary real proofs cannot guarantee cheap integer mass by (11), even with completely new columns. A randomized equivariant method using at most $b$ fair bits and always returning a valid integer proof of mass at most $M$ has $`2^b M\ge\binom{N-1}{\lfloor N/3\rfloor}`$ by (10). If it always returns the unique-triangle class, its output min-entropy is at least $`\log_2(N!)-O(N)`$ bits by (12). Uniformly relabeling the direct proof uses at most $`\log_2(N!)`$ bits of **entropy**. Exact sampling need not use a bounded number of fair bits. No random choice or input-dependent advice is charged to the algebraic proof itself. These are additional restrictions on a procedure for choosing it.

## A second family with the same arithmetic obstruction

On $`n+1`$ pigeons and $n$ holes, use Boolean indicators $`x_{ij}`$. A column is a literal refinement of an empty row, a pair sharing a hole, or, in the functional version only, two marks in the same row. Use the same pointwise model, costs and merging rule. Symmetry acts by independent permutations of rows and holes. This test concerns the cost of **respecting symmetry**. Unrestricted integer lists of mass $`2^{O(n)}`$ already exist in both versions by [Potechin–Zhang, Appendix B, Theorem 29](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=16).

For any prime $`p\le(n+1)/2`$ which does not divide $D$, select $p$ pairs of rows, placing both marks of each pair in its own hole. The remaining $`n+1-2p`$ rows occupy distinct other holes. Every row has exactly one mark. Simultaneously cycle the pairs and their holes, with one cycle on the first member of each pair and another on the second members. Every active column contains one of the prescribed collisions. By the signed fixed-point argument, some active column is invariant under this rotation. Hence it specifies **all** $p$ collisions. The restriction of its positive literals to these $`2p`$ rows is exactly the paired pattern, since the board has one mark per row. Permuting these rows gives $`(2p)!/2^p`$ different assignments of pairs to the chosen holes. We can independently vary the set of occupied holes on these rows. Thus in either version

```math
DM\ge J\ge\binom np\frac{(2p)!}{2^p},\qquad d\ge2p. \qquad (13)
```

If instead the moved rows all use one common hole, the fixed column requiring all these marks costs just one image under their row permutations. It already contains collisions. Merely knowing there is no fixed **individual violation** gives no comparable orbit bound after merging columns. The distinct moving holes in (13) supply the missing premise.

[Dawar et al., section 6.3 and Theorem 20](https://drops.dagstuhl.de/storage/00lipics/lipics-vol345-mfcs2025/html/LIPIcs.MFCS.2025.40/LIPIcs.MFCS.2025.40.html) use row-sum equations, collision equations and Boolean equations. The symmetry of the linear IPS certificate acts on the equation variables too. Their rational circuit size bound and finite-characteristic observation use different resources. Our invariant integer lists always exist by taking one column per full assignment with coefficient one and then forgetting the source. That observation is why (13) is a size claim.

## Denominator length forced by the orbits

Use $`\Lambda(s)=\mathop{\mathrm{lcm}}(1,\ldots,s)`$ and $`P(s)=\prod_{p\le s,\ p\ {\rm prime}}p`$. We need only elementary bounds. Every binomial coefficient of order $s$ divides $`\Lambda(s)`$ by the factorial valuation formula, since each power of a prime contributes at most one to its valuation. In particular $`\Lambda(s)\ge 2^s/(s+1)`$. Similarly $`\Lambda(2r)/\Lambda(r)`$ divides $`\binom{2r}{r}`$, since each prime power in $`(r,2r]`$ contributes one to the valuation there. Summing over dyadic intervals up to the next power of two gives $`\log_2\Lambda(s)\le4s`$. Only primes at most $`\sqrt s`$ can occur with higher powers, losing at most $`\sqrt s\log_2 s`$ bits on passing to $`P(s)`$. Hence

```math
s-o(s)\le\log_2 P(s)\le4s . \qquad (14)
```

For integral proofs take $s=N$ for ordering and $`s=\lfloor(n+1)/2\rfloor`$ for pigeonhole. There is a prime greater than $`s/8`$ and at most $s$ for large $s$ by (14). Equations (11) and (13) give $`2^{\Omega(s\log s)}`$ terms in either invariant model.

More generally, for any sequence of invariant rational lists with $`J=2^{o(s\log s)}`$ the largest prime at most $s$ missing from $D$ is $`o(s)`$, taking zero when none is missing. Otherwise the corresponding factorial bound is too large on a subsequence. By (14),

```math
\log_2 D\ge s-o(s). \qquad (15)
```

The same conclusion holds from mass $`M=2^{o(s\log s)}`$ alone. At sizes with $`\log_2 D\ge s`$ it already holds, and at all other sizes use $`J\le DM`$. In the unique-triangle ordering class the divisibility by every prime from five through $N$ uses no cost hypothesis.

## Rational upper controls

**Ordering.** Apply the balanced direct expansion (9) with a uniform average of the split at each call. It uses degree $N$, one cycle per triangle column and mass $`2^{(\log_2 N)^2/2+O(\log N)}`$. Indeed at depth $j$ every node has size at most $`2+\lceil(N-2)/2^j\rceil`$ and costs at most three times that many child occurrences. Starting at base cost two and multiplying at most $`L=\lceil\log_2 N\rceil`$ such factors gives this bound. This is also the [reviewed leading benchmark](../ge-check-two/review.md).

There is a sharper denominator and support count than charging all $`N!`$ permutations. On a call of size $r$ average over all $`b_r=\binom r{\lfloor r/2\rfloor}`$ choices of the split and use the symmetric child lists. This gives an invariant proof inductively.This is a new averaging choice at each recursive call. A child that receives a distinguished extra vertex is symmetrized over all its labels including that vertex. The estimates require no equivalence to a single average of global relabelings.

At depth $j$ the sizes lie between $`N/2^j-1`$ and $`N/2^j+3`$ by the one-step range from $`\lfloor r/2\rfloor`$ to $`\lceil r/2\rceil+1`$. A common multiple of the split denominators in this band costs at most $`N/2^j+O(\log N)`$ bits. Start with the smallest size $z$ occurring and $`b_z`$, then multiply by each integer from $`z+1`$ to the largest size. This works because $`b_{r+1}/b_r`$ has numerator dividing $`r+1`$. A common denominator for the whole proof is the product of these multiples over the depths. For support charge the maximum $`3r b_r`$ at each depth. Consequently

```math
\log_2 D\le 2N+O(L^2),\qquad \log_2 J\le 2N+O(L^2). \qquad (16)
```

This realizes linear common-denominator bit length and exponential support simultaneously with the leading mass guarantee. It explains why charging a full symmetric list by its support can be too expensive for rounding.

**Functional pigeonhole.** Use [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) with one surplus pigeon and a symmetric inclusion-exclusion expansion within each line. Write $`r_i,c_j`$ for row and column counts and $`u_j=\prod_i(1-x_{ij})`$ for empty-hole indicators. Then on every Boolean board

```math
1+\sum_j u_j=\sum_i(1-r_i)+\sum_j(c_j-1+u_j).
```

Each row term is its empty-row indicator minus the sum of all positive row monomials of sizes $`a\ge2`$ with coefficients $`(-1)^a`$. Each column term is the corresponding sum for its column. These are legal violations, using functionality for the row terms. Multiply by

```math
\frac{1}{1+\sum_j u_j}=
\sum_{T\subseteq[n]}\frac{(-1)^{|T|}}{|T|+1}\prod_{j\in T}u_j ,
```

which follows by integrating $`\prod_j(1-tu_j)`$ from zero to one. The result is invariant. Discard conflicts, including any hole declared empty while fixing a mark there. Both mass and support are at most $`O(n)4^n`$ by the displayed expansions. Degree is at most $`n(n+1)`$ and the common denominator divides $`\Lambda(n+1)`$. This construction uses $`O(n)`$ bits for that denominator. The finer mass estimate from the first-mark expansion in the cited paper is unnecessary here. We have used its empty-hole multiplier to test denominator length at single-exponential cost.

## Exact controls and limitations

[Replay](symmetry.py) checks all 1,075 eligible free graphs from three through eight labels, then 920 greedy maximal examples from nine through 31. At multiples of three, freeing $k$ edges instead of $`k-1`$ at one vertex can leave its complement with insufficient degree to guarantee $k$ neighbors of each direction. This tests the face argument, without asserting optimality of (10).

A direct global relabeling average of the balanced split at three through six labels gives supports 5, 28, 305 and 1,366 and common denominators 1, 3, 30 and 60. The recursive procedure for (16) has the same support and denominator counts in these tests. Its multilinear equality and invariance under adjacent swaps are checked through six, and its depth, size bands and denominator multiples through 4,096. For the specified cyclic tournaments on 5, 7, 11, 13 and 17 labels the script checks all 1, 3, 17, 37 and 177 translation-fixed internal patterns containing triangles. At five and seven it also enumerates automorphisms fixing zero and finds minimum orbit sizes 24 and 720.

The functional construction is checked by multilinear expansion on one through four holes. The supports are 4, 29, 189 and 1,073, masses 4, 22, 114 and 526, and common denominators 1, 2, 6 and 12. For 2, 3, 4, 5, 7, 8 and 9 moving pairs the script enumerates the possible positive subsets of a fixed board. In each case there is just one fully rotation-fixed positive pattern containing a collision. The test includes prime powers with shorter nontrivial orbits. For up to four pairs it checks the full row orbit count and the one-hole failure directly. Negative literals cannot remove the forced positive requirements.

All these bounds concern the specific costs and actions stated here. Arbitrary asymmetric replacement, including preselecting a public order of labels, remains available. Nothing here gives a superconstant ratio of the unrestricted integer and real optima.
