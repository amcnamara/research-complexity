# Face count, upper limit and the charge to one pair

Use the notation of [the array construction](diagonals.md) and [the matching comparison](matching.md). There are $`q=9m/2`$ matching rows and $`e=\binom q2`$ actual row-pair coordinates. The affine dimensions of the old and aggregate hulls are $`d_0=e+qm-q+3m`$ and $`d_0+1`$. Logarithms are base two.

## The size of the jump

Let $`p\ge2`$ be the largest power of two with $`1100p\le m`$, for sufficiently large $m$. Then $`p\gt m/2200`$. The construction gives

```math
\log f(K)\ge \log B_p
=\log(p!)+2\sum_{j=1}^{p-1}\log(j!)
=p^2\log p-O(p^2).
```

Indeed the diagonal lengths sum to $`p^2`$ and $`\log(j!)=j\log j-O(j)`$. The correction $`j\log(p/j)`$ is $`O(p)`$ per diagonal. The lower bound uses prices of polynomial magnitude and a **fixed** aggregate price. Varying only the ordinary row-pair entries suffices. It even works on one fixed face. By contrast [the old price count](matching.md) is $`d_0+\Theta(m\log m)`$ on the entire old hull.

For the upper bound let $`K_3`$ display all three products separately. We bound both counts at once.

```math
\log f(K)\le\log f(K_3)\le e\log m+O(m^2).
```

The first inequality is projection. For the second, pull all prices back to the reduced chart. At each matching row at most one exit is special, namely a designated exit with a product. For a fixed price record the nonempty subset of best **ordinary** exits at each row, allowing all ties, in at most $qm$ bits. The other ordinary prices can be ignored. Whenever an ordinary exit is used, replacing it by another ordinary exit changes only that row's ordinary price. It cannot create a conflict since repeated exits are allowed. Hence one can identify all ordinary exits of a row, price the resulting option by their maximum, and keep just the row pairs, bits, special flags and products. The ordinary indicator is one minus the matched incidence and special flag, so it can be omitted affinely. Given the face of this smaller hull and the recorded menus, lift every ordinary choice independently to all its best labels. This recovers precisely the original winners. The argument would fail for a shared capacity on exit labels.

The smaller hull has at most $`e+7m`$ binary coordinates. Every nonempty face has a relative interior point equal to the mean of $`H=e+7m+1`$ vertex occurrences. Choose affinely spanning vertices and repeat one to fill the list. Any supporting equality at this mean holds at every chosen vertex by positivity and thus on the whole face. Distinct faces have disjoint relative interiors. Record the **sum** of these occurrences. The $`7m`$ non-edge sums give at most $`(H+1)^{7m}`$ choices. The $e$ edge sums are nonnegative integers with total at most $`Hq/2`$, since each generator uses a matching. Thus

```math
 f(K_3)\le 2^{qm}(H+1)^{7m}\binom{e+Hq/2}{e}.
```

The logarithm of the binomial is at most $`e\log m+O(e)`$ by the factorial estimate. This proves the upper bound. It uses only integer coordinates and the support restriction within each generator, with no assumption on the precision of exposing prices.

Consequently $`\log f(K)=\Theta(m^2\log m)=\Theta((\dim K)\log(\dim K))`$. The total number of printed old host readings, including redundant ones, is also $`\Theta(m^2)`$. This gives the same growth relative to their count. The constants in the lower and upper leading terms have not been matched.

**Precision of the query itself.** A fixed dictionary and deterministic interpretation of an input string as one complete exposed face require at least $`\log B_p-O(1)`$ bits in the worst case just to distinguish the order family. With $`O(m^2)`$ explicitly listed price fields of equal width and no other order-dependent input this forces $`\Omega(\log m)`$ bits per field of capacity. The rank construction attains both orders of magnitude. This is a bound on distinct query descriptions, independent of the size of the two fixed formulations. Recovering only a support value is weaker. The unperturbed rank prices can even have the same maximum because the empty array label wins for all of them.

## Tests of the mechanism

* **A sparse list of row pairs.** If only $s$ of the possible matching edges are allowed, after counting menus the smaller chart has at most $`s+7m`$ entries. Repeating the centroid argument without the matching sum bound gives $`\log f\le qm+(s+7m)\log(s+7m+2)`$. Thus $`s=O(m^2/\log m)`$ cannot give superlinear growth relative to the original quadratic dimension. This tests edge deletion with the other readings retained. Arbitrarily projecting an unrestricted dense row system need not amount to forbidding the hidden edges.
* **Few third labels.** Suppose the aggregate uses only a prescribed set of $k$ of the third products. Partition by the $k$ corresponding bit values. Each part is a face, and there the new coordinate is an affine function of old flags. Every exposed face is determined by its possibly empty intersections with these parts. The log count is at most $`2^k\log(1+f(K_0))`$, and is also bounded by the full-list estimate. In particular bounded $k$ cannot give the jump. Conversely one may place the path labels of the array construction inside any prescribed $k$ with $`k\ge1100p`$. All other labels are pinned and their ports forced to non-own exits. Omit the third disagreement terms outside that set. This gives $`\Omega(k^2\log k)`$ for growing $k$. It suffices for a superlinear count if $`k\sqrt{\log m}/m\to\infty`$. The smallest growth rate of $k$ that suffices is unresolved.
* **Projection and individual observations.** Keeping just the original edge readings on the constructed face gives the convex hull of the diagonal subcubes, with only one allowed nonempty diagonal per generator. The full ordered simplices need the additional height in their exposing prices. In fact in the pure edge projection an exposed face containing the empty choice and every successive prefix must contain the entire image. Subtracting successive tied prices sets every edge price to zero. In the full construction the same height is read by the same old product slots for every order. The new aggregate binds them consistently.


