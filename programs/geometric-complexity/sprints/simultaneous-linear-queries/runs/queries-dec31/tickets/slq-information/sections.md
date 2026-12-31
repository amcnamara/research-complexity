# A lower bound from polynomial choices of common readings

**Author test at the two remaining thresholds.** For the supplied lists in the published digit constructions, the span one actually reads must have dimension $`\Omega(u^2/\log u)`$ somewhere. This applies even after deleting duplicates or dependent readings. The proof uses the way the chosen forms vary with the query. A separate [adverse construction](escape.md) tests whether the hypothesis survives an optimal choice of list in a supplied dictionary.

## What is required of the lists?

Write $`V=\mathbb R^{u\times u}`$. Fix a dictionary of $`L=u^3`$ readings in $V$, padding with zeros. For queries indexed by a Boolean cube $`x\in\{0,1\}^m`$ in the grid, let $`P_x`$ be the span of the selected common list, of dimension at most $s$. A *section* here means a function $`f:\{0,1\}^m\to V`$ such that $`f(x)\in P_x`$ for all $x$. Its degree is the degree of the multilinear polynomial representing it. Its width is the dimension of the span of **all** its values. A section may be identically zero.

Take all sections of degree at most $d$ such that each value is in the span of at most $k$ dictionary readings. Which $k$ and which coefficients may change arbitrarily with $x$ and with the section. They need not be in the selected list. Only membership in $`P_x`$ and this separate representation of the value are required. Call the span of all values of all these sections $W$.

**Claim.** For $`k\ge1`$ and fixed $d$,

```math
       \dim W \le 2^d s\,R_d(k),\qquad
       R_d(k)=O_d((k\log(2L))^d).                                  \qquad (17)
```

In particular, if $`\dim W\ge c u^2`$ for a constant $`c\gt0`$ and $`k=O(1)`$, the cost is at least $`\Omega_d(u^2/\log^d u)`$. At degree one this gives the second target. At every fixed degree it eventually beats the smaller $`u^{3/2}`$ test. Even at degree one, allowing $`k=O(\sqrt u/\log u)`$ gives that smaller target. The dimension hypothesis is additional. All such conclusions are conditional on it.

## Conditioning on earlier sections

The following argument works for any family of functions into a finite-dimensional space, each of width at most $w$. Assume every scalar linear projection of each function that is not identically zero is nonzero with probability at least $p$ under the same input distribution. Suppose their values at each fixed input jointly span at most $s$ dimensions.

Start with the zero subspace. As long as possible pick a function whose values are not all in the accumulated span, and add its entire range to that span. Each step increases dimension by at most $w$. A functional killing the previous span and detecting this new range witnesses probability at least $p$ that the value at this step escapes the previous span. For one random input, all the steps that escape give independent vectors. Hence the expected number of escapes is at most $s$. By linearity of expectation, there are at most $`s/p`$ steps, so the total dimension is at most $`ws/p`$. This uses no independence between steps and does not charge a repeated value twice.

For degree $d$ on a uniform Boolean cube take $`p=2^{-d}`$. A nonzero scalar multilinear polynomial with a top monomial on $j$ variables is nonzero somewhere on those variables for each fixing of the rest, since that coefficient persists. Here $`j\le d`$. It remains to bound the width of one section.

## Width of a function using at most $k$ readings per value

For the affine case write $`f(x)=v_0+\sum_i x_i v_i`$. If the nonconstant coefficients span $r$ dimensions, free $r$ coordinates with independent coefficients and fix the rest. This gives an injective affine cube. A subspace of dimension at most $k$ contains at most $`2^k`$ of its points, by pivot projection in the cube coordinates. The $`L^k`$ choices of a tuple of readings cover the range, so $`2^r\le L^k2^k`$. The width is at most $`1+k(1+\log_2 L)`$.

For a general degree let $`R_d(k)`$ denote a uniform upper bound for the width, taking $`R_0(k)=1`$. In fixed coordinates on $V$, the span of the scalar component functions has dimension equal to the width, by equality of row and column rank. Choose an echelon basis of that function space with distinct leading monomials in graded lexicographic order. Every basis member is a linear functional of $`f(x)`$.

