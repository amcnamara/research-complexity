# Which costs really require a quadratic host?

The [order certificate](routing.md) gives $`\Theta(n^2)`$ tetrahedra. Disjointness already certifies its lower bound. Here are two ways to relax the model, and an explicit cost for sharing nonlinear price computations.

## Keep only the labeled ties

Allow a fixed vector of arbitrary real observations per label, of length $k$. For every signed direction on a response hull $P$, allow any new affine price on those $k$ observations producing exactly the same maximizing labels. This even allows a different nonlinear choice of the entire new price per direction. Then $`k\ge\dim P`$. Integer directions suffice for the lower bound when $P$ is rational. This statement also applies with many representatives per label if one can fix one representative per label that wins whenever its label wins.

Indeed choose a flag of nonempty faces from a vertex to $P$ with $`\dim P`$ strict inclusions, by descending through facets. Every face of a rational polytope is exposed by some integer direction by adding scaled rational active facet normals, with zero for the whole polytope. Pull the winning-label sets across. The induced faces in the observation hull are the convex hulls of the corresponding vectors. They are nested and each inclusion is strict since a newly winning label strictly lost at the preceding face. Thus their dimensions must increase at each step. Conversely, coordinates on the affine hull suffice, so this count is exact for unrestricted fixed observations.

For the [full dictionary and faces](faces.md) the counts are as follows. Here $`m=|I|\ge2`$ in the mixed row, $`j=|J|`$, and $`c,w`$ count retained bit-bit and bit-exit products.

| Object | Affine dimension |
|---|---:|
| $`H_n`$ | $`13\binom n2`$ |
| Correlation endpoint | $`n+\binom n2`$ |
| Perfect matching endpoint | $`\binom n2-n`$ |
| Mixed display | $`m+\binom j2+(m-1)j+c+w`$ |

For the first two rows evaluate an affine equality on the all-zero assignment, then on every singleton and finally on the two endpoints of each product. All coefficients vanish. For perfect matching, the $n$ row equations are independent since pairwise sums of vertex weights can all vanish on a complete graph with at least three vertices only if the weights are zero. A coefficient vector $u$ constant on perfect matchings must have equal sums on the three pairings of any four vertices by matching the rest identically. In particular $`d=u_{1k}-u_{2k}`$ is independent of $`k\ge3`$. Set $`p_1=(u_{12}+d)/2`$, $`p_2=(u_{12}-d)/2`$ and $`p_k=u_{1k}-p_1`$. The four-vertex identities give $`u_{ik}=p_i+p_k`$ on every edge. This also follows from the general Edmonds–Lovász–Pulleyblank formula as quoted in [Beck, Haase and Sam, Theorem 10](https://arxiv.org/pdf/0711.4151#page=4).

For the mixed display, the $j$ matching-row equations are independent because each has its own exit variables. In an affine equality first set every matching row to an exit. Vary one row between exit $i$ and another while independently toggling bit $i$. The mixed difference forces that product's coefficient to vanish if present. All products of this form vanish from the equality in succession, including when every cross product is retained. Changing one exit now forces all exit prices in each row to be equal. Replacing any two exits by an internal pair forces that edge price to be the sum of the two row prices. Subtract those multiples of the row equations. The remaining equality on free bits and bit-bit products is trivial by the singleton and pair test.

**Loop overlap.** Permit repeated, intersecting closed edge walks, with moved-sheet counts individually priced. In a simplicial triangulation with $T$ tetrahedra and at most $B$ tetrahedra at a vertex there are at most $4T$ vertices, each with at most $3B$ neighbors. At most

```math
4T\sum_{l=1}^L (3B)^l
```

nonconstant candidate walks have length at most $L$, even counting open walks and starting points. Repetitions can be priced by their total weight. Basing by conjugation changes no moved count. Thus even demanding only the perfect matching endpoint and its ties forces $`T=\Omega_{B,L}(n^2)`$. This bound uses affine pricing of the individual readings. Computing arbitrary extra features of the entire vector would change it.

**Without length or incidence bounds.** For the entire $`H_n`$ there are $`2^{2n^2-n}`$ distinct binary assignment labels. In any connected closed triangulated integral homology three-sphere with $T$ tetrahedra and $V$ vertices, there are $2T$ triangles and $`V+T`$ edges by Euler characteristic. The non-tree edges give $`T+1`$ group generators. Every five-sheeted action lands in $`A_5`$ since the sign factors through trivial first homology. There are at most $`60^{T+1}`$ based actions, even before imposing the triangle relations. Hence

```math
T\ \ge\ (2n^2-n)/\log_2 60-1 .
```

The counting argument needs distinct readings across assignments and allows multiple covers per assignment. It does not give the same quadratic conclusion for either endpoint by itself.

## A price for a single scalar encoding on the finite grid

For comparison with [the integer message bound](discrete.md), allow $b$ fixed observations in addition to all old readings and any affine price on them. Send also one arbitrary scalar depending on the full objective. A single shared circuit of affine and binary maximum operations on this scalar supplies further prices, with any **fixed affine readout of its gate values per label**. Let $g$ be the number of physical maximum gates. Reuse, all affine operations and how the scalar itself is formed are free. For the ternary tie probes let $`s=r-\mathop{\mathrm{rank}}\nolimits D`$ as in the message proof. For $`s\ge1`$ one must have

```math
2^g(2s+1)\ge 3^s .
```

Indeed fixing the chosen side of each maximum gives at most $`2^g`$ affine formulas for the joint output. Ties may be settled consistently either way. Restrict to the tests with zero pivot entries and eliminate the fixed observations by the same linear operation as in the [planar case](discrete.md#two-real-prices-and-selectable-completions). On one branch, $s$ affine functions of one scalar have at most $s$ isolated zeros, contributing at most $`2s+1`$ sign patterns including zeros. Functions identically zero cost none. All $`3^s`$ patterns are needed.

For exact individual scores on the integer box this strengthens to $`2^g\ge (2A+1)^{s-1}`$. On each branch the residual vector lies in an affine line or point. One nonconstant coordinate separates the points on a line, so there are at most $`2A+1`$ distinct grid points on it. The same reasoning with $h$ scalars gives $`2^g\ge (2A+1)^{\max(0,s-h)}`$ by selecting coordinates injective on each affine image. This does not count maxima performed in label-specific computations absent from the shared circuit. It does not lower-bound support-only evaluation. Compare [the separate integer grid control](https://github.com/amcnamara/research-complexity/blob/8e0f035f80cf01af184f3055a595c36b63bc3979/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/redesign-control/grid.md), where a scalar with growing precision suffices if its decoding is paid.

## Replay

[dimension.py](dimension.py) does exact integer elimination with row rescaling on the actual displayed coordinates. It obtains dimension 78 for the order-four full hull. The matching and correlation pairs are $`(2,10),(9,21),(20,36)`$ at orders four, six and eight. At order 22 the two-port, three-port and unprojected mixed ranks after subtracting the affine constant are $`219,223,289`$. The latter tests use a base point, single changes of exit, single introduced matching edges, singleton and pair bits, and single bit-exit changes. No enumeration of general mixed configurations is needed.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host
python3 -B "$d/dimension.py"
```