## Arbitrary common addition and recoding

Let $`K+Q=R`$ for any nonempty polytopes in the same coordinates. The [face inequalities](matching.md#mixed-two-port-comparison) imply

```math
 f(K)\le f(R)\le f(K) f(Q).
```

Every one of the $`B_p`$ witnessing directions still gives a different **positive** face, even when the negative faces vary. This uses the whole exposed sum face. There need not be a canonical label for each individual sum point. The [approximate comparison](robust.md) survives small error without requiring any decomposition by labels.

For a direct comparison put the old hull in the same ambient space by appending zero. If the same $Z$ is added, then $`\log f(K_0+Z)\le\log f(K_0)+\log f(Z)`$, while the new side retains its lower bound. Thus additions with $`\log f(Z)=o(m^2\log m)`$ cannot close this count gap. Arbitrary additions can. For instance $`Z=K+K_0`$ gives the same face count on both translated comparisons, since weighting either summand twice still realizes exactly the same pairs of faces with common exposing direction. This observation is solely about normal fans. It offers no cheap description of $Z$, whose count is already large. With a supplied formulation of $Z$ a literal common addition to a pair pays two copies and one coordinate addition per output per side.

Invertible affine changes preserve every face, and affine embeddings are enough on the hull. A linear projection may merge faces. For a replacement of coordinate $T$ on this mixed hull by one fixed meridian order or normalized self-linking as in [aggregate-cost](../aggregate-cost/result.md), the old singles stay available and the conversions are affine with nonzero slope. The face counts and every maximizing configuration, including its whole cover fiber, persist. The signed slopes are applied **after** the nonnegative aggregate has been measured. The host comparison uses the hypotheses of that construction alone. The counting argument requires no geometric assumption.

For a pair, transform both sides linearly and add any translation only to the positive side. Transport prices by transpose and keep the scalar offset. The original XOR conversion uses $m$ new incidence terms and bounded entries. The single-order and fixed-order charts use at most $`O(\log m)`$ bits per coefficient and a common polynomial scale. The disjoint row wiring and the displayed labels use $`O(m^2)`$ entries and $`O(m^2\log m)`$ indexed bits. The underlying host, when used, still has $`\Theta(m^2)`$ tetrahedra with the stated bounded stars. No marking depends on the rank orders. Arbitrary dense transformations must pay their actual wiring and bit costs. Precision statements apply to transported price boxes, with the scalar error scaled if prices are rescaled. Arbitrary nonlinear recoding of known bits would include multiplication and changes the class of affine objectives.

## Inequalities even with a free starting system

A polyhedron with $r$ inequalities and arbitrary equations has at most $`2^r`$ nonempty faces. Each is determined by the subset of inequalities tight at a relative interior point. This holds for unbounded polyhedra as well. A formulation projecting onto $R$ therefore needs

```math
 r\ge\log f(R)\ge\log B_p=\Omega(m^2\log m).
```

This is an absolute scalar-pair charge on the positive side alone, strictly larger in order than a dimension floor. It makes no assumption that a lift reveals any individual generating configuration. It does not prove a difference between the **minimum** extension sizes of the two mixed problems.

More generally take any fixed base polyhedron $A$, allow free real variables, arbitrary equations, $r$ additional inequalities on everything jointly and an arbitrary affine projection onto the positive side. A nonempty face before projection is determined by a face of $A$ and the subset of additional inequalities tight at a relative interior point. Indeed the original tight rows specify exactly the smallest face of $A$ containing that point's base projection. Together with the new tight rows and all equations they specify the full face. Free variables contribute only a whole-space factor. Thus

```math
 r+\log f(A)\ge\log B_p .
```

The same holds under [the support error guarantee](robust.md). Take $A$ to be the **actual** old hull, the old perfect matching polytope in [matching.md](matching.md), or a Cartesian product of boundedly many such systems. Even with that grant, $`\Omega(m^2\log m)`$ additional inequalities are needed. This reuse comparison charges faces of the granted polyhedron. Substituting an arbitrary unknown extension of the old hull for the hull itself can increase that budget.

For perfect matching primitives on fixed graphs with a total of $s$ labeled edges and $v$ vertices, the corresponding necessary inequality is

```math
 r+s+v\log(2v)+O(v)\ \ge\ \log B_p .
```

This includes equations coupling different graphs and arbitrary sharing of their coordinates. In particular with $`v=O(m)`$ and no extra inequalities it forces $`s=\Omega(m^2\log m)`$. A simple graph alone needs $`v=\Omega(m\sqrt{\log m})`$ by the quadratic edge bound. A fixed collection of graphs used through linear projections fits this test. Direction-dependent graph design or nonlinear transformations of the input prices need not fit it.

Finally, the log face count itself has an upper limit of order $`m^2\log m`$ for this display. The obstruction cannot grow beyond that by counting its faces, even if every third product is supplied separately. Nothing here rules out larger polynomial sizes.
