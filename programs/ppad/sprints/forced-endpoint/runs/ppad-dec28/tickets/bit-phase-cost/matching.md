# Matching two arrays captures the full phase question

**WIDTH · sharing · candidate.** Use the [two-path model and costs](saturation.md#inputs-and-cost). The following equivalence removes the incidental layout of the paths. It respects arbitrary accepting paths, repeated queries, nonuniform polynomial size and independent choices on mixed inputs.

Let $`D_k`$ have two data words $`X,Y`$ of length $k$, indexed from zero. Its wiring consists of two permutations $`\alpha,\beta`$ of $`[0,k)`$ given as arrays of values in $`\lceil\log_2 k\rceil`$ bits, with $`k\ge2`$. The required bit on permutation inputs is

```math
 D_k=\bigwedge_{i=0}^{k-1}(\neg X_{\alpha(i)}\lor\neg Y_{\beta(i)}).
 \qquad (1)
```

On nonpermutation arrays the program may answer arbitrarily. Define $`D_k^*`$ by fixing $`\alpha`$ to the identity.

1. A polynomial-size program on the two-edge prints with a witness of $`O(n/\log n)`$ phases on each raw positive exists if and only if one exists for $`D_k`$ with $`O(k/\log k)`$ phases.
2. This equivalence still holds if the same witness must have $`O(N)`$ length on prints and $`O(k\log k)`$ length on arrays.
3. For phases alone, one can equivalently use $`D_k^*`$. A simple use of one permutation in the reverse simulation can multiply length by $`O(\log k)`$.

Throughout, nondeterminism chooses one successful path. There is no assumption that all successful paths use few phases. In each equivalence the required witnesses can also be made the only kind of accepting path by adding a counter for switches and, when required, a counter for length. Increment the switch counter just on a change of the last nonconstant field. This costs a polynomial factor.

## From a matching to actual prints

Let $P$ be the least power of two at least $k$ and take $`n=12P`$. In particular $n$ is a multiple of 24. Assign active odd and even sites by

```math
 u_j=4P+2j-1,\qquad v_j=8P+2j-2,\qquad 0\le j\lt k.
```

Give them values $`X_j,Y_j`$ respectively. All other sites are empty. In **each** order use the consecutive groups

```math
 (u_{\alpha(i)},v_{\beta(i)},2i+1,2i+2)\qquad(0\le i\lt k)
```

then append all remaining sites in fixed alternating order starting odd. Both paths are Hamiltonian since each permutation uses its active bank exactly once, and the dummy sites are distinct and disjoint from those banks. The only pairs at which both sites could be occupied are the first pairs of the groups. This makes $`I=D_k`$.

Pin the colour entries as in [the lower bound](saturation.md#simultaneous-lower-bounds) for the required raw polarity. Thus there are no mixed instances in the image. The printed names of active sites are $`4P+2j+1`$ and $`8P+2j`$. Each name consists of fixed high bits, the bits of $j$ and one fixed low bit. No carry can reach the high part. All dummy neighbours of active sites are in the low range. Sorting each pair therefore has a fixed orientation, including the join between consecutive groups. This matters for the length assertion. Each printed varying name bit is literally one wiring bit of the arrays. Each varying table bit is one data bit. Substitution into **any** program changes no arc count, increases neither length nor phase count and introduces no need to check the permutations.

## From two paths to matchings

Conversely let $`n=2m`$. Group the edges of each path into odd-numbered and even-numbered edges in the *printed sequence*, irrespective of the order inside a record. These are matchings of sizes $m$ and $`m-1`$. Each joins odd to even sites. Together the four matchings cover precisely the constraints to check.

Use arrays of length $`k=m+2`$. Give a site with printed name $z$ the virtual index $`\lfloor z/2\rfloor`$ on the side of its parity. The odd side uses indices $`1,\ldots,m`$, and the even side $`2,\ldots,m+1`$. Fill unused indices with data zero. A virtual data query is a fixed data position or a constant. In a real row, determine the odd endpoint by one low name bit and read the requested higher bit in the corresponding name. A zero leading bit may be inserted when needed. Each virtual name bit thus costs a constant number of literal tests, all on wiring. This avoids repeatedly subtracting an offset from a binary name.

Complete a perfect matching by pairing the two unused odd indices $`0,m+1`$ with the two unused even indices $`0,1`$. For the matching short by one edge, one odd and one even site, the two endpoints of the path, are unmatched. Add rows pairing the unmatched odd with dummy even $0$, dummy odd $0$ with the unmatched even, and dummy odd $`m+1`$ with dummy even $1$. These rows never violate (1). On legal paths recover the two endpoint names from the first two and last two records. The endpoint is respectively the unique name present in the end record but absent in its neighbour. Keep the four endpoint names for the two paths in the program state. This costs an initial $`O(\log n)`$ wiring tests and polynomially many control states. The completed arrays really are permutations on both sides, independently for each of the four calls.

Use the accepting alternative for $`b=1`$ and a true answer on all four matchings, and the alternative for $`a=1`$ and one guessed occupied pair. For the latter, read a guessed record and test the two indicated data sites. The result is the completion choosing $b$ on mixed prints. For the former concatenate the four programs by redirecting success to the next start. Truth permits choosing each witness independently. Falsehood leaves some call with no passing path. Four physical copies and a polynomial number of copies for saved endpoint data suffice. Internal literal queries expand by a constant, with an initial and final $`O(\log n)`$ allowance. If $`p,T`$ are the guaranteed phases and length at $`k=m+2`$, the composed bounds are $`4p+O(1)`$ and $`O(T+\log n)`$. Ill-formed prints may follow any bounded branch. This is a total acyclic program for the family, with no claim about other valid descriptions.

## One permutation for unrestricted length

On the array domain $`\pi=\beta\circ\alpha^{-1}`$ is a permutation and $`D_k=D_k^*(X,Y,\pi)`$. To replace an arc testing a bit of $`\pi(j)`$, guess $i$, verify $`\alpha(i)=j`$ by all its printed bits, then test the desired bit of $`\beta(i)`$. Both signs work because the verified location is unique. Use $`O(k\log k)`$ additional vertices and arcs per substituted arc or fewer, length $`O(\log k)`$ and only the wiring side. This proves the phase assertion, with an explicit charge for repeated inverse lookups. The reverse substitution is immediate.

## An exact cover count for the balanced test

The ordinary rectangle cost of a single matching is almost the full data length already. Put $`k=2t`$ and let both input words have weight $t$. Regard them as subsets, and write $Z$ for the complement of $Y$. Acceptance is now exactly $`\pi X=Z`$. Put $`L=\binom{k}{t}`$. The least number of positive rectangles between data and wiring covering all positive inputs of this balanced restriction is

```math
 L^2/2 .
 \qquad (2)
```

This applies equally with two permutations. The constraints for $`(X,Z)`$ and $`(\overline X,\overline Z)`$ are identical, giving the upper bound. For the converse begin with a nonempty positive rectangle. Fix any permutation in it. The data rows determine distinct sets $X$, since $Z$ is forced by $X$ and that permutation. Partition $`[0,k)`$ into nonempty atoms of membership in all these $X$, of sizes $`a_1,\ldots,a_r`$. There are at most $`2^{r-1}`$ possible $X$, since selecting all but the last atom's membership leaves at most one way to get weight $t$. The allowed permutations lie in a coset of the pointwise stabilizer of this collection of subsets, which can only permute sites **within** atoms. Thus there are at most $`\prod_i a_i!`$ of them. Starting with one set and its complement gives two parts of size $t$. Each further binary refinement into nonempty parts divides the factorial product by a binomial coefficient at least two. Consequently

```math
 2^{r-1}\prod_i a_i!\le 2(t!)^2 .
```

There are $`k! L`$ positive pairs in total, giving the claimed lower bound upon division. With two arrays multiply both counts by $`k!`$, the number of choices of $`\alpha`$ per $`\pi`$. This lower bound is valid for every protocol or program whose certificates induce monochromatic rectangles. Its logarithm is at most $`2k`$. Going beyond the target phase order at polynomial size requires information about sharing or how these rectangles are generated, beyond counting a cover.
