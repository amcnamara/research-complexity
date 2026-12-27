# Counting a simultaneous output fibre

**SYNTH · compare · candidate.** Retain the full cube, free affine maps, free sharing and binary ANDs of [the scalar test](weight.md). This argument replaces the endpoint calculation for one block by an integer count. It both handles simultaneous outputs and improves the scalar bound beyond the first range.

Let $`k=2^s\ge2`$, $`n=qk+a`$, $`q\ge1`$, $`0\le a\lt k`$. Write $`D(a)`$ for the set of powers of two occurring in $a$, and $`w(a)=|D(a)|`$. Define

```math
 C(n,k)=\sum_{j=1}^{s}\lfloor n/2^j\rfloor
       =q(k-1)+a-w(a)=n-q-w(a).
 \qquad (5)
```

The equality follows by summing the contributions of the binary digits. For any subset $S$ of weight places up to and including $k$, write $`L(S)`$ for the minimum over **arbitrary** choices of $`\deg E_d\lt d`$ of the number of ANDs to output all $`f_d=e_d+E_d`$, $`d\in S`$, in one circuit. Each $`e_d`$ is on all $n$ bits. The $`E_d`$ may be unrelated, asymmetric, or designed to enable sharing.

* **Simultaneous.** If $`\{k\}\cup D(a)\subseteq S`$, then $`L(S)=C(n,k)`$. The unaltered outputs attain it. In particular this is exact for all $`s+1`$ low bits of the weight.
* **Scalar.** For the single output, even when $`q=1`$,

```math
 q(k-1)+\lfloor a/2\rfloor
 \ \le\ L(\{k\})\ \le\ M(e_k)\ \le\ C(n,k).
 \qquad (6)
```

In both statements the lower bound applies to **each** choice of the alterations. Attainment takes them all zero.

## Circuit side of the count

Let $`r=1+w(a)`$ and let $N$ count the inputs on which the outputs indexed by $`\{k\}\cup D(a)`$ are all one. A circuit with $g$ ANDs satisfies, when $N$ is positive,

```math
 \nu_2(N)\ge n-g-r ,
 \qquad (7)
```

where $`\nu_2`$ is the exponent of two. Query one affine input of a first remaining AND, whenever necessary. On both branches that gate becomes affine and all its uses are replaced. Queries cost at most one dimension each. After at most $g$ queries all outputs are affine on the current cell. The joint ones inside it are empty or an affine space of dimension at least $`n-g-r`$. Sum their cardinalities over the partition. This also handles dependent outputs and constant restrictions. It is a counting argument about the same circuit and charges no queries to its construction.

