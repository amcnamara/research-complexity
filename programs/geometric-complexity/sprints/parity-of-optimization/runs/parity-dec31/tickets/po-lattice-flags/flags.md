# A full flag of distinct first changes

**Necessary condition for [signed](../../../../../../OBLIGATIONS.md).** For every valid graph and every fixed topological order there exists one nested flag of generic prices, from the whole correlation polytope down to an edge, with $D$ strictly increasing indices of first-changing maxima. The $D$ residue differences are linearly independent over the binary field. At each of the first $`D-1`$ levels the corresponding change can also be witnessed strictly inside a winner. All statements concern the entire physical prefix, including bypassed computations.

This gives a location requirement at polynomial scale. Following the **same** first change down to some true side already fails at a triangle.

## Exposure and the first index

Use the [sprint model](../../../../SPRINT.md) with $`n\ge2`$, $`D=n(n+1)/2`$ and $`C=C_n`$. Write $`p(x)`$ for the singles and pair products of word $x$. The graph uses just price coordinates and zero, binary sums and maxima with unlimited sharing. Charge each gate once. Require exact output parity on every signed integer price, with no bound on the lattice summand in $`C+2Q`$. We use the [reviewed lattice and wall statements](../po-check/review.md) at `b46df4ee0da53fe7b8cdae180bb7cb3a48c289c5`.

Expose a positive-dimensional face $A$ of $C$ at a relative interior price $u$ of its normal cone. Call this center generic if every exposed wire face is parallel to the direction space $`W_A=\mathrm{span}_{\mathbb R}(A-A)`$, meaning all its differences belong there. This holds off finitely many proper hyperplanes in $`W_A^\perp`$. Rational generic choices and their positive integral multiples suffice. For $`A=C`$ use zero. A refinement is a sufficiently small perturbation exposing a subface while retaining all previous strict exclusions. Thus every wire face shrinks by inclusion. We allow **all** perturbation directions, with generic refinements of a given target subface chosen in its normal cone.

A wire changes at $u$ if its exposed vertices have at least two residues modulo two. Equivalently its slopes on arbitrarily close full-dimensional regions have at least two residues, since every vertex is exposed by a small generic perturbation. A valid output changes at $u$ by the distinct residues of the tied words on nearby open winners. Inputs are constant in this sense. A sum of nonchanging wires cannot change because exposed faces add, and their vertices are sums of vertices. Hence the first changing gate $`i(u)`$ is a tied maximum with two fixed distinct child residues. Its exposed vertices have exactly these two residues. Denote their nonzero difference by $`d(u)`$.

Under refinement the first index can only increase weakly. If it stays equal, the same two residues must occur and the difference stays fixed. In particular at a generic center for $`B\subset A`$ equality requires

```math
 d(u)\in \overline W_B,\qquad
 \overline W_B=(W_B\cap\mathbb Z^D)\bmod 2 .
```

The use of the saturated lattice matters. A formal tied term inside a face need not be a vertex.

## The triangle test

