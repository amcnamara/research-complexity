# Joint overlap can hide from every small group

**Adverse examples for [the joint charge](overlap.md)** at `254e7ee69df79a9668bb362bc5d3a387cde0294e`. Use both-bank residuals (2) of [the local argument](local.md) at `73442bdda74d19e8b278e93b913483e988f17bb7`. These examples separate the obstruction to shared dimension from the cost of producing all readings.

## What one common space must carry

With the notation of (12)–(13) there is an order-free bound stronger than (15). For **every** subspace $H$ of the physical slack space,

```math
                     \sum_{j\in J}\dim(E_j\cap H)\le \Delta\dim H .     \qquad (16)
```

For a subspace $W$, the set of possible leading positions of nonzero vectors has cardinality $`\dim W`$. Indeed an echelon basis gives exactly those positions. The leading positions for $`E_j\cap H`$ are among both $`B_j`$ and those of $H$. Count each position of $H$ at most $`\Delta`$ times. For example if $`\dim((K_j+H)/H)\le r/4`$, then at least $`3r/4`$ dimensions of $`E_j`$ lie in $H$. Thus at most $`4\Delta\dim H/(3r)`$ labels in $J$ satisfy that bound. This also applies to the span exposed by any earlier labels, with no restriction on the order of exposure. The use of $`E_j`$ matters. A lift can contain unrelated directions on completely different slots.

## Preserving a given recovery while removing all small intersections

Take **any** realization of the relation model, of width $b$, and an integer $`k\ge2`$. Express each original slack by an equation as a sum of $k$ new nonnegative variables. Remove the original inequality. This gives $`kb`$ inequalities and exactly the old feasible projection onto the old variables.

Choose distinct positive numbers $`t_j`$ and the positive vectors

```math
          u_j=(1,t_j,\ldots,t_j^{k-1})/
                              \left(\sum_{h=0}^{k-1}t_j^h\right).
```

Split each slack in these proportions at every column of label $j$. On other atoms use equal proportions. Fix the section before testing. All parts of a slot have the same availability as the old slot. Repeat each decoder vector on its parts to get exactly the old mixed readings. If the original body preserved full faces, the new one does too. This even preserves a decoder identity valid everywhere upstairs.

The new spaces are exactly $`u_j\otimes K_j`$. For any at most $k$ labels their sum is direct, since the Vandermonde columns are independent. Apply functionals dual to these columns to any proposed relation. For $`k=2`$ this gives pairwise zero intersection at twice the width, however large the old intersections were. For fixed $k$ this preserves the order of **any hypothetical** small realization.

Consequently, a lower bound requiring even one nontrivial relation among at most a fixed number of label spaces in all constant multiples of the proposed width would already exclude that width. The manipulation allows complete redesign of the individual inequalities and uses no genericity of the original columns.

## Two arrangements at the threshold for joint sharing

