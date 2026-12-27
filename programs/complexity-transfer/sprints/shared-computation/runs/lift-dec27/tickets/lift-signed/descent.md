# Real coefficient mass under the full Index lift

**Candidate.** Six addresses suffice for a lossless lower bound on **real mass**, with no bound on the number of coordinates a summand reads. The proof converts one exact labelled partition into one signed cube identity. It does not count states of a covering graph. The distinction matters even for a fixed alphabet.

## Statement

Let $F$ be an unsatisfiable CNF on $N$ independent input bits, with tautologies discarded. The answer $A$ specifies one falsified clause. Its violation fixes $`w_A`$ distinct bits. Minimize over finite real identities on the entire cube,

```math
1=\sum_{A,W} c_{A,W} 1_W(z),\qquad W\subseteq A,\qquad L(F)=\min\sum_{A,W}|c_{A,W}|.
```

Here $A$ also denotes the violation subcube, $W$ any subcube refining it with literals of either sign, and $`|W|`$ its number of fixed bits. Identical cubes can be combined using any eligible label for ordinary mass. There are no new proof coordinates.

Use the full product of Alice's addresses $`a\in[m]^N`$ and Bob's tables $`b\in(\{0,1\}^m)^N`$, with $`z_i=b_i[a_i]`$. A real algebraic partition sums pointwise to one. Each nonzero term $M(a,b)=u(a)v(b)$ has one valid answer throughout its nonzero rectangle. Let $`R_m(F)`$ be the infimum of the sum of their maximum absolute entries. Allow every such factor, label choice and overlap. For $`m\ge2`$ put

```math
h=\lfloor m/2\rfloor,\qquad p=h/m,\qquad \rho=\sqrt{(m-1)p(1-p)}.
```

Then

```math
\min\sum_{A,W}|c_{A,W}|\,m^{w_A}\rho^{|W|-w_A} \ \le\ R_m(F) \le\ \min\sum_{A,W}|c_{A,W}|\,m^{|W|}. \qquad (1)
```

The minima are over labelled identities, possibly different on the two sides. We may use any finite decomposition before merging at the left. For $`m\ge6`$, $`\rho\ge1`$ and in particular

```math
R_m(F)\ \ge\ m^{\min_A w_A}L(F). \qquad (2)
```

For $m=2,3,4,5$ the extra-bit factor in (1) is below one. This limitation of (2)'s proof gives no cheap decomposition. At $m=1$ Bob knows the whole assignment and can break ties by clause order using at most one unit indicator per clause.

For the upper bound, split each $W$ by Alice's addresses on all its fixed bits. In every piece Bob checks precisely the selected entries. These rectangles are disjoint for that $W$, with its coefficient copied unchanged.

## One common conditional average

For the lower bound sample independently in each block a uniform address and an independent uniform table of Hamming weight $h$. All decoded words have positive probability. This is a test on a subset of legal inputs. Correctness on the full product implies correctness on this subset. Apply the **same** linear map $`M\mapsto\mathbb E[M\mid z]`$ to all terms. It preserves the constant sum exactly. No input law or randomness is granted to the protocol.

Fix a term with label $A$ and normalize it to maximum entry one. Its factors can both be bounded in absolute value by one since the domain is a product. Its image is zero off $A$. On $A$ condition first on the local input pairs at the clause coordinates, with their decoded bits prescribed. For each such choice the remaining function still factors. Many choices make it identically zero.

Indeed, in a clause coordinate let $T$ be the projection of the nonzero rows and $`t=|T|`$ its cardinality. Every nonzero column must agree with the required bit at **all** addresses in $T$. Let $k$ be $h$ for a required one and $m-h$ for a zero. Given the required decoded bit, the chance that the address lies in $T$ and the table has all those agreements is zero if $`t>k`$, and otherwise

```math
\frac{t}{m}\prod_{j=1}^{t-1}\frac{k-j}{m-j} \ \le\ \frac{t}{m}2^{-(t-1)}\ \le\ \frac1m . \qquad (3)
```

The address stays uniform, and the remaining entries are sampled without replacement. Even for odd $m$ the first ratio is at most one half. These necessary events are independent across the $`w_A`$ clause coordinates and independent of the free blocks. Correlations in either factor can only remove choices. Thus the surviving slices have total conditional probability at most $`m^{-w_A}`$, the same for every free decoded word.

