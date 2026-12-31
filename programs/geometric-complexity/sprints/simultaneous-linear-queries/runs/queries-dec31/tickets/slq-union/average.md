# Average support on any subspace suffices

**CONSTRUCT · unrestricted equivalence.** The two tests in [binary.md](binary.md) can be complemented by one that allows arbitrary data subspaces and charges the average support. The cost on the original problem is still a worst-case union of readings for all outputs.

For $`E\subseteq\mathbb R^{m\times j}`$ of dimension $`d\gt0`$, suppose a dictionary of $L$ real linear forms on $E$ answers **every** sign query $x$ exactly for every $`W\in E`$. Write $`c(x)`$ for the number of distinct indices in the common list, chosen independently of the data. Let $`s=\mathbb E_x c(x)`$ for uniform independent signs. Then

```math
 \boxed{\quad T(u)=\Omega(u^2/\log u)
 \quad\Longleftrightarrow\quad
 d=O\big(s\log_2(2L)\big)\ \text{uniformly for such schemes}.\quad} \qquad (12)
```

One direction follows by restricting original full schemes to differences of bit inputs. We prove the other by turning any sequence with unbounded ratio on the right, passing to a subsequence where it tends to infinity, into a strict upper bound along an explicit sequence on the left.

Two difficulties are that arbitrary row mixing can send signs outside the alphabet, and changing row signs can send $W$ outside $E$. We use many copies of $E$ in a larger output space, with only signed permutations on the query side. This changes the two-sided spanning method of [TENSOR, (3)](https://github.com/amcnamara/research-complexity/blob/e77b3df41e19edac6404eaef412664d3ebc3fd6f/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive/amplification.md). We give the new spanning proof in full.

## First crop the dimensions

Signs span the full input space, so $`d\le L`$. Retain the rows and columns of $d$ pivot positions on $E$, extending back by the inverse of this restriction when storing the readings. To make a sign query $x$ on retained rows, fill the other rows by a fixed sign vector $b$. Also query $`-x`$ with the **same** fill. Half the difference cancels the missing rows. Some choice of $b$ gives expected total cost at most $`2s`$, by averaging independent uniform retained and omitted signs. Discard unwanted outputs. Thus we can assume $`m,j\le d\le L`$ at this constant loss. In what follows $s$ is the mean after cropping.

## A balanced family of row maps

Let $a$ be the smallest power of two at least $m$. Take $a$ sign vectors of length $m$ as the rows of the first $m$ columns of a Walsh matrix of order $a$. The columns are orthogonal, since distinct binary characters sum to zero against each other. Compose each diagonal sign matrix with each of the $m$ cyclic shifts, obtaining $`b_0=ma\le2m^2`$ signed permutations. For any matrix $X$ of side $m$, averaging $`P^\top X P`$ over the family yields $`(\mathrm{tr}(X)/m) I_m`$. The signs kill the off-diagonal entries and the shifts average the diagonal.

Choose

```math
 J=2m^2 j,\quad
 p=b_0\left\lceil\frac{3mJ}{d b_0}\right\rceil,\qquad
 3mJ/d\le p\le4mJ/d,
```

the upper bound following from $`mJ/d\ge2m^2`$. Repeat the family uniformly to get $`P_1,\ldots,P_p`$. There exist fixed real $`J\times j`$ matrices $`Q_l`$ such that

```math
 \sum_{l=1}^p P_l E Q_l^\top=\mathbb R^{m\times J}. \qquad (13)
```

To prove it, take a nonzero $`m\times J`$ test matrix $Z$ of rank $t$. For each $l$, the condition of annihilating $`P_l E Q_l^\top`$ under the matrix inner product imposes

```math
 \dim\{Z^\top P_l M:M\in E\}
```

independent linear equations on $`Q_l`$. Let $H$ be the orthogonal projection onto the column space of $Z$. Replacing $`Z^\top`$ by $H$ does not change the kernel. On an orthonormal basis $`M_1,\ldots,M_d`$ of $E$ the sum of the squared Frobenius norms $`\sum_i\|H P_l M_i\|_F^2`$ is at most this dimension. Indeed one may rotate the basis to start with the kernel and the remaining basis vectors have image norms at most one. Summing over the independent variable blocks $`Q_l`$ gives at least

```math
 \sum_i\sum_l\|H P_l M_i\|_F^2
 =\frac{pt}{m}\sum_i\|M_i\|_F^2
 =\frac{ptd}{m}\ \ge 3Jt\gt(m+J)t \qquad (14)
```

independent constraints. The equality uses the averaging identity and $`\mathrm{tr}(H)=t`$.

Here is the simultaneous choice over all $Z$. Factor $`Z=AB^\top`$ using $`(m+J)t`$ parameters. For every rank $t$ and possible nonsingular minor of order $`(m+J)t+1`$ in the constraint matrix, solve those equations for that many entries among the $`N=pJj`$ entries of all $`Q_l`$. By Cramer's rule every bad choice is in one of finitely many images of rational maps with at most $`N-1`$ parameters, on the domains where the chosen minor is nonzero. Each such image lies in the zero set of a nonzero polynomial. In fact the monomials of degree at most $h$ in the $N$ coordinate functions number $`\binom{N+h}{N}`$ and, after clearing a common denominator to power $h$, lie in the polynomial space of degree $`O(h)`$ in at most $`N-1`$ variables. For large $h$ there is a nontrivial dependence. The product of the finitely many nonzero polynomials cannot vanish everywhere over the reals. This proves (13).

## From average to worst case

For a sign mask $`\sigma`$ let $`D_\sigma`$ be its diagonal matrix. Equation (13) still holds after left multiplication by $`D_\sigma`$. Fix a linear choice of preimages of the matrix units and extend linearly. Thus any $`m\times J`$ data matrix $U$ has the fixed linear decomposition

```math
 U=\sum_l D_\sigma P_l M_{l,\sigma}(U) Q_l^\top,\qquad M_{l,\sigma}(U)\in E.
```

For each mask used, store the given dictionary on each of these $p$ matrices. For a request $x$, the corresponding lists recover

```math
 U^\top x=\sum_l Q_l M_{l,\sigma}(U)^\top(P_l^\top D_\sigma x).
```

Every inner request is a sign word. The sum of their list sizes has expectation $`ps`$ over a uniform mask for **each fixed** $x$, regardless of correlations among the words. Thus $`m+1`$ fixed masks suffice to ensure that every $x$ has some mask of cost at most $`2ps`$. Indeed the probability of failure is at most $`2^m 2^{-(m+1)}`$ by Markov's inequality and independent masks. Choose one successful family before storage. Given $x$ choose the cheapest mask from the list sizes alone, and read only that mask's union of lists. The right-side recombinations require no further readings. There are no free measurements of the original matrix. In fact $s$ is positive since the inputs span and $`d\gt0`$.

The new storage $`L'=(m+1)pL`$ is polynomial in $L$ and the cost is at most $`8mJs/d`$. Use a sum of two sign queries for a bit query. This gives test 1 of [binary.md](binary.md) with full dimension $`mJ`$ and cost times $`\log_2(2L')`$ at most

```math
 O\left(mJ\,\frac{s\log_2(2L)}{d}\right).
```

To see that the lengths grow, for any fixed nonzero $`W\in E`$ an output with nonzero column is nonzero on at least half the sign cube by flipping one sign. Thus $`s\ge1/2`$ before cropping. An unbounded ratio requires unbounded $L$. Apply the signed lifting in [binary.md](binary.md) at $`u=(2L')^8`$. The full original alphabet, cubic storage and worst-case cost follow there. In particular (12) permits a construction to charge an activation by its probability, since $`s=\sum_l\Pr_x(l\text{ is read})`$. No independence of activations or fixed output directions is required.

## Scope of the amplification

The requirement of success on every word is important in (12). If only a fraction is cheap, a complete scheme with a sufficiently cheap fallback is still needed to bound the mean. [The dense-sign test](binary.md#from-a-dense-sign-family-to-all-signs) instead permits missing words on full data spaces. [DIMENSION's grid lemma](https://github.com/amcnamara/research-complexity/blob/048643d44f75d821aeab8025d7d38e65a9946549/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/density.md) treats partial coverage on the original integer grid. The three hypotheses differ. The estimates above do not by themselves construct a sequence with unbounded ratio.

### Adverse case for mixing the two hypotheses

Take even $m$, $`j=m^2`$ and

```math
 E=\{[y,\mathbf1 c^\top]: y\in\mathbb R^m,\ c\in\mathbb R^{j-1}\},
 \qquad d=m+j-1.
```

Every row and column is needed for injective coordinate restriction. Store the $`L=d`$ independent coordinates. On balanced signs just the $m$ readings of $y$ recover all outputs. These words have fraction $`\binom m{m/2}/2^m\ge1/(m+1)=\exp(-o(m))`$ since the central binomial coefficient is maximal. Their cost satisfies $`m\log_2(2L)=o(d)`$. On **every** unbalanced word, including the all-positive one, the output

```math
 (x^\top y,(\mathbf1^\top x)c)
```

has rank $j$ as a linear function of the data. Thus even a new dictionary needs $j$ readings on each such word. At most half the signs are balanced, by flipping the first sign, so the mean cost of any complete scheme on this space is at least $`j/2`$. This refutes a conversion from the partial-coverage estimate to the mean estimate on the same space. The density method in [binary.md](binary.md) uses **full** matrix data. The example supplies no lower bound for the original grid.
