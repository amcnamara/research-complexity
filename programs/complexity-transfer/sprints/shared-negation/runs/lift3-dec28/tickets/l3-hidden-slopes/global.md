# What arbitrary global filters change

**WINDOW · circuit · candidate.** With unrestricted global filters and free selection a polynomial bank **can** cover the whole promise. At growing widths the obstruction returns if a low trial pass bit must actually certify rejection. This is a different hypothesis from the [adaptive local probe bound](banks.md). Both statements include signed copies and allow the final circuit to reuse every gate.

## Why free selection alone cannot suffice for a lower bound

Keep the [same fixed comparison](detector.md#the-comparison-and-the-words). Write $`P=16v`$ and $`\ell=\log_2 P`$. Use a singleton cell per vertex, identity identification on edges and no shift. Make one trial for each integer $`j\in[0,P]`$. Below weight $j$ retain all locally legal five-bit labels, above it retain none. At equality choose one odd global witness deterministically if possible and keep only its labels. Otherwise keep none. The lists are antitone on the full cube. Nested words of equal weight are identical, and any legal label of the larger word is legal below it.

The following is an implementation. Test the binary system in slope variables and vertex contributions, with the equation on each enabled tuple and odd total. Existence is equivalent to membership in $V$ by the offset argument in the detector. A signed circuit of size $`O(P^3)`$ can also choose a witness by eliminating with fixed pivot order, setting free bits to zero and back substituting. Pay for the flags of enabled equations and use a zero row for a disabled one. There are linearly many variables and rows. A pivot step takes $`O(P^2)`$ binary gates, including the flags for the first eligible row and a broadcast of its entries.

Compute every raw threshold and every threshold omitting one bit for $`O(P^3)`$ gates. At equality to $j$, the omission threshold $j$ is exactly the complement of that bit. Both polarities of the signed circuit therefore cost only positive gates on this slice. The absence flag of a label is the OR of local illegality, the threshold at $`j+1`$, and the threshold at $j$ conjoined with failure to be chosen. All trial absences together cost $`O(P^4)`$ and **zero NOTs**. Every negative has a trial retaining an odd witness with zero exceptions. Thus even a bank using only one identification can cover if every filtered list sees the full input and the choice is free.

To make the selection physical, take the [binary selector](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) with $`k=\lceil\log_2(P+1)\rceil`$ NOTs among $`4(2^k-1)`$ gates. At the selected trial test that all labels at one vertex are absent. This is the correct positive bit. Sharing the selected omission flags **before** the signed computation reduces the total to $`O(P^3)`$, including the omission and routing tables and one decision. This implements a separator on both full closures. It gives no unbounded saving. With the reviewed pair in parallel one can coarsen the same raw flags for its bins and pay $`O(P^{7/2})`$ in total. A construction that uses only the free-cover implication has omitted the cost of choosing such a valid trial.

## A bound for decisions at growing widths

Allow arbitrary global antitone lists, all the identifications, shifts and cells from [the bank model](banks.md#scope-and-conclusion), and the optional common $H$ there. At each selector configuration allow up to $T$ trials. On the selected residual negatives a rejection by a trial must

* imply an odd witness with at most $r$ nonproduct cells in its retained lists, and
* persist to any smaller residual negative still at these flags and still passed by $H$.

Require some such rejection at each residual negative passed by $H$. An AND of pass bits computed positively after fixing selector flags suffices, with arbitrary raw access inside the trials. The rejecting index may change from word to word. No tests are imposed outside the selected negatives for the pass bits. As in the [original packing condition](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/packing.md#rejection-requirement), this covers capped guards that certify the stated bound whenever a trial rejects.

Assume at most $`2^k`$ configurations for $k$ selector NOTs. Flags may be arbitrary functions of any fixed number of integer sums with bounded individual summands, each reading a bounded number of ports, with each port occurring in boundedly many summands. This includes raw weight, coarsened affine rank with fixed bounded groups, and additional local histograms. The actual individual pair answers may be used. The trials themselves have no such restriction. For any fixed positive $\epsilon$ and fixed polynomial $T$,
```math
                   b^3(r+1)\le P^{1-\epsilon}
             \quad\Longrightarrow\quad k\ge\ell-O(1).             \qquad (1)
```
This holds at the eighth power and at all fixed degrees. It excludes even a subsequence with unbounded savings in this class. For a fixed positive power gap $`\epsilon`$ the constants may depend on it, the polynomial degree, the local sum bounds and the host constants.

## Keep the increments fixed while hiding the lengths

Here are the construction details. They extend the [previous joint-sum line](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/packing.md#selectors-using-several-sums-of-local-tests). In particular, adding a new cut to vary a length must not silently change a tested summand. Include raw weight among the sums. Put $`a=4br+1`$ and use core sets of size
```math
                       s=\lceil C b(a+1)\rceil
```
for a sufficiently large fixed $C$. This is $`O(b^2(r+1))`$ and $`o(P)`$. Take the [disjoint connected sets](banks.md#one-physical-family-with-independent-hidden-lengths) and a matching of their boundary edges into $D$. There are $`\Theta(P)`$ matched contacts by expansion and degree three. For the optional $H$ discard a conflict with the anchor and fix a failed permission word passed by $H$ **before** choosing any of the contacts, using zero singletons in the sets and a zero pin at every candidate contact's main endpoint. All later changes on the constructed words enlarge these lists.

Choose a reference spanning tree in every set, imposing its homogeneous equations without a contact, and use ordinary main parities. For a candidate $i$ temporarily attach at its tree root and impose a star at its main endpoint. Compute the vectors $`\Delta_{i,0},\Delta_{i,1}`$ of changes to the sums upon activation. Only summands reading a port of this main endpoint can matter. Let $`N_i`$ consist of the two endpoints and all vertices read by those summands. Each $`N_i`$ has bounded size, and each vertex belongs to boundedly many of them. There are boundedly many pairs of increment vectors by bounded incidence and bounded integer values. Retain a linear-sized family with a common pair.

### Long contacts and padding

For each candidate take a ball at its root in the chosen spanning tree. We can cut it at a bounded radius, leaving the ball as a short attached tree, without changing any entries at $`N_i`$ through the cut. Indeed among $`|N_i|+1`$ disjoint successive pairs of depth layers above any constant minimum radius some pair misses $`N_i`$. Cut between those layers by dropping each severed edge from the two tree equations. The outer forest remains homogeneous. The minimum radius can exceed all fixed coarsening sizes. Increase $C$ so the layers exist at every root. Take $`B_i`$ to include both endpoints and the entire potential ball through the maximum such outer depth, using a common bound. Sizes and numbers of memberships in these sets are bounded. Thin greedily to linearly many candidates so each $`B_i`$ misses the others' $`B_j`$ and $`N_j`$. This deletes only boundedly many candidates per step.

Select one candidate per touched set. Among these representatives make an additional conflict if one candidate's $`N_i`$ meets the entire set of another. Direct each conflict from a witnessing neighborhood. Outdegree is bounded since the sets are disjoint. Every induced subgraph thus has bounded average degree, so greedily removing a minimum degree vertex and its neighbors gives an independent family of size $`\Omega(P/s)`$. Keep a sufficiently small constant times $`P/s`$ of these as long contacts. Discard other candidates in their sets and every candidate whose neighborhood meets a long set. This costs at most a constant times $s$ per long contact by the bounded memberships. Linearly many short candidates remain. Install these as short trees, initially at star, after the chosen cuts. No cut or attachment changes another increment pair.

### Protected tree edges

In each long set protect every spanning tree edge incident to its own $`N_i`$. Only a bounded number $K$ of edges are protected. Contract these edges, root at the attachment and order the resulting vertices with parents first. Use a uniform nonempty prefix of this order. Expand the contracted vertices and sever all tree edges between the prefix and the remaining forest, again leaving homogeneous equations on both sides. No cut changes the list at any vertex of $`N_i`$, and the separation of the long sets from all other neighborhoods protects every other increment. The side containing the root is the repeated tree. The first omitted edge has slope zero at its included end, exactly as in the shorter-prefix test. There is no need to recognize the forest in the circuit.

The total number of crossing tree edges before cuts is at least $`s/b-1`$ for any fixed partition into cells. At least $`s/b-1-K`$ are unprotected, each added at a different prefix step. The [first omitted edge argument](banks.md#what-a-single-trial-must-lose) still bounds the number of nondifficult lengths immediately before such an addition by $`a+1`$. Extra protected edges introduced at the same step cannot decrease the class count. Thus the probability of a difficult tree is at least $`1/(2b)`$ for $C$ sufficiently large.

## Counting simultaneous rejections

Pair long contacts arbitrarily before drawing the lengths, and pair the short ones separately, dropping at most one of each. With $m$ long pairs, each trial has at least
```math
     n=\Omega(m/b)=\Omega(P/(b^3(r+1)))
```
pairs with a difficult first tree except with probability $`\exp(-\Omega(m/b))`$ by independent lengths. If $`k\gt\lceil\ell\rceil`$ there is nothing to prove. Otherwise union over all trials at all configurations to fix one placement with this many difficult pairs for each. Under the hypothesis of (1) the exponent is at least a fixed positive power of $P$. The union even works for $`T=2^{o(m/b)}`$.

Let $p$ be the linear number of short pairs. At level $q$, $`0\le q\le p`$, activate all $m$ long pairs by $`(0,1)`$ or $`(1,0)`$ according to independent assignment bits and the first $q$ short pairs by $`(0,1)`$. Other pairs are stars. Every activated pair contributes exactly $`\Delta_0+\Delta_1`$ to the sums. Each level thus has one configuration, even if different levels give the same flags. The pair output and its individual answers are fixed.

Suppose $`j\lt q`$ have the same flags. In any given trial freeze the assignments on all but $n$ difficult pairs, using a common lower bound for $n$ across trials. Two upper assignments in this slice with distance at most $`h=\min(n,q-j)`$ have a common physical predecessor at level $j$ in the sense of the sums. Reset $h$ long pairs including the differences to stars and keep $`j+h`$ short activations. The number of activated pairs is exactly $`m+j`$. This word is still an actual residual negative with $H$ high and the flags of level $j$.

If the trial rejected both distinct assignments it must reject the predecessor. On one differing difficult tree, a conflict precludes one of the two witnesses outright, or more than $`4br+1`$ classes occur. In the latter case their ties occur at more than $r$ cells by the connected fragment count. At the predecessor both opposite witness labels are retained in each such cell. The fixed XOR prevents a product list. This contradicts the exception bound. Hence by the binary ball packing bound in each slice, then summing over the frozen coordinates of **that trial**, its rejected fraction is at most the reciprocal of
```math
                   \sum_{i=0}^{\lfloor h/2\rfloor}\binom ni .
```
Consequently $T$ is at least this sum, even though the difficult coordinates can be different for every trial.

For $`T=O(P^u)`$ choose a fixed integer $`d\gt u/\epsilon`$. Gaps of $`2d`$ or more are impossible since $`n=\Omega(P^\epsilon)`$. A linear number of configurations is needed even for nonconsecutive classes. This proves (1). For a shared gap of order $`\sqrt{\ell}`$ or $\ell$ on this line, the corresponding requirements are $`\log_2 T=\Omega(\ell^{3/2})`$ and $`\Omega(\ell^2)`$ by the same binomial term at radius $`\lfloor h/2\rfloor`$ (if the preliminary union fails the bounds already hold). Each step changes raw weight by eight. This rules out ordinary contiguous raw windows of both scales, as well as any unbounded gain from merging configurations in this model.

The decisive hypothesis here is certification at the predecessor. An unguarded free selector can use an entirely different trial there, as the exact-weight example shows. A selector depending on the locations beyond the bounded sums, or a computation using compatibility of many trials with no individual rejecting certificate, can also escape. No lower bound on unrestricted implementations follows.
