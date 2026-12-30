# The first comparisons of a minimum split-graph support

**Structural lemma for the binary control.** Let $`H`$ be a simple graph on $`d`$ vertices. Suppose a signed scalar graph for the support of its stable-set hull uses exactly $`d`$ physical binary maxima. Use free affine operations, all real prices, arbitrary sharing and the same recession convention as in [the group bound](groups.md). In any topological order, the first gap up to sign and positive scale is one of

* the price of a vertex $`i`$ whose neighbors form a clique,
* the price difference of adjacent $`i,j`$ with equal **closed** neighborhoods.

The latter pair are called true twins. After orientation, the suffix with that first bit zero still gives a dimension-minimum representation on deleting $`i`$. This is a necessity for actual comparisons in every minimum graph.

## One translated layer

Use the triangular equations before (2) of [the group bound](groups.md). The hull has full dimension by the empty set and singletons. The raw rows $`L_g`$ span since an annihilated price would give zero width. Thus $`d`$ is a lower bound and equality makes $`L`$ invertible. As in [the raw spanning tree argument](../binary-ancestors/tree.md#a-spanning-tree-with-raw-directions) at `f71967663872f154e5793101304ffe06f70b329c`, one can prescribe every gap value by setting $`w=L^{-1}(s-N[s]_+)`$. Every strict word occurs on an open set. Substitution gives a vertex $`p=l+L^\top\delta`$. Every vertex occurs since one can move inside its open winning region to strict gaps, and $`\delta`$ is unique given the vertex. Indeed the inverse from gaps to prices is continuous, and the map from prices to gaps is continuous as well.

At fixed later bits, the two choices of the first bit give

```math
 p_0=l+\sum_{g\gt1} L_g^\top\delta_g,\qquad p_1=p_0+r L_1^\top,\qquad
 r=c_1+\sum_{g\gt1}N_{g1}\delta_g .                                     \qquad (13)
```

In a cell passing the first hinge, $`L_1 w\gt0`$ and $`p_1`$ wins over or equals $`p_0`$, so $`r\ge0`$. Some $`r`$ is positive by full dimension. All positive values agree since binary differences along a fixed oriented line are identical. Normalize the gap by positive scaling so the possible values are zero and one, allowing the constant one. The function $`r`$ is affine on vertices as $`\delta`$ is. The first coordinate $`\delta_1`$ of the adjoint is also affine and binary there.

Orient the first comparison so $`\delta_1=0`$ at the empty set. Reversal replaces the hinge by $`h_1-s_1`$ and $`\delta_1`$ by $`r-\delta_1`$. This merely exchanges the two endpoints when they differ. The set with $`\delta_1=1`$ is nonempty. Every such vertex translates by the fixed $`-L_1^\top`$ to one with $`\delta_1=0`$. The images are **exactly** the vertices in the zero layer where $`r=1`$, by (13) and the freedom to switch the first bit.

## What a binary translation permits

The function $`\delta_1`$ has zero constant term. Its value on a stable set is the sum of its singleton values, each zero or one. Some singleton $`i`$ has value one. Its translated image omits $`i`$, since otherwise the sum could not vanish. Thus the $`i`$th entry of $`L_1`$ is one, and every vertex in the one layer contains $`i`$. Conversely every stable set containing $`i`$ lies in that layer. [First.lean](First.lean), theorem `literal`, verifies this deduction with the translation and binary values as hypotheses.

Write the singleton image as $`S`$. No nonneighbor of $`i`$ is in $`S`$, since translating the stable pair consisting of $`i`$ and that nonneighbor would give a coordinate two. Hence $`S`$ is a stable subset of the neighbors. Put $`R=V(H)\setminus N[i]`$, with $`N[i]`$ the closed neighborhood. The images are exactly $`S\cup I`$ for stable $`I\subseteq R`$. In the zero layer the affine binary function $`r`$ indicates precisely this family.

* If $`S`$ is empty then $`r`$ is one at the empty set and zero at every singleton neighbor of $`i`$. Two nonadjacent neighbors would give value minus one on their pair. Thus the neighbors form a clique, and $`L_1`$ reads price $`i`$.
* Otherwise $`r`$ vanishes at the empty set. Since $`r`$ attains one, some singleton is an image, forcing $`S=\{j\}`$. On the zero layer $`r`$ is then membership of $`j`$ by its singleton values. Every vertex in $`R`$ may accompany $`j`$ and no other neighbor of $`i`$ may do so. Thus $`N[i]=N[j]`$, and $`L_1`$ reads price $`i`$ minus price $`j`$.

The zero layer consists of all stable sets after deleting $`i`$. Its affine hull is the coordinate hyperplane $`p_i=0`$, and by (13) the output row $`l`$ and later raw rows vanish in coordinate $`i`$. Indeed the differences of the zero-layer vertices already span that hyperplane and are in the span of the $`d-1`$ later rows. Fixing the first bit to zero therefore allows the remaining prices to be arbitrary, taking price $`i`$ sufficiently negative. The suffix with the first hinge removed computes exactly the smaller support. It has $`d-1`$ physical maxima and invertible remaining raw matrix.

**Scope.** This also implies that an induced cycle of length at least four precludes equality. Neither a simplicial vertex nor one member of a true twin pair can be essential to keeping such a cycle. A simplicial vertex cannot occur, and a deleted twin on the cycle can be replaced by its mate since the two cannot both occur. The exclusion already follows from [the cycle argument](../full-reading/matching.md#apply-the-obstruction-to-cycles) and [face restriction](../full-reading/strict.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` by applying them to the induced cycle. The proof here needs the identity of the first gate, which the face count does not specify.

## Consequence for a split graph

Use a clique of options with prices $`Z`$ and an independent set with prices $`x`$. Write the cross adjacency as a binary matrix $`W`$ with options indexing rows. Include a zero row for the baseline when measuring row distances. If the minimum Hamming distance between these rows is at least $`b+2`$, **every** dimension-minimum graph starts with $`b`$ distinct independent-coordinate hinges, after positive scaling and orientation. In fact each deletion removes one column. In the first $`b`$ steps all option rows are distinct and still have at least two neighbors in the independent set. No option can therefore be simplicial. Distinct options cannot be true twins, independent vertices are not adjacent, and an option with two independent neighbors cannot be a true twin of an independent vertex.

Here the comparisons really are on original prices, even before earlier substitutions. To see this, suppose gate $`g`$ removes independent coordinate $`i`$. In its smaller graph the layer calculation says that its raw gap is $`x_i`$ and its coefficient before the bit is

```math
 r_g=c_g+\sum_{k\gt g}N_{kg}\delta_k
      =1-\sum_j W_{ji} p_{Z_j}.                                          \qquad (14)
```

The right side tests whether $`i`$ is available at the chosen option, including the baseline. The formula persists in the full graph. The earlier removed vertices only change independent coordinates, and the later adjoints depend only on later bits. In particular $`p_{Z_j}`$ is the same as in that suffix. Comparing coefficients in the full-dimensional adjoint coordinates gives $`N_{kg}=-\sum_j W_{ji}L_{k,Z_j}`$ for $`k\gt g`$. This is zero when $`k`$ is a later gate in the prefix, since its raw row also reads only an independent price. Thus no earlier hinge term enters any prefix gap. The corresponding $`\delta_g`$ is just membership of $`i`$ in the actual vertex. The earlier zero-layer argument kills the independent coordinate in all later raw rows.

All orientations and scalings used here preserve the gatewise residual products up to a swap of the two slots. Under scaling, the forward rows scale and their backward coefficients scale reciprocally. For a reversal, use $`[-s]_+=[s]_+-s`$ throughout later affine forms. This exchanges the two forward rows and, for each substituted continuation, exchanges the two backward coefficients $`r-\delta,\delta`$. The formal contributions at other gates are unchanged by this substitution, as can be checked by treating each earlier hinge output as a free scalar. Uniform independent slot marking and keeping both slots of a gate are invariant under these exchanges.

The dimension-minimum hypothesis matters. With extra rows one can lose both invertibility and the ability to prescribe the first bit while fixing the other bits. This argument supplies no such compulsory prefix for a general larger budget.
