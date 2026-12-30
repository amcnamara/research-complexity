# A sharp cycle bound and an optimal matching projection

**Candidate.** Fix a simple cycle of $`L\ge3`$ distinct vertices of a real polytope $P$ containing zero. Require every consecutive pair, including the closing pair, to be the entire vertex set of an exposed edge at some price with $`h_P\gt0`$. Require their $L$ changes to be pairwise nonparallel, ignoring orientation. The prices need not lie in one plane. A single acyclic real affine and binary maximum graph computing the scalar support on all real prices with $G$ physical maxima satisfies

```math
 L\le 2^G-1.                                                    \qquad (6)
```

A linear image of a bipartite perfect matching polytope attains equality in each dimension $`D=G\ge3`$. In **every** optimum graph for this example the cycle forces the same ordered counts of comparison changes, including $`2^{D-1}`$ uses of the last maximum. This is one traversal of actual scalar winners. No hidden label is prescribed in advance.

For binary $P$ there is a stricter bound, also under arbitrary redesign,

```math
 L\le 3\cdot 2^{G-2}-1\qquad (L\ge4).                           \qquad (7)
```

We do not claim sharpness of (7). All lower bounds also apply with a fixed finite absolute error on the full real domain by the reviewed ray argument. The geometric assertions in that case describe the homogeneous limit.

## Counting, and rigidity in the equality case

