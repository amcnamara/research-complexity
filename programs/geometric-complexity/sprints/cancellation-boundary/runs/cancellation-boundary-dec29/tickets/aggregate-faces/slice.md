# Facets and comparisons forced by small price boxes

Use the [support tests](robust.md) for the [matching arrays](diagonals.md), with $`d=p^2`$, $`D=d+1`$ and $`0\le\epsilon\lt1/(8D)`$. All centers agree outside the $d$ row-pair coordinates kept by $`\pi`$. Let $a$ equal this common part with zero array entries. In this note use $x$ for a vector of $d$ prices. The relevant price slice is $`a+\pi^{\mathsf T}x`$. Its boxes have centers $`x_\rho=\pi a_\rho`$ and radius $`1/4`$ in sup norm. They are disjoint by integrality and distinctness. Take the same upper test at each center and lower test on each boundary as before.

**Two consequences.** For any passing pair $`g=h_R-h_Q`$, one fixed image of $R$ in dimension $`d+1`$ has at least $`B_p`$ facets. Separately, even if the approximant is a single arbitrary signed affine and maximum circuit, the number $G$ of physical binary maxima satisfies

```math
 B_p\le 2^{G-d}\binom{G}{d},\qquad
 G\ge d\log_2 p-O(d\log\log(4p)).
```

These claims apply to real coefficients. Both use the **same** price boxes for all candidate representations. The perturbations in the proof choose witnesses after the representation is given.

## Perturb the tilts

For any continuous scalar output $g$ satisfying the tests and any $`\ell_1`$ perturbation $`\|\eta\|_1\lt1/D-8\epsilon`$, the function

```math
 x\longmapsto g(a+\pi^{\mathsf T}x)-(b_\rho+\eta)\cdot(x-x_\rho)
```

has an interior minimum on box $`\rho`$. Indeed the former boundary excess over the center was at least $`1/(4D)-2\epsilon`$ and the change costs at most $`\|\eta\|_1/4`$. The complement of a proper affine subspace is open and dense, and a finite intersection of open dense sets is dense. In particular we may choose the tilt $`b_\rho+\eta`$ outside any finite list of proper affine subspaces. This strengthening needs no relation between the tilts in different boxes. It also works for the finite test with positive diameter bound in [robust.md](robust.md) by subtracting the interpolation loss from the strict boundary excess before choosing the perturbation.

## A fixed projection with many facets

For the pair, exclude the proper subspaces

```math
 \mathrm{aff}(\pi F)-\pi q
```

for every face $F$ of $R$ with $`\dim\pi F\lt d`$ and every vertex $q$ of $Q$. At the minimum the [directional containment](robust.md#a-different-tilt-for-each-order) puts $`b_\rho+\eta+\pi q`$ in the projected positive face for every maximizing negative vertex $q$. Thus the projected positive face has dimension $d$. Now take the linear image

```math
 P_R=\{(\pi r,a\cdot r): r\in R\}.
```

At the minimizing price $x$, the face exposed by $`(x,1)`$ projects onto the same full-dimensional set in the array. Its last coordinate is determined affinely there, so it has dimension $d$. If another price $`x'`$ gives the same face then $`(x-x')\cdot y`$ is constant over that full-dimensional set of array points $y$, hence $`x=x'`$. Distinct boxes give distinct faces. Since $`B_p\ge2`$, the image has dimension $`d+1`$ and all these faces are facets. This also proves the original face bound without using the sign alignment of rank displacements.

For $`R=K`$ and a point negative summand at zero, the central directions themselves suffice. The projected upper facets are simplices, with unimodular array projections by the prefix subtractions. The high count therefore survives one fixed scalar observation in addition to the array edges. The array projection alone loses these ties by [the deletion test](counts.md). The extra scalar here combines many displayed coordinates and must pay for the whole fixed linear form.

## A single scalar output with sharing

Take one finite acyclic graph with signed affine gates, biases and binary maxima, using arbitrary fan-out. Larger maxima count by their reduction to binary gates. A physical gate reused at the same input is charged once. Use the ternary records of [the supervisor's prefix proof](../../reports/2026-12-30-025116-prefix-faces.md#why-a-single-scalar-circuit-must-pay) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. The change here is to force isolated records by local tests even with bounded input prices and nonzero error.

Fix left win, right win or equality at each gate. By substitution in graph order the resulting set in the price slice is given by affine equalities and strict affine inequalities, with affine output. For every nonempty such set of positive dimension choose a nonzero vector $v$ along its affine hull and let $c$ be an affine output gradient on the set. At any point of this set a sufficiently short step in either direction along $v$ stays there. Avoid in advance the hyperplane of tilts $b$ with $`b\cdot v=c\cdot v`$, for every such record. With this choice an interior tilted minimum cannot lie in a positive-dimensional record. Each box consequently contains a point whose exact record is a singleton in the entire slice.

Count incidences between these points and binary winner lists that resolve their ties in either direction. With a binary list fixed, substitution gives a polyhedron in the slice with $G$ weak inequalities. At a singleton point the active comparisons have rank $d$. Indeed their equalities together with strict versions of the other comparisons recover the ternary record by the same substitution, even for reconverging paths. Smaller rank would allow a short segment. Thus there are at least $d$ ties, each independently resolvable. Each of the $`2^G`$ lists contains at most $`\binom{G}{d}`$ such points since a set of $d$ independent active rows determines at most one point. Each point belongs to at least $`2^d`$ lists. Counting proves the displayed bound. If $`G\le d\log_2 p`$, the binomial term has log at most $`O(d\log\log(4p))`$ by the factorial estimate. Larger $G$ already suffices. Use $`\log_2 B_p=d\log_2 p-O(d)`$.

Counting just a single binary choice per point without the active rows could fail. On the line $`\max(0,-x,x-1)`$ admits the same flat winner at both zero and one. Small negative and positive tilts select the two different corners. The equality comparisons distinguish them.

One can also allow value gates for fixed nonempty polytopes $`X_j`$ applied to affine combinations of earlier signals. Record the entire maximizing face at each physical call. For a specified face, tying its vertices and beating all other vertices strictly again gives affine constraints after substitution. The same avoidance proves

```math
 G\log_2 3+\sum_j\log_2 f(X_j)\ \ge\ \log_2 B_p .
```

This counts evaluations at different inputs separately. In particular a bounded number of fixed matching calls with $`O(m)`$ vertices and $`O(m^2)`$ labeled edges contribute only $`O(m^2)`$ by [the matching estimate](matching.md). These statements concern deterministic value gates on one shared graph. They give no charge for an unmodeled oracle that selects graphs after seeing prices or supplies tie-breaking advice. The finite mesh justified for the pair uses its positive width. For a general circuit a sufficient replacement is a Lipschitz bound on its output along the slice, using the same corner interpolation. None of these circuit or facet arguments is formalized.