Here are examples with $`p=m=q^2`$ along primes $q$ tending to infinity, $`d=m^2`$. The total cost of the **additional** slots is $`O(qd)=O(pm^{3/2})`$. The examples can be installed in any lift using free boxes. To give examples with exactly the claimed residual spaces use the [separate product bounds of Section 6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5` as the base. Its chosen one-selector columns have zero residuals since each retained value and every slack of that section is separately affine. The full projected faces are correct. **This base costs cubic width.** The constructions realize the overlap profiles at the quoted extra cost and do not realize the whole experiment at that cost.

Choose a fixed subset $W$ of the binary words with size $`\lfloor 2^m/(32q)\rfloor`$, excluding zero and all unit vectors. This is possible for all sufficiently large $q$. On $`W\times W`$ use a surjection $a$ onto $`[d]`$. At each label specify a list $`P_j`$ of auxiliary coordinates of size at least $d$. Supply a matrix $`A_j`$ with $d$ columns, zero rows elsewhere, and distinct rows

```math
                     (1,t,\ldots,t^{d-1}),\qquad 0\lt t\lt1
```

on this list. Use a separate variable in $`[0,2]`$ for each physical auxiliary coordinate. At a one-selector atom of label $j$ on the rectangle, assign the vector $`A_j e_{a(x,y)}`$. Assign zero outside, also on the inactive atoms. All values are fixed before testing.

At each label, every listed lower slack has exactly that rectangle as its positive positions. Its two densities have order $`1/q`$. The upper slacks are everywhere positive. The auxiliary projection of the residual space is exactly

```math
                 \{(A_j w,-A_j w):w\in\mathbb R^d\}.                  \qquad (17)
```

Indeed the constant upper-box terms cancel, and the zero and unit lower columns in either bank vanish. The residuals give all the indicated column pairs by surjectivity. On the specified cubic base, (17) is the entire residual space up to zero coordinates. On any other base one can still select $d$ lifted directions at each label projecting bijectively onto (17). The old decoder can ignore the extra boxes.

### All labels of a group expose the same space

Partition into $q$ groups of $q$ labels. Give each group its own $d$ lower coordinates and use exactly the same matrix for every label there. The joint dimension is $`qd`$. For any order within a group the first label adds $d$ dimensions and every other label adds zero. Reversing the order changes which label pays. Each group attains the $`O(\sqrt m)`$ limit of labels per quadratic space in order of magnitude. Splitting the augmented lift as above with $`k=2`$ makes pairwise intersections zero while each group now spans only $`2d`$. Any two distinct labels of the group pay all that dimension in either order.

### Direct sums on every small group, even after erasures

Index the labels by the points of the affine plane over the field of $q$ elements. Use the vertical lines and all lines $`y=ax+b`$ in that field. There are $`q(q+1)`$ lines, $`q+1`$ through a point, $q$ points on a line, and a unique line through every pair of distinct points, by solving for the slope or taking the vertical line.

Make $`h=2d/q`$ copies of every line as lower coordinates. Let $`P_j`$ consist of all copies through point $j$. The count is $`2d(q+1)`$ lower coordinates and as many upper coordinates. Each lower position has $q$ owners with both densities of order $`1/q`$. For any set of at most $`q/2`$ labels, each point has at least $`q/2`$ lines through it meeting no other chosen point. These provide at least $d$ private rows of its matrix among the chosen labels. Any $d$ rows there are independent. Restricting a relation to these private coordinates makes every coefficient vector zero. Thus every such subset is in direct sum in **every** order. Yet the joint rank is at most $`2d(q+1)`$ by (17), since all upper directions are negatives of lower ones.

Under a uniform test, call a point hit when its prescribed word is in $W$. The expected number hit is at most $`q/32`$. With probability at least $`7/8`$ at most $`q/4`$ are hit, by Markov's inequality. All lower coordinates on lines avoiding the hit points are available. On this **one event**, any subset of at most $`q/4`$ unhit labels still has direct $d$-dimensional contributions after projection to available slots. Each point can avoid the other selected points and the hit points using at least $`q/2`$ of its lines. Thus checking all these small groups would miss the joint sharing even on the available coordinates.

## Preserving dimensions on a given small-rank family

In the plane construction, suppose one starts from an arbitrary section with $`\dim K_j\le D_*`$ at every label. One can instead preserve each original dimension and enforce directness for every subset of at most $`q/2`$ labels using $`O(qD_*)`$ extra inequalities for positive integer $`D_*`$.

At label $j$ choose a linear map $`L_j`$ on the old slots into $`\mathbb R^{D_*}`$ injective on $`K_j`$. Take $`\lfloor q/2\rfloor`$ blocks of $`D_*`$ lower coordinates. At label $j$ use ones plus a small multiple of $`u_j\otimes L_j z_j(x,y)`$ with the Vandermonde vector of that block count. Finiteness permits keeping all these lower coordinates strictly between zero and two. Use ones on the other atoms. The old decoders ignore the added boxes. The residuals in them are linear images of the old ones, so the new space at each label is a graph over the old one. This gives the stated bound by the same dual-functionals argument, including for $`D_*\lt q`$. Thus even preservation of the individual dimensions at width $`O(pm^{3/2})`$ is compatible with forcing directness in all these small groups if such a realization with $`D_*=O(d)`$ is found. No claim of sparse projections for these last added slots is needed.
