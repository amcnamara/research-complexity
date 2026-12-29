# Removing unnecessary equations handles constant tables too

**WINDOW · circuit · candidate.** This strengthens the [leaf calculation](escape.md). On the **same** projected path product the cheap decision works with **all** edge tables, including arbitrary mixtures of constant and nonconstant tables inside an unknown connected region. This matches the [pruning obstruction](relay.md) with only the three original lower inputs and no restricted-column argument. More generally the next preprocessing preserves exact global feasibility on every binary affine system on a fixed graph of bounded degree with bounded coordinate blocks. It uses only positive gates in the original membership bits. It can enlarge a local set even on failures.

## Retain the equations needed by a connected witness

Use [the fixed experiment](cut.md#what-is-achieved). A logical edge may carry $q$ parallel bits, with $q$ a fixed constant. Consecutive mentions of support below count whole edge blocks, even if some entries of a block are zero. A local set $`A_v`$ is affine. Reject empty sets separately. Form all pairs $`(z,p)`$ such that $`z\cdot a=p`$ on $`A_v`$. Here $z$ has one vector per incident block and $p$ is a bit. A witness of inconsistency chooses such a pair at each vertex, with the two slope vectors equal on every edge and total contribution one. Necessity and sufficiency follow by separation of the sum of the local affine sets from zero in common edge coordinates, as in [the dual boundary test](cut.md#the-dual-interface).

Call a slope unary if it is nonzero on exactly one edge block. First test the original lists for a unary pair at the two ends of some edge, with the same nonzero block vector and different contributions. If present they give a witness with zeros elsewhere. Keep the **absence** of this obstruction as a positive pass bit.

Starting with all legal pairs, iterate the following rules in parallel, always keeping the zero pair.

1. Retain a pair only if every incident block vector has a matching vector in the current list at the other end. The contributions do not have to agree.
2. For a unary pair require, at the other end of its supported edge, a matching pair with at least two nonzero blocks.

At the fixed point take the new local set $`A'_v`$ defined by **all the surviving equations** there. It contains $`A_v`$. Intersecting equations already takes their linear span. There is no assumption that the retained lists are subspaces.

If the preliminary test passes, global feasibility is unchanged. To prove this, take a global witness on the original system. Whenever a supported edge has unary slopes at both ends they form an isolated pair. Their two contributions must sum to zero by the preliminary test. Replace both by zero. These replacements are disjoint and do not change any other block vector. The resulting witness still has odd sum. Every remaining unary slope has a matching nonunary neighbor in this witness itself. Thus every one of its pairs survives every round, by induction. All chosen equations hold on the enlarged local sets. Conversely every assignment feasible before the replacement remains feasible. This proves the equivalence with the preliminary test included. In particular two contradictory singleton prescriptions at the ends of a single edge explain why the preliminary test is necessary.

Legality of a specified pair is a conjunction of **absences** of the points violating its equation. All subsequent support rules use only AND and OR on these legality bits. The preliminary bad bit and the assertion that some surviving equation excludes a specified point are also positive in absences. De Morgan duality therefore supplies the desired pass bit and every membership bit of the enlarged sets using only AND and OR on the original positive point tests. This argument does not require availability of the absence bits or a free negation gate. At bounded degrees and block sizes there are $`O(P)`$ pairs, $`O(P)`$ gates per round and $`O(P)`$ rounds since deletions are permanent. The complete preprocessing costs $`O(P^2)`$ gates and zero NOTs. All lookups use the fixed original alphabet, never a parameter growing with the saving.

## Why the mixed estimate also works on the dual side

At the fixed point of the matching rule, the projected **sets of slopes** on an edge agree. Taking linear spans commutes with projection, so the projected spaces also agree. These spans are the annihilators of the directions of $`A'_v`$ by the defining equations and nonemptiness. Thus on the expanding all-owner graph with block width $`Q-1\ge3`$, the [majority argument](sockets.md#why-the-mixed-sum-suffices-here) applies to those spans. Their dimensions are $`d-\dim A'_v`$, which exchanges the two excesses and leaves the sum of their minima invariant. Therefore the mixed bound **after this dual preprocessing** also suffices for the shared one-piece detector. Empty lists or the isolated contradiction take precedence. One can run both preprocessing directions independently and AND the tests, sharing their clipped ranks.

## A large class that becomes dense

Suppose that outside $a$ sites each original affine hull either

* has codimension at most one, or
* has **all** its legal slopes supported on just one common incident block, which can depend on the site.

The second condition allows any affine restriction on that block, of any codimension, with all other blocks free. No types, orientations or locations are supplied. At a site of the second kind survival of any nonzero slope requires a nonunary slope at its neighbor. If that neighbor is of the second kind there is none. If it has codimension at most one there is at most one nonzero candidate and hence at most one possible matching block vector. A unary slope here is determined by this vector. Consequently the enlarged hull at this site has codimension at most one, except possibly when its neighbor is exceptional. Sites of the first kind already have this bound. With maximum number of neighbors $\Delta$ and maximum ambient dimension $D$,
```math
             \sum_v e^+_v(A'_v)\le D(1+\Delta)a .
```
Together with the corresponding representative bound on a whole piece, this permits $`a=O(P/w)`$ arbitrary exceptions on the linear-sized graph. The proof does not require an expander in this case.

For a full logical parity column on **any** fixed graph of sockets, absorb all constant edge tables into the right sides. At a socket with zero remaining terms the list is full or empty. With one remaining term the hull restricts just that block, to the affine span of a nonempty fiber when it exists. With at least two terms the [fiber interchange proof](escape.md#remove-leaves-at-the-level-of-affine-points) gives exactly one affine constraint. All unused blocks are free. These are precisely the preceding cases with $`a=0`$, even for arbitrary original charges at the sockets. The original odd-charge column fails by summing its equations. The new algorithm rejects it either by the preliminary checks or on hulls of codimension at most one. Arbitrary changes at $`O(P/w)`$ sockets are allowed with the stated budget if the projected system is still infeasible.

## One output for the unrestricted-table comparison

Use [the projection in the competing computation](escape.md#project-away-the-reserved-edges) to the same fixed collection of path pieces. Replace leaf removal by the preceding algorithm. For a pure column failure each projected piece needs only one guard asserting the dense condition plus the positive tests, including the new pass bit. The guard complement or exact clipped flag is paid through the shared count. Inactive pieces pass by default, even when arbitrary masks appear on other pieces. Coherent positives still pass since the projection preserves their odd solutions. The circuit needs neither a table nor the index of a failing piece on the input. In particular it rejects all the unrestricted failures used against arbitrary positive deletions, including when only one of many pieces is failed.

With $p$ pieces and fixed allowances $`a_i`$ for exceptional sites on each, this gives a raw residual test at $`O(P^3)`$ gates, and a single test with the reviewed pair at $`O(P^{7/2})`$ gates and at most
```math
             \log_2(1+P/\ell+p+\sum_i a_i)+O(1)
```
NOTs, by the [shared price](cut.md#join-and-price) including storage, guards, core, terminal AND and OR. This works when even one failed piece fits its allowance. At the $`\Theta(P/\ell)`$ packed scale with no exceptions, the upper and lower counts agree at $`\ell-L`$ up to constants at $`P^8`$. The earlier surjective-only proof is retained to locate the lost premise in that method. This version does not use surjectivity of any table outside the elementary fact that a nonconstant binary table attains both values.

The operation adds points by pruning **equations**, as well as dropping variables in the relay application. It need not retain the dimension of a list even when every point of the original list is indispensable on some positive. This is a genuine escape from the deletion class. It leaves a concrete problem when many sites carry several independent equations involving multiple blocks.
