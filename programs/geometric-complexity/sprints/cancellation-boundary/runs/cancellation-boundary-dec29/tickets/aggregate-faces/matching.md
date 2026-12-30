# The matching control and the old display

Count nonempty exposed faces, including the whole polytope. Write $`f(P)`$ for their number and use base-two logarithms. For even $q$ tending to infinity let $`e=\binom q2`$. For the mixed problem take $`q=9m/2`$ and let $`K_0`$ denote the old two-port hull. The following bounds separate the matching baseline from the new array construction.

```math
\begin{aligned}
\log f(\mathrm{PM}(K_q)) &= e+q\log q+O(q),\\[0pt]
\log f(K_0)&=d_0+\Theta(m\log m),\qquad d_0=e+qm-q+3m .
\end{aligned}
```

Here $`d_0`$ is the old dimension, with the rank proof in [the previous ticket](../aggregate-cost/scalar.md) at `c312c680337d40247466c4af8a0bb7f2b7b9d88f`. The first estimate also applies at the full perfect matching endpoint on $n=11m/2$ rows, replacing $q$ by $n$. These estimates concern faces, even when their generating sets contain many tied configurations.

## Perfect matching upper bound

For any fixed loopless multigraph on $v$ vertices and $s$ labeled edges with some perfect matching,

```math
\log f(\mathrm{PM})\le s+\log(v!)+O(v).
```

