# An exponential family on one genuine square

PRIOR · realization · scope of the ranking precedent · hand argument

Take the [ordered test](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) on an actual balanced one-isolate square of side $s$. Fix its full integer inventory. Average its point laws over permutations preserving the isolate and the two other name classes. Let $P$ denote this family through level $k$. There is a constant $D$ depending only on the implementation such that, for $`2\le k`$ and $`s\ge Dk`$, the following hold.

* Through $P$ there is a relatively open piece of an affine space of dimension $`2^{k-2}`$ of invariant feasible laws. Every positive observation still comes from this very square with its real order under some permissible renaming. All proper tables and even all top tables after hiding just the comparisons incident to any specified centre stay fixed.
* Within this piece only $P$ admits a consistent extension one level further. For this conclusion we can drop the population equations at the next level.
* The same statements hold for the [three tests without inventories](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md). In the scalar cases take the larger group fixing just the isolate, and use its own average for $P$.

This measures affine dimension even after deleting **all** forced zeros. A list of positive orbits alone would not imply it. Any representation projecting affinely onto the full set of invariant laws needs at least this many scalar variables, since an affine map cannot increase dimension. There is no such conclusion here for a representation that selects one feasible law or decides nonemptiness.

## The reusable part of ranking theory

For strict rankings of $k$ distinct objects, the space of signed functions vanishing on marginalization to every proper subset has dimension the derangement number. See Clémençon, Jakubowicz and Sibony [Theorem 1, p. 22](https://arxiv.org/pdf/1403.1994v1#page=22) and Sibony, Clémençon and Jakubowicz [Theorem 28, p. 44](https://arxiv.org/pdf/1601.00399v1#page=44), both attributing the dimension to Reiner, Saliola and Welker. The distinct names in a ball test do **not** ensure distinct observable types after permutation averaging. The derangement count does not give the dimension of the invariant image. Ties elsewhere in the test are also allowed.

Here is the useful repeated-letter specialization. In the free unital associative algebra over the rationals on $`A,B`$, identify a vector $f$ with a formal linear combination of words. The coefficient of $u$ after formal differentiation by $a$ is

```math
 (D_a f)(u)=\sum_{i=0}^{k-1} f(u_{1:i}\,a\,u_{i+1:k-1}),\qquad |u|=k-1 .
```

The product rule deletes **one occurrence**, counting equal outputs repeatedly. Write $`H_k`$ for the common kernel in degree $k$. Drensky and Holtkamp, [Corollary 2.4, p. 4](https://arxiv.org/pdf/math/0312082v1#page=4), with [Example 2.6(i), p. 5](https://arxiv.org/pdf/math/0312082v1#page=5), give the Hilbert series directly. The field has characteristic zero and the associator ideal of the free nonassociative algebra is multihomogeneous and stable under both derivatives by Leibniz. Set both grading variables equal to $z$ in the corollary to obtain

```math
 \sum_{m\ge0} \dim H_m\,z^m = \frac{(1-z)^2}{1-2z},
 \qquad \dim H_k=2^{k-2}\quad(k\ge2).
```

These locators use the 2003 text of the [2006 paper](https://doi.org/10.1007/BF02874777). One can check the specialization directly. For homogeneous $u$ of degree $m$, a right inverse to $`D_b`$ is

```math
 u\longmapsto \sum_{j=0}^{m}\frac{(-1)^j}{(j+1)!}\,b^{j+1}D_b^j u .
```

Differentiate and telescope. For $`a\ne b`$ it preserves the kernel of $`D_a`$ since the derivatives commute and $`D_a b=0`$. Thus $`D_A`$ is surjective with kernel of dimension $`2^k-2^{k-1}`$ in degree $k$, and $`D_B`$ maps that kernel onto its counterpart one degree lower. Subtraction gives the formula. This dimension calculation is prior mathematics.

## From words to the specified marginal equations

Use two recognizable classes of checked roots on the [compiled square](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#after-balance-there-is-exactly-one-square). Class $A$ has the first-column flag $X$, and class $B$ has horizontal predecessor in $A$. Both are losing roots. On this square every row has one of each, and the horizontal step pairs them bijectively within the row. The step and reverse step are visible in the [ball parses](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). The flags used here can be read without any order.

Choose $k$ noninitial rows with the same pair of rooted induced ball shapes, recording winner status on every vertex of each ball. There are boundedly many such pairs for fixed radius and degree. Greedily impose cyclic row distance greater than $2R$ within a largest class, removing at most $4R+1$ row indices per selection. This works for $`s\ge Dk`$ with $D$ large enough. Each graph edge changes the cyclic row by at most one, so balls from different selected rows are disjoint. Only one root will be chosen per row.

For each content $i$ use one fixed set of $k$ named centres and fixed disjoint named ball copies, $i$ of kind $A$ and $k-i$ of kind $B$. Take these copies from the square. An arbitrary strict order of these centres is possible with those same named balls. Assign the copies in the desired order to the selected rows in increasing order using the relevant type in each row. The disjoint isomorphisms respecting winner status extend to a permutation by matching unused names within classes. Different orders can use different permutations.

For $`f\in H_k`$ put a signed change on each such ordered observation on that particular set of names, of weight

```math
 \frac{f(w)}{i!(k-i)!}
```

where $w$ reads the types in increasing row order. Use zero on all other observations and levels. Hold **all** the balls fixed and hide just the comparisons touching one specified name $x$ of type $a$. For a fixed remaining order exactly the $k$ possible insertions of $x$ contribute. Their sum vanishes by $`D_a f=0`$, with precisely the same denominator throughout. Hence deleting the name entirely gives zero too, even with its unannotated type recorded. In particular each fixed-name summand in the conditional type equations is unchanged. Cases where the added name was visible in a retained ball have no changed term, by disjointness. This proves every restriction, normalization and inventory equality for the variation. All vote moments are unchanged, including for $k=2$.

Now average this signed change over the relevant group. All equalities survive. Its support lies in the positive support of $P$ because of the simultaneous realization above. Finiteness gives a neighborhood of zero in $`H_k`$ in which adding the averaged change preserves positivity on that support. We may work over the reals by scalar extension or take small rational perturbations.

To check injectivity, for each word $w$ sum over **all** sets of $k$ centres the probability of strictly ordered checked roots spelling $w$. Denote this invariant linear observable by $`M(w)`$. Do not filter by shape or separation in this sum. Before averaging the change in $`M(w)`$ is $`f(w)`$, by the factorial normalization. Averaging leaves it unchanged. For instance $AAB-2ABA+BAA$ changes the triple law while preserving each pair comparison even with all three balls given. A joint vector of all comparisons would of course specify the preorder.

## One further centre

Suppose the perturbed family extends. For any fixed rank position and any word on the other $k-1$ positions, compare the two totals $M$ obtained by inserting $A$ or $B$ at that position. Expand the first total over assignments of distinct names to the ranks, counted once since the order is strict. For a given assignment of the other names, split each term for $x$ in class $A$ by the name $y$ of its horizontal successor. Query $y$ too. This uses at most $k+1$ centres.

In any positive extension, every two-name projection belongs to the support of an actual relabelling of the same square. Thus $y$ is in $B$, its predecessor is $x$, and they tie. It cannot be one of the other ranks. The joint preorder therefore puts $y$ in exactly the same strict relation to each retained rank as $x$. Conversely the split from $y$ by its predecessor yields the identical event on the identical set of names. For each retained assignment these masses form a matrix indexed by $`x,y`$ with inadmissible entries zero. Its row sums give the first expansion and its column sums the second, by the full named restriction equations. This argument works at $k=2$ as well.

Consequently $M$ is constant along every edge of the binary cube and hence constant. The unperturbed $P$ extends, so the difference $f$ must be constant as well. Its insertion sum is $k$ times that constant, forcing zero. This step uses joint comparison with an additional visible name. Pairwise rank frequencies alone would not provide the matrix with these two prescribed marginals.

## Arithmetic control and verification

Take $`k=C(j+1)`$ with fixed positive integer $C$ and $`s=2j+4+(j+2)^d`$ at large $j$ on the [accepting universal frame](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md#an-accepting-frame-and-genuine-uncertainty-in-the-rank). The separation condition holds since $`k=o(s)`$. It holds also on the [actual waiting control](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md#a-coarse-answer-on-the-same-fixed-sentence) with its own fixed compiler constant $c$. The stationary blank transition toggles a bit, starting at zero with optional stop only at zero. Thus by the [square image formula](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) the balanced sizes are precisely $`n=2cs^2`$ for odd positive $s$, including one. Divisibility, integer square root and parity suffice, in polynomial time in the bit length of $n$ given numerically. On the sampled sides this is exactly odd $j$. At the accepted sizes each of the $`2^k`$ words contributes a different positive orbit, even before varying the law. The affine dimension and the obstruction to extending particular laws coexist with this easy existence decision. See also [COUNT's two controls](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/comparisons.md#cost-for-the-two-fixed-controls).

[Order.lean](Order.lean) checks cancellation after a colour map for one named insertion, constancy from the two sums, and rigidity of a killed difference. Lean 4.19.0, trust level zero, warnings as errors, with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound` across the three results. Run `lean --trust=0 -DwarningAsError=true -j1 path/to/Order.lean` with this mathlib and its dependencies on `LEAN_PATH`. It assumes the incidence and deletion hypotheses. The dimension, transfer to the compiler, support and applicability claims are hand arguments.

Run `python3 -B directions.py` here. [The test](directions.py) found exact rational nullities 1, 2, 4, 8, 16 and 32 at levels two through seven. Through level six it enumerated every named ordering for each basis vector and checked the two sums in a nine-row model. The waiting tests use three illustrative multipliers, exponent seven and 100 sample indices each. They check arithmetic only.