Use the homogeneous graph with one hinge per physical maximum and the [reviewed extra row](../check-triangular/review.md#dimension--confirmed). The $G$ bits before that row specify a section chamber uniquely. In fact the bits fix all comparison input forms by forward substitution. A bit zero on a chamber means either a nonzero form negative on its interior or the zero form. This recovers all three signs and hence the chamber by [the section test](sections.md#fixed-sections-and-signs). Each chamber interior has a unique scalar winner since the linear readout equals the support there. Several chambers may give the same winner.

Choose a witnessing wall for each prescribed edge as in [the walk argument](cycles.md#actual-scalar-winners). Within each winner region use a simple path of incident chambers joining the incoming and outgoing witnesses, deleting loops if necessary. Distinct winner regions have disjoint chamber interiors. This gives a simple closed walk with $L$ visible steps and $H$ silent ones, using $`L+H`$ distinct chambers. At least one step is silent by the parallel pair theorem. This proves (6).

There is also a direct count by first comparison changes, as in the [earlier local facet charge](../merged-fan/adjacency.md). Fix a topological order. On a step with first change at row $i$, the previous $`i-1`$ bits determine its comparison input form. That nonzero form is normal to the crossed facet and parallel to the scalar change on a visible step. Thus such steps give at most $`2^{i-1}`$ of the prescribed directions, with no genericity premise on the other comparisons. Summing gives (6) again.

If (6) is tight, **every prefix attains its capacity**. For each row $i$ every earlier word occurs on exactly one visible step first changing that row. The simple walk has precisely one silent step and visits all $`2^G`$ bit words. No input form can vanish identically on a realized earlier prefix since both completions occur. No later bit can change together with the first bit on a step. Indeed on the starting side its input form would vanish on the same facet, so it would be a nonzero multiple of the first changing form. Both forms are fixed on the prefix preceding the later row. That prefix fixes the earlier change bit and therefore the later sign as well, contradicting both completions.

Exactly one bit thus changes per step. Row one has one visible change, and it must return, so the silent step also changes row one. Cut there. The path visits all bit words once, with change counts $`1,2,4,\ldots,2^{G-1}`$ in row order. Up to complementing starting bits, this is the reflected Gray order. The uniqueness given these counts is [Kliem, Example 2.7 and Lemma 2.10](https://arxiv.org/pdf/2110.07286v2#page=4), with indices reversed. For a direct check, the last bit must change on alternate steps starting and ending with a change because it cannot change twice in a row. Contract its pairs to obtain a path through all shorter prefixes with the remaining counts, and induct starting with the single-bit path. The new constraint here is how **any** extremal graph forces the Gray path, including the location of the silent return.

## The binary obstruction

Fix the first $`G-2`$ bits. Within this prefix all scalar gradients lie in a fixed affine plane or smaller space. Indeed the earlier contributions are linear there. After substitution the only new input forms are a fixed linear form for the penultimate hinge and a fixed linear form plus a multiple of that hinge for the last. All gradients differ by combinations of the two fixed slopes.

At most four binary points can lie in that space. Use independent coordinate projections on its direction space. If there are four, the projection bijects them with the corners of a square and the inverse on the plane is affine. They form a parallelogram. Neither diagonal can be an exposed edge of $P$ since its midpoint is also on the other diagonal. Just two directions remain. If there are at most three points, a simple cycle of length at least four uses at most two edges between them. Taking all three would already close a triangle. Consequently the last two rows can account for at most two visible steps per prefix even across repeated visits. The earlier rows supply at most $`2^{G-2}-1`$ by the first-change count, proving (7). The argument also works for any affine copy of a binary polytope under an injective affine map.

## A projected matching attaining (6)

Let $`D\ge3`$, $`q=(1/2,\ldots,1/2)`$, $`c_1=0`$ and $`c_i=1`$ for $`i\gt1`$. Define

```math
 B=\left\{t\in\mathbb R^D:0\le t_i\le c_i+\sum_{j\gt i}t_j\right\},
 \qquad P=B-q.                                                 \qquad (8)
```

The first width of $B$ vanishes at the zero suffix. The **two lifts used below** have strictly positive widths everywhere. The point $q$ satisfies all inequalities of (8) strictly, so every nonzero price has positive target support. The corner with bits $b$ is denoted $`p_b`$ before translation. Choose either endpoint working backwards. If $`m_i=\sum_{j\gt i}b_j`$ then

```math
 (p_b)_i=b_i\left(2^{m_i}-\mathbf 1_{\{i=1\}}\right).            \qquad (9)
```

Indeed one plus the sum of the suffix doubles at each selected coordinate above one. The only duplicated point is the origin at the two words with zero suffix.

**Matching realization.** Use a layered directed acyclic graph with nodes $`(r,m)`$, $`0\le m\le r\le D`$, and a separate sink. Start at $`(0,0)`$. At each $`r\lt D`$ go to $`(r+1,m+b_i)`$ for $`b_i=0,1`$ and $`i=D-r`$. The arc for $`b_i=1`$ contributes $`(2^m-\mathbf 1_{\{i=1\}})e_i`$ where $`e_i`$ is the coordinate unit vector. All nodes at level $D$ go to the sink. Add a forced sink-to-start arc contributing $`-q`$ and loops at every node except start and sink. Other contributions are zero. Take left and right copies of the nodes and one bipartite edge per directed arc.

A perfect matching gives a permutation. The cycle through the forced arc is one complete path closed by that arc. Acyclicity of all forward arcs leaves only loops elsewhere. Conversely every path gives such a matching. Summing the contributions of the chosen edges is a linear projection with images $`p_b-q`$. These generate exactly $P$ by the elimination below. There are $`O(D^2)`$ nodes per shore and as many edges, with $`O(D^3)`$ bits sufficient for the sparse graph and map including the powers of two. This is a weighted projection. This reasoning only specifies the cycle for prices pulled back by the given map.

**One graph and its sections.** At price $w$ use

```math
 z_i=w_i+\sum_{j\lt i}r_j,\qquad r_i=\max(0,z_i),\qquad
 h_P(w)=\sum_{i=2}^D r_i-q\cdot w .                             \qquad (10)
```

This is direct interval elimination in (8). Even when the first width vanishes it still contributes its width times the positive part. Some corner maximizes for every price and every word wins uniquely as a point for strict matching signs. All comparison sign patterns occur by choosing $z$ first and recovering $w$ from (10). For ties the whole maximizing face is the convex hull of the winning corners. One may use all compatible bit choices, which reach every maximizing point that is a vertex. At the collapsed width either first choice gives the same point. Alternatively, every winning vertex is approached from a strict chamber, so its word can be chosen compatible by continuity. This proves the projected matching identity and gives $`2^D-1`$ distinct vertices.

The graph uses $D$ binary maxima at depth $D$, with linear wire count using partial sums, constant-size coefficients and sparse indexed size $`O(D\log(2D))`$. In particular it does not require writing the powers of two at the gates. For the strict model add the final coordinate, use the identity columns and last column $`-q`$, and set the earlier widths to

```math
 1+s c_i+\sum_{i\lt j\le D}t_j .
```

They are at least one throughout the feasible suffix for either cap. Fixing the last coordinate to $s$ gives support $`\sum_{i=1}^D r_i+s h_P`$, and allowing it to range up to cap one or two gives the same formula at that cap. There are $`2(D+1)`$ inequalities per lift with a common map. Back substitution gives the aligned section vertices

```math
 x_s(b)=(1+s)p_b+b_1 e_1-sq,\qquad
 x_1(b)-x_0(b)=x_2(b)-x_1(b)=p_b-q .                          \qquad (11)
```

This is simultaneous transport of the whole fan, with all face ties as in (3) of [the section proof](sections.md#when-the-target-determines-the-difference).

## One return with no change in winner

List the reflected words in the order obtained by prefixing zero to the shorter list and then one to its reversal, starting with the empty word. Close the list from $`10\cdots0`$ to $`00\cdots0`$. Each step flips one bit. For any internal flip at $i$, set $`z_i=0`$ and all other $`z_j`$ to the strict signs of the common bits. Equation (10) recovers a nonzero price. The two neighboring chambers are incident along a facet because the change from $z$ to $w$ is continuous, bijective and triangular linear with unit diagonal on each sign orthant. The section tie exposes exactly the two corresponding endpoints. For the target the closing step alone is silent by (9). Deleting that step and identifying its ends leaves a simple cycle through all $`2^D-1`$ winners.

For a visible flip at $i$, normalize the target difference to have coordinate $i$ equal to one. Coordinates above $i$ vanish. At each $`j\lt i`$ the normalized coordinate is $`b_j`$ times the sum of all the later normalized coordinates, by (8). Thus the last nonzero position recovers $i$, and the nonzero earlier positions recover the entire earlier word. In the open reflected list, for every $i$ each earlier word occurs at exactly one flip of $i$. Induct on the list length, using the single first-coordinate change in the middle and the two copies with opposite first bits. Hence no two visible directions are parallel. The single silent edge in every section is parallel to the one visible flip of the first bit. This proves equality and shows why the loss of one chamber in (6) is necessary.

**After redesign.** The bound (6) forces $`G\ge D`$. The graph (10) attains this, so the rigidity statement holds for every optimum, in any topological order after taking the homogeneous limit. The strict triangular dimension is exactly $`D+1`$ for this example. Indeed $`0\in\mathrm{int}(P)`$ forces the last unclamped form to equal $`h_P`$ away from zero, and at zero by homogeneity. The first $`k-1`$ rows therefore suffice as a graph, so $`k-1\ge D`$. In particular every minimum strict pair reproduces the extremal cycle constraints. Nonminimal representations can add silent steps and redistribute changes.

[checks.py](checks.py) checks the formulas with integers after doubling coordinates. It compares direct dot products on all corner images to the predicted maximizing point sets for all ternary patterns through dimension six, then on every cycle wall through dimension nine. It also checks matching images, distinct directions, the two increments across three sections, binary planar quadruples through dimension five, the two adverse tests from the pinned example and shrinking interval, and the simplex traversals in [the walk proof](cycles.md#a-simultaneous-sharp-control-on-a-binary-matching-projection). These checks are finite. The general statements above are hand proofs.
