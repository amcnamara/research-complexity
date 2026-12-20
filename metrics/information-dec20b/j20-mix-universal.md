# Universal mixtures of binary interaction models at the parameter-count scale

MIX · `j20-mix-universal` · start `321d94a86` · 20 December 2026. Hand proof, finite checks and partial Lean. This concerns **every strictly positive target**, a different question from [the particular weighted band family](j20-mix-containment.md) at `e7aace6b2`. Independent verification and priority open.

## Claim and resource

On $N$ visible bits write $`\mathcal E_{N,k}`$ for the positive laws proportional to $`\exp f(x)`$ with $f$ any real multilinear polynomial of degree at most $k$. This is the full binary order $k$ interaction family. Write $`M(N,k)`$ for the smallest number of such laws sufficient to represent **every strictly positive law exactly** by a convex mixture. Each target can change the weights and all the laws. There is one latent label, arbitrary private randomness, and no restriction on graph, coefficients other than finiteness, or computational time. The input is the law itself. There is no training or sample access requirement.

For $`2\le k\le N`$ put $`V(N,k)=\sum_{i=0}^k\binom Ni`$ and $`t=\lfloor\log_2(\lfloor N/k\rfloor+1)\rfloor`$. Then

```math
 \left\lceil\frac{2^N}{V(N,k)}\right\rceil \le M(N,k)\le 2^{N-kt} .\qquad (1)
```

In particular for every fixed $`k\ge2`$,

```math
 M(N,k)=\Theta_k(2^N/N^k).\qquad (2)
```

The pairwise case uses order $`2^N/N^2`$ components. With the asymptotic covering estimates below it satisfies

```math
 1\le\liminf_{N\to\infty}\frac{M(N,2)V(N,2)}{2^N} \le\limsup_{N\to\infty}\frac{M(N,2)V(N,2)}{2^N}\le2 .\qquad (3)
```

This is about numbers of components. For fixed $k$ the optimal worst-case fixed-length binary address costs $`N-k\log_2 N+O_k(1)`$ bits. The improvement over an order $`2^N`$ count is polynomial in count and logarithmic in address bits. No sharp integer optimum or matching leading constant is asserted.

