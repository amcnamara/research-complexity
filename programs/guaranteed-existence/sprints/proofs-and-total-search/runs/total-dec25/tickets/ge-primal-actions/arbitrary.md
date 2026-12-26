# The unrestricted control already costs exponential support

**Consequence of prior results.** For $`n\lt m\le2n`$ every real list in the [board model](single.md) has support $`J\ge2^{\Omega(n)}`$. In particular **arbitrary integer mass** is exponential even on the functional board with $`m=2n`$. This argument uses neither symmetry nor a degree cap. With either single symmetry the [integer constructions](single.md) already attain the same exponential order. The [orbit counts](support.md) instead give explicit rates using just the empty-row terms, even on partial matchings. A symmetry-specific obstruction on the full cube should beat the arbitrary exponential benchmark.

Here is the deduction with all conversions. It uses the graph theorem of Mikša and Nordström and the complement completion of Braulov, Filmus and Smal. The same two ingredients in different roles occur in the [sparse alphabet test](../ge-lift-alphabet/sparse.md) at `b9c28955f0ccf98774c1e5fccd3772daf8434cd0` and the [pointer support proof](../ge-synth-pointer-bits/support.md) at `a7701169422a51517213ff8074bac2f3ae26b8c5`. We give the surplus graph calculation explicitly. The complete-board corollary for one surplus alone would not suffice.

## Sparse restriction for a whole interval of surpluses

For large $n$ choose eight distinct neighbors of each row uniformly, independently across rows. We need a bipartite graph in which every set of $`k\le n/2048`$ rows has at least $k$ unique neighbors, meaning holes adjacent to exactly one row of the set. If this fails for a nonempty set with $u$ unique and $w$ total neighbors, then $`u+2(w-u)\le8k`$ and $`u\lt k`$, so $`w\le5k`$. The probability of such a failure at size $k$ is at most

```math
\binom{2n}k\binom n{5k}(5k/n)^{8k}
\le\left[2e^6\,5^3(k/n)^2\right]^k
\le(1/4)^k .
```

The last inequality even uses $`e\le3`$. The sum is less than one. Fix a good graph. This is an existence argument, with no sampling in the certificate.

Set all nonedges to zero. Every term either vanishes or becomes a term containing an empty neighborhood of a row or an edge conflict at one of the two ends. There is no requirement to hit every hole. The restricted support has size at most $J$ and the restricted identity holds on the entire edge cube. Even the plain list is legal in this functional system. Complement the variable convention if necessary to have zero indicate a selected edge.

[Mikša and Nordström, JACM 2024, Theorem 5.8, pp. 37:38–39](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) applies to this functional graph pigeonhole formula. Its earlier version is [Theorem 4.9](https://arxiv.org/pdf/1505.01358#page=20). The parameters here are constant left degree eight, boundary factor one and expansion range linear in $n$. There are $`8m=O(n)`$ bits and initial width at most eight. The theorem gives size $`2^{\Omega(n)}`$ for polynomial calculus resolution (PCR), counting monomials. We use it over the rationals. To justify that field for the given real list, keep its support and solve the finite rational evaluation system by elimination. Since a real solution exists, a rational solution exists with at most this support. We make no claim about its mass.

## Why the cost of the complement equations is polynomial

Subtract one from the formal weighted sum of the restricted twin monomials, using independent symbols $x,y$ for each bit and its complement. The result has at most $`J+1`$ terms, is multilinear without conflicting pairs and vanishes on every complementary Boolean assignment. [Braulov, Filmus and Smal, v1, Lemma 3.1(a), pp. 10–11](https://arxiv.org/pdf/2612.37676v1#page=10) supplies a polynomial-sparsity expression as a sum of multiples of $`x+y-1`$. Here is a weaker quadratic accounting from their pivots, enough for support.

On $s$ terms write $`f+xg+yh`$ at one pair. The three slices have total sparsity $s$ and omit this pair. Both $`f+g`$ and $`f+h`$ vanish on all valid assignments of the remaining pairs, as does their difference. If $f$ is the sparsest, use

```math
-f(x+y-1)+x(f+g)+y(f+h).
```

If $g$ is the sparsest use

```math
g(x+y-1)+(f+g)+y(h-g).
```

Exchange $x,y$ and $g,h$ for the last case. Recurse on the two smaller problems in one fewer pair, charging the first multiplier directly. With sorted slice sizes $`a\le b\le c`$ the total number of multiplier monomials is at most

```math
a+(a+b)^2+(a+c)^2\le(a+b+c)^2=s^2 ,
```

since $`2bc\ge a^2+a`$ for nonnegative integers in this order. With no pairs left the only vanishing constant is zero. This proves the claim. No coefficient height is needed.

In PCR form each restricted monomial from its source by successive literal multiplications. Form each multiplier monomial times its complement axiom the same way. The multipliers use at most $`8m`$ literals each, as the recursion uses each pair at most once on a branch. Subtracting the side sum from the original sum gives one formally. There are $`O((J+1)^2)`$ products with at most three monomials each and $`O(n)`$ multiplication steps apiece. Even adding them one at a time costs polynomially many monomial occurrences in $`J+n`$. The exponential PCR bound proves the assertion.

[Sparsity.lean](Sparsity.lean) checks both pivot identities, their quadratic budget and the unique-neighbor counting implication. The existence estimate, application of the two sources and simulation are hand arguments. This deduction gives no real mass lower bound from support alone, and no new priority claim about the general proof systems.
