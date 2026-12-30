# Equal scores and loop spectra with different joint choices

GLUE · [Incidence theorem](edges.md) · Candidate counterexample

Take $`s\ge0`$ independent two-choice matches and one five-choice match. There are two rational lifts with the same projected **multiset** of vertices, including hidden ones, and identical permutation cycle types along every observed closed walk. One admits two consistent choices of endpoint labels. The other admits none. Prescribing either system of direct edges forces exactly $`4\cdot2^s`$ base edges to contain projections of hidden vertices at minimum. Each display uses only $`617+2s`$ inequalities. The exact scalar cost after replacement is $`4+s`$ physical binary maxima.

## Matching and the loops

Write $`P=\Delta_4\times[0,1]^s`$, with $`\Delta_4`$ the probability simplex on $`0,1,2,3,4`$. For a simplex of $m$ choices take the bipartite graph on two copies of $`0,\ldots,m-1`$ with the diagonal and both directions between zero and every other index. Its perfect matchings are the identity and the $`m-1`$ swaps with zero. The row at zero identifies the choice. All other edge incidences are affine in that row. Use one component with $`m=5`$ and $s$ with $`m=2`$, retaining just one of the two complementary coordinates in each latter component. This is an affine isomorphism with the perfect matching hull, preserving every signed price up to an affine change of the score, including all ties.

In the simplex at every cube vertex observe the two triangles $0120$ and $0340$. Include all cube edges at each simplex vertex. Each observed edge is an exposed tie. For example price its two simplex indices at one, the others at zero, and use signed unit prices fixing the cube vertex. For a cube edge uniquely select a simplex index and leave the varying bit unpriced. There are six labels at every vertex. Use identity on the cube edges, on $`12,34`$ and on $`01,03`$. The permutations from $0$ to $`2,4`$ respectively are as follows, with labels numbered from zero.

| Display | First generator | Second generator | Jointly fixed labels |
|---|---|---|---|
| A | $`(01)(23)`$ | $`(02)(13)`$ | $`4,5`$ |
| B | $`(01)(45)`$ | $`(23)(45)`$ | none |