**Prior exposure and prediction.** [Montúfar, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) and [Theorem 16 and Remark 17](https://arxiv.org/pdf/1008.0204v4#page=11) were known from the previous ticket. I proposed using two Hamming ball partitions. Before testing, the checkpoint predicted the same mechanism for $k$ parts and flagged possible failure of faciality, independent interpolation, removal of leakage, or priority. The key quantity is a cover by exposed subsets whose entries admit arbitrary log interpolation. It is invariant under coordinate permutations and bit flips. Its product rule below allows **arbitrary dependence** across the parts, provided the required cross interactions are available.

## Lower bound and exposed subsets

The dimension cost is elementary. The square-free monomials indexed by subsets of at most $k$ coordinates give $`V(N,k)`$ parameters including the constant. A single normalized component needs at most $`V(N,k)-1`$. With $m$ components there are at most $`m V(N,k)-1`$ parameters including mixing proportions. The map to the $`2^N-1`$ free target coordinates is smooth. If the parameter dimension is smaller, restrict to bounded boxes and cover each by cubes of side $`\eta`$. The image has vanishing target volume as $`\eta\to0`$ by the Lipschitz bound on each box. Take a countable union. Zero mixture weights are included by allowing all real weights summing to one in this dimension argument. This cannot cover the positive simplex. The same obstruction works for closure of individual components, by stratifying on their finite supports. Indeed the log ratios on a limiting positive support are limits of log ratios on that support, hence still lie in the same finite-dimensional linear space.

For the upper bound call $C$ a simplex face if there are polynomials on the cube of degree at most $k$ with the following properties.

1. A penalty $g$ vanishes exactly on $C$ and satisfies $`g\ge1`$ elsewhere.
2. For each $`x\in C`$ an interpolating function $`f_x`$ equals one at $x$ and zero at every other point of $C$.

All polynomials can be multilinearized on the cube. In the embedding by monomial statistics, the first item exposes the face and the second gives independent columns. The indicator values in item 2 are prescribed **only on the face**. These are the simplex supports behind [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6). Every nonempty subset $`C'`$ of $C$ has the same property. Retain the desired interpolating functions, add $`\sum_{x\in C\setminus C'} f_x`$ to a sufficiently large multiple of $g$ and use finiteness of the cube to keep the penalty at least one outside $C$. This allows overlapping covers to be partitioned by assigning each word to one covering face and dropping empty cells.

If parts have penalties of degrees at most $k$ and interpolation degrees $`l_i`$ with $`\sum_i l_i\le k`$, their Cartesian product is again such a face. Add the penalties and multiply the corresponding interpolating functions. The counts of covering cells multiply. The coefficient of each product is free, so even a table that fails to factor over the parts can be interpolated. This product step would not be justified by simply taking independent distributions on the parts.

## Direct partition into products of balls

On any block with fixed center let $`u_i`$ be the bit indicating disagreement with the center, an affine function, and put $`s=\sum_i u_i`$. For the ball of radius one use

```math
 g=s(s-1),\qquad f_{\rm center}=1-s,\qquad f_{\rm flip\ i}=u_i .\qquad (4)
```

The penalty is nonnegative on all integer values and vanishes exactly at zero and one. Interpolation degree is one. The quadratic exposure is why this reasoning starts at $`k=2`$, even for a single block.

Take $k$ disjoint blocks of length $`b=2^t-1`$ and fix all remaining bits arbitrarily. On one block index the coordinates by the nonzero vectors in $`\{0,1\}^t`$. The coordinatewise sum modulo two of the indices whose bits are one is the syndrome. The zero-syndrome words are centers. A nonzero syndrome identifies exactly the one bit to flip to reach a center, and a zero syndrome needs no flip. Thus the radius-one balls partition the block into $`2^{b-t}`$ sets. This is the usual perfect Hamming partition. The elementary argument establishes the only coding fact needed for (1).

Use the product rule and include a linear disagreement penalty on fixed remaining bits. There are $`2^{N-kb}(2^{b-t})^k=2^{N-kt}`$ cells. Arbitrary scores on each cell use degree at most $k$. For example for two blocks, the cross terms between the affine indicators in (4) fit any matrix of log entries. Since $`2^t\gt N/(2k)`$, the upper estimate has the asserted order once we justify exact positive realization.

## Finite correction for every positive target

The implication from a simplex cover to exact mixtures is prior work. See [Montúfar, Lemma 4 and appendix](https://arxiv.org/pdf/1008.0204v4#page=13) and the fixed-template proof in [Fathi, Proposition 20.4, p. 96](https://zenodo.org/records/24847656/files/Generalized_Simpson_Conversions.pdf#page=96). We provide quantitative bounds that give a contracting iteration. The correction is needed because finite quadratic or higher-order potentials inevitably give positive mass **outside** their assigned cells.

Take a disjoint partition $`C_1,\ldots,C_m`$ as above with corresponding $`g_j`$ and $`f_{jx}`$. Set

```math
 B=\max\left(1,\max_{j,y}\sum_{x\in C_j}|f_{jx}(y)|\right).
```

In the perfect product construction we may take $`B=(2b-1)^k`$ since one block has absolute sum $`|1-s|+s\le2b-1`$. For a positive target table $p$, write $`a=\min_y p_y\gt0`$ and let $`p_x/2\le q_x\le p_x`$. Use the unnormalized component

```math
 R_j(q,y)=\exp\left(\sum_{x\in C_j} f_{jx}(y)\log q_x-\lambda g_j(y)\right), \qquad \lambda=B\log(2/a)+\log(8Bm/a).
```

On its own cell this gives $`q_y`$. Off the cell it is bounded by $`a/(8Bm)`$ since $`|\log q_x|\le\log(2/a)`$. For each $y$ put $`L(q)_y=\sum_{j:y\notin C_j}R_j(q,y)`$. Then

```math
 0\le L(q)_y\le a/(8B),\qquad \sum_x\left|\frac{\partial L(q)_y}{\partial q_x}\right| \le m\,\frac{a}{8Bm}\frac{2B}{a}=\frac14 .
```

Thus $`p-L(q)`$ maps the closed box into itself and is Lipschitz with constant at most $`1/4`$ in the supremum norm. Iteration from $p$ has a fixed-point limit $`q_*`$ in the box. At the limit $`\sum_jR_j(q_*,y)=p_y`$ for every word. Each component has finite coefficients. Its total mass is positive, and using these masses as weights for the separately normalized components gives the exact mixture. There is no limiting infinite penalty in this proof.

With zeros in the target, exact representation by finite positive components is impossible. In closure use the same partition, omit cells of mass zero and realize the conditional table on each positive-mass cell by limits. For example use the subset property to restrict to its positive support, interpolate its log table there and send its exposure penalty to infinity. This also gives arbitrary positive TV accuracy with finite parameters. The count in (1) does not demand a single uniform parameter bound across targets tending to the boundary.

## Transferring a general covering density

Write $`C(n,j)`$ for the least number of closed binary Hamming balls of radius $j$ covering $n$ bits. Let

```math
 \mu^*(j)=\limsup_{n\to\infty} C(n,j)V(n,j)2^{-n}.
```

Overlaps are allowed. The preceding product construction works for $k$ radius-one coverings on balanced blocks, by disjointizing each block and retaining affine interpolation on its assigned subset. The exposure degree is still at most two. The known radius-one density $`\mu^*(1)=1`$ is recorded in [Krivelevich, Sudakov and Vu, after Conjecture 1.1](https://www.ias.edu/sites/default/files/math/csdm/02-03/mkrivelevich_covering_codes_with_improved_density.pdf#page=1). Since $`V(N,k)\sim N^k/k!`$, this gives

```math
 \limsup_{N\to\infty} \frac{M(N,k)V(N,k)}{2^N} \le\frac{k^k}{k!} .
```

In particular (3) follows. A second comparison retains the entire asymptotic radius $k$ covering constant without a factor for separating distances. With $`s\ge1`$ spare coordinates and $`N-s\ge k`$,

```math
 M(N,k)\le C(N-s,k)\left(2^s+k C(s,1)\right).\qquad (5)
```

Indeed on the first $`N-s`$ coordinates cover by balls of radius $k$. A shell of distance $`j\le k`$ about a center is exposed by $`(\sum_i u_i-j)^2`$ and admits interpolation of degree $j$. For a word differing on $J$ of size $j$, use $`\prod_{i\in J}u_i`$. At distance $k$ pin all spare bits individually, paying $`2^s`$ cells per center. At each smaller distance multiply the shell by the radius-one cover on the spare coordinates, paying $`C(s,1)`$ cells. These products use interpolation degree at most $`j+1\le k`$. All product cells are exposed, and the earlier subset argument resolves any overlap, including overlap between different centers' shells.

Take $`s\to\infty`$ with $`s=o(N)`$ and $k$ fixed. Then $`C(s,1)/2^s=O(1/s)`$ even by the elementary perfect partition on a subset of coordinates, and $`V(N,k)/V(N-s,k)\to1`$. It follows that

```math
 1\le \liminf_{N\to\infty}\frac{M(N,k)V(N,k)}{2^N} \le \limsup_{N\to\infty}\frac{M(N,k)V(N,k)}{2^N} \le\min\left\{\frac{k^k}{k!},\mu^*(k)\right\} .\qquad (6)
```

Thus [Krivelevich, Sudakov and Vu, Corollary 1.4](https://www.ias.edu/sites/default/files/math/csdm/02-03/mkrivelevich_covering_codes_with_improved_density.pdf#page=2) gives the additional bound $`e(k\log k+\log k+\log\log k+2)`$ for $`k\ge3`$. [Shapiro, v1, Corollary 1.2](https://arxiv.org/pdf/2605.19094v1#page=1) gives another applicable bound for $`k\ge6`$. The limits take $N$ large first at each fixed order. No converse from a mixture to a covering code is asserted.

## What the comparison establishes

* **Published question.** [Montúfar, v4, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) concerns containment of one finite exponential family in mixtures of another. We specialize the source to the full positive simplex and the receiver to the binary order $k$ model. [Theorem 16 and Remark 17](https://arxiv.org/pdf/1008.0204v4#page=11) give an order-$`2^N`$ universal upper bound at fixed $k$, with several tight special cases. Remark 17 discusses incomplete cover characterizations and possible improvements. It does not pose (2) as a conjecture. The present bounds determine the order in this specialization, without solving the general problem.
* **Closest coding comparison.** [Montúfar and Morton, Lemma 12](https://arxiv.org/pdf/1511.03570#page=10) give full evaluation rank on the appropriate Hamming balls. [Their Theorem 16](https://arxiv.org/pdf/1511.03570#page=13) uses radius $k$ coverage for **dimension** of the tropical model. Full dimension allows a proper subset of the positive simplex. In fact a whole radius $k$ ball has $`V(N,k)`$ independent columns, so the only order $k$ function vanishing there is identically zero. For $`k\lt N`$ it is not a proper exposed simplex face. Separating its shells supplies the missing exposure. Even without (5), covering by the $`k+1`$ shells per center and applying the older simplex-cover lemma recovers the order (2) from standard covering bounds. Equations (4) and (5) give explicit implementations and (6) avoids that shell overhead.
* **Other overlap.** [Montúfar and Morton, Proposition 10(1)](https://arxiv.org/pdf/1211.0932#page=6) already use affine independence of a radius-one ball for prescribing product laws on selected rows of a kernel. The arbitrary table on a product of exposed balls here uses all interactions through the chosen order. The earlier [fixed-template argument](https://zenodo.org/records/24847656/files/Generalized_Simpson_Conversions.pdf#page=96) supplies the box-correction idea. Only the explicit contraction estimate in that step is claimed as a calculation here.
* **Search and priority.** Searches used mixture decompositions, hierarchical models, binary interactions, Carathéodory numbers, Hamming covers and simplex faces. The 20 December search screened the citing titles returned by OpenAlex for [the decomposition paper](https://openalex.org/W1536451449) and [the dimension paper](https://openalex.org/W2252430241), including the recent [Fathi record](https://zenodo.org/records/24847656). These records need not include every edition or later work. Semantic Scholar rate-limited its citation query. I did not locate the same universal count in the checked sources. The order conclusion is a short combination of existing tools. Priority and any implication from other work remain open.
* **Significance.** This is a resource bound in the same exact universal-coverage task, with unrestricted visible interactions through a fixed order, and gives a direct way to transfer future covering-code density bounds. It does not improve a training algorithm, establish practical numerical conditioning, settle the exact leading constant, or imply a general theory for other information tasks.

## Verification

[Exact Python tests](j20-mix-universal.py) check 46 partitions on 131,012 words, 348,160 interpolation values with Boolean degree checks, 64 nontrivial overlapping shell cuts, and 384 positive outside contributions on two rational tables in a correction box. [Lean](j20-mix-universal.lean) checks the radius-one exposure equality and the existence of an exact corrected table from the box and contraction hypotheses at trust zero with standard axioms. The interpolation argument, analytic estimates, coding transfer and dimension calculation remain hand arguments. Reopen on an earlier equivalent guarantee, a gap in realization, or a materially sharper structural result.
