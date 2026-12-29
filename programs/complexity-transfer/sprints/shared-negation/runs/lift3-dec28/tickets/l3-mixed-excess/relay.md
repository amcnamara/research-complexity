# A linear obstruction after positive pruning, on the same failures

**WINDOW · circuit · conditional candidate.** In the [fixed comparison](cut.md#what-is-achieved) and [zero-cost physical installation](installation.md) consider arbitrary **positive deletions**. We allow many such calculations with arbitrary shared gates before a free choice of the best result, partition and polarity at the input. The following example prevents both using the [piecewise bound](cut.md) for a growing saving and always obtaining small mixed cost on [the logical sockets](sockets.md) by such deletions. It does not forbid joining constraints and changing their representation.

## Which operations are charged

A physical pruning is a monotone map from the full word to subsets of its local lists preserving feasibility on all coherent positives. Preserving even one solution on each such word suffices. Indeed restricting to the single port used at each site by one solution leaves a positive word where that entire choice is forced. By monotonicity each of these ports survives on every larger word. The argument still works if one keeps subsets of local affine hulls or takes their hulls again. The images can involve the entire graph. No bound on the number of propagation rounds is assumed.

A logical pruning takes permissions to subsets of their local reduced hulls. It must preserve feasibility at least on every ordinary coherent logical singleton row of the entire socket graph. It too retains every point of every such row below the input. Ordinary positive support propagation on tuples satisfies this weaker condition, as does positive affine-point propagation. Logical prunings can also receive raw physical inputs through the fixed installation, which is a positive wire map on the entire permission cube.

Let the total size of the prunings and an optional common positive test be polynomial, with shared outputs charged once and at most polynomially many explicit maps. The common test must pass $`U\cap Z`$. Only failures it passes have to be dealt with. The test can see all the individual final answers of the reviewed pair. For prunings the monotonicity argument from singleton subwords requires raw monotonicity or explicit preservation of all their indicated choices. It would be incorrect to grant a rank flag that changes between these words.

Then some **one actual residual failure of zero physical mixed excess** passes the common test and has simultaneously the following properties, with constants independent of the choice of maps.

1. On every pruned physical system, for every partition and polarities,
```math
                 \sum_i\min(c_i^+,c_i^-)=\Omega(P).                    \qquad (1)
```
   In particular neither pure sum can be made small. There is no need to enumerate partitions, to restrict how many are considered or to charge a gate for their choice.
2. On every pruned logical system the sum of the smaller local excesses is $`\Omega(P)`$, even if the ambient blocks are narrowed to the spans of surviving projections before evaluating the cost.

Both statements hold for fixed arbitrary polynomial degrees, including eight, at all sufficiently large orders. With one linear source they hold also at total size and number of maps $`2^{o(P)}`$. We additionally show that failure can be concentrated in one unknown active piece among $`\Omega(P/\ell)`$ pieces. The common test and even the whole bank of additional tests specified below can be charged together.

## An active path in every owner

Write $n$ for the linear number of skeleton owners, $`J=\max(4,\Delta+1)`$ for the given cycle length, and $Q$ for the fixed original alphabet. First use all owners in one connected piece. The **source** for Index lifting is obtained by removing the reserved socket from each cycle, leaving a path of $`J-1`$ sockets, retaining all skeleton links. It is connected and simple, with no isolated vertices. This changes no physical wire or logical socket. On a packed induced expanding set of $T$ owners do the same and retain just the internal links. Every other link coordinate will be pinned to zero at both ends.

This path replacement has linear middle-third edge boundary. For a cut of boundary $b$ and smaller size $u$, at most $b$ paths are split, because each split path uses at least one internal edge of the cut. Round each path to a representative's side. If $a$ is the smaller number of rounded owners then $`u\le(J-1)(a+b)`$ and $`ha\le b+\Delta b`$ for the supplied expansion $h$. Consequently $`b\ge\lambda T`$ for a fixed positive $\lambda$ in the middle third. This is the path version of the [cycle estimate](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once).

At each path socket take all source tuple permissions independently. The two end sockets are adjacent to the same reserved socket in the full graph. Split the alphabet of their two edges to it into labels $`(a,b,r)`$ with two colors $`a,b\in\{0,1\}`$ and $`Q/4`$ indices $r$ for each pair. Use the following positive wires.

* At the first endpoint a source permission enables all copies with $a$ equal to the first bit of its adjacent path label. At the last endpoint do likewise with $b$. The two color tests are fixed by tuple positions. The mask on each enabled copy is just the source permission. No logical label is read as extra data.
* At the reserved socket permit exactly the diagonal pairs $`(z,z)`$ of these labels. This relates the two actual edges. It has no direct product factor across them. Use the same marked unit socket as in the installation, omitting that one owner later when counting.
* At internal path sockets use the source permissions. For several disjoint packed pieces pin every crossing link to zero. At owners outside all pieces use a fixed consistent zero row.

Every coherent source row extends to a coherent logical row using any of $`Q/4`$ choices at each reserved socket **independently**. The two colors depend on the path endpoints of that row. Thus there is no need to choose a fixed copy working for all rows. Conversely, any odd marginal solution gives one on the path graph by summing over the extra labels at each endpoint. All sockets have odd total. In particular every odd-charge column fails, by adding the parity equations weighted by the coefficients. The test with unrestricted tables needs neither balanced fibers nor surjectivity.

This is a wire substitution on the actual graph. The reserved sockets still enforce their common labels, the marked request still supplies the only possible odd input to the core, and all the local dimensions on the physical words are zero, one or three. Every image lies in $Z$ by the [full installation calculation](installation.md#no-intermediate-site-is-needed). Both orientations are fixed even though the labels that survive in a particular coherent choice vary.

## A positive test of what a pruning retained

For each pruning require nonemptiness everywhere. At every used owner other than the marked one run the following test.

* On a logical pruning require at least three distinct diagonal labels to remain at its reserved socket. Test membership of the actual reduced point of each label. If the output is a list of generators, take its hull by a bounded positive truth table before testing.
* On a physical pruning require some tuple vertex at the reserved socket with both zero and its nonzero port retained. At **both** neighboring cell-tree interiors require dimension at least two. A test for this asks for three distinct retained points. It works because a line over the binary field has only two elements.

Every supported source row passes all the tests. The logical statement follows by the independent choices just made and the singleton argument. At an unmarked reserved socket, choose one such label $z$ and a different one. The physical tuple vertex for $`(z,z)`$ can be used or unused by selecting the corresponding singleton row on the whole system. The two incident cell trees have private trivalent interiors at the neighbors of this vertex. In each solution the address at each of the two neighboring interiors on the edge to this tuple must match its use. In addition the fourth bit at each such interior can be changed independently, together with the matching ignored core incidence. This gives at least three distinct local choices at each of the neighbors. All these choices survive by monotonicity from coherent singleton words. This uses actual physical positives even if they are outside the residual.

The tests are positive AND/OR calculations of size $`O(P)`$ per map, including the OR over the tuple positions. AND them for **all** maps, with the optional common test. On the generated words substitute constants for the individual pair answers in that test. All row choices and their supersets in source permissions still pass. A flag whose value needed recomputing on every unobserved subword was not used.

## One failure works against every choice

First take the one large source. If the combined test rejected all source columns, its monotone circuit of size $g$ would produce a binary rectangle DAG with at most $`2g+1`$ nodes. At a gate use the product of accepting rows and rejecting columns, passing an OR through its accepting input and an AND through its rejecting input. Reused gates need one node. At an input, the selected permission on the row and its failure on the column identify a defective path socket. Even if copied, it is the same tuple permission. Constants have empty rectangles. Count the sources in the connected output cone by its binary wires. Thus the [original lower premises](installation.md#consequences-for-the-target) give
```math
               \lambda T \le 768\lceil\log_2(2(2g+1))\rceil .             \qquad (2)
```
This fails for $`T=n`$ and $`g=2^{o(P)}`$. Take a column the combined test passes. Each of the following bounds now holds deterministically and simultaneously on this very word.

At each tested logical socket the retained hull lies on the diagonal. It has dimension $`j\ge2`$. Each of its two projections has dimension $j$ by injectivity there. The ambient dimension, even if reduced separately to the two projected spans, is at least $`2j`$. Thus $`d-1-j\ge j-1\ge1`$. Every tested owner costs at least one in the mixed sum. Identifying the two edges as a single variable would be a different operation.

For each physical pruning fix a qualifying tuple vertex $x$ per tested owner with its two cell-tree neighbors $u,v$. The triples for distinct owners are disjoint. The cell trees for different owners' reserved cycle edges are private. At $x$ the direction is exactly the pair vector on those edges, with all other coordinates pinned. At $u,v$ the dimensions are at least two. Fix **any** partition and sign for each piece.

* If $x$ is in a primal piece its codimension excess is two.
* If one of $u,v$ is in a dual piece its dimension excess is at least one.
* Otherwise $x$ is in a dual piece and both neighbors in primal pieces. At $x$ the dual space imposes equality of the two selected coordinates and leaves the others free. These two links to the other pieces are terminals. They form one isolated ungrounded pair in the local short-vector graph. They meet no other vertex on this side. Hence this pair contributes one to the dual component count and different such $x$ give distinct components.

Every owner forces a separate unit of cost. This proves (1) by taking the best signs. On the original one-piece graph both pure sums are linear for the same reason. If a pruning could even empty one list on every column, the nonemptiness test would already contradict (2).

## More than one hard piece

For a polynomial budget $`P^a`$ choose packed sets of $`T=\lceil C_a\ell\rceil`$ owners, covering a fixed positive fraction and giving $`p=\Omega(P/\ell)`$ sets. Use the same *one* installation, with the stated zero crossing pins. With all but one piece at top and a coherent row there, all retention tests still pass, including on the other pieces. In any chosen piece some column must pass with the others at top, by (2) with $`C_a`$ sufficiently large to dominate the fixed polynomial including the retention tests. In fact the same argument holds with the other pieces fixed at any settings above coherent rows. This proves the simultaneous linear charges even with a single failure. Arbitrary mixtures of positive settings and columns on the pieces are in $Z$. An all-positive product succeeds. Any failed piece precludes the globally odd solution.

The same estimates on surjective columns follow if using the [earlier crossed-column hand deduction](https://github.com/amcnamara/research-complexity/blob/09a90ce00ebd9c3eb3afab5e1eef6829705369d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/crossed.md#the-restricted-statement) within the original fixed-alphabet proof. We distinguish this use from (2) on unrestricted columns. No larger alphabet or new numerical lifting input is assumed. The more restricted comparison is useful for an explicit low-cost evasion.