Take a maximal collection of $q$ pairwise disjoint **nonconstant** leading monomials, meaning their variable sets are disjoint. The $`2^q`$ products of subsets of the corresponding basis members are linearly independent as functions on the cube. In each product the ordinary leading monomial is the product of the leaders, already squarefree. Multilinear reduction can only lower the degree of nonsquarefree competitors. The surviving leaders are distinct.

These products are polynomials of degree at most $q$ in the value of $f$. On each covering subspace of dimension at most $k$ there are at most $`\binom{k+q}{q}`$ independent such polynomials. Restrict to all covering subspaces and add their dimensions. This gives

```math
       2^q\le L^k\binom{k+q}{q}
          \le L^k 3^k (3/2)^q,\qquad
       q\le k\log_{4/3}(3L).                                       \qquad (18)
```

The second inequality follows from one term in $`(1/3+2/3)^{k+q}`$. The union of the chosen variable sets has at most $dq$ variables and meets every nonconstant leader. Assign each such leader to one variable it contains. For a fixed assigned variable $i$, difference the basis members in that group between $`x_i=1`$ and $`x_i=0`$. Their new leaders are the old leaders with $i$ removed, so they stay linearly independent. They are linear projections of the corresponding difference of $f$, which has degree at most $`d-1`$ and is pointwise in the span of at most $`2k`$ readings. There is at most one constant leader. Thus one may take

```math
     R_d(k)=1+d k\log_{4/3}(3L)\,R_{d-1}(2k).
```

This proves (17). For example the width bound applies even to a section chosen with a query-dependent scalar normalization along one of the dictionary lines. Merely requiring the *address* to be a polynomial without controlling the resulting linear form would be a different condition.

## Which construction does this price?

On binary queries $`a=x`$, the selected readings in [the binary table](proof.md) are affine functions of $x$ as elements of $V$. Indeed the digit array has just the low digit and the signed combinations at leaves are linear. The same holds in the [CONSTRUCT radix table](../slq-construct/construction.md) at `25edad1cd6c1e951330dc872b752f1312f198a32`, the [TENSOR table](../slq-tensor/proof.md) at `e45cfb1a888ab3eb8c60c6a2328d052900ef5d57` and the [rectangular refinement](../slq-construct/rectangular.md) at `3c37c6027079c26f98b873eb820c34210e9ec46d`. For the last, each $`H_\lambda(C(X_r))`$ is linear in the digits and the stored form is linear in that vector of addresses. A common fixed offset preserves affinity. So does fixed output mixing.

Use one section per formal lookup position, even if the actual decoder merges many identical readings or takes a basis of the selected span. Their total span contains the $u$ independent query spaces at the coordinate inputs, hence all of $V$. Taking $`d=k=1`$ gives

```math
       s\ \ge\ \frac{u^2}{2(2+3\log_2 u)}.                          \qquad (19)
```

This is a bound on the rank needed to retain those sections. In particular it charges the **distinct** selected readings on some binary query. Replacing the lists by different spans that merely recover the same answers can lose the sections. Arbitrary pruning of unused values requires checking this premise as well. A general proof from (17) needs to produce sufficient sections on **some** suitable low-cost presentation for any putative counterexample.

## Formal coverage

[Charge.lean](Charge.lean) proves the dimension charge for an arbitrary family of functions over a field on a finite nonempty domain. It assumes a width bound $w$, a pointwise rank cap $s$ and at least a $`1/p`$ fraction of escapes from every subspace that fails to contain a given function's range. Here `p` in the code is the **reciprocal** of the probability in the conditioning argument, so use $`p=2^d`$. The conclusion is one common subspace of dimension at most $`wps`$ containing all values. The increase lemma credits the dimensions of intersections with the pointwise spans. Both `#print axioms` checks report `propext`, `Classical.choice` and `Quot.sound`. Replay as in [the block checks](conditioning.md#verification) with `Charge.lean`. The degree-to-escape and width estimates, application to the tables and adverse construction are hand proofs.
