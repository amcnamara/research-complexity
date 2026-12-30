# One binary cycle forces exponentially many silent section edges

**Candidate for faces and signed circuits.** The [binary join of cubes](../merged-fan/join.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a` already exhibits exponential reuse on individual cross directions. Here one cycle, fixed before any choice of graph, forces exponentially many crossings **between** visible changes. Each occurs inside a different scalar winner region. The minimum number of physical maxima is still the dimension.

## Claim and quantifiers

Let $r$ be sufficiently large, $`N=2^r`$, $`D=2r+1`$ and

```math
 A_a=(a,0,0),\qquad B_b=(0,b,1),\qquad
 J_r=\mathrm{conv}\big(\{A_a:a\in\{0,1\}^r\}
             \cup\{B_b:b\in\{0,1\}^r\}\big).
```

There exists **one** cyclic alternating order of all $`2(N-1)`$ vertices with $`a\ne0`$ and $`b\ne0`$, having the following property simultaneously for every integer $`0\le t\le\lfloor r/5\rfloor`$. For every homogeneous signed graph of at most $`D+t`$ physical binary maxima for the scalar support, every facet traversal of these winners as in [the walk proof](cycles.md#actual-scalar-winners) has silent steps at **at least**

```math
 M_t=\frac{1}{2\cdot16^{t+3}}\left\lfloor\frac{N}{16(t+3)}\right\rfloor      \qquad (12)
```

**distinct intermediate winners**. These steps first change one of the first $`D-1`$ comparisons in any fixed topological order. Hence one physical comparison is first on at least $`M_t/(D-1)`$ such steps. At minimum size the count of forced silent steps is $`\Omega(N)`$. Throughout the range it is $`\Omega(2^{r/5}/r)`$.

Equivalently, use any [strict triangular pair](sections.md#fixed-sections-and-signs) with $`k\le D+t+1`$. In each of those winner regions a nontrivial section edge has the **same** oriented vector at all three section parameters. It moves by translation by its winner per unit. The many edges in this statement are distinct since each is incident to two chambers with that one velocity. Their directions may repeat. For arbitrary affine graphs with bounded absolute error on all real prices, this applies to their homogeneous limits.

### The scalar and the matching

Put $`S(x)=\sum_i\max(0,x_i)`$. The support at $`(x,y,u)`$ is

```math
 \max\{ S(x),u+S(y)\}.                                         \qquad (13)
```

This takes $D$ physical maxima at depth two, with linear wire count and constant coefficients. Every pair on opposite sides with nonzero labels has a fixed integer price exposing exactly its edge. Give $x,y$ the strict unit signs of the two words, positive on ones, and set $`u=S(x)-S(y)`$. The common value is positive. The normalized differences $`(a,-b,-1)`$ are distinct even up to scale. The nonzero words on each side affinely span their respective $r$-spaces, using the unit words and one two-element word. Together they span affine dimension $D$. The [raw row rank test](cycles.md#a-simultaneous-sharp-control-on-a-binary-matching-projection) therefore requires at least $D$ gates even on open neighborhoods of these winners.

For the matching realization use two internally disjoint directed routes from a source to a sink. In each route place $r$ successive binary choices by splitting into two intermediate nodes and then rejoining. Read one edge on the one branch at each choice into its route's coordinates and the entrance to the second route into the last coordinate. Close by a forced sink-to-source arc and add internal loops. Take a bipartite graph on two copies with edges for these arcs. As in [the weighted example](extremal.md#a-projected-matching-attaining-6), a perfect matching consists of one closed route and loops elsewhere. This uses $`O(r)`$ edges and vertices and reads actual incidence coordinates. The strict construction from (13) has $`k=D+1`$ and $`2(D+1)`$ inequalities per capped lift.

In (13) one can traverse any such order. Between successive cross ties keep the winner and change the losing signs one at a time, moving the height price to keep strict slack. This needs at most $r$ silent steps per winner. Each visible step changes the last maximum. All the ties in the full fan coexist in this same graph.

## The constraint in one segment of the cycle

Write $p$ for the number of comparisons before the final linear readout. For a strict pair take $`p=k-1`$ and the unclamped $z$ from (1) in [the section proof](sections.md#fixed-sections-and-signs). For a scalar graph take $`p=G`$. In either case the readout agrees with the support on the open positive regions used here and $`D\le p\le D+t`$.

Take a linear hyperplane $W$ containing the raw input rows of the first $`D-1`$ comparisons. Every visible step with target direction outside $W$ leaves all those comparison bits unchanged. Otherwise the first changing row has its input gradient in $W$ by substitution and is normal to that facet, parallel to the target change. This uses [the first-change argument](cycles.md#proof-with-ties), so later simultaneous changes do not affect it.

Once that prefix is fixed, all possible readout gradients lie in one affine space of dimension at most $`p-(D-1)\le t+1`$. Substitute the fixed prefix into each remaining row and the output. The new raw rows of the remaining comparisons span all differences by forward substitution. These raw rows can depend on the fixed prefix.

Call a block of $`h=t+3`$ successive vertices good for $W$ if they are affinely independent and every one of its $`h-1`$ successive cross directions lies outside $W$. If there were no prefix change on a silent step **between** the first and last of these visible crossings, all $h$ winners would come from one prefix. Their affine dimension $`t+2`$ is too large. Thus every good block forces a silent prefix change at one of its internal winners. Disjoint blocks force distinct winners. Each such step has zero target increment by (4) in [the edge calculation](sections.md#first-test-at-an-edge).

## One order for all hyperplanes

Sample two independent uniform permutations of the nonzero words and interleave them, alternating the sides. Fix $t$ and $W$ temporarily. Divide the beginning into $`B=\lfloor N/(16h)\rfloor`$ successive disjoint blocks of length $h$. The conditional probability that the next block is good, given any previous blocks, is at least $`\rho=16^{-h}`$.

To prove this, include the zero words temporarily. At least half of the $`N^2`$ cross directions lie outside $W$. Substituting $`(a,-b,-1)`$ in an equation of $W$ gives either a nonzero constant or an equation determining one bit from the others. Removing the two zero words and at most $`N/16`$ previously drawn vertices loses at most $`(2+N/16)N`$ pairs. Thus for large $r$ at least $`3N^2/8`$ outside pairs remain. From this bipartite graph repeatedly remove any vertex of degree below $`N/8`$. Fewer than $`N^2/4`$ edges are removed, so both sides of the remaining graph have at least $`N/8`$ vertices.

The next vertex is uniform on its unused side. With probability at least $`1/8`$ it is in this remaining graph. Keep this graph fixed during the block. For each following choice there are at least $`N/8`$ neighbors of the current vertex. The affine span of the vertices already chosen **in this block** contains at most $`2^{h-2}`$ binary points by projecting to independent coordinates. This excludes previously chosen neighbors as well. For large $r$ at most $`N/16`$ options are lost this way, uniformly for the stated range of $t$. Each extension therefore has conditional probability at least $`1/16`$. This proves the bound, irrespective of which side starts the block.

Let $`X_j`$ count good blocks among the first $j$. Conditional on a history, $`2^{-X_j}`$ is multiplied by one or by one half on the next block, the latter with probability at least $`\rho`$. Hence

```math
 \mathbb E[2^{-X_B}]\le(1-\rho/2)^B,\qquad
 \Pr[X_B\le \rho B/2]\le 2^{\rho B/2}(1-\rho/2)^B
 \le \exp\big(-(1-\ln 2)\rho B/2\big).                           \qquad (14)
```

The second bound follows by restricting the expectation to the displayed event. No independence between blocks is required.

Although $W$ varies over real hyperplanes, the subset of cross directions it contains is determined by a basis of **those contained directions**, with at most $`D-1`$ members. A direction belongs to $W$ exactly when it is in their span, among this finite list. There are at most $`(N^2+1)^{D-1}`$ traces by padding the basis list with blanks. For each trace and each allowed $t$, the factor $`\rho B`$ is $`\Omega(2^{r/5}/r)`$. The logarithm of the number of tests is $`O(r^2)`$. Thus a union bound in (14) gives a single successful order for all of them for sufficiently large $r$. Each test uses the same permutations, with the blocks defined separately for each $t$. This proves (12). The existence argument does not require listing graphs or computing a good order as part of the matching representation.

## A finite witness at thirteen gates

[hyperplanes.py](hyperplanes.py) fixes two permutations of the 63 nonzero six-bit words. The associated cycle has 126 distinct winners at $`D=13`$. In **every** optimal graph it requires silent prefix changes at six or more different winners. This is a separate finite certificate with $`t=0`$.

Group the winners by side and position modulo three within that side, giving six groups of 21. For each group choose either of the two incident visible directions at each member. All $`2^{21}`$ selections in each group have rank 13 by exact integer elimination. The script keeps independent rows sorted by leading nonzero column, clearing pivots by cross multiplication and removing common factors. Once full rank is attained it counts every continuation. Thus in each group some member has **both** incident directions outside $W$, since otherwise one could select only directions in $W$. These two directions are nonparallel. They force a silent change at that middle winner by the three-vertex argument above. Distinct middle winners suffice even if the adjacent triples share endpoints.

This check uses the recorded permutations. Other orders or partitions can fail the rank test. In particular using consecutively grouped blocks on a separate trial with Python's `Random(6)` shuffling first the left then the right list of integers from 1 through 63 gave only 2,097,144 full-rank selections out of 2,097,152 in the first left group. A failed rank test on one group does not imply that the whole cycle has a cheap traversal.

## Coverage and limitation

[Blocks.lean](Blocks.lean) proves the finite moment bound and the corresponding tail count at integral thresholds. The hypothesis `frac` requires at least fraction $`\rho`$ next successes on each fiber of the current count. This follows by adding the preceding completion inequalities over all histories with that count. The two permutations, geometric success criterion, probability lower bound and final union bound are hand arguments. With Lean 4.19.0 at trust zero, `Counts.moment` and `Counts.tail` use only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/cap-sections
(
  cd lean &&
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Blocks.lean"
)
python3 -B "$d/hyperplanes.py"
```

The [prior join calculation](../merged-fan/join.md) bounds how many different cross directions the last gate of a minimum graph has to witness across the complete bipartite family. The [fixed-choice observation](../gradient-fibers/fibers.md) also uses substitution in a triangular graph. The argument here forces silent edges on one predetermined cycle simultaneously for all allowed designs, with a linear allowance of extra gates. The result concerns a binary matching projection and the specified triangular or signed model. It gives no general conversion of an arbitrary pair of lifts to this model. It prevents a charge per required silent section edge even if the charge chooses only distinct winner regions. A stronger charge would need to distinguish what one comparison can do across the selected price cones for the actual target.