## All free subsets at once

Work on a surviving slice. On one free block use the contrast

```math
\psi(s)=\frac{s-p}{\sqrt{p(1-p)}} .
```

As a kernel $`K(i,b)=\psi(b[i])`$ on uniform addresses and tables of weight $h$ it has zero row and column means. Its row Gram matrix, averaging over tables, has diagonal one and off-diagonal $-1/(m-1)$ by permutation symmetry and zero column sums. With both spaces given probability inner products, the associated operator times its adjoint is therefore $1/(m-1)$ times the projection off constants. Choose orthonormal zero-mean address functions $`e_j`$ for $`1\le j\le m-1`$ and set $`g_j(b)=\sqrt{m-1}\,\mathbb E_i e_j(i)K(i,b)`$. These table functions are zero-mean and orthonormal, and

```math
K(i,b)=(m-1)^{-1/2}\sum_{j=1}^{m-1}e_j(i)g_j(b).
```

Adjoin $`e_0=g_0=1`$. For a bit $s$ the density of conditioning a block on $`z_i=s`$ is $`1+\psi(s)K(i,b)`$ relative to its unconditioned law. This is zero on a mismatch and the reciprocal bit probability otherwise. Multiply over the free coordinates. With $J$ a multi-index of basis choices, $`S_J`$ its nonzero positions, $`E_J,G_J`$ the tensor products, the conditional average of the free factors is

```math
\sum_J \langle u,E_J\rangle\langle v,G_J\rangle \prod_{i\in S_J}\frac{\psi(z_i)}{\sqrt{m-1}}. \qquad (4)
```

Both tensor families are orthonormal across **all** indices, including different supports. By Bessel and Cauchy–Schwarz the sum over $J$ of the absolute products of the two inner products is at most $`\|u\|_2\|v\|_2\le1`$. There is no binomial factor for the possible subsets.

Expand each nonconstant factor in (4) on the two point indicators. Its absolute coefficient sum is

```math
(|\psi(0)|+|\psi(1)|)/\sqrt{m-1}=1/\rho .
```

Hence the weight $`\rho^{|S_J|}`$ exactly cancels this expansion cost. Attach the fixed clause violation to each cube. Equation (3) pays the remaining $`m^{w_A}`$ in (1). Restoring the maximum entry and summing proves the assertion for every partition, even when terms have different labels at the same point. This finite real conversion can enlarge support exponentially and can introduce denominators. It does not preserve integer coefficients, degree, or computational efficiency.

**Sharp clause factor.** Take all $`2^w`$ clauses excluding individual words on $w$ bits. Each base input has its own unique answer, so $`L=2^w`$. Both sides of (1) equal $`(2m)^w`$ by the bare clauses. The two clauses on one bit already force the factor $m$.

## Checks and comparison

[Exact tests](fibres.py) enumerate every nonempty address projection and each target bit for $`2\le m\le10`$. They check the Gram matrix and (3), and compare direct fibre sums with the two-coordinate expansion on signed, nonproduct choices of each factor for $m=6,7$. [Lean](Contraction.lean) checks the orthonormal-family estimate and the weighted coefficient sum in a slice. The tensor representation, sampling, clause event and interpretation as a proof remain written arguments.

The orthogonality mechanism is the one in [Lee and Zhang, ICALP 2010](https://doi.org/10.1007/978-3-642-14165-2_41), [v1, Definition 5 and Theorems 7–8](https://arxiv.org/pdf/1003.1443v1#page=7), following the pattern matrix method. Even $m$ gives a strongly balanced sign matrix after restricting the columns. Odd $m$ here uses a biased contrast. The additional operations are conditioning the **whole identity**, paying the clause projection and expanding each contrast into two literals. The [earlier local estimate](https://github.com/amcnamara/research-complexity/blob/c0e9c9d5fc81e023b2050c8f7887349749ee466e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/rectangles.md) bounds one character at a time on a different grouped input with a separate moment test. Equation (1) takes arbitrary base mass as input on the ungrouped Index relation. Priority and independent review remain open.
