# Building the smaller systems directly

COUNT · [three tests](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) · [support facts](paths.md) · [coefficient replay](extensions.py)

Let $`b=3\cdot2^R-2`$, the maximum number of vertices in a closed subcubic ball. We count bit operations for fixed compiler, radius and $C$. Inputs here are the scheduled size $`n=2cs^2`$ and level $`k\le\min(n,C(j+1))`$. First assume $`s\gt k\ge10^6 b^3`$, with (4) of [the corner proof](corners.md#the-scalar-tests-agree-on-every-table) and $`k\ge h+4`$ if using the centred square. These assumptions apply eventually in the claimed range.

## Symmetry and local checks

An answer specifies the set of centres, a closed induced ball with actual vertex names at each, and the joint preorder of queried checked roots. A permutation acts simultaneously on all occurrences, including centres. Use the following groups.

| Condition | Group fixing name one | Other name classes |
| --- | --- | --- |
| Fixed winners | $`S_{n/2-1}\times S_{n/2}`$ | Nonisolated winners and losers |
| Either scalar | $`S_{n-1}`$ | One class of all nonisolates |

The sole-isolate and vote tests apply at the queried centres. In the scalar case compute the votes when needed, with no prescribed winning class for any nonisolated name. One can check simultaneous extension as balls by taking the union $U$ of all displayed names and edges, checking simplicity and maximum degree three, and rereading every named induced ball **in this union**, including all edges within the rim. All visible paths and edges are mandatory in any extension. Conversely unused names can be added without edges for this balls-only test. Check the flag, horizontal tie, immediate vertical step, wrap and pair compatibility tests in both directions on the queried roots. See [the precise local conventions](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data). Every condition is preserved on deletion, recomputing the union from the retained balls.

The unpruned list still has $`2^{\Theta(k\log(k+1))}`$ orbits in the worst case. For the upper bound partition $`bk`$ vertex occurrences, assign classes and ranks and use a finite choice of ball shapes per centre. For the lower bound use [the disjoint-ball matching](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/quotient.md#a-matching-that-survives-the-quotient). The strict comparison order fixes the centres and intersections recover the matched pairs even if their name colours are forgotten. Thus larger symmetry in the scalar versions alone cannot give the desired bound.

## Why one can generate only exponentially many candidates

Here are the details of the transfer from [the earlier encoding](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/support.md). Its hypotheses on positive outcomes are now supplied by [the new path proof](paths.md), with no type counts. Put
```math
 m=\left\lfloor k/(10^5 b)\right\rfloor,\qquad
 \Delta=b^2,\qquad u=\left\lfloor m/(\Delta+1)\right\rfloor .
```

1. **Small connected restrictions.** For at most $`t\le2m`$ centres with connected union, adjoin all visible vertices as centres and then their owners, at most $`t+2bt`$ names in total. The isolate alone has a fixed answer. Otherwise each position is covered. In one positive extension of this small reading every displayed edge is internal to a cell or crosses one of the four directed joins. On a spanning tree, add the corresponding zero or signed unit steps from a common origin. Comparing two paths or adding a further edge uses at most $`2bt+1\le k/1000`$ moves. By the short path result two vertices have the same owner exactly when their offsets agree. Each other edge also has the indicated displacement. Thus an offset and a slot within a cell identify a vertex, with no choice of a numerical global origin. Give the tree by parentheses, its step labels, each vertex's slot, class and query status, and for each neighbour its step and slot. This finite alphabet encodes all edges by dictionary lookup in $`O_R(t)`$ bits. The extra coordinates can then be discarded.
2. **Splitting at the full level.** Connect centres when their balls intersect in a name. The components correspond to connected unions. At most $b$ centres see any one vertex in a common graph extension, so the maximum degree is at most $`\Delta`$. Keep components of size at most $m$ whole. In each larger component, root a spanning tree and cut off the subtree of a deepest vertex with at least $u$ remaining vertices below it counting itself. This removes between $u$ and $`1+\Delta(u-1)\le m`$ vertices. Repeat and keep any final nonempty remainder. At most $`k/u+k/m=O_R(1)`$ blocks come from the large components in total.
3. **Aligning blocks.** Each block has the small connected code. For each pair among the boundedly many blocks of large components, encode disjointness or a small connected code for their joint restriction with two centre colours. For an intersecting pair, recover its separate answers by keeping each side's balls, and specify isomorphisms to the given block codes, ignoring auxiliary offsets and slots. On $v$ connected vertices of degree at most three one can try at most $`v6^v`$ alignments by choosing the image of a start and the local neighbour bijections along a traversal. The index costs $`O(v)`$ bits. This recovers every cross-block coincidence of names. Take equivalence closure and verify all required equalities and inequalities. For a true positive tuple the original names specify the alignments, even if the auxiliary coordinates from different extensions disagree. No extension of all $k$ readings by their owners is assumed.
4. **Joint ranks.** Use the consecutive ranks of the full queried preorder. Record their number. In each block the first visits to queried roots along a tour of its spanning tree have successive cyclic rank differences bounded in magnitude by the intervening walk lengths, by [the two-arc argument](paths.md#small-paths-inside-full-observations). These lengths are at most $`2bm`$ individually and at most $`2bk`$ in sum. Signs and unary magnitudes suffice. For small whole components sort by initial rank, including a symbol for absence. Encode this nondecreasing list by unary counts for the possible initial values and give the component codes in the sorted order. There is no previous indexing to restore. The remaining boundedly many blocks can use binary initial values. All ranks, including ties between components, now cost $`O_R(k)`$ bits.

Enumerate these records with the stated size budgets, discarding malformed records. For example loop over block counts and sizes by unary compositions, choose the trees and finite local fields, and try the bounded lists of alignments and the rank strings. Reconstruction, testing and canonicalization take at most $`2^{O_R(k)}\mathrm{poly}(\log(n+2))`$ bit time in total. To canonicalize, colour $U$ by name class, query status and consecutive rank for queried roots, using a separate symbol elsewhere. Traverse each connected component trying all starts and neighbour orders. Use its least coloured adjacency string and sort the component strings. This costs at most $`v6^v`$ traversals per component of size $v$. The union and query flags recover the full balls. Any colour-preserving isomorphism extends over unused names exactly when the capacities are respected, so equality of the canonical strings tests orbit equality.

Include the empty answer and close the resulting list under all query subsets, restricting and renumbering ranks. This costs at most a further factor $`2^k`$ before canonicalization. Let $N$ denote the number of retained orbits. Thus $`N=2^{O_R(k)}`$. Extra locally admissible entries do no harm. No probability from any feasible law has been discarded, including at level $k$.

## Multiplicities without permutations of all names

Use one variable $`p_{[E]}`$ for the mass of **one named event** in its orbit. Set $`p_{[\varnothing]}=1`$, require nonnegativity and, for a representative $E$ on $I$ with $`|I|\lt k`$, require
```math
 p_{[E]}=\sum_{\substack{F\text{ listed on }I\cup\{x\}\\ F|_I=E}}p_{[F]}
 \qquad(x\notin I).
 \qquad (7)
```
Here and in the sum, restrictions include every old comparison. It suffices to use each visible unqueried $x$ separately and one fresh $x$ from each nonempty remaining class. Permutations fixing every visible name are transitive on fresh names of that class. **Do not multiply a row by the number of possible choices of this new centre.**

To compute a row, fix all visible names and $x$ pointwise. Choose the subset of these fixed names in the new ball, including $x$. For each name class $i$ choose a number $`f_i`$ of further names out of the $`m_i`$ still available after fixing $x$. There are at most $`b-1`$ further names altogether. Use $`f_i`$ placeholders in increasing label order for that class. Enumerate each simple edge set on the chosen vertices once. Insert a new checked root, if present, at a tie or in a gap in at most $`2k+1`$ ways. Retest locally and look up the canonical child. Each valid pattern contributes the integer
```math
 \prod_i \binom{m_i}{f_i}
 \qquad (8)
```
to its child's coefficient, or zero if the child is omitted. Indeed every selection of actual fresh names fills the ordered placeholders uniquely. Conversely sorting the fresh names of a concrete extension recovers exactly one pattern. This handles graph automorphisms even when several placeholders are interchangeable. Distinct patterns with identical canonical child **add**. There is no factorial charge for sorting the old names. The subsets of fixed names cost at most $`(bk+2)^{O_R(1)}`$ trials.

For the scalar rows use two fixed distinct nonisolate names $`x,y`$. Let $p$ be the probability of a vote at $x$ and $q$ that both vote. Generate their singleton and pair answers directly, reserving the specified centres before using (8). In the pair case use the union of at most $`2b`$ sites, enumerate its two ball subsets, the edges in each and all comparisons. The union uses every chosen site. Retest agreement and add contributions once per concrete answer. Keep all overlaps, including one centre lying in the other's ball. For $`a=n-1`$ the first and second moments are
```math
 \mu=1+ap,\qquad \nu=1+3ap+a(a-1)q .
 \qquad (9)
```
The coefficient three includes the diagonal and both orders with the isolate. Each pair of distinct nonisolates is ordered. With **just** the corresponding row for the chosen test impose
```math
 \begin{aligned}
 n(n+1)-(4n+2)\mu+4\nu &\le0 &&\text{for split},\\[0pt]
 n^2-4n\mu+4\nu &=0 &&\text{for centred}.
 \end{aligned}
 \qquad (10)
```
The fixed-winner version instead uses its prescribed centre tests and name classes. There are no conditional inventory rows or extra constraints copied from an argument with more spare names.

## Exact equivalence and bit lengths

The named systems are linear and invariant, including the unconditioned scalar row. Averaging keeps feasibility, and every positive atom contributes to the average on its orbit. In the other direction expand the listed values to all concrete answers and set omitted values to zero. For a listed parent, equivariance and (7) give every one-name restriction. An omitted parent has no listed child by deletion closure. This also ensures normalization at every level. Equations (9) and (10) restore the original scalar condition by invariance. Thus the smaller polytope represents **all invariant feasible laws**, or equivalently all averages of feasible laws, including their top-level probabilities. No attempt is made to recover a particular unsymmetrized law from its average.

There are $`O_R((k+1)N+1)`$ rows including nonnegativity. A restriction coefficient counts at most $`O_R((2k+1)n^{b-1})`$ extensions, since the new centre is fixed. In a scalar row the two centres are fixed before at most $`2b-2`$ fresh names, followed by the factors in (9) and (10). Coefficients have $`O_R(\log(n+2))`$ bits. These bounds allow dense storage and include adding repeated indices. If feasible, the bounded polytope has a rational vertex with $`O_R(N(\log(N+1)+\log(n+2)))`$ bits per coordinate by determinants. [Polynomial bit complexity of rational linear feasibility](https://www.sciencedirect.com/science/article/pii/0196677480900024) therefore gives, including construction and using the numerical value of $n$ in binary,
```math
 2^{O_R(k)}\mathrm{poly}(\log(n+2)).
 \qquad (11)
```
On unary input add the cost of reading and counting the size. This yields the requested $`2^{O(k)}\mathrm{poly}(n)`$ bound. For fixed winners and split the bound also covers all smaller levels $`k\ge2`$. A bounded $k$ allows the full list with (8), at a constant depending on the compiler. A violation of $`s\gt k`$ in the specified range gives only finitely many sizes since $`S(j)`$ grows superlinearly. The size condition (4) for the centred argument also has only finitely many exceptions. Use the full list on those as well.

## Finite comparison

[extensions.py](extensions.py) independently compares the coefficients obtained by keeping only initial subsets of the available names and using (8) against all named extensions in symmetric fixtures. Two fixed and four scalar cases use six sites, radius one, through four queries. These use assigned order data and a degree vote. Across 21,806 individual restriction equations, 12,820 used a visible new centre. Including the singleton and pair checks, 2,594 sums had distinct retained patterns with repeated orbit index. The split and rescaled centred expressions for vote counts one, three and four were respectively $`(20,16)`$, $`(0,0)`$ and $`(2,4)`$. The fixtures check the arithmetic and multiplicities only.