These are the [classical six-label actions](../../../../../../GLN.md) from [Bartel and Dokchitser, Example 2.4](https://arxiv.org/pdf/1103.2047v6#page=8). The generators commute and square to the identity. Each nonidentity parity of a word gives a double transposition in both actions. Thus every walk returning to its starting vertex gives the same cycle type in the two displays. The identity edges connect the whole observed graph, so a joint section must be constant and fixed by both generators. The contrast requires two loops. On a single cycle one tests fixed labels of its one product.

Each triangle has nonidentity product. By [the induced-part bound](edges.md) at least two of its edges must be subdivided. These edge sets are disjoint across triangles and cube copies. Attainment uses the three parts $`\{0\},\{1,2\},\{3,4\}`$ times the entire cube. This also proves that a large number of subdivided edges need not reflect independent work.

## A small inequality description with the actual prescribed edges

The vertex construction in [the incidence proof](edges.md) suffices at fixed size. Here we give explicit inequalities on the observed lift itself. They also allow us to compare vertex multiplicities without having to list its vertices.

First omit the cube. Write $x$ for the simplex probabilities and $`t_D=\sum_{i\in D}x_i`$ for the masses of the three parts above. Use six real coordinates $`y_{Dc}`$ per part with

```math
\sum_c y_{Dc}=t_D,\qquad
24 y_{Dc}\ge -t_D,\qquad 24 y_{Dc}\ge -(1-t_D).
```

Over a pure vertex $i$ this leaves just the unit simplex of its part with all other coordinates zero. For each of the four crossing edges $ij$ oriented out of $`i=0`$, put $`B=\{0\}`$ and let $C$ contain $j$. For each of the six prescribed pairs $`(a,b)`$ on that edge put

```math
r=1-x_i-x_j,\qquad H=1-y_{Ba}-y_{Cb}+4r .
```

For each of $`(D,l)=(B,a),(C,b)`$ and each label $c$ impose

```math
\left|y_{Dc}-t_D\mathbf 1_{c=l}\right|\le4H. \qquad (1)
```

There are $`5+36+4\cdot6\cdot2\cdot6\cdot2=617`$ inequalities with free equations. The simplex and row bounds give boundedness. All pure endpoint generators $`z_{i,a}`$ of the incidence proof satisfy (1). For each pair the two specified endpoints have $`H=0`$. Every other pure generator has $`H\ge1`$. Thus the projection is exactly the simplex. A face over either internal edge is the product with the unit label simplex by convexity and the row bounds. This realizes precisely identity there.

On a crossing edge, $`H=0`$ in (1) forces both specified rows to be the chosen unit vectors times their masses. Hence $`y_{Ba}+y_{Cb}=t_B+t_C\le1`$, so $`r=0`$. The face $`H=0`$ is exactly the required joining segment. For each forbidden pair include as a test point the corresponding $`w_{ij,ab}`$ of [the incidence proof](edges.md). It has two masses of $`1/2`$, with entries $`29/48`$ at the selected labels and $`-1/48`$ elsewhere in those rows. The other row vanishes. This satisfies the row bounds. On this edge any prescribed pair misses at least one selected label, so $`H\ge 1-28/48`$. On other crossing edges $`r\ge1/2`$ and the two selected entries sum to at most $`58/48`$. In either case (1) holds since its left side is at most one. The same convex combination of this point and the fiber barycenters as before excludes the forbidden segment. The point need only be feasible for this argument.

## Why the projected vertex multiplicities agree

At a pure vertex the two fibers are identical. At any other $x$ the constraints that distinguish the displays can matter locally for at most one crossing edge. Here is the estimate.

Fix a crossing edge. For a tested row $`(D,l)`$ set $`d_D=t_D-y_{Dl}`$ and $`e_D=5\min(t_D,1-t_D)/24`$. From the row sum and bounds we have $`d_D\ge-e_D`$, and the left side of (1) is at most $`d_D+2e_D`$. Indeed each off-label entry is bounded below by $`-e_D`$ and above by $`d_D+e_D`$ by summing the others.

If $`r\ge\min(x_i,x_j)`$ and $x$ is not pure, then $`r\gt0`$. For both parts, $`\min(t_D,1-t_D)\le \min(x_i,x_j)+r\le2r`$ because they contain opposite endpoints. Thus $`e_D\le r/2`$. For either tested row,

```math
H=1-t_B-t_C+d_B+d_C+4r\ge d_D+7r/2\ge3r.
```

In particular $`4H\gt d_D+2e_D`$. All these constraints are strictly slack, even on the larger set with just the simplex and row bounds. The remaining condition $`r\lt\min(x_i,x_j)`$ requires **both** endpoint masses to strictly exceed every outside mass. At most one edge qualifies. Strict slack persists locally for the other edges, including at equality in the test.

Consequently, near a nonpure $x$, permuting coordinates within one row identifies the two displays over the base. For the one possibly relevant edge use the permutation taking its partners in A to its partners in B. The other constraints are locally redundant by the strict estimates and continuity, also at the image under that permutation. Such an invertible local map preserves extremality, since a point in a nontrivial open segment is already in a short one. Over pure points extremality is exactly extremality in the fiber. This proves equality of the projected vertex multisets for all $x$, and therefore of the number of maximizing lift vertices at every tie.

Now take the product of each display with the same $s$ unit intervals and project identically on them. Product vertices are pairs of vertices and edges vary one factor, by separation of exposed faces. This gives precisely the desired cube transports and preserves the equality of projected multiplicities. In particular two distinct systems arise from actual optimizer faces with each lift fixed before all scores.

## Replacement and exact cost

One can take $`R=2P`$ using either display with doubled projection and $`Q=P`$ using its ordinary description. The lifts work simultaneously at every real price. The negative lift uses $`5+2s`$ inequalities. The combined dimension is $`O(s+1)`$ and the sparse indexed descriptions use $`O((s+1)\log(s+2))`$ bits with constant-size coefficients, by copying the fixed components. At the vertex $v$ the exposed projected pair is $`(2v,v)`$. Over a tied edge the negative endpoints are adjacent, so requiring direct adjacency in each lift separately gives exactly the prescribed relation above. This is an additional rule. Joint optimality alone permits every endpoint choice. Independent tied responses need not have a valid difference, for example $`2v-w`$ for distinct vertices $`v,w`$.

Replacing the positive display by twice the ordinary simplex and cube already erases the extra labels. To keep six choices one can use a product with an ignored six-point simplex, making all transports identity for five more variables in affine dimension and six inequalities. One can also take $`R=P`$ and $`Q=\{0\}`$. Any further common summand cancels from the scalar function. No direct-edge assertion is needed for that operation.

On price coordinates $`(u,v)`$ the answer is

```math
\max_{0\le i\le4}u_i+\sum_{j=1}^s\max(0,v_j).
```

This takes $`4+s`$ binary maxima, maximum depth three, $`O(s+1)`$ wires and constant-bit coefficients. For actual matching prices use each diagonal sum and its single-swap corrections, also linear work across these constant-size components. The following rank argument covers arbitrary real affine gates, biases and sharing. Write each binary maximum as one input plus the positive part of the input difference. Eliminate affine intermediates. There is one raw input linear form per difference in addition to its bias and earlier positive parts. In any direction annihilating those $G$ forms, all positive parts stay fixed along the entire line. The output varies with the same linear slope on every such line. Even bounded absolute error on all real prices forces the same maximum and minimum slope of the target there by taking the two ends to infinity. Hence every such direction annihilates all differences of vertices. Their span has dimension $`4+s`$, so $`G\ge4+s`$. This prices only the scalar, with no promised witness output.

## Check and scope

Run `python3 -B check.py` here. It checks both actions, the $150$ generators per five-choice display from the vertex construction against (1), the exposing equalities and midpoint identities, the projected generator lists on all $31$ nonempty simplex faces, and the possible edge regions on $1815$ nonpure grid points. It does not enumerate the vertices of (1). Their multiplicity comparison is the local argument above. The counting minimum is for the prescribed direct relations alone. Transferring a further cost to scalar evaluation would require a proof that arbitrary replacements must retain or recover them.
