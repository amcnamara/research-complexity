# Recovering shared vertices from short walks

This is an independent check of [the support bound](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/support.md) at a **fixed** integral inventory. The issue is that a positive outcome with $k$ queried centres may have no room to add even one vertex. I use a walk covering every displayed edge. Within any short part of it the same displacement from equal owners has the same endpoint. With a small extra record this is enough even before using the horizontal circuit exclusion.

Use [the named ball and row test](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) with $`s\gt k\ge 10^5`$, $`B=3\cdot 2^R-2`$ and $`L=\lfloor k/10^4\rfloor`$. As in [the path estimates](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/paths.md), the inputs are coverage by checked cells, inverse moves and commuting diamonds, the tied mass calculation, and the comparison tests. Here are the precise uses.

* On a positive small reading, one can request a further name, choose a positive answer and later forget some of the names. This follows from nonnegativity and restriction. Endpoints and any still needed paths must remain. Only the support assertion survives forgetting.
* A supported vertical path of length $`1\le t\le k/10`$ cannot return to a tie. Its successive classes advance by one modulo the number of classes even in an extension by one root. A return therefore exhausts those classes. Every other root would tie one of the first $t$ terms, contradicting $`s^2\gt ts`$ by the conditional mass $s$ of a tied row. The proof uses the conditional mass after retaining this path.
* Two short paths in one supported reading from the same owner with the same displacement have the same endpoint. Swap perpendicular moves one at a time by the [local diamond test](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#the-walks-that-can-be-used), using inverse joins for negative steps. After each swap forget the old intermediate name if unused. Cancel inverse steps, keeping both original endpoints and the other path. The final words coincide. In particular if two occurrences of one owner are connected, their net vertical displacement must be zero. After sorting, the horizontal part preserves the tie and the remaining vertical part could otherwise return to a tie. This conclusion allows nonzero horizontal displacement.

## Encoding one or two short walks

Take one walk of at most $L$ ordinary edges in the displayed union, or two such walks with a shared vertex. For two walks give one index in each at a common occurrence. For one choose any origin occurrence. Write $t$ for the total number of steps, at most $`2L`$.

For each step keep one original observer whose ball contains that edge and project to just these observers. Adjoin all walk vertices and their checked owners in one positive extension. This costs at most $`t+2(t+2)`$ queries, since the occurrences number at most $`t+2`$. For positive-length walks every vertex is nonisolated. Each occurrence has a cell owner and a slot in its cell. The fixed slot alphabet can include the letter. Ordinary edges give zero displacement within the same owner, or a signed horizontal or vertical unit displacement by the checked joins. Store those steps and slots in order. The two origins have offset zero. Prefix addition and subtraction relative to the origin give coordinates $`(x_i,y_i)`$ for each occurrence $i$.

Between any two occurrences $`i,j`$ use the subwalk between them, or go by the common origin when on different walks. Its owner path has length at most $t$ and displacement $`(x_j-x_i,y_j-y_i)`$. Each comparison uses two paths of length at most $t$, so even retaining the initial reading, both paths and a hundred further names for any single swap costs at most $`5t+106\lt k`$. Repetitions do not change this count.

Store one bit per integer in $`[-t,t]`$. Set the bit at $d$ precisely if there are occurrences $`a,b`$ with the same owner and $`x_b-x_a=d`$. Then

```math
 \text{same vertex at }i,j
 \quad\Longleftrightarrow\quad
 y_i=y_j,\quad \text{bit at }x_j-x_i\text{ set},\quad
 \text{slot}_i=\text{slot}_j .
```

The forward direction follows by ownership and the vertical exclusion. For the converse take $`a,b`$ witnessing the set bit. We have $`y_a=y_b`$. The path from $a$ to $i$ and that from $b$ to $j$ have equal signed displacements, because $`x_i-x_a=x_j-x_b`$ and $`y_i-y_a=y_j-y_b`$. They have the same starting owner. Sorting identifies their ending owners. Equality of slots now identifies the named vertex. This proof uses neither a minimal period nor a global grid. [Walk.lean](Walk.lean) verifies the mask address, this decoding equivalence and its restriction to a pair given the stated local properties.

The mask and all per-step data use $`O(t+1)`$ bits. The choice of the common occurrence takes $`O(\log(t+2))`$ bits. In particular, the walks can revisit one owner after winding. One must test equality of slots as well as equality of owners.

## Reconstructing the full outcome

Traverse each nontrivial connected component of the union once in each edge direction. Such a closed walk exists since each vertex has equal incoming and outgoing degree in the doubled graph. One can follow unused directed edges until returning to the start and splice in further closed walks at visited vertices until none remain. The total number of steps is at most $`3Bk`$. Store name class and query status at the occurrences. A singleton component can only be the isolated name and is stored separately.

Keep walks of length at most $L$ whole. Split each longer walk into consecutive pieces of length at most $L$, with the last vertex of one repeated at the start of the next. Cutting every $L$ steps gives at most $`6Bk/L=O_R(1)`$ pieces from all long walks together. Use the short code on each piece and on each whole short walk. For every pair of pieces from long walks record disjointness or give the two-walk code. Only constantly many pairs are needed. A whole short walk is a separate component and needs no pair codes.

There are no unknown alignments. Occurrence indices in every pair are the indices in its two original piece sequences. Read off equality within sequences and between sequences by the bit test. Discard a decoding whose declared equalities disagree with their equivalence closure or with the observed colours. The quotient of occurrences is the visible vertex set. **All** edges, including boundary edges and nontree edges, are exactly consecutive pairs in the walks. Recompute the induced balls from the reconstructed union. A positive tuple has precisely those balls by simultaneous extension. Different small auxiliary readings may give conflicting coordinates, slots or additional edges outside these walks. Only equality of the original occurrences is used across pieces. This avoids any need to glue the auxiliary extensions.

## Interleaving the rows

In the original outcome let $r$ be the number of distinct queried root classes. Record these ranks only on the first visit to each queried root in a component's walk. When the gap between consecutive first visits is $`g\le L`$ steps, the cyclic rank distance in the original preorder is at most $g$. Indeed a larger distance would leave at least $g$ distinct intervening classes **on each arc**. Retain the endpoints, one representative per chosen class and one observing centre per edge. Adding the vertices and owners of this subwalk costs at most $`5g+4`$ names in all. The retained strict comparisons survive. The owner steps in the new preorder have cyclic distances at most one and cannot span either arc. This proves the estimate even at the full level.

Use a sign and a unary magnitude for each cyclic difference. Short gaps charge at most the total length of the walks. At most $`3Bk/L`$ gaps are longer, each costing $`O(k)`$ bits by the trivial rank bound. Number ranks in increasing order from zero, and give a walk with no queried roots initial value $r$. Sort the whole components by initial value and give the counts at each possible value in unary with separators. The cost is linear in the number of components plus $`r+1`$. There is no cost for recovering a former component order under simultaneous renaming. Use the same sorted order for specifying which walks have been split. If $`r=0`$ no rank differences are needed.

These data use $`O_R(k)`$ bits including delimiters. Enumerate permitted lengths as unary compositions of the indicated budgets, then the finite fields, masks, indices and ranks. Test identifications and local admissibility and discard inconsistent strings. Deduplicate, then close under every subset of the queries with comparisons restricted and ranks renumbered. This is a list of size $`2^{O_R(k)}`$ generated in $`2^{O_R(k)}\mathrm{poly}(n)`$ bit time using [the component canonicalization](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/quotient.md#generating-and-pricing-the-matrix). Every positive orbit of every feasible family occurs. The enumeration may keep forced zeroes. Its construction needs no test for completion to a common ordered square.

## Checks

[tours.py](tours.py) tests the records on split tori of height 47 and widths 3, 4, 7 and 19, at radii one and two, with pieces of length at most 16. Each site has two slots joined by an edge. Horizontal and vertical edges use different slots. The small widths deliberately allow short horizontal periods in these controls. A two-piece record reverses the horizontal sign and interchanges slot names compared with the one-piece records. Different origins are allowed. The equality decoder uses only the recorded data. It compares every resulting class and edge with the original after reconstruction.

There were 152 trials, 21,444 directed steps, 2,167 pieces and 1,289 intersecting pairs. Of 3,456 individual or paired readings, 934 used masks with nonzero return offsets. There were 408 vertices belonging to at least three pieces and eight rank changes across the cut. This tests the decoding argument under the stated local conditions. The controls do not represent the ballot or verify any feasibility claim.

The four declarations in [Walk.lean](Walk.lean) passed Lean 4.19.0 with only `propext` and `Quot.sound` reported. The local path properties, bit cost and passage from ordered ball laws to the finite readings are proved by hand.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-orbits
python3 -B "$here/tours.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin) < "$here/Walk.lean"
node graph/github_math.cjs "$here/walks.md"
```