The support and a laminar list of tight odd cuts suffice. This is the standard description following [Svensson and Tarnawski, v2, Section 2.2, Lemma 2.2](https://arxiv.org/pdf/1704.01929v2#page=11). Here is a direct dual argument for the exact face count needed.

By [Edmonds, Theorem P](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf#page=1) the perfect matching constraints are nonnegativity, degree one at each vertex, and $`x(\delta U)\ge1`$ for odd $U$. Parallel labels can be summed and split back by distributing each chosen edge in the required proportions. For a minimizing direction, linear programming duality expresses the cost vector as vertex potentials on incidence rows, nonnegative multiples of odd cut vectors, and nonnegative edge slacks. The sum of the potentials and cut multipliers is the minimum. An optimum is characterized by avoiding edges with positive slacks and crossing each positively weighted cut exactly once. This gives the **entire** face, including ties.

Represent each cut by the side omitting a fixed root. Among optimal duals minimize the sum of cut multipliers weighted by $`|U|(v-|U|)`$. This finite linear program attains its minimum by feasibility and the lower bound zero. If positive odd sets $A,B$ cross, remove the smaller of their two multipliers from both. Give it to the intersection and union if the intersection has odd size, otherwise to the two differences. The old cut vectors summed minus the two new ones equal twice the edge indicator between the two differences in the first case, or between the intersection and the outside of the union in the second. Put the residual into edge slacks. Singleton cuts may stay as redundant constraints. Feasibility and optimum are unchanged, but evaluating the same cut identity in the complete graph strictly decreases the secondary objective. All four parts are nonempty by crossing and the omitted root. Thus the positive sets are laminar.

Record the slack mask in $s$ bits. Complete the laminar forest with the full set and all singletons, keeping membership flags. Inclusion gives a rooted tree with $v$ leaves and no unary branch, hence at most $`2v-1`$ nodes. Arbitrarily order children, encode the shape by parentheses, mark the members with one bit per node, and list leaf labels by a permutation. This proves the bound. It charges no cost magnitude and is valid on a face or a linear image by taking the exposing preimage. Faces of a face are faces of the whole polytope.

## Many distinct chains with arbitrary edge masks

Fix a root $r$ and a spare vertex $s$ among the $q$ vertices. The others form an ordered sequence of unordered pairs $`A_1,\ldots,A_l`$ with $`l=(q-2)/2`$. Require that each odd prefix

```math
B_i=\{r\}\cup A_1\cup\cdots\cup A_i
```

has exactly $i$ internal matched pairs. These are simultaneous equalities in valid upper bounds. Reserve the following edges.

* Both endpoints of each $`A_i`$ can pair with each other and with $r$.
* Between successive pairs reserve one edge by a fixed rule.
* The spare can pair with every other vertex.

For $`q\ge4`$ these are $`3q-6`$ mandatory **permissions**. Retain any subset of the remaining edges and forbid the rest. This intersection is a nonempty exposed face. Pair all the $`A_i`$ internally and match the root to the spare. More generally each prefix leaves one free vertex, and when the next two vertices arrive one may match any permitted pair of the three, keeping the remaining vertex free. Finish by pairing it with the spare.

Every retained edge occurs. To leave a prescribed vertex of some earlier pair free, pair the root with its mate at that step, using internal pairs before and afterwards. This also permits any later edge from that free vertex to a new pair. All spare edges and root edges work by the same rule. Consequently the whole mask can be recovered.

To recover the order, consider all odd subsets $U$ of the vertices other than the spare, with $`|U|\ge3`$. Call the number of vertices not internally paired in $U$ its deficiency. We show that the sets with deficiency one on **every** winner are precisely the $`B_i`$.

1. In the initial internal-pairs matching the deficiency is the indicator of $`r\in U`$ plus the number of split pairs. If this exceeds one, $U$ is already excluded.
2. If $r$ is absent and one pair splits, at least one whole pair lies in $U$. Match one of its members to the root and the other to the spare. This adds two to the deficiency while preserving all prefix conditions.
3. If $r$ is present and no pair splits, failure to be a prefix gives consecutive pairs with the first outside $U$ and the next inside. Match one member of the first to the root, its other member via the reserved bridge to the next pair, and the remaining member of that next pair to the spare. Keep all other pairs internal. The root and both members of the second pair now contribute three to the deficiency.

Hence different orders, and different permissions at a fixed order, expose different faces. There are at least

```math
\frac{(q-2)!}{2^l}\,2^{e-3q+6}
```

faces. This and the upper estimate give the first formula. One may expose each face by summing the prefix slacks and forbidden entries and minimizing. The weights use $`O(\log q)`$ bits per edge with unit positive gap. A conjunction of tight equations is enough, with no selection among the ties.

[chains.py](chains.py) compares the recursion with all ordinary perfect matchings through $q=12$, tests universal tight sets and single optional edges, and checks every mask through $q=8$.


## Mixed two-port comparison

For a lower bound on $`K_0`$, use the same chain and permissions on the $q$ matching rows, allowing unmatched rows to exit. Reserve one fixed exit per row and choose any subset of other exits independently. Require the same prefix equalities, forbid the other edges and exits, and put no price on bits or products. Every perfect matching in the preceding argument remains a winner, so every retained edge and the order remain visible. Each permitted exit can occur. Leave the desired vertex of the last prefix free, and use exits on that vertex and on the spare in place of their edge. This also works for any exit on the spare. Thus there are at least

```math
\frac{(q-2)!}{2^l}\,2^{e-3q+6+q(m-1)}
```

different exposed faces. Bits are completely free in each of these ties.

For the upper estimate we use two elementary monotonicities. A linear image has at most as many faces as its source since the target face is the image of its exposing preimage. Also

```math
 f(P)\le f(P+Z)\le f(P)f(Z)
```

for any nonempty polytope $Z$. Indeed the faces for the same direction add, so the ordered pair of faces determines the sum face. Conversely the sum face determines both components. If it coincides for two directions, every pair of summands optimal for the first has optimal sum for the second, forcing both summands optimal for the second. Reverse the roles. No uniqueness of point decompositions or generic perturbation is needed.

Use the [signed two-port construction](../signed-control/control.md) at `3e493a41da93a353bd049315c7d321267a191113` **before** removing parallel edges. It gives the sum of $`K_0`$ and the bit cube as a linear image of a perfect matching polytope. For the size estimate the multigraph version is important. Its counts are

```math
v=q+4m+3(q+m),\qquad
s=e+qm-2m+6m+8m+4(q+m)-1 .
```

Here are the details relevant to the comparison. There are $q$ real rows and a pair of new vertices on the chain out of each of the $`2m`$ designated rows. The ordinary exits go to row outlets, omitting exactly one special exit per designated row. The first chain link takes the row into special service. Otherwise the second link has two labeled versions encoding one additional bit choice. The two end ports per bit have a shared outlet for a single special selection and a joint edge for two such selections. The single actions have two alternatives each, the joint action four alternatives, separate from the original row pair. Thus each local state gives the original readings plus an independent bit in the bit coordinate. With no special selection the two inactive links carry the two bits. With one special selection it carries the true bit and the inactive link carries the extra bit. With both selected the joint edge carries both bits. Port products use the true bit on selected ports and zero otherwise.

The $`q+m`$ outlets each receive two more vertices making a triangle, with one connecting edge between consecutive triangles. Given a subset of outlets already used, the parity of the three remaining vertices in each successive triangle determines whether its outgoing edge is needed. The incoming edge ends at one added vertex and the outgoing edge starts at the other. The remaining vertices can be covered precisely when their number is even, and then uniquely. The parity at the last triangle is correct since the mandatory $`q+4m`$ vertices and the number of outlets are both even. This proves the required image identity including all original labels. Only the edge labels, sums of boundedly many input coordinates, are needed. They use $`O(m^2\log m)`$ indexed bits, with no cost expansion into extra subdivision vertices.

Consequently

```math
\log f(K_0)\le s+\log(v!)+O(v)=d_0+O(m\log m).
```

Together with the chain lower bound this proves the second estimate. The old display already gives more than $`2^{d_0}`$ faces. Its log count divided by $`d_0`$ tends to one. A perfect matching control of quadratic edge count and a linear number of vertices cannot give the extra logarithmic factor of [the aggregate construction](diagonals.md).