This simulation for one output is [Kulikov's observation in Chistopolskaya and Podolskii, Lemma 5](https://arxiv.org/pdf/1810.08668v2#page=7). Their Theorem 6 gives the stronger general parity decision tree bound by Fourier granularity. Here the simple fibre count suffices.

## Exact valuation from the highest layers

For an output with squarefree monomials indexed by a family $`\mathcal A`$ (possibly including the empty monomial), on Boolean arguments use the following equality **over the integers**. Write $`x_U=\prod_{i\in U}x_i`$. Then

```math
 \bigoplus_{U\in\mathcal A} x_U
   = \frac{1-\prod_{U\in\mathcal A}(1-2x_U)}{2}
   = \sum_{\emptyset\ne T\subseteq\mathcal A}
         (-2)^{|T|-1} x_{\bigcup_{U\in T} U}.
```

Multiply these expansions for the $r$ designated outputs and sum over the cube. Choosing $b$ monomials altogether, at least one per output, with union size $u$ gives a summand $`(-2)^{b-r}2^{n-u}`$. There is a sharp threshold at $`b_0=q+r-1`$.

1. If $`b\gt b_0`$, the valuation is at least $q$.
2. If $`b=b_0-h`$ with $`h\ge1`$, the need for one choice per output gives $`u\le k+a+(b-r)k=n-hk`$. Thus the valuation is at least $`q-1+h(k-1)\ge q`$.
3. At $`b=b_0`$ the valuation is $`q-1`$ exactly for $`u=n`$. This forces $q$ distinct monomials of degree $k$ from the largest output and one monomial of degree $d$ from each smaller output, all pairwise disjoint. Every repeated name, every lower-degree choice and every extra choice from a smaller output loses at least one name.

Each such partition is present once. The number of partitions is

```math
 \frac{n!}{(k!)^q\,q!\,\prod_{d\in D(a)}d!}\,.
```

It is odd. Indeed $`\nu_2(t!)=\sum_{i\ge1}\lfloor t/2^i\rfloor=t-w(t)`$, and $`w(n)=w(q)+w(a)`$. Both numerator and denominator have valuation $`n-w(q)-w(a)`$. In particular the $`q!`$ for the **unordered** selection in the largest output is essential. This proves

```math
 N\equiv 2^{q-1}\pmod {2^q},\qquad
 g\ge n-r-(q-1)=C(n,k).
 \qquad (8)
```

The carry construction in [the scalar test](weight.md#carry-price-and-the-first-gap) supplies all the low bits with this cost. This proves the simultaneous claim. When $`a=0`$ the only output used is $`f_k`$. For example, at $`n=12`$ and $`k=4`$, there are 5,775 partitions into three quartets. Every cubic or lower alteration leaves the number of ones congruent to four modulo eight, excluding eight ANDs.

## Transferring the scalar endpoint by restriction

For (6), successively eliminate $`\lfloor a/2\rfloor`$ gates on a single path by the cuts in [the scalar test](weight.md#charging-affine-cuts-under-redesign). The alternating form starts with rank $`qk+2\lfloor a/2\rfloor`$ and loses at most two per gate. At every stage there is a nonsingular $`qk`$-dimensional subspace. Aligning the form there with $`I_{qk}+J_{qk}`$ makes every coefficient of degree $k$ one by the proved substitution identity. In particular there must still be a nonlinear output before every required cut. Now use (8) at $`a=0`$ on the remaining scalar circuit. This costs $`q(k-1)`$ in addition to the eliminations, as asserted.

For $`q\ge2`$ the improvement over $`\lfloor n/2\rfloor+k-2`$ is $`(q-2)(k/2-1)`$. The gap left in (6) is

```math
 a-w(a)-\lfloor a/2\rfloor=\sum_{j=2}^s\lfloor a/2^j\rfloor .
```

Thus **every** residue $`a\le3`$ is exact, including **all** arities $`n\ge k`$ at $`k=2,4`$. The first gap between the original bounds, $`n=2k+4`$, closes at nine for $`k=4`$. For $`k\ge8`$ the scalar comparison there still gives $`2k`$ versus $`2k+1`$. Asking also for the bit of place four (up to lower-degree changes) forces $`2k+1`$. One cannot assume such a bit is available from a scalar circuit.

The argument uses the full cube twice, in (7) and in summing each monomial. It makes no assertion on a promise domain. [Pullback.lean](Pullback.lean) covers the binary determinant step of the scalar restriction.

[Fibre.lean](Fibre.lean) checks the arithmetic. `WeightBit.partitions_odd` proves oddness from the factorial identity, with the smaller binary places supplied in descending order. `WeightBit.fibre_bound` derives $`n+1\le g+r+q`$ from two finite sums for the same integer. Here `b` in Lean counts choices **beyond** one per output, so its threshold is $`q-1`$. The hypotheses supply the equality between the sum of nonempty cell sizes and the integer expansion, the dimension and union bounds, and the factorial enumeration of the full covers at that threshold. Constructing these objects from a circuit and its Boolean polynomials, counting the covers by partitions and realizing the upper circuit remain hand arguments.

[Replay](counts.py) checks 114 dense lower-layer tuples, 140 partially symmetric tuples with named variables and 1,277 unperturbed counts against (8). It also checks the factorial quotient and two failure controls. At 20 inputs the raw count for the bit of place eight is 904,400 with valuation four. Requiring also the bit of place four gives 257,754 with valuation one. The latter proves 17 ANDs for those outputs together. The former count on its own certifies only 15.
