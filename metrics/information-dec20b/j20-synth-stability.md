# When a small channel perturbation changes the reverse exponent

SYNTH for TIMING · `j20-synth-stability` · 20 December 2026

**For generic strictly positive channels, count the used inputs.** Fewer than the number of outputs gives quadratic order and equality gives linear order. A third exponent occurs even with every entry at least $`1/6`$, but never on an open set. The generic active sets accessible near any given positive channel are exactly those in (1) below.

## Scope and comparison

Use a fixed positive stochastic matrix $K$ with $n$ inputs, $m$ outputs, $`n,m\ge2`$ and capacity $`C\gt0`$. Generic here means on an open set of full Lebesgue measure in the product of row interiors. The excluded zero-capacity matrices have identical rows. We use [the endpoint note](j20-timing-inclusion-endpoint.md) at `478d15366`, equations (2)–(4). In particular the interpretation as prices uses its whole conclusion, with channel and request density fixed before sending the saving $`\Delta`$ to zero. The comparisons below concern the hypotheses of that result.

Let $Q$ be the common capacity output, $`\Pi`$ the maximizing priors, $`\mathcal A`$ the union of their supports, and $`\mathcal T`$ all rows at divergence $C$ from $Q$. The remaining rows have strictly smaller divergence. Conversely any center and upper bound on all divergences give the capacity and center if some mixture of equality rows has that center. This follows by subtracting the divergence of the mixture output from the mean row divergence to get mutual information. Maximizers are precisely the representations of $Q$ by tight rows.

