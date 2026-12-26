# A comparison at every labelled pair

Fix a pair and order its endpoints by label. Its profile records the central bit and three multisets of full vertex degrees, one for each class among the other vertices.

* The common class sees both endpoints.
* The first exclusive class sees just the first endpoint.
* The second exclusive class sees just the second endpoint.

The two endpoint degrees follow from the class sizes and the bit. The profile determines all degree-filtered counts in either whole neighborhood, including the other endpoint when adjacent. Use an arbitrary real map of this profile, different at each pair, nondecreasing under edge additions on the full graph cube. It need not be increasing in a list of statistics taken as independent variables.

Follow [one step of the construction](graph.md#three-slots-per-choice). Write $X$ for the old graph and $Y$ for the result of all advances including support updates, followed by deletion of $`e=\{a_0,a_1\}`$, where $`a_i`$ is a chosen central main vertex on side $i$. Write $`D=D_r`$ and $`m=bj`$ before step $j$.

## A switch for every pair except the deletion

The following exchange, adapted from [the disjoint comparison](https://github.com/amcnamara/research-complexity/blob/c96282fde0e31d3c2f4b89f2f1a1432595fe79da/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-neighbors/profile.md#disjoint-pairs), will also handle incident pairs. Take one new neighbor $`t_i`$ of each $`a_i`$ by its advance, with $`t_0,t_1`$ distinct and nonadjacent. Replace the two new edges $`a_i t_i`$ in $Y$ by $e$ and $`t_0t_1`$. The resulting graph contains $X$ and has the same degree as $Y$ at every label.

**Disjoint pair.** Choose $`t_i`$ from the three newly used cyclic helpers on its side, avoiding both observed labels. Cyclic helpers are independent. Both observed rows stay unchanged. The score on $Y$ is at least its value on $X$.

**Incident pair.** Observe $`a_i,z`$ with $z$ different from the two deleted endpoints. We use boundaries of the **same** type on both sides, avoiding $z$. They are nonadjacent. Choose the type so that in $Y$ the vertex $z$ sees $`t_i`$ if and only if it sees $`a_{1-i}`$.

1. If $z$ is universal or in the opposite main class it sees both boundaries on side $i$ and the opposite endpoint. A remainder vertex sees its own type and the opposite endpoint.
2. If $z$ is another main on side $i$ with slot $q$, write $p$ for the slot of $`a_i`$. For $`q\lt p`$ its old left prefix has length at least $`d-p+r+1`$. For $`q\gt p`$ its old right prefix has length at least $`1+p+r+1`$. Choose that type. The core edge to the other endpoint is present.
3. A helper sees exactly one of the two types whenever its own label is excluded from consideration. A left helper sees right, and right and cyclic helpers see left. If it sees $`a_{1-i}`$ in $Y$, choose the type it sees. Both boundaries of this type are different from $z$. Otherwise choose the type it misses. In that case $z$ cannot itself be either chosen boundary. A boundary on side $i$ already sees the whole opposite main class and a boundary on the opposite side has just acquired its edge to $`a_{1-i}`$.
4. All remaining vertices miss $`a_{1-i}`$ and see at most one boundary type. Choose a type they miss. This uses the separate support sets.

The exchange leaves the row at $z$ unchanged. At $`a_i`$ it replaces $`t_i`$ by $`a_{1-i}`$. These labels have exactly the same degree $`D+4`$ in $Y$ and after the switch. They have the same adjacency to $z$. Thus their roles in the three classes simply interchange, preserving the profile and the bit at the observed pair. Monotonicity again gives the comparison from $X$ to $Y$.

The auxiliary supergraph of $X$ can differ between pairs. Every inequality concerns the **same** $Y$. No incident loss remains to be paid by another row.

## The direct profiles before the step

Use any two fresh central main vertices on opposite sides, and independently any fresh central matching slot. Their endpoint degrees are all $D$. The main pair has bit one, the matching pair bit zero. The following table gives the multiplicities in their profiles. Repeated degree values are counted with multiplicity.

| Class | Degree | Main pair | Matching pair |
| --- | --- | ---: | ---: |
| Common | $`v-1`$ | $s$ | $s$ |
| Common | $`D_*`$ | $`22d`$ | $`22d`$ |
| Common | $`D+5`$ | $`6m`$ | $`6m`$ |
| Common | $`D+4`$ | $`6m`$ | $`6m`$ |
| Common | $D$ | $`4d+4r-12m`$ | $`4d+4r-12m`$ |
| Each exclusive | $`D+5`$ | $`3m`$ | $`3m`$ |
| Each exclusive | $`D+4`$ | $`3m`$ | $`3m`$ |
| Each exclusive | $D$ | $`3d-1+r-6m`$ | $`3d+r-6m`$ |

**Main pair.** The common vertices are the universal vertices, the core except the pair, and the two own prefix sets on each side. There are $`6m`$ advanced main vertices. Each fresh main sees exactly one of the two boundaries of every earlier advance on its side. Indeed for different slots the two prefix lengths change in opposite directions by the same nonzero amount. Thus $`3m`$ promoted boundary helpers on each side are common, and $`3m`$ are exclusive to the opposite row. Each exclusive class consists of the $`3d-1-2r`$ opposite helpers missed by the other row plus $`3r`$ own cyclic helpers. In each cyclic list of a fresh slot $p$, the promoted labels in its prefix of shifts come from spent slots in $`[p-r,p)`$. By (2) there are exactly $m$ such slots. This gives $`3m`$ exclusive degrees $`D+5`$.

**Matching pair.** The common neighbors are the universal vertices and the first $`H+2d+4r`$ common bank positions. The promotions give precisely the common counts above. For $`P_p,Q_{p+r}`$ the remaining neighbors are their private banks and $r$ prior matching partners each. The prior partners of $`P_p`$ advance in slots $`[p-r,p)`$, those of $`Q_{p+r}`$ in $`(p,p+r]`$. Each has $m$ such advances by (2). Its private bank supplies $`2m`$ more occurrences of $`D+5`$ and $`3m`$ of $`D+4`$. There is one extra exclusive vertex of degree $D$ on each side compared with the main pair. In particular every entry of the table is fixed before labelling, regardless of adaptive choices.

## The direct profiles after the step

Call the two old profiles $U$ (main) and $V$ (matching). For equal central bits the following sufficient comparison works here. Preserve the $s$ universal common labels. Within each class inject the remaining old labels into the new class with weakly larger degrees.

To justify this under graph monotonicity, realize the two profiles by nested graphs at the given pair. First place the old labels in the new classes by the injections, then place all new labels. Join the universal vertices to everyone. Each nonuniversal class member needs its stated degree less $s$ and its one or two edges to the pair. These remaining degrees are nonnegative and at most $`34d`$. Use prefixes of a common ordered list outside the new union, the pair and the universal vertices, with shorter prefixes for the old labels in the old graph. This list contains at least $`280d-2-68d`$ vertices because each endpoint has residual degree at most $`34d`$. No edges between nonuniversal class members are needed. This realizes both profiles by inclusion. In particular the construction allows a nontrivial order on the three class sizes and degrees.

* **Deletion.** Its new profile dominates $V$. The bit is zero. The old common vertices all remain with nondecreasing degrees and four boundary helpers become common. In either exclusive class the only departures are the two new boundaries of the opposite main vertex. Both had old degree $D$ by distinctness of the advances in each list. The three new cyclic helpers on this side are exclusive with degree $`D+5`$. They cover both departures and the one extra $D$ of $V$. All other old exclusive vertices keep their status and weakly increase in degree.
* **Insertion.** At any advanced central matching edge the new profile dominates $U$. The bit is one. All old common and exclusive members retain their status with nondecreasing degrees. The four new common bank labels were adjacent to neither endpoint. Ignore them and one old exclusive degree $D$ on each side when placing $U$. This pair also retains at least its actual old value by the disjoint argument.

Since each old profile occurs on the graph, it is attainable at any fixed labelled pair by relabelling. For a local value $f$ the deletion loses at most $`\max(0,f(U)-f(V))`$, and any central insertion gains at least its own such quantity. The two old profiles themselves need not be comparable.
