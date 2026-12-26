# Complete grids and sparse incidence

Use [the selection theorem](selection.md) under its assumptions. In this file $s$ denotes the typical star size. Thus $`s=\Theta(\sqrt k)`$ and $`R=P/k`$. Replacing $`\sqrt k`$ by $s$ there changes fixed constants only. In particular any upper bound $`O(s^{1-\delta})`$ on local list size for fixed $`\delta\gt0`$ allows $`L=s^{\delta/2}`$ for large sizes.

## Disjoint complete grids

Make each grid a vertex class. A requirement can disperse its $`O(s)`$ stars through many grids. If within each grid it uses at most $`s^{1-\delta}`$ of them, (8) gives $`D(E)=\Omega(R\ln k)`$ for the whole event. It suffices that a constant fraction of the pivots have such a list in **their own** grid at the chosen broken requirement. The list can use arbitrarily many of its other stars in other grids, up to its total budget.

There is also a result when most of a support is in a bounded number of grids. If at most $`k^{1-\epsilon}`$ labels lie outside their union, each deletion there has a certificate covered by those grids and the scattered labels. Each grid has size $`O(k)`$, so [the scattered-exception estimate](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/exposure.md#certificates-with-scattered-exceptions) gives the same conclusion if a fixed positive fraction of the pivotal labels break such requirements.

These tests have a joint consequence. Suppose $`D(E)=o(R\ln k)`$ along a sequence. Use **any fixed** lists of at most $`Cs`$ stars covering the supports. Fix $`\delta,\epsilon\gt0`$ small and an integer $`h\ge1`$. For all but a vanishing fraction of the words in $E$, all but $`o(P)`$ pivotal labels have the following properties for **every** broken requirement.

* More than $`s^{1-\delta}`$ stars of its list are in the grid of the label.
* Its support has more than $`k^{1-\epsilon}`$ labels outside every union of $h$ grids.
* It has more than $`k^{1-\epsilon}`$ simultaneous pivots at this word.

Indeed a violation on any fixed positive fraction of labels costs $`\Omega(R\ln k)`$ by the preceding tests and [the deletion estimate (7)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md). Divide by the mass of $E$ and let the fixed fraction decrease. At a given requirement only $`Cs^\delta`$ grids can qualify for the first property. Thus a putative violation on disjoint complete grids must combine concentrated pivotal labels and substantial dependence outside a bounded collection of grids.

## Two different geometries

The two incidence examples of [the array](array.md#incidence-and-labels) illustrate why the natural classes of the complete example cannot simply be assumed on the sparse example. In the first copy there are $`n_0=s^3`$ vertices per side and $`b^2=s^4`$ edges. In a complete component every edge is internal to a class on $`2s`$ vertices. On the graph of triples, every partition of the vertices into classes of maximum size $`\mu n_0`$ has at most
```math
\left(\mu+\sqrt{2/s}\right)b^2 \qquad (11)
```
internal edges. The same bound applies just to the classes of size at most $`\mu n_0`$ of an arbitrary partition.

For completeness, the sparse example is a Wenger graph. In the notation of [Cioabă, Lazebnik and Li, Theorem 2.1](https://arxiv.org/pdf/1402.3341#page=4) use the point $`(x,y,z+xy)`$ and line $`(t,y+tx,z+tx^2)`$ in characteristic two. Their two incidence equations hold, and the point relabeling is invertible. The bound below uses just the second singular value $`\sqrt{2s}`$ for $`W_2(s)`$. Here is a direct derivation. Let $M$ take a function on columns to its sums over the neighbors of each row. On functions $`f(t)\chi(ay+b'z)`$ of the three column coordinates, for a fixed nontrivial additive character $`\chi`$ of the field, it acts on the first coordinate by the matrix
```math
(\chi(t(ax+b'x^2)))_{x,t}
```
and preserves the character in the other two. These character spaces are orthogonal and complete by the finite character sum, since a nonzero multiplier permutes the field. The constant character gives the all-ones matrix. Otherwise the inner product of two rows of the displayed matrix is $s$ if $`ax+b'x^2`$ agrees at the two indices and zero otherwise. Every fiber has size at most two by the degree bound. The squared norm is thus at most $`2s`$. This gives, for row and column sets $`U,V`$,
```math
e(U,V)\le s|U||V|/n_0+\sqrt{2s|U||V|},
```
by splitting off the constant functions. Sum over the small classes and use $`\sum\sqrt{|U||V|}\le n_0`$ to obtain (11).

## When even choosing the classes after the word fails

For the complete example, use each component as one original bundle. For the graph of triples take any original grouping of the rows into bundles. Consider precisely the conserved vector (1). Fix $`\rho\gt0`$ and any $`L\to\infty`$. Even allowing **arbitrary partitions of the original stars after the word is known**, the conditional fraction of $E$ where $`\rho P`$ pivotal labels have both endpoints in one class each and certificates covered by at most $`s/L`$ stars of their own class is $`o(1)`$. This even allows unlimited stars outside that class and a separate cover per deletion. The assertion is about full, unrestricted certificates before any bits are exposed.

First, uniformly for any vertex partition, very few first-copy edges can be internal in small intersections of a bundle with a class. Write $`F_{pj}`$ for the set of edges of bundle $p$ with both endpoints in class $j$. Given fixed $`\eta\gt0`$, choose a constant $`\zeta\gt0`$ so that for large sizes
```math
\sum_{p,j:\ |F_{pj}|\lt\zeta b}|F_{pj}|\le\eta b^2 . \qquad (12)
```

* In a complete component let $`x_j,y_j`$ count its rows and columns of class $j$. Then $`|F_{pj}|=x_j y_j`$ and $`\sum_j\sqrt{x_jy_j}\le s`$. The small terms total at most $`\sqrt\zeta\, b`$ per bundle.
* For triples use (11) on the restriction to the first copy with $`\mu=\eta/4`$. At most $`2/\mu`$ larger classes remain. The small terms in those classes contribute at most $`(2/\mu)\zeta b^2`$, so a sufficiently small $`\zeta`$ suffices.

Second, a certificate for a regular pivotal deletion in bundle $p$ must include all but at most $`su`$ original zeros of that bundle. It has to force $`H_p\lt r_j`$ in (1), where here $j$ denotes the rank index. The bundle holds at least $`b-r_j-su+1`$ forced zeros after deletion since at most $`su`$ ones can go to exported wires. The original word has at most $`b-r_j`$ zeros in the bundle. Allowing for the deleted bit gives the stated bound. Thus a class and bundle with even one such certified deletion as above contain at most
```math
s^2/L+su=o(b)
```
original zeros in $`F_{pj}`$, since any star touching one of those internal edges belongs to the class. This argument uses only the primary pool, regardless of the other probes.

Finally take $`\eta`$ small compared to $`\rho`$ and remove the negligible irregular and private contributions as in [the mass count](array.md#actual-deficit). By (12) a success on $`\rho P`$ labels needs disjoint sets $`F_{pj}`$ of size at least $`\zeta b`$ with total size $`\Omega_\rho(b^2)`$ and each containing a vanishing fraction of zeros. At any fixed partition there are at most $`b/\zeta`$ sets of that size, so summing over their subcollections costs at most $`2^{b/\zeta}`$. A specified union of this size has at most one fourth zeros with probability $`\exp(-\Omega_\rho(b^2))`$ by independent fair bits. There are at most $`(2bs)^{2bs}=\exp(o(b^2))`$ partitions of the first-copy vertices. This covers all partitions even if choices on the second copy are adaptive. Sum, restore the irregular exception and divide by (2). This proves the conditional claim.

The obstruction is compatible with the actual logarithmic deficit. Even on disjoint complete grids, (8) for dispersed labels cannot be assumed to explain it. On the sparse graph, (11) additionally limits how many labels can be internal when the classes are small.
