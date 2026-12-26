# Why the new triple matters

Here is a control on the [abelian shift obstruction](twists.md). Earlier classes can have different shift subgroups at different frozen values. Merely knowing that every pair of axes has already occurred together need not bound a new class by a fixed power of the product of the old class sizes. The new class can still expand.

Use three axes $u,v,t$. The first two each have $`2^d`$ labels, assigning each nonzero binary vector of length $d$ once and repeating the first such vector once. For convenience write $u,v$ also for the vectors. Take $`d\ge2`$ even. Let $t$ be a bit. The data group is the additive group of binary $d$ by $d$ matrices. Horizontal moves may change active axes among $u,v$. Vertical moves change $t$ keeping $`x+tuv^\top`$ fixed, where $x$ is the data matrix. All sums are over the binary field.

The following orders hold at **all** fixed values of the other axes.

| Active axes | Dimension of the rectangle subgroup | Order of each class |
|---|---:|---:|
| $u,t$ | $d$ | $`2^{2d+1}`$ |
| $v,t$ | $d$ | $`2^{2d+1}`$ |
| $u,v$ | $0$ | $`2^{2d}`$ |
| $u,v,t$ | $`d^2`$ | $`2^{d^2+2d+1}`$ |

Indeed differences of nonzero vectors span the whole vector space. Holding $v$ fixed, the reachable shifts are all matrices $`wv^\top`$ with $w$ arbitrary. The subgroup varies with $v$. With both axes free we get every matrix unit. The last stage has no new pair, but the order exceeds every fixed power of the product of the first three orders as $d$ increases.

## The classes support bounded-degree expanders

On each active horizontal axis take the eight directed unit-shear moves on a torus of side $`2^{d/2}`$. With both axes active use the union of these two lists. Both the one-axis walk and the average of the two individual walks on the product have a constant gap by the [CF bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L358-L385) and the tensor eigenbasis. If $t$ is active include the vertical involution adding $`uv^\top`$ and flipping $t$. The frozen labels never change. When just one horizontal axis is active the identification $`w\mapsto wv^\top`$ or its transpose identifies the class translations with the vector factor.

For a uniform choice of horizontal labels, let $Z$ denote the translation in this identification or in the full matrix group. For every nontrivial real character $`\chi`$ of the relevant binary group,

```math
|\mathbb E\chi(Z)|\le1/2.
```

A nonzero linear functional on the repeated vector list takes value one with probability between $1/2$ and $`1/2+2^{-d}`$. In the matrix case the character tests the bit $`u^\top M v`$ for a nonzero matrix $M$. With probability at least $1/2$, $Mv$ is nonzero, by considering a nonzero row. Thus the bit is one with probability between $1/4$ and $3/4$.

For clarity, take a real test function $f$ on a class with $t$ active and use a common coset origin for both bit levels. Let $`p_i(x)`$ be the horizontal average at $x,t=i$ and let $D$ be the mean conditional variance of $f$ around these averages. The horizontal gap bounds $D$ by a constant times the horizontal Dirichlet energy. With $x$ uniform, let $E$ be the average squared difference along a vertical move. Adding and subtracting the endpoint values of $f$ gives

```math
\mathbb E_{x,Z}(p_0(x)-p_1(x+Z))^2\le3(2D+E).
```

The character bound diagonalizes the translation average on the mean-zero subspace with norm at most $1/2$. Subtracting the two means, the left side is at least half the sum of the two variances plus the squared difference of the means. Hence $`\mathrm{Var}(f)\le D+3(2D+E)`$ by total variance. Indicators give uniform expansion. The class with $t$ inactive only uses the horizontal bound.

Consequently one can also make hard matching graphs on all four sets of classes. Pad the permutation lists to the same constant length with identities and make them lazy. A common constant power gives absolute nontrivial spectral radius at most $1/2$. Take the union of the four resulting CF blow-ups with one common clone count as in [the slice argument](slices.md#one-ambient-edge-list). Within any one scale the copies are identical by the group translation identifications. The example tests the need for the triple argument, without giving a packing at all scales.

**Finite check.** Run `python3 rectangles.py`. For $d=2,3,4$ it checks the subgroup cardinalities by closure of the tiny additive sets and all 66,061 nonzero matrix tests and 25 nonzero vector tests, including label multiplicities. The odd dimension tests only the algebra. The expansion and blow-up deductions above are by hand.
