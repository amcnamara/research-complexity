# Two affine bits with only polynomially many exceptional rows

**Strongest branch claim here.** There is an absolute constant $`w_0`$ such that, for all sufficiently large $n$ in the packed regime, [the two-bit conclusion](branches.md) holds for every prefix $p$ satisfying

```math
 \min(|p|,h-|p|)\ge w_0 .
 \qquad (11)
```

This includes the full range in the [hour-two one-bit report](../../reports/2026-12-27-052444-hour-02.md#each-attainable-branch-separates-the-sparse-block) for sufficiently large $n$. At most $`2B\sum_{j=0}^{w_0-1}\binom hj=n^{O(1)}`$ rows are excluded. The constant is chosen before $n$ and does not depend on the selector, the messages or a circuit. The remaining exceptional prefixes are outside the claim.

The proof below replaces the [stronger probability guarantee](law.md) by a cheaper one. It uses the elementary minimum-basis and determinant argument in (3) but **does not need Lovett's theorem**. An exponentially small factor in the number of equations can be absorbed in the walk count.

## A cheaper distribution

Use binary logarithms. For every $`n\le q\le n^2`$ there is one law on $`N=2^n`$ bits satisfying, for every event $A$ given by at most $q$ binary affine equations,

```math
 \Pr[X\in A]\ge 2^{-5q-3}\Pr_{\mathrm{uniform}}[A].
 \qquad (12)
```

Every sample is an address function with charged De Morgan size at most $`C(q+n\log^2 n)`$ for an absolute $C$. First we give a random function $H$ from the addresses to at most $`10q`$ slots such that **for every fixed set** of at most $q$ addresses the probability that $H$ is injective there is at least $`2^{-5q-2}`$. This is a use of the two-level hashing idea of [Fredman, Komlós and Szemerédi, 1984, Section 2](https://www.cs.princeton.edu/courses/archive/fall09/cos521/Handouts/storingasparse.pdf#page=2). The circuit chooses no tables using the set. Instead we account for guessing the bucket sizes.

Put $`a=\lceil\log q\rceil`$, $`L=2^a`$, $`b=2a+2`$ and fix a set of at most $q$ addresses for the analysis only.

1. Apply a uniform binary linear map from $n$ bits to $b$ bits. Every pair collides with probability $`2^{-b}`$, so with probability at least $`7/8`$ the set remains distinct.
2. Independently map the $b$ bits linearly and uniformly to $a$ bits. Given success in step 1, the expected sum of squared bucket sizes is at most $`q+q(q-1)/L\le2q`$, counting ordered pairs. With probability at least one half this sum is at most $`4q`$.
3. Guess a uniform vector of $L$ nonnegative integers $`m_j`$ of sum at most $q$. The number of possibilities is $`\binom{q+L}{L}\le 2^{3q}`$. If $`\sum_j m_j^2\gt4q`$, use a constant output as the entire sampled function. Otherwise assign disjoint successive slot intervals of lengths $`s_j`$, the least powers of two at least $`\max(1,m_j^2)`$. They sum to at most $`L+2\sum_j m_j^2\le10q`$.
4. Independently for each bucket choose a uniform multiplier in $`\mathbb F_{2^b}`$. Multiply the first compressed address by that multiplier in the field and take the first $`\log s_j`$ coordinate bits for the offset inside the interval. For a fixed distinct pair the difference after multiplication is uniform, so the chance of collision is $`1/s_j`$. Given correct counts, the union bound in bucket $j$ is $`\binom{m_j}{2}/s_j\lt1/2`$. Across buckets the multipliers are independent. The chance of successful separation is at least $`2^{-L}`$.

These probabilities multiply to at least $`2^{-5q-2}`$. In particular the law of $H$ depends only on $`n,q`$.

Let $R$ be the independent part of a consistent system in (12), of positive rank at most $q$. Form a matrix $P$ with one row per address, the unit vector of its slot. In the order of address integers let $I$ be the greedy column basis of $R$. Conditional on the hash separating $I$, the rows $`P_I`$ are independent. With the address monomials $`w_x=\prod_{i:x_i=1}v_i`$ and $`W=\mathrm{diag}(w_x)`$ from (3), the minor of $`RWP`$ on the slots of $I$ is a nonzero polynomial. The $I$ term has a nonzero coefficient and no other basis has its monomial, by the strict minimum of the sum of address integers. Its degree is at most $`nq`$.

Use a field $F$ of characteristic two with size the least power of two greater than $`2nq`$. Independent uniform $`v_i\in F`$ retain full row rank with probability at least one half, by the polynomial zero bound. Finally choose independent uniform binary linear functionals $`\lambda_j`$ on $F$, one per slot, and output

```math
 X_x=\lambda_{H(x)}(w_x).
 \qquad (13)
```

The collection of functionals represents a uniform binary linear functional on the direct sum of the slot spaces. Thus conditional on full rank, $RX$ is uniform by the argument of (4). Multiplying the probabilities proves (12). Inconsistent and rank-zero systems satisfy (12) trivially. The hash need only separate the basis of the fixed system being tested.

## Why the sampled function is small

Both binary linear maps cost $`O(n\log n+\log^2 n)`$ gates by direct XORs. A first fixed table addressed by the $a$ bucket bits gives the multiplier, interval start and truncation mask, altogether $`O(\log n)`$ bits per row. A field multiplication, masking and binary addition give the slot. A second fixed table, padded up to a power of two, gives the coefficients of $`\lambda_j`$. The monomial $`w_x`$ needs at most $n$ field multiplications on $`O(\log n)`$ bits. As in [the first gate count](law.md#gate-count-for-each-draw), all arithmetic together fits $`O(n\log^2 n)`$ charged gates.

Here is the table count explicitly. For a table with $`2^v=O(q)`$ rows, $`v=\Theta(\log q)`$, and $`O(v)`$ output bits, reserve $`u=\lfloor\log(v/2)\rfloor`$ low address bits. Generate equality indicators on the high and low parts in $`O(2^{v-u}+2^u)`$ gates using partial conjunctions. Form every subset OR of the low indicators by taking one more OR per subset, at most $`2^{2^u}\le 2^{v/2}`$ gates. For each output bit, gate the appropriate low function by each high indicator and OR the results. The cost across outputs is $`O(v2^{v-u})=O(2^v)`$. The two tables therefore cost $`O(q)`$ in total. All constants are charged and shared. This proves the claimed bound with a uniform absolute constant $C$.

## Use larger permutation families

Choose once and for all an integer $`g\ge 1000(C+1)`$ and put $`w_0=g+2`$. For any prefix in (11), reserve up to two coordinates to keep the basis positions of the chosen attainable branch exterior, just as in [the copy argument](branches.md#copies-with-a-common-exterior). Choose $g$ groups, each with one unreserved coordinate carrying the minority bit of $p$ and $`\lfloor n/(4g)\rfloor`$ unreserved coordinates carrying its majority bit. In a tie use either designation. Enough positions remain because $`h=n-O(\log n)`$. All other coordinates stay fixed.

Permutations within the groups give

```math
 d=(1+\lfloor n/(4g)\rfloor)^g,\qquad
 \log d=(g+o(1))\log n .
```

For each copy choose one such permutation back to $p$. All permutations preserve the family and its exterior. Family membership requires the fixed coordinates and exactly one minority bit per group. A scan maintaining whether any and whether at least two have appeared costs $`O(n)`$ in total. Thus all three properties of the copy argument hold. The larger family uses no additional table of permutations in the witness.

Put $`k=\lceil16 n^2/g\rceil`$, $`q=2k`$. For sufficiently large $n$ this lies in the range of (12). The sampled function costs at most

```math
 C(2k+n\log^2 n)\le (32C/g+o(1))n^2 .
```

With the two sparse patterns costing at most $`3n^2/4+O(n)`$ and the address selections costing $`O(n)`$, every starting table again fits $`s=n^2`$. Apply (7)–(8) with mean degree at least $`d/4`$ and $`k\le d/32`$. By (12) a cheap start has at least $`2^{-5q-3}(d/32)^k/8`$ legal walks. Consequently

```math
 \log |Y|\ge k(\log d-5-\log k)-5q-6
 =\bigl(16(1-2/g)+o(1)\bigr)n^2\log n .
 \qquad (14)
```

This contradicts the gate-list count in [the first proof](branches.md#check-the-exact-inner-budget-and-count-endpoints). This order of choices uses $C$ only from the distribution, independent of the number of groups.

**More tags on balanced prefixes.** For the original $`h/4`$ range take $`d=2^{\lfloor n/5\rfloor}`$, $`k=\lceil64n\log n\rceil`$, and $`q=\max(n,rk)`$ for any codimension $`r=o(n/\log n)`$. Use (12) in place of (1). The extra log loss is $`5q+3=o(n^2)`$, the law costs $`o(n^2)`$ gates and at most $r$ coordinates are reserved. The bracket in (10) still exceeds $`n/6`$ eventually. This proves separation on every branch containing such a flat, including every attainable setting of that many affine bits.