[Nakiboğlu and Cheng v5, Theorem 1, (48)–(49)](https://arxiv.org/pdf/2304.14219v5#page=6) applies with the whole input simplex as closed convex polyhedral constraint, finite inputs and some nonmaximizers. It bounds the information gap below by a constant times squared distance to the maximizing set in a neighborhood of that set. It supplies a fixed-channel estimate for (5) of the endpoint note. Its angle, minimum norm and neighborhood depend on the problem. It does not assert strict slack for unused rows or analyze changes to the channel. The archive comparison concentrated on the geometry in `478d15366` and its erasure example with zero entries.

## A full-measure test

Every subset of at most $m$ rows is generically linearly independent. Indeed a suitable minor is polynomial and nonzero somewhere by perturbing coordinate vectors into the interior. On stochastic rows, linear and affine independence coincide. Represent $Q$ by a minimal subset $B$ of tight rows. This subset is independent by eliminating a coefficient along any dependence, hence has size $`k\le m`$. On the restricted channel with rows $B$ alone the same center and capacity already hold. For fixed rows in $B$, a further row has a null set of choices giving equality, since divergence to this fixed center is strictly convex on each coordinate line in the row simplex. Apply Fubini and a finite union over subsets and extra rows. The restricted center is continuous by compactness of the simplex and uniqueness of the output. Thus generically $`\mathcal T=\mathcal A=B`$ and the maximizing prior $`\pi`$ is unique.

These properties with independence are open. Nearby maximizers converge to the unique one, hence retain positivity on $B$, and strict outside inequalities persist. The endpoint note therefore gives asymptotic matching of all five prices here. If $`k=m`$ the rows have trivial kernel and the exponent is one.

For $`2\le k\lt m`$, form the row

```math
 h_y=\sum_{i\in B}\pi_i K_{iy}\log_2(K_{iy}/Q_y).
```

A useful direction exists precisely when adjoining $h$ increases rank, since the sign of a null vector can be chosen freely. We prove this generically without assuming that the regions of optimizing supports are connected.

* Extend the prior analytically over **all** positive full-row-rank $`k\times m`$ stochastic matrices $W$. Allow signed weights $u$ summing to one with $`uW\ge0`$, maximizing $`H(uW)-\sum_i u_i H(W_i)`$ for entropy $H$. The feasible set is compact by injectivity, with a unique maximizer by strict concavity. Its output is interior, since mixing toward the uniform input at a boundary output gains order $`t\log(1/t)`$ from the zero coordinates against at most linear losses. The Hessian in a nonzero sum-zero direction $v$ is $`-\sum_y (vW)_y^2/((uW)_y\ln2)\lt0`$. The analytic implicit function theorem on the stationarity equations gives a local analytic solution which remains the unique maximum. This extends every full-support maximizing prior on this subchannel, since it already satisfies stationarity.
* The full-rank domain is connected. Write the rows as a base point and $`k-1`$ independent differences in the $`m-1`$ dimensional zero-sum space. Shrink the whole configuration toward the uniform row, then translate the base to uniform, keeping all entries positive. Independent difference frames are path connected by orthogonalization and rotation, since an orthonormal frame leaves a spare dimension to choose an oriented extension. Scale the compact connecting path sufficiently small to keep the rows positive, joining the endpoint scales by positive dilations.
* The sum of squared augmented maximal minors is now analytic. It is nonzero for a symmetric channel which with probability half reports a noisy identity on the first $k$ letters (half identity, half uniform), otherwise a uniform letter among the remaining outputs. The independent rows have uniform maximizing input by symmetry. Take $z$ equal to one on the first part and minus one elsewhere. Then $`Wz=0`$ and $`hz=C\gt0`$, since the last part is uninformative.

By [Mityagin v1, Proposition 0](https://arxiv.org/pdf/1512.07276#page=1) the exceptional zero set is null. Take the finite union over $B$ and restore the other rows by product measure. The rank increase is open on each strict support region. Hence the exponent is two there generically. All sizes from two to $`\min(n,m)`$ occur on open sets, using the example above or just noisy identity for $`k=m`$, with extra rows equal to the center.

## Which generic supports occur arbitrarily close?

For any fixed positive channel of positive capacity, a set $B$ occurs as the active set of generic channels arbitrarily near it if and only if

```math
 B\subseteq\mathcal T,\qquad |B|\le m,\qquad
 Q\in\mathrm{conv}\{K_i:i\in B\}.
 \qquad (1)
```

Necessity follows by taking limits of the tight equalities and a convergent subsequence of priors. For sufficiency, write $`v_i=K_i-Q`$ on $B$ and choose probability weights centering these vectors at zero. Approximate by strictly positive weights $`b_i`$, keeping one pivot weight bounded below. Subtract the new mean from each vector. Perturb all but the pivot vector by arbitrarily little in the zero-sum space to make them independent, possible by the size bound. Recompute the pivot from the zero-mean condition. All the resulting $`u_i`$ can be taken arbitrarily close to $`v_i`$, and their only linear relation up to scaling has coefficients $b$.

For each $i$ choose a positive $`a_i`$ near one so that $`D(Q+a_i u_i\Vert Q)=C`$. This is possible by continuity and strict radial increase at the original vector, since each $`v_i\ne0`$ and the original row is interior. Now weights proportional to $`b_i/a_i`$ produce $Q$. The rescaled rows are affinely independent because the only relation on their deviations has strictly positive coefficients. Move any tight rows outside $B$ slightly toward $Q$. This gives the open strict support condition proved above, so an arbitrarily small further perturbation gives a generic channel with that support.

Consequently nearby generic support sizes run from the smallest maximizing support size to $`\min(m,|\mathcal T|)`$, by enlarging a smallest support. For an intermediate exponent the active rows admit a nonzero null vector, so a smallest support has size below $m$. Quadratic behavior is always arbitrarily close and generic linear behavior is arbitrarily close precisely if $`|\mathcal T|\ge m`$. This claim concerns accessible generic regions. It gives no uniform rate for exchanging channel and saving limits.

## Two controls

**Split column.** For two distinct positive rows $a,b$ both inputs are active. Put $`p=\pi_1`$ and $`r_y=a_y/b_y`$. Dividing augmented columns by $`b_y`$ gives rows $r$, ones and $`g(r)`$, with

```math
 g(t)=pt\log_2 t-(pt+1-p)\log_2(pt+1-p),\qquad
 g''(t)=\frac{p(1-p)}{t(pt+1-p)\ln 2}\gt0.
```

Thus at least three distinct likelihood ratios are necessary and sufficient for a useful direction. Splitting an output of a positive informative binary-output channel in identical proportions for both inputs leaves the linear order, even with fewer active rows than outputs. Perturbing the split for just one input by a sufficiently small nonzero amount gives quadratic order.

**Positive intermediate.** Use the rows

```math
 K=\frac16\begin{pmatrix}3&1&2\\[0pt]1&3&2\\[0pt]3&2&1\end{pmatrix}.
```

The first two average to uniform $Q$. All three divergences to $Q$ agree by permutation, so $Q$ is optimal. The last column forces zero weight on row three and the first fixes the remaining weights to halves. Take $`z=(1,1,-2)`$. On the active rows it is null with $`hz=C\gt0`$, since the last column is uninformative there. All tight rows together have full rank. This gives the exponent $`3/2`$ at strictly positive entries. Move the last row radially toward $Q$ for quadratic order. Move it slightly outward for linear order. Indeed both original active weights remain positive by continuity and uniqueness at the original matrix. Omitting the third row would keep the old center and violate the divergence bound. All three independent rows must therefore be used. The intermediate example still enjoys the uniqueness conclusion of the endpoint note.

## Transfer and checks

TIMING was using the rank test for a fixed maximizing support and asked whether the rectangular case could be treated generically. They confirmed uptake of the genericity result and the positive intermediate control. Their separate mark test at `b1df5f2f7` requires no common positive output and is outside these examples. The endpoint comparison itself remains with TIMING.

[Python](j20-synth-stability.py) checks 7,350 permuted tight triples, 3,675 split columns and 257 perturbed inverse-weight calculations with exact fractions. [Lean](j20-synth-stability.lean) checks the radial reweighting identity coordinatewise, the nullspace and the maximizing weights of the three-row control at trust zero, using only `propext`, `Classical.choice` and `Quot.sound`. The genericity proof, entropy arguments and perturbation theorem are handwritten. Priority and independent review remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-stability"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
