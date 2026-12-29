# A rank cap with no bound on the total number of cut conditions

**Candidate · circuit.** The preceding [quotient](quotient.md) and [site tables](moving.md) sum a small number of parity coordinates. Here even a linear number of independent conditions is allowed. The new restriction is on the **variation** of the dimensions of local images on a fixed partition. We avoid enumerating the images on growing blocks. The [application](cycles.md) gives a connected test where a small quotient of the earlier form is impossible.

## Subspaces at the physical cut

Use the [same costs, graph, charges and closures](quotient.md#fixed-comparison-and-consequence). Fix a partition into blocks. On the all-owner template take supported tuple coefficients in a block and impose the cycle and internal link equations. Include a variable $a$ for the common socket total and impose that total at each socket. Project this homogeneous system to $a$ and the nonzero-symbol marginals of **all** outgoing links. The result $`Y_i(x)`$ in block $i$ is a linear subspace, increasing by inclusion as permissions increase. Its slice $a=1$ is the needed affine image. Empty slices are allowed. The zero symbol is recovered by the total. All projected systems together, with $a=1$ and matching cut data, give exactly the logical feasibility test. Internal witnesses can be chosen separately once the projected data match.

The identical argument works directly on the full host. In a block put one coefficient per enabled star with total $a$ at each vertex. The contribution to a binary incident edge is the sum of coefficients at stars carrying a one there. Equate the two contributions at every internal edge and project to the remaining edge contributions and $a$. At $a=1$ the system contains every coherent row. Every covering table excludes it, since its affine equations hold on all enabled stars and summing cancels the common edge terms against the odd charge. Thus the projected decision separates the original closures. There is no proof that an inexpensive rank cap holds everywhere on this version.

Here are the hypotheses for the price. Take $`G=1+\log_2 X=o(\ell)`$ and $`V=O(\ell X^\gamma)=P^{o(1)}`$ as in [the scale calculation](../l3-row-mass/growth.md#uniform-prices). The local permission vectors have lengths $`N_i=O(V)`$ and $`\sum_i N_i=O(P)`$. Each local system has $O(V)$ variables and equations, and all projected and internal lengths sum to $O(P)$. The intervals

```math
 l_i\le d_i(x)=\dim Y_i(x)\le l_i+b_i
```

are fixed. Set $`2\le w\le w_0=\lfloor c\ell/G\rfloor`$ with $c$ sufficiently small. Require

```math
 J_{\max}=\sum_i\left((b_i+1)\lfloor N_i/w\rfloor+b_i\right)=O(P/w).
                                                                    \qquad (9)
```

For instance $`O(P/\ell)`$ variable blocks of size $`O(X\ell)`$ with bounded $`b_i`$ suffice when the total length is linear. The floors $`l_i`$ may sum to a linear quantity. One may also have $O(P)$ bounded blocks with $`b_i=0`$. A block for which both polarities of the projected equations are directly available on the branch may be omitted.

## One order of physical NOT inputs

Define $`H_i`$ as the weight of the local permission vector and put

```math
 j_i=(b_i+1)\lfloor H_i/w\rfloor+
       \min(b_i,\max(0,d_i-l_i)),\qquad J=\sum_i j_i .            \qquad (10)
```

These are increasing integers **on all inputs**. For a cut at $`(b_i+1)f+h`$ with $`0\le h\le b_i`$, use the ordinary lower weight test at $fw$ if $h=0$. For positive $h$ compute the monotone predicate $`d_i\ge l_i+h`$ clipped to zero below weight $fw$ and one from weight $(f+1)w$ up. This is exactly the desired cut even outside the cap. The unclipped rank test has a signed circuit of size polynomial in $`V+\ell`$. Eliminate to compute a basis for the homogeneous solutions and take the rank of the projected rows. Apply the [cleared-set recursion](quotient.md#decision-cost) only within this block. The number of cleared sets per predicate is at most $`P^{1/2}`$ for the same choice of $c$. Thus even the rank cuts **before** selection are positive at fixed polynomial price.

Concatenate the unary lists of cuts, of total length $`J_{\max}`$, and count them by threshold tables. Select $J$ with $`k_0=\lceil\log_2(1+J_{\max})\rceil`$ NOTs. A cut is false just when all the other cut bits sum to at least the selected count. Compute every such test by a separate triangular table, for $`O(P^3)`$ gates in total. Exact local indices and exact weight bands now follow by the fixed quotient and remainder of each index. On the indicated intervals the dimension is also known exactly. No complement of a list of all input permissions is required.

## Recover a basis without enumerating the image

For each block and each prefix of length $p$ of its projected coordinates, let $`r_p`$ be the dimension of the prefix projection of $`Y_i`$ and $`q_p`$ the dimension of the subspace **of the image** with that prefix zero. Both are increasing functions of the permissions and $`r_p+q_p=d_i`$. The test for $`q_p`$ adds zero prefix equations before computing the image dimension. Using the exact local weight band, perform each threshold test on $`r_p`$ and $`q_p`$ by the same local recursion. On a true dimension flag for $`d_i`$, the complement of $`[r_p\ge h]`$ is $`[q_p\ge d_i-h+1]`$, with constant gates beyond range. This supplies both signs of each pivot test $`r_p=r_{p-1}+1`$.

Projection to the pivots is a bijection from $`Y_i`$ to all bit vectors there. Indeed a nonpivot coordinate is determined by its predecessors since adding it does not raise dimension. Hence the pivot projection is injective and both dimensions are $`d_i`$. For each pivot ask whether a vector exists with that pivot one, every other pivot zero and a specified value on one output coordinate. Run the two tests for values zero and one. Exactly one holds. Repeating these tests gives both signs of a basis matrix, with zero rows at unused indices and no exponential enumeration of possible pivot masks. For every fixed mask the test is monotone in the permissions. Supply the two pivot rails as fixed parameters throughout the [band recursion](counts.md#one-table-per-actual-group-of-sites). These rails depend on the first round of local answers, and that round does not depend on them.

Use the basis coefficients as variables of a final ordinary linear system with one slice condition per block and equality of the cut data. A signed feasibility circuit on these matrices becomes a positive circuit on their two rails by computing dual gates. It returns **only feasibility**. All variables and equations of this last system total $O(P)$, so ordinary elimination costs $`O(P^3)`$. Including all cuts, bands, basis tests and repeats over local coordinates costs $`P^{3/2+o(1)}`$ for local calculations since each block contributes only polynomially many in $`V+\ell`$ times $`P^{1/2}`$. The selector, excluded-bit counts and global system thus fit $`O(P^3)`$ gates. The exponent is independent of $w,X$.

There are two distinct guarantees. As stated this is a decision with the claimed price on the inputs satisfying the intervals. To use it in a full route, require **preselection guards** ensuring the intervals whenever the branch is selected. For a positive support test and a positive violation test as in [the routing argument](quotient.md#arbitrary-source-and-scores), include them with $B,E$ respectively. A full source with $s$ gates and $k$ NOTs then gives

```math
 s'=s+O(P^3+k),\qquad k'=2+\max(k,k_0)
```

when the guards fit that price. Literal $`P^8`$ allows $`s\le P^8-P^4`$ eventually for logarithmic $k$. A source at the cap alone gives the stated additive term, hence every fixed exponent above eight. On all actual positive labels on the branch the leading bits are $01$ and the remaining suffix after the count is zero. Thus the uniform score bound becomes $`2^j+4\cdot2^{k_0}=O(2^j+P/w)`$ with the same quantifiers as (3). A growing width preserves $`2^k=o(P)`$ at this cost. One cannot assume that the intervals can be checked positively at this stage for arbitrary partitions. The next test gives explicit guards.
