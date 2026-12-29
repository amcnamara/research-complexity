# A single raw port in a prescribed group, with bounded changes of both counts

Continue with [the fixed model and two kinds of links](local.md). Divide the $P$ raw ports in any way into $`g=Cu`$ groups of sizes differing by at most one. Here $`C\ge2`$ is fixed and $`2\le u=O(\ell)`$. The partition precedes the placement. There is a set of $`\Omega(g)`$ groups, determined before the data, in any of which variable permissions can be placed. One prescribed group from this set suffices. We can also specify a different such group for each permission.

## Statement

Consider a fixed binary matrix $A$ with $n$ columns, at most $h$ ones and target $`\tau`$. Each coefficient $`y_i`$ is forced to zero unless its input permission $`x_i`$ is one. Success means solvability of $`Ay=\tau`$ over the binary field. For a sufficiently small family constant $`c\gt0`$ suppose

```math
 n+h+\ell^2\le cP/(g\ell^2).                                     \qquad (3)
```

There is a wire map $`z(x)`$ with **one** requested raw input port per coefficient, all other ports constant, such that for every permission vector

* success maps into $U$, failure into $V$, and both lie in [the smaller disagreement](../l3-minimal-faces/components.md#shared-selector) $`Z^\dagger=\{A^\dagger=0,B_*=1\}`$,
* $`|z(x)|=b+|x|`$, and
* the two positive feature counts satisfy
```math
 |D(z(x))|=b_D+d_D|x|,\qquad |H(z(x))|=b_H+d_H|x|,\qquad
 \rho(z(x))=0.                                                  \qquad (4)
```
Here $`d_D,d_H`$ are positive bounded integers independent of the placement of individual coefficients and their settings, and $`\rho`$ is the earlier clipped component rank at cutoff $`O(P/\ell)`$.

The constant $b$ can be chosen anywhere in $`[v+\epsilon P,P-\epsilon P]`$ for any fixed $`0\lt\epsilon\lt1/4`$ at sufficiently large orders. The constants $`b_D,b_H`$ may depend on this choice. The placement also provides at least $`2u`$ fixed high ports in each of the selected groups with many candidate control ports. The map is not asserted to work at a specified vector of cap values chosen before the construction.

## Physical terminals

The [tuple graph](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) and [ordered split convention](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) give one reserved socket per owner of the fixed skeleton. It has two cycle coordinates and no link coordinate. At that socket there is a tuple for each cell $`(i,j)`$ of a $q$ by $q$ array, $`q=2^{32784}`$. All entries in a row are leaves of one private trivalent tree, all entries in a column of another. These cell trees may have many additional leaves at the opposite socket. There is a separate unit tree with these tuples and the anchor as leaves. The anchor has a single guest edge. Each tuple has an unused matched request into the core. All the trees used below belong to this owner's cycle or unit trees. They are disjoint across owners.

Take $`m=16`$. Use disjoint row sets $`I_1,I_2`$ and disjoint column sets $`J_1,J_2`$, each of size $m$. For each array $`I_h\times J_h`$ use the minimal subtrees in its row and column trees joining the chosen leaves. Each common leaf now joins its row and column by a degree-two site. This is the expanded bipartite body of [the local argument](local.md#an-equality-link-with-a-movable-defect). Put a parity link on the first array and an equality link on the second.

1. Use the anchor as the unary permission. Run along its unit tree to a tuple $`(i_1,j_*)`$ with $`i_1\in I_1`$ and $`j_*`$ outside both column sets, and approach the first body through the corresponding row tree. Equality holds along the wire. The raw variable port is the single one toward the unit tree at the anchor. Its zero star is permanent.
2. Use another row $`i'_1\in I_1`$ and a column $`j_2\in J_2`$ to join the two bodies via the tuple $`(i'_1,j_2)`$, through the two associated trees.
3. Exit the second body along a row in $`I_2`$ via a tuple with column outside both column sets. Use that tuple's matched request as the output wire to the core.

An added leaf path first meets its minimal subtree at a degree-two point, by trivalence and the leaf condition. Distinct contacts in any one body use different branch trees, hence have distinct meeting points. There is no crossing of used wires at any other tuple. Unused guest edges and requests, including those toward neighboring sockets, carry zero. The placement uses a bounded number of physical vertices per owner because $q$ and the degree bound are fixed. It need not be the same shape in different owners.

There are $`\Theta(P)`$ owners. The pair of changes in (1)–(2) belongs to a fixed finite range, since both stop inside this owner. Keep a most frequent pair. At least $`\eta P`$ possible controls remain for a constant $`\eta\gt0`$. Therefore at least a constant fraction of the $g$ groups each have $`\Omega(P/g)`$ such control ports. Indeed groups with fewer than $`\eta P/(2g)`$ account for at most $`\eta P/2`$, and each group contains at most $`\lceil P/g\rceil`$ ports. The exits matched to those controls are distinct core vertices. The selected types and groups can depend on the order.

## Routing and the actual signs

Build the following logical network inside the core, making the matched exit of each used guest terminal a leaf location. There it transmits equality to its core route. Use one signal $t$ and impose

```math
 Ay=\tau t.
```

Drop empty identities. Terminate $t$ at the one-leg odd parity body, which forces $`t=1`$ globally. The equality and parity sites for the equations use ternary trees, with degree-two transmissions. Avoid single-occurrence pins in the following way. A one-term even equation on a symbol can use three copies of the symbol. A symbol with no equation uses may be added twice to a redundant even equation. Splitting repeated uses by equality trees has linear total size. This also covers empty targets and zero columns. Subdivide to make the logical graph simple. Each nontrivial site with two or more incident wires allows either bit at each incidence. Use both links of [the local proof](local.md#join-many-links) on each logical connection, counting the guest pair already present on each permission wire. Long chains of degree-two transmissions between consecutive logical sites need only the one pair. In particular no other hard pin is needed.

All the core link bodies have $`m=16`$ except the one-leg source, for which take $`m=\lceil B\ell\rceil`$ with $B$ a sufficiently large fixed constant specified below. The subcubic pattern has size $`O(n+h+\ell^2)`$, since nonempty rows have total size at most $h$ plus the target entries, and the source body has quadratic size in $m$. Rows with no entries and target one are identical and only one such row is retained. The core is a fixed cubic expander of linear order. Apply the [allowed-set subdivision argument](../l3-joint-lists/support.md#route-to-a-set-without-specified-destinations) at `d98866fba74efcebf5d33c9f3db7a835e59126a2` in this expander. Allow each permission leaf the core endpoints belonging to its specified group. There are $`\Omega(P/g)`$ choices per leaf. The proof uses only maximum degree, expansion, size and the protected leaf terminal. Specifically the probability that two forbidden half walks intersect is $`O(g\ell^2/P)`$, with dependency degree $`O(n+h+\ell^2)`$. Thus (3) suffices for the same local lemma. Keep each leaf at its original terminal when trimming the paths. The routing uses $`O((n+h+\ell^2)\ell)=o(P)`$ vertices. At a leaf the additional request exists in the prescribed matching. Use the corresponding owner's terminal just described. There is at most one per owner, by distinctness of the selected core endpoints.

Subdivision lengths do not affect the local proof. A true solution is a coherent row. Conversely every pair of links transmits equality by summation or ordinary equality, and the unary permissions have exactly their prescribed logical effect. On failure all active lists are affine with no common solution. As in [the direct affine projection](../l3-product/product.md#the-map-and-constants), take a sum of equations with left side zero and right side one. Its local sums supply equal slopes at both ends and right sides of odd total. Edge offsets on a spanning tree correct those right sides to the actual first-core singleton charge. This covers all enabled stars. Unused exterior lists added below can be arbitrary since the contradictory sum is supported only on the active part. Equations at active sites can ignore all unused incidences in obtaining this sum.

## Disagreement and padding

After routing, reserve $`2u`$ further control ports in each of the selected groups. Indeed even the whole routed part and its neighbors use $`O(P/(g\ell))=o(P/g)`$ sites. These reserved ports are at distinct unused anchors, one per owner. Protect them and their neighbors, in total $`O(gu)=o(P)`$ vertices, from the next placement.

For the positive certificate obstruction choose a connected tree $K$ of small fixed linear order in the unused guest outside the protected vertices. The excluded guest vertices number $`O(n+gu)=o(P)`$, leaving a giant by [guest expansion](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#two-disjoint-expanders-in-the-host). Give each vertex of $K$ the singleton star of its tree incidences, one on the tree, zero elsewhere. In the homogeneous slope equations the tree supports arbitrary slopes with all other slopes zero, giving every even contribution vector on $K$ by paths. Thus each such vertex stays an uncertified singleton for [the component test](../l3-minimal-faces/components.md#relations-sound-without-assuming-inconsistency). This kills its unit test and leaves more components than the cutoff, so $`\rho=0`$ and $`A^\dagger=0`$. The chosen tree and all padding are independent of permissions.

For the primal tests set $`t=0`$ and all active bits zero except in the source body. Use the same defective solution as in [the local proof](local.md#an-equality-link-with-a-movable-defect) to hide the odd source. Everywhere else use the forced tree and zero exterior. This family extends on every domain of size up to a fixed multiple of $`\ell`$ larger than the largest [tested region plus its conditioning](../l3-minimal-faces/interfaces.md#condition-every-local-test-at-once), by taking $B$ more than twice that multiple. Its singleton projections survive the first pruning. To check each conditional affine test, extend the pins to the entire tested region. The resulting assignment uses those surviving stars and respects the specified boundary. Thus these projections also survive the subsequent consistency rounds and $`B_*=1`$. This remains true for both signs.

For padding, keep zero enabled at unused vertices. Exclude from modifications all used sites, the tree and their immediate neighbors. The excluded fraction can be made as small as desired by choosing the tree fraction small. Any number of additional ports up to fifteen per remaining vertex may be included. Since the active part uses $`o(P)`$ vertices, the minimum weight at $`x=0`$ is $`v+o(P)`$ and the maximum possible padding reaches $`P-o(P)-O(|K|)`$ in total. Include the reserved ports first as permanent ones, costing at most $`2gu=o(P)`$ additions. No reserve is needed in the other groups. This still leaves every integer in the claimed interval available.

The fixed surroundings do not change the feature variations. Across an edge leaving the active or tree region toward an unused neighbor both bits are fixed zero. Primal consistency factors across these edges. In the dual they are independent unconstrained slopes at both ends. One can drop such edge coordinates from both sides and add them back consistently in the extension game. Indeed keep any previously observed bit and otherwise set any common bit. Product strategies on the two regions combine by restriction, and projecting a global strategy gives the corresponding local one. The other side is nonempty by the fixed zero and tree assignment and by zero slopes. Thus the surviving exterior sets are constant as the permissions vary, and (1)–(2) give (4).
