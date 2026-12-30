# What an adaptive support call can pay for

RED · Extension of the [finite comparison count](grid.md) · [Matching checks](controls.py)

## Value calls and shared computation

Keep the grid, target, error and $G$ physical binary maxima of the finite theorem. Also allow calls to fixed nonempty polytope supports. Their arguments may be affine functions of the raw input and earlier signals, including other support values and maxima. Only the scalar value returns. All polytopes and the finite acyclic graph are fixed before testing. The same evaluation may be reused freely. A new evaluation at a different argument is another call.

For a polytope $X$ define its number of vertex and face incidences by

```math
I(X)=\#\{(v,F):v\text{ a vertex of }X,\ F\text{ a face of }X,\ v\in F\}.
```

Include $X$ as a face. Write $`X_j`$ for the polytope at each physical call. Then

```math
(m!)^{bt}\le 2^G\binom{G}{\min(d,\lfloor G/2\rfloor)}\prod_j I(X_j).
```

**Proof.** For a closed branch resolve binary comparisons weakly as before. At each call choose a maximizing vertex, imposing its weak score inequalities against every vertex of that polytope. In topological order the substituted scores are affine on the branch. The regions can now have many inequalities. The [slicing bound](slices.md) is independent of this number.

Keep the binary choices and the chosen vertices fixed. At an interior-box vertex of a section of ambient dimension $s$, record also the **whole maximizing face** of each call. Given the chosen vertex, this determines exactly which of its inequalities are tight. In the slice coordinates those rows are known since all earlier branches have already been fixed. Let $r$ be their joint rank. The remaining tight binary rows must extend that rank to $s$ by the [vertex argument](grid.md#counting-physical-comparisons). Some $s-r$ such rows suffice. For given faces in this section the rank $r$ is fixed, so there are at most $`\binom{G}{s-r}`$ vertices with these records.

Bound that binomial by the displayed maximum. Sum over possible incident faces for each chosen vertex. The sum over all sections for a single branch still costs at most $`(H+1)^d`$ times the per-section record bound, by capacity. Finally sum over the chosen vertices and the binary choices. This gives exactly the stated product. Distinct branches may count the same grid point. The bound allows that overcount.

## Consequences for representations

If $X$ is the image of a polyhedron with $f$ inequalities, then $`I(X)\le3^f`$. Lift $v$ and $F$ to their full preimages inside the polyhedron. They are nested nonempty faces. Each is determined by the inequalities tight at its relative interior. Indeed a point with those same tight equalities can be extended a short distance through the relative interior point while preserving all other inequalities. The face property then puts the point in the same face. Each inequality has three statuses for the nested pair, and projection recovers the pair. Equations are free. Boundedness of the lift is unnecessary when its image is the specified polytope.

Consequently the finite count still gives

```math
G+(\log_2 3)\sum_j f_j\ge (1/4-o(1))bn^2\log_2 n
```

at a balanced split. A network may call one lift and then adapt later prices to its value. This argument does not charge a shared evaluation once per recipient. For a difference of two supplied supports one can even omit the charge on a **subtracted convex function of the original prices**. Move it to the target side and use the convex-addition statement of the finite theorem. It suffices that the final difference meets the error bound. A negative term depending on earlier nonlinear values need not be convex as a function of prices.

In particular if $`|h_A-h_B-h_{C_n}|\le1`$ on the integer box and $A$ has $f$ lift inequalities, use $b=1$, one positive call and $G=0$. This gives $`3^f\ge(m!)^t`$ with no price on $B$. The [supervisor's face argument](../../reports/2026-12-30-025116-prefix-faces.md#why-the-positive-lift-must-pay) gives $`2^f`$ for an exact all-price identity. Here the two supports need not agree with that identity anywhere between grid points. Whole common removal can change both supplied terms. The bound applies anew to any replacement with the same finite guarantee.

## Matching comparison

A perfect matching polytope on $`v\ge2`$ vertices and $a$ labeled edges has at most $`2^a`$ vertices. The [supervisor's odd-cut argument](../../reports/2026-12-30-025116-prefix-faces.md#other-physical-operations-and-the-matching-control) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` gives at most $`2^a(2v+1)^{2v}`$ nonempty faces. Thus

```math
\log_2 I(X)\le 2a+2v\log_2(2v+1).
```

For clarity this uses [Edmonds, Theorem P](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf#page=2). On the degree-one face the odd-set inequalities are odd-cut lower bounds of one. Delete the zero edges of the face, recorded in $a$ bits. Orient tight odd shores away from one root. For crossing shores replace them by their intersection and union if the intersection is odd, otherwise by their two differences. The original cut sum exceeds the replacement sum by twice the edges between the differences in the first case, and twice the edges between the intersection and outside the union in the second. Since the replacement cuts are each at least one, all those extra edges have been deleted. The pairs of tight equalities are therefore equivalent on the remaining graph. The sum of $`|S|(v-|S|)`$ over shores strictly decreases at each replacement. A laminar family suffices. Its inclusion tree with labeled singleton leaves and one root uses fewer than $2v$ nodes. Singleton equations already follow from degrees. A parent index per slot gives the stated bound. This is the supervisor's matching estimate, used here to price the incidence count.

Hence even adaptive scalar matching calls on simple graphs of $O(n)$ vertices cost only $`O(n^2)`$ bits apiece in the count. With $b=1$ and $`G=o(n^2\log n)`$ at least $`\Omega(\log n)`$ such calls are required. This is a size restriction on the call graphs. A much larger graph, free access to witnesses or an unrelated price-dependent choice of graph falls outside the conclusion.

### An exact control on the same type of integer grid

Take $D$ disjoint four-cycles, each with the two perfect matching values $`w_{11}+w_{22}`$ and $`w_{12}+w_{21}`$. Their support sum needs exactly $D$ binary maxima at unit error already on integer radius six, with no other support calls. The upper bound uses the direct comparisons and addition on all signed prices and preserves ties.

For the lower bound set only the first edge price in each cycle to $6$ or $-6$ independently. Two different corners and their midpoint give an endpoint sum minus twice the midpoint value of six per changed coordinate. The inputs are integral and one affine branch cannot contain both corners, since error one allows only four. There are $`2^D`$ corners. This lower bound persists with any convex addition. In a pair with an explicit common summand, removing it restores the exact $D$-gate cost. The control also has $`I(X)=4^D`$, from two endpoints and two incident faces per endpoint per segment.

Run `python3 -B controls.py` here. The checks compare 43,435 pairs of corners through eight cycles and all incidence records through six. They test an integral shear, a shrinking recoding and common removal on all 2,401 radius-three single-cycle inputs, including 231 ties. The proofs of the general counts are hand arguments.