Every three distinct words expose a triangle. This is classical [three-neighborliness in cut coordinates, Corollary 2.5](https://pure.uvt.nl/ws/portalfiles/portal/1216097/ConeIII.pdf#page=5). A direct quadratic exposure is given in [the area note](../po-lattice/area.md#counting-edges-forced-by-the-boundary-of-a-wall) at `70b9362cc6b03793df1bca4908053e0dfcc3fa8d`. The three side differences modulo two are distinct, so the first gate at a triangle can survive on **at most one** of its three generic true sides.

It can miss all three. Let $a,b,c$ be the three binary correlation vertices. Put the one comparison

```math
 H(w)=\max\{(a+b)\cdot w,2c\cdot w\}
```

before a supplied graph and add $`H+H`$ to its output. This uses $`O(D)`$ physical gates including additions and preserves parity everywhere. All gates before this comparison are linear. At every triangle center the difference reduces to $`a+b\ne0`$ modulo two. In the local chart of the three scores the gap is $`A+B-2C'`$. On the three true sides its signs are positive, negative, negative, taking the $`ab`$ side first. The zero line cuts the two strict winner sectors of $a,b$, witnessed by $`(2,0,1)`$ and $`(0,2,1)`$. These are transverse scores up to a common shift. The two differences of the three vertices are independent, so these perturbations are available. A later gate must take every true side. Even equality of the binary direction with one side is insufficient.

In fact at **every** generic center with at least three tied words the first maximum has an odd change inside a winner. If it had none, its residue would be constant throughout each local open winning sector, by crossing generic walls along perturbed segments. Both of its labels occur. Every pair of tied words is adjacent, for instance by exposing the pair with minus the product of the two Hamming distances. Any two words with different gate labels must have pair difference $`d(u)`$, by crossing a generic wall. With at least three words there are at least two crossing pairs, impossible by [distinct pair recovery](../po-check/review.md). Thus some internal wall witnesses that difference, with every earlier gate even there. This locates the internal change at the first gate itself, sharpening the local observation in [the supervisor rank note](../../reports/local-rank.md#a-simultaneous-constraint-that-the-cycle-alone-misses) at `f20e268ed2e98ddc95ea437661feca568985152f`.

## A family closed under the required facet step

We need a facet whose reduced direction space omits any prescribed nonzero difference. To keep the same option at the next step consider a graph $G$ on bit indices with allowed pairs $E$. Write $`B(G)`$ for the correlation face requiring every missing product to vanish. Retain the singles and coordinates in $E$. This has dimension $`|V(G)|+|E|`$, with a unimodular simplex of zero, singleton and allowed two-bit words, by the unit pair pivots. Include also any number of standard pyramid apices on independent unit axes, and allow affine lattice isomorphisms in the saturated face lattice. Call the resulting family $`\mathcal A`$. It contains $C$, from the complete graph.

Take a member of positive dimension and a nonzero residue difference in its saturated lattice coordinates. We exhibit a facet in the family on which this difference is impossible.

1. For a nonzero apex coordinate, omit that apex.
2. For a nonzero pair coordinate, set the product to zero and retain all apices. The smaller graph simply loses the pair.
3. Otherwise choose a nonzero single $i$. Let $J$ be its neighbor set. Use the tight face of

```math
 f_i(x)=-x_i+\sum_{a\in J} x_i x_a
       -\sum_{\{a,b\}\subseteq J,\ ab\in E} x_a x_b\ \le 0 .
```

Extend this linear functional on the correlation coordinates by zero on the old apices. On a permitted word put $`t=\sum_{a\in J} x_a`$. Every pair of selected neighbors is allowed. Hence $`f_i=x_i(t-1)-\binom t2`$. For $`x_i=0`$ equality means at most one neighbor is selected. These tight words give the base on deleting $i$ and all pairs internal to $J$. For $`x_i=1`$ all other selected indices are neighbors. Equality means exactly one or two of them are selected. We get the extra vertices

```math
 \{i,a\}\quad(a\in J),\qquad
 \{i,a,b\}\quad(a,b\in J,\ ab\in E).
```

These are new independent pyramid apices. Indeed delete single $i$ using the tight equation, which has coefficient minus one there. The base uses the remaining singles and surviving pair coordinates. The new pair vertices pivot on $`ia`$ and the new triples pivot on $`ab`$ internal to $J$. In this order the matrix of base simplex columns, new apices and old axes is unit triangular up to permutations and fills all remaining coordinates. An integral change of basis keeps the base fixed and takes the new apices to the unused unit axes. This proves both the facet and saturated lattice claims, including isolated $i$. Its equation excludes the prescribed difference since the pair coordinates of that difference vanish. This last exclusion is in the binary field.

The score is a neighborhood version of the switched weight-one/two inequality in [the earlier simplex test](../po-lattice/volume.md#which-faces-force-the-responses). On the full Boolean quadric polytope compare [Padberg’s clique inequality in Letchford, (4.10)](https://leeds-faculty.colorado.edu/glover/532-en_maevex_6020_panopto_datasheet_0.pdf#page=112) at parameter one after flipping the center bit. Restriction to the indicated product faces and closure by integral pyramids are proved here.

## The nested flag

Start at zero with the full polytope. Given a generic center in dimension $`k\ge2`$, use its first difference $`d_k`$ in the facet step. Take a generic infinitesimal refinement to that facet. Indeed, a direction exposing the facet within the old face suffices, and a relatively open set of such prices exists arbitrarily close to the previous center. All strictly excluded wire vertices remain excluded. All previous gates and now the old first gate are monochromatic. Repeat until dimension one. For the resulting flag

```math
 i_D\lt i_{D-1}\lt\cdots\lt i_1,\qquad
 d_k\in\overline W_{A_k}\setminus\overline W_{A_{k-1}}
```

where $`A_0`$ can be either endpoint. The nested spaces give linear independence by taking the largest index in any putative relation. Thus the changes are paid by distinct physical gates even under arbitrary reconvergence. Every level above the edge also supplies an interior wall as proved above. Its row on all maxima starts with a one at that level's index. These separate local witnesses form a triangular minor. This refines the [global pivot bound](../po-lattice/propagation.md#a-price-for-extraneous-walls-at-order-one) in location, with no new numerical size exponent.

## Checks

[Exact replay](facets.py) verifies the complete tight sets and triangular unit columns for every permitted product pattern through five bits, including $5120$ pivot choices at five bits. It checks every binary triple through seven bits and the local side and internal score fixtures. [Lean](Flags.lean) verifies the neighborhood score and equality cases, strict increase given two labels and restriction, and descent to a full ordered list given the facet step. The face geometry, construction of the coordinate bases, and graph application are written proofs. The axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. No independent confirmation or priority claim.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice-flags
python3 -B "$d/facets.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Flags.lean")
node graph/github_math.cjs "$d/flags.md"
```
