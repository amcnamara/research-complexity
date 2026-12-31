# Overlap can be compulsory on every shortest list

**SPAN · author construction and obstruction.** The [overlap inequality (4)](overlap.md) suggests trying to regroup any sufficiently short lists until their typical overlaps are small. Even allowing the best choice of shortest lists in the supplied dictionary, this step has to use more than the numerical budget and local deletions. Here is a transformation that preserves either prospective small-cost counterexample while imposing **large** overlaps. It does not disprove either remaining lower bound.

## Statement

Take any sequence of full schemes in [the sprint model](../../../../SPRINT.md) at unbounded sizes $v$ with worst cost $`t(v)=o(v^2)`$. We obtain full schemes at $`u=8v`$, with at most $`u^3`$ fixed real measurements, of worst cost at most

```math
                   128t(v)+O(u\log^{14}u).                       \qquad (11)
```

The input to (11) can be [CONSTRUCT's scheme](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md), independently found by [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md). The output is then subquadratic on the entire grid. Hypothetical input costs $`o(v^{3/2})`$ or $`o(v^2/\log v)`$ would survive at their respective scales.

Let $`\ell=\lceil\log_2 u\rceil`$, $`n=2\lceil u\ell^6/2\rceil`$. Here $n$ counts graph vertices. Draw $a$ uniformly on the full grid with $`K=u^4`$. Take **any** choice of successful lists with mean excess over the minimum for that query in the new dictionary at most $`o(n)`$. In particular one can always choose a shortest list.

In the notation of [the overlap test](overlap.md#statement), let each selected reading individually belong to at least one activated space $`U_i`$. This includes every query-dependent partition into subsets labeled by their indices, taking their linear spans. It also allows fixed larger spaces and shared labels across lists. Suppose the expected sum of activated dimensions $s$ is $`o(u^2)`$, and the weighted sum of log inverse probabilities $H$ is $`o(u^2\log u)`$. This includes the singleton test, and in particular allows $`H=O(u^2)`$. For every linear map $T$ of rank at least $`3u(u-1)/4`$ with $`\sum_i p_i P_i\preceq (8s/(u(u-1))) I`$, where $`P_i`$ projects onto $`T U_i`$, we prove

```math
 \boxed{\displaystyle O=\sum_{i\ne j}p_{ij}\mathrm{tr}(P_iP_j)\ge 12 n}\space
 \quad\text{for all sufficiently large sizes}.                     \qquad (12)
```

Such maps exist by (3). No restriction on their conditioning is used. The following construction forces the labels on almost all the graph edges. The [overlap proof](graph.md) then treats an arbitrary collection of containing spaces and a common $T$ chosen with full knowledge of the lists.

**Boundary.** The individual containment hypothesis matters. If allowed to discard the graph readings and solve their part again, one can just read coordinates on the exceptional columns. Their number times $u$ is $`O(u\log^{14}u)`$. A sequence of such replacements need not preserve (12). Neither a lower bound for the minimum over dictionaries nor a conclusion about lifts or circuits follows from (12).

## Graph, colors and column coordinates

Use a path through $`1,\ldots,n`$ and 30 perfect matchings between the first and second halves. Parallel edges have separate labels. Orient all edges from smaller to larger vertex. There are $`m=16n-1`$ edges, including $`15n`$ chords, and maximum degree 32. Fix matchings with the local sparsity property proved in [the graph argument](graph.md#local-rank). Assign each chord of the first 15 matchings to its left endpoint and each remaining chord to its right endpoint. Each vertex owns 15 chords. Mark one of the 15 at each vertex.

Use a prime $`q`$ between $`u/\ell^4`$ and $`3u/\ell^4`$ by [Bertrand's postulate](https://www.ms.uky.edu/~sohum/ma330/files/manuscripts/bertrand.pdf) applied to the ceiling, an established result. Set

```math
 b=\lfloor q/4\rfloor,\qquad h=\lfloor b/(8\ell)\rfloor,\qquad\space
 f=\lfloor u/\ell^8\rfloor .
```

Choose binary rows $`H_v`$ of length $b$ for the vertices, every set of at most $h$ independent modulo $q$. Here and below $v$ as a subscript indexes a vertex. To see existence, sample $h$ uniform binary rows independently at fixed positions. At each step at most $`2^{h-1}`$ binary rows lie in the previous span, by choosing pivot coordinates. Thus failure on some set has probability at most $`n^h h 2^{h-b}=o(1)`$. We have $`f\le h`$ eventually.

Batch the vertices into sets of at most $f$, using one special output column per batch. Their number is $`\lceil n/f\rceil=O(\ell^{14})`$. For each such column make the following invertible change on the row coordinates of the demand matrix $`az^\top`$. The listed entries of the transformed column are the displayed query values times its own $`z_j`$.

* Reserve the same $`b+1`$ raw query coordinates, called $x$ and $y$ with $y$ scalar, across all columns. For each vertex in this batch make one tag with query value $`B_v=y+H_v x`$ using ordinary integers. These rows are independent over the reals by the modular rank test.
* Give each chord owned by this batch a separate anchor, an unreserved raw coordinate. Write $`A_v`$ for the anchor of the marked chord at vertex $v$. Use the same initial pool of $f$ raw coordinates for these marked anchors in every batch.
* At each vertex allocate $`2\ell^5`$ more anchors, called carry anchors. All anchors in this column use distinct unreserved raw coordinates. There is room since $`b+1+f(15+2\ell^5)=o(u)`$.
* Complete the rows to a basis using raw coordinates. Call these last positions the completion positions.

Leave ordinary columns unchanged. This defines an invertible linear transformation $`\mathcal L`$ of the ambient matrix space. We describe the dictionary in the transformed coordinates. Store each described matrix after applying $`\mathcal L^{-1}`$, paired with the original arbitrary $W$. Any span identity for $`\mathcal L(az^\top)`$ therefore decodes the required outputs with exactly the same list. For (12) one can compose $T$ with $`\mathcal L^{-1}`$ and apply $`\mathcal L`$ to all containing spaces. This preserves the dimensions, rank and image projectors.

## Readings

In ordinary columns partition the $`u\times u`$ array into $`8\times 8`$ tiles of side $v=u/8$, omitting the special columns by projection. For each row tile of the query use two base-$`v^4`$ digits per entry. They suffice since the high digit is less than $`8^4`$, at most the radix for large $v$. Use the original scheme for each digit on each tile and recombine by the place values. Projection simply restricts the required identity to the ordinary output columns of the tile. Even charging two copies uses at most $`128v^3=u^3/4`$ readings, accessing at most $`128t(v)`$ on one common list.

Let $B$ denote the coordinate space on the special columns, of dimension $`O(u\ell^{14})`$. Choose one matrix $`w_{v,c}`$ per vertex and color $`0\le c\lt q`$, all entries jointly algebraically independent over the field generated over the rationals by the ordinary dictionary entries. This is possible since the generating set is finite at each size. These matrices serve as shared masks.

1. For each oriented edge $`i\to j`$ and pair of colors $`c,d`$ store the difference $`w_{i,c}-w_{j,d}`$ with the following additions. A chord adds the unit at its anchor. A marked chord also adds its owner's endpoint color times the unit at its tag. A path edge adds nothing.
2. For each carry anchor store three readings, the unit there plus $`q e`$ times the unit at its vertex's tag, for $`e\in\{-1,0,1\}`$.
3. Store the unit at each completion position and at each tag. Every use of these units is charged.

The graph uses $`m q^2=O(u^3/\ell^2)`$ readings, and the other additions use $`O(u\ell^{14})`$. Thus the total fits for all sufficiently large $u$. No masks are separately available.

For **all** queries one can choose color zero throughout. Give each chord the desired coefficient at its anchor. On each path edge put the negative sum of the coefficients of chords crossing that cut. Each chord's mask difference telescopes along its path, so the aggregate mask is zero. Choose $`e=0`$ at the carry anchors and use the individual tags and completion positions. Each coefficient depends linearly on $z$, with the same indices for every output. Together with the ordinary tiles this proves (11). Shorter selections below dispense with the tag readings on typical queries.

## Obtaining the tag values without extra readings

With probability $`1-o(1)`$ every raw entry is positive and every marked anchor is invertible modulo $q$. The exceptional probability is at most $`u/K+f(1/q+1/K)`$. On this event let

```math
 c_v=B_v A_v^{-1}\bmod q,\qquad\space
 t_v=(B_v-c_v A_v)/q,                                             \qquad (13)
```

choosing the color in $`[0,q-1]`$. Then $`|t_v|\le K`$ since $`0\le B_v\le(b+1)(K-1)`$. We need $`t_v`$ to be a signed sum of that vertex's carry anchor values with coefficients in $`\{-1,0,1\}`$. The following elementary estimate holds simultaneously for all vertices with probability $`1-o(1)`$.

Condition only on $x,y$ and the pool of marked anchors, with all those anchors invertible. Within a vertex its $`2\ell^5`$ carry values remain independent uniform grid coordinates. Take $`\lfloor\ell^4/4\rfloor`$ disjoint batches of $`8\ell`$, ignoring leftovers. In one batch take all sign vectors with equally many signs of each kind and first sign positive. Their number is $`N=\binom{8\ell}{4\ell}/2\ge 2^{8\ell}/(16\ell+2)\gg K`$.

For any fixed such vector the signed sum is the sum of $`4\ell`$ independent differences of uniforms. With probability $`\Omega(1/\ell)`$ the first $`4\ell-2`$ differences sum to a number of magnitude at most $`K/4`$. Indeed bin the two independent identically distributed partial sums of uniforms into $`O(\ell)`$ intervals of that length and sum squared bin probabilities. The last two differences then need to hit one prescribed value of magnitude at most $`5K/4`$. This has probability $`\Omega(1/K)`$ by using $`\Omega(K)`$ first differences within $`K/16`$ of half that value, since each required difference has probability $`\Omega(1/K)`$ by the triangular law.

Let $X$ count hits in the batch. We have $`\mathbb E X\ge c N/(\ell K)`$ for an absolute positive $c$. Different sign vectors are linearly independent in pairs. Fixing all but two pivot coordinates gives joint hit probability at most $`1/K^2`$. Therefore $`\mathbb E X^2\le \mathbb E X+N^2/K^2`$, and by Cauchy–Schwarz $`\Pr[X\gt0]=\Omega(1/\ell^2)`$. The chance that every batch misses is at most $`\exp(-\Omega(\ell^2))`$. A union bound over $n$ vertices suffices, regardless of reuse of raw coordinates in other columns. Intersect with the positivity event afterwards.

For these good queries use the colors (13) at the endpoints of every edge. Use one successful batch at each vertex and coefficient choice zero on unused carry anchors. The path coefficients still telescope. All terms for a tag come from its own column, so the tag coefficient is $`(c_v A_v+q t_v)z_j=B_v z_j`$. No individual tag reading is needed.

## Why a shortest list must use the colors

Fix a good query. Let $M$ be its minimum cost in the ordinary dictionary on the ordinary columns alone. The preceding selection with an optimal ordinary list has length $M$ plus one reading per path edge, chord, carry anchor and completion position.

In any successful list within $`o(u^2)`$ total size, the mask coefficients must cancel individually for each $z$. Indeed the at most twice as many distinct masks used are independent modulo the sum of $B$, the selected ordinary span and the transformed target space. That sum has dimension $`o(u^2)`$ and is defined over the base field. A maximal minor witnessing independence modulo it can be made nonzero by specializing the masks to complementary vectors, hence is nonzero by algebraic independence. This argument is simultaneous for all the finite choices. Ordinary columns therefore require at least $M$ readings.

Set all entries of $z$ to one. Every chord and carry anchor and completion position is strictly positive and needs its own reading. Summing mask cancellation over colors and over vertices on one side of a path cut forces the total coefficient on the path edge to be minus the sum on the crossing chords. Every cut has a crossing chord and each chord's total is its positive anchor. This proves the matching minimum. On each vertex in the left half exactly one incident term has sign opposite to all the others when each edge occurs just once. It is the outgoing path edge. In the right half it is the incoming path edge. This includes the end vertices. Cancellation at that vertex separately for each color forces a common color. The tag equation with no individual tag and one reading per carry anchor forces this color to equal (13), by reducing the integer coefficients at this $z$ modulo $q$.

With additive excess $r$ the same reasoning applies away from at most $`2r`$ vertices. Mark endpoints of any edge read more than once, and vertices with a repeated carry position or an individual tag reading. Each anomaly consumes at least one excess index. Discard their incident edges, at most $`64r`$. For a policy of mean excess $`o(n)`$ discard the entire graph also on bad queries and queries of excess above $n$, losing $`o(n)`$ edges in expectation by the probability estimate and Markov's inequality. On all other queries the short-list argument applies by (11). Thus on average $`16n-o(n)`$ graph readings are present at the prescribed colors. This is the input to [the proof of (12)](graph.md).
