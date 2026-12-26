# Six half tilts with a single global list

Take $`m=6`$, $`s=3`$ and $`\epsilon=1/100`$. Each block has $`n\ge1`$ signs. The density relative to fair signs is $`\prod_{i=1}^6(1+X_i/2)`$, where $`X_i`$ is the product of block $i$. Encode negative parity by a one. Each parity vector of weight $j$ has probability $`3^{6-j}/4096`$, with uniform conditional words. The all-zero mass $`\rho=729/4096`$ exceeds $`1/8+1/100`$.

The [list converse](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/hierarchy.md#claim-and-scope) gives, with $`b_n=2^{-n}\binom{n}{\lfloor n/2\rfloor}`$,

```math
K\ge\frac{8\rho-1-8/100}{7\cdot64\rho\,b_n^6(6n-1)}
=\frac{163}{37800\,b_n^6(6n-1)}
=\Omega(n^2).
```

The order follows from the central binomial estimate $`b_n=\Theta(n^{-1/2})`$ for either parity of $n$.

## An independent upper construction

Here is a decomposition directly on six blocks. A row of four decimal labels denotes the corresponding six-bit parity vectors. Select a type with probability its multiplicity divided by 1024 and permute the six block positions uniformly.

| Multiplicity | Vectors | Hamming weights |
|---:|---|---|
| 729 | 0, 1, 2, 3 | 0, 1, 1, 2 |
| 87 | 3, 6, 12, 9 | 2, 2, 2, 2 |
| 135 | 7, 56, 11, 52 | 3, 3, 3, 3 |
| 63 | 3, 5, 60, 58 | 2, 2, 4, 4 |
| 9 | 3, 15, 59, 55 | 2, 4, 5, 5 |
| 1 | 3, 12, 48, 63 | 2, 2, 2, 6 |

Each row has four distinct points whose binary sum is zero. Translating one point to zero leaves two independent vectors and their sum, hence a plane. A uniform point in the permuted plane has the exact target profile. Indeed the weighted histogram of the last column is

```math
(729,1458,1215,540,135,18,1)
=\big(\tbinom{6}{j}3^{6-j}\big)_{j=0}^6 ,
```

and the permutations make every vector of the same weight equally likely. It remains to simulate the law of fair signs conditioned on each such plane, whose density is 16 on its support.

Choose two coordinates on which the plane projects bijectively by taking independent columns of its two direction vectors. Each remaining bit is an affine function of these two bits. This gives four parity equations, each involving at most three blocks. Let $`Y_a`$ be the total **integer** negative count in the blocks of equation $a$. These counts can overlap. A tuple of four count values fixes whether the plane constraints hold. Conditional on a realized admissible tuple the ideal law is uniform over all words realizing it.

Retain only tuples within $`100\sqrt n`$ of each of the four fair means. Under fair signs each count has variance at most $`3n/4`$. By Chebyshev, a union bound and the density factor, the conditional mass lost is at most $`16\cdot4\cdot3/(4\cdot100^2)=48/10000`$. This bounds TV after renormalizing, and the retained set is nonempty.

For each retained tuple $y$, use its conditional probability after renormalization as the weight within this plane. The component is the normalized exponential with score

```math
-(6n+8)\ln(2)\sum_{a=1}^4(Y_a-y_a)^2 .
```

Each count is affine in the visible signs. The score is a finite real quadratic even with overlaps. Every off-tuple word has weight at most $`2^{-6n-8}`$, while at least one on-tuple word has weight one. Conditional on the tuple the component is exactly uniform. Its TV error is thus at most $`1/256`$. The total error is at most $`48/10000+1/256\lt1/100`$.

The type, permutation and realized tuple together make **one** label with precomputed probability. There is no observed tuple or extra random seed. At most $`6\cdot720(200\sqrt n+1)^4`$ labels suffice, giving the claimed order with finite coefficients.

## Cross-checks

The [pinned construction](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/hierarchy.md#six-half-tilts) instead uses [the supervisor's triple pairing](https://github.com/amcnamara/research-complexity/blob/2074e0753552c4a63dc9e6a80fa44363ed196a09/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-060558-three.md#use-two-parity-cells-per-group) twice. In the ordered 64-entry triple profile, each run has length at most 27, so antipodal positions differ. Pairing gives eight distinct pairs. The two equations per pair use counts on at most two blocks, hence each variance is at most $`n/2`$ under fair signs. The density factor is four. With the stated window the loss is at most $`8/20000`$ per triple, and the finite penalty adds at most $`1/400`$. Both triples together spend less than $`1/100`$. Product label probabilities and addition of scores implement the product on the same six blocks.

[planes.py](planes.py) verifies all permuted profiles, solves the plane equations, checks their solution sets and recomputes the converse coefficient. For $`n=1,2`$ it verifies the full finite mixtures by rounding each orbit contribution down to lower-bound overlap. This is rigorous integer arithmetic. Uniform block permutation and invariance under permutations of sites within blocks make each sorted count tuple one orbit on which both probabilities are constant. All tuples fit the window at these two lengths. The calculation checks 11 and 97 tuple labels respectively before expanding permutations. The estimates for all lengths above do not use this enumeration.
