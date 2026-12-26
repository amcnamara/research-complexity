# Square alternating rectangles, independent check of (12) and degree

**Confirmed.** I checked [the proof in matching.md](https://github.com/amcnamara/research-complexity/blob/427c3b6714f62c72dacd44e6f152653f9920966c/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-rectangles/matching.md) of `ge-order-rectangles` at `427c3b6714f62c72dacd44e6f152653f9920966c`. The pin includes six files. The verdict concerns only the square lower bounds in (12) and their degree assertion. It excludes extensions, upper bounds, later proofs and priority.

For $`n\ge1`$ take a square of independent Boolean entries. One finite real linear combination of cube indicators equals one pointwise on the full cube. Each cube fixes a full row of ones, a full column of zeros, or either alternating rectangle on two rows and two columns. Additional literals are arbitrary. Remove inconsistent cubes, combine equal cubes and discard zero weights. Let $L$ be either the entire row sublist or the entire column sublist, counting each cube once even if it fixes several violations. Write $`k(W)`$ for its number of distinct fixed cells.

```math
\begin{aligned}
\max_{W\in L} k(W)&\ge 2n-1,\\[0pt]
|L|&\ge\left(\frac{n}{5m}\right)^m,\qquad
\sum_{W\in L}|c_W|\ge\left(\frac{n}{80m}\right)^m
\quad(1\le m\le n/5,\ m\text{ integral}).
\end{aligned}
```

There is no bound on degree, support or precision in the hypotheses. No added variables or error are allowed. For $`n\lt5`$ only degree is at issue.

**Independence.** I am a returning reviewer with material exposure to the ordering control, tournament costs, matching, lifting and signed moments in this run. I froze the row-constant test, the cheap decision list challenge, random unresolved blocks and the column check before seeing this proof. The result record preserves that test and exposure verbatim. After pinning I checked the proposed matching functional and reconstructed the geometric identity using distinct projected lattice points. The matching functional and cone partition come from the pin. The lattice count and permutation exchange below are separate checks of the proof.

## First test and a failed small construction

On a row-constant input let $S$ be the set of one rows. No alternating pattern occurs. If $`S\ne\emptyset`$ there is no zero column, so the row sum is one. At the empty set the row sum is zero. Its difference over all rows is therefore

```math
\sum_{S\subseteq[n]}(-1)^{|S|}\mathbf 1_{S\ne\emptyset}=-1.
```

If a cube misses any row, toggling that row pairs equal values with opposite signs. Hence some row cube touches all rows. Its full row costs $n$ cells and the remaining rows cost at least $n-1$ more. This includes $n=1$.

The restricted identity can use just $n$ unit weights. For each possible first winning row require that full row and one chosen zero in each preceding row. This even attains the degree threshold on the restriction. Every such choice fails globally for $`n\ge2`$. Give the last row all ones, set the first row to a singleton one at the position the last term needs zero there, and leave intermediate rows empty. The neighborhoods are nested. No column or rectangle term can help, yet the only winning row fails its chosen test. Thus the restricted degree computation alone gives no exponential cost estimate.

## Checking the signed test

In a square block of side $`m\ge1`$, regard cells as edges of a bipartite graph. Let $`H(A)`$ indicate a perfect matching using edges in $A$. The positive squarefree monomials form a basis by triangular evaluation on subsets. Thus $`T(x_A)=H(A)`$ defines a single linear functional. For disjoint positive and negative masks $P,N$ its response is

```math
D(P,N)=\sum_{B\subseteq N}(-1)^{|B|}H(P\cup B).
```

In particular a nonzero response requires a perfect matching among the fixed cells, of either sign.

**Alternating rectangles.** Fix all other choices in the difference. Write $A$ for the resulting edge set, containing $`(u,x),(v,y)`$ and missing $`e=(u,y),g=(v,x)`$. If $A$ has a perfect matching the four values are one. Otherwise no matching after adding both edges can use both, since the old diagonal would replace them.

For a separate check of the two single additions, suppose each succeeds. Take their matchings as bijections $`M_e,M_g`$ from rows to columns. They use $e$ and $g$ respectively. Put $`\sigma=M_g^{-1}M_e`$. On distinct cycles of $u,v$ use $`M_e`$ on the cycle of $v$ and $`M_g`$ elsewhere. If they share a cycle, use $`M_e`$ along the segment starting at $v$ up to but excluding $u$, then the old edge $`(u,x)`$, then $`M_g`$ elsewhere. Indeed each step takes the next row's $`M_g`$ column, and $`x=M_g(v)`$ closes the segment. Both constructions give a matching in $A$, impossible. Hence the mixed two-edge difference is zero. This proves cancellation for every refinement in either orientation.

In particular the point weights of $T$ vanish off the nested matrices. Two incomparable row neighborhoods give the two columns of an alternating pattern. Nested neighborhoods can all be made prefixes by ordering columns in successive differences and then inserting each row after its prefix. The later label wins. Tied rows can be put in any order.

**Normalization.** Let $f$ indicate some winning row. The constant has response $`H(\emptyset)=0`$. In inclusion-exclusion for $f$ the union of the specified complete rows admits a matching exactly when every row was specified. Consequently

```math
T(f)=(-1)^{m+1},\qquad
\Lambda(g)=(-1)^{m+1}T(fg),\qquad \Lambda(1)=1.
```

Every point with nonzero weight under $`\Lambda`$ has a winning row and nested neighborhoods. Zero columns are impossible there. A row cube implies $f$ so its absolute response is $`|D(P,N)|`$. This also verifies the pinned degree proof using the entire square as the block, independently of the range of $m$ for (12). At $m=1$ the normalized test simply evaluates the one bit at one.

## Mixed signs and the projection

Edges outside $`P\cup N`$ remain forbidden. The risk in (16) is counting many completions of the same optional vector or splitting its residual into too many parts. I checked both possibilities.

Write $`a_e`$ for the row and column incidence vector of an edge, $b$ for the all-ones margin vector and $C$ for the cone generated by the positive edges. For $`B\subseteq N`$ let

```math
Q_B=\left\{z\in\mathbb R_{\ge0}^N:\space
\mathrm{supp}(z)\subseteq B,\quad b-\sum_{e\in N}z_ea_e\in C\right\}.
```

This is a coordinate projection of the nonnegative unit-margin arrays on $`P\cup B`$. Every entry is at most one. For any such array a subset of rows sends its whole weight to its neighbors, so it has at least as many neighbors as rows. To see sufficiency, start alternating paths from all unmatched rows of a maximum matching. Any reached free column gives an augmenting path. Otherwise all reached columns are paired with reached rows, all neighbors of reached rows are reached, and the starting rows are extra. This contradicts the inequality unless the matching is perfect.

Apply this argument to the positive support. Subtract the smallest weight along a perfect matching and renormalize if any weight remains. At least one edge disappears each time. Thus the array is a convex combination of allowed permutation matrices. It follows that $`Q_B`$ is an integral polytope if nonempty and its nonemptiness indicator is $`H(P\cup B)`$.

### Number of parts

For nonempty $P$ intersect $C$ with the hyperplane of row weight one. Both the row sum and column sum are one, so the slice has dimension $`d\le2m-2`$. A triangulation with the given vertices suffices. The pinned coning construction works because the same vertex order restricts to each common face. For computation I instead lifted edge $`(i,j)`$ to height $`2^{mi+j}`$ with zero-based indices. The lower envelope projects to the whole slice by minimizing height on each vertical fiber. Projected lower faces meet face to face since both lifts on an overlap are that minimum. On a lower face the heights are affine functions of the incidences. A cycle would force equal sums on alternating edges, impossible for distinct powers of two. Forests are independent by peeling leaves, so the lower faces give simplices. The test in `geometry.py` solves row plus column potentials on each spanning forest and checks that every other edge is above them.

Select $d$ coordinate functionals independent on the direction space of the slice. This gives an injective projection on its affine span. If $r$ selected coordinates are rows and $`s=d-r`$ are columns, the projected slice lies in a product of two standard simplices of volume $`1/(r!s!)`$. Each maximal projected simplex has volume at least $`1/d!`$ by integrality and nondegeneracy. Their interiors are disjoint, so there are at most $`\binom dr\le2^d`$ of them. Counting even repeated faces and including the empty face gives at most

```math
2^d\,2^{d+1}\le 16^m
```

relatively open cone parts. This includes a point slice with the convention of unit zero-dimensional volume. For empty $P$ use just the origin.

### One signed contribution per part

Index a part by the independent rays $`S\subseteq P`$ of its simplex, taking the empty set for the origin. For exact optional support $`J\subseteq N`$ and residual in this part, the cell $`Q(J,S)`$ is the projection of the strictly positive unit-margin arrays on $`E=J\cup S`$. The coefficients on $S$ are uniquely determined by the residual and vary linearly on its span. This projection is therefore one-to-one for this cell and for its closure.

A nonempty such cell is the relative interior of a single integral polytope. Indeed positivity gives a relatively open set in the margin flat. Its closure is the full nonnegative array polytope on $E$ by interpolation with a positive point. Each attainable zero lies on a proper supporting hyperplane. The preceding decomposition into matchings proves integrality after projection as well. Nonemptiness is equivalent to having a perfect matching and every edge lying in some perfect matching in $E$, by averaging those matchings. In that case

```math
\dim Q(J,S)=|E|-2m+\kappa(E),
```

where $`\kappa(E)`$ counts connected components on all vertices. Negating column coordinates makes the incidence columns oriented differences. Their rank is the size of a spanning forest since each extra edge is a sum of signed path differences.

**Pinned count.** Cutting any relatively open cell through its interior in relative codimension one replaces its sign by twice that sign plus its opposite. Hyperplanes containing or missing the cell leave it intact. Including all affine-span and facet equations thus gives a common refinement with unchanged signed count. A nonempty closed polytope has count one by taking an interior point relative to its span and pairing every proper nonempty open face with the open segments from the point to it. These are the relative interiors of the corresponding pyramids. Every noncentral point has a unique radial endpoint. The same count holds for a point. This justifies the cut argument, including lower-dimensional cells.

### Independent check by dilation

For a positive integer $t$ count **distinct** lattice points in $`tQ_B`$. I recover the signed count from the constant coefficient of this polynomial in $t$. The following details establish the constant even for a cell whose affine span has smaller dimension than the ambient space.

Take any closed integral polytope of dimension $d$ and triangulate using its vertices. Choose a relative interior point $w$ off the finitely many simplex facet hyperplanes. Assign each point to the maximal simplex entered by moving an infinitesimal distance toward $w$. For the relative interior use the opposite movement. The latter excludes every boundary point by a supporting inequality. At a simplex facet the test uses the sign of the corresponding barycentric coordinate of $w$. Thus each simplex receives a half-open copy, and reversing the direction complements the opened facets. Just the simplex containing $w$ is fully closed in the first partition and fully open in the second. All others have both signs since the coordinates sum to one.

For simplex vertices $`v_0,\ldots,v_d`$, write a lifted lattice point of height $t$ uniquely in rays $`(v_i,1)`$. Its coefficients must be positive at open facets and nonnegative at closed ones. Remove nonnegative integer parts to leave coefficients in $`(0,1]`$ and $`[0,1)`$ respectively. This leaves finitely many lattice representatives with integer heights $`0\le h\le d+1`$. For each representative the number of ways to restore the parts at height $t$ is

```math
\binom{t+d-h}{d}=\prod_{j=1}^d\frac{t+j-h}{j}.
```

For $`1\le t\lt h`$ this is zero as required. Its constant coefficient is one at $h=0$, zero at $`1\le h\le d`$ and $`(-1)^d`$ at $h=d+1$. Height zero occurs once in a completely closed simplex only. Height $d+1$ occurs once in a completely open simplex only. A point contributes one directly. Thus the polynomial constants are one for a nonempty closed polytope and $`(-1)^d`$ for its relative interior. The empty set contributes zero. This uses polynomial continuation from positive scales, avoiding any assumption about dilation of an open cell at zero.

For each $t$ the cells are disjoint and exhaustive in the projection. A point with exact support $J$ contributes to exactly those $B$ containing $J$. Alternating over $B$ cancels it unless $J=N$. Comparing constant terms gives

```math
\begin{aligned}
D(P,N)
 &=(-1)^{|N|}\sum_{S:\ Q(N,S)\ne\emptyset}(-1)^{\dim Q(N,S)},\\[0pt]
|D(P,N)|&\le 16^m .
\end{aligned}
```

This agrees with (17) for arbitrary mixed masks, including $`N=\emptyset`$. Counting all full arrays before projection would weight points by the number of completions and would require a different argument.

## Random placement, with support charged separately

Choose uniform $m$-sets of rows and columns independently. Order all outside labels uniformly before all block labels. The crossing entries are fixed by the later-wins rule. For each such placement, including its outside order, apply $`\Lambda`$ inside. This test is common to the entire identity. Every point it charges extends an order and has a winning row. Consequently only row terms can contribute. If a cube also fixes an alternating pattern its contribution is zero.

Write $`v_W`$ for the signed evaluation of a fixed row cube at that placement, before averaging over placements. A winning row must be internal since any outside row loses to every internal column. Thus either the outside and crossing entries fail a requirement or the internal cube retains a complete row. In the latter case $`|v_W|=|D(P,N)|`$ for the internal masks. In particular, a nonzero evaluation requires an internal perfect matching of fixed cells.

Choose any inclusion-maximal matching of $q$ fixed cells of $W$, signs ignored. Its $2q$ endpoints cover every fixed edge since any uncovered edge could be added. If its endpoint set meets the block in an exact subset $U$ of size $a$, a nonzero response forces $`a\ge m`$. Each of the $m$ disjoint internal matching edges must use at least one of these endpoints.

Put $`p=m/n`$. On either side, inclusion of $k$ specified labels is impossible for $`k\gt m`$. Otherwise the successive factors $`(m-i)/(n-i)`$ are at most $p$. Independence across sides bounds the probability of the exact intersection by $`p^a`$. For each choice of block sets with this intersection, at least $`\max(0,q-a)`$ matching edges lie outside. Their directions are independent fair bits by swapping the labels in each disjoint pair in the uniform order. Further constraints can only reduce the event. The conditional cost is at most $`2^{a-q}`$, valid even for $`a\gt q`$.

Summing these bounds and using $`5p\le1`$ gives

```math
\begin{aligned}
\Pr[v_W\ne0]
 &\le 2^{-q}\sum_{a=m}^{2q}\binom{2q}{a}(2p)^a\\[0pt]
 &\le (5p)^m 2^{-q}(1+2/5)^{2q}
  =(5p)^m(49/50)^q\le(5p)^m.
\end{aligned}
```

This includes the endpoint $n=5m$ and an empty tail when $`2q\lt m`$. For the row sublist $L$ we have $`\sum_{W\in L}c_W v_W=1`$ at every placement. At least one evaluation is nonzero there. The union bound and then, separately, the triangle inequality and the mixed coefficient bound give

```math
\begin{aligned}
1&\le\sum_{W\in L}\Pr[v_W\ne0]\le |L|(5p)^m,\\[0pt]
1&\le\sum_{W\in L}|c_W|\,\mathbb E|v_W|
 \le(80p)^m\sum_{W\in L}|c_W|.
\end{aligned}
```

Here the probability is on ordinary placements. The signed block evaluation is inside the event. The first line imposes no bound on any coefficient. Both resource estimates follow by division.

Finally $`Y_{ij}=1-X_{ji}`$ is an involution on inputs and sends a mask pair to $`(N^{\mathsf T},P^{\mathsf T})`$. It exchanges the two selected sublists and exchanges the alternating patterns, preserving simultaneous violations. It commutes with merging and preserves each coefficient and degree. Applying the row argument to the transformed identity proves all three column bounds.

## Adverse examples and finite coverage

[controls.py](controls.py) checks all labelled ternary masks through side three and every choice of the earlier zero tests above. On side three there are 144 masks with both a complete positive row and an alternating rectangle. Across 27 proposed lists and 115 nested winning inputs there are 936 missed list-input pairs, with every list failing.

[geometry.py](geometry.py) uses permutation enumeration and a signed subset transform for the left side of (17). The right side uses the regular triangulation and dimensions above. Adjacent row and column swaps generate each orbit of $P$. For each representative the script uses **every** disjoint $N$, weighting the count by the orbit size. The peak columns report absolute values for all masks, masks with all three edge states, and masks with a complete positive row. A zero for an empty class is a placeholder. The last column is the largest number of distinct cone parts used on the representatives.

| Side | Positive orbits | Pairs tested | Labelled pairs covered | All | Three states | Row | Parts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 3 | 3 | 1 | 0 | 1 | 2 |
| 2 | 7 | 39 | 81 | 1 | 1 | 1 | 12 |
| 3 | 36 | 1,935 | 19,683 | 2 | 1 | 2 | 104 |
| 4 | 317 | 390,815 | 43,046,721 | 4 | 4 | 4 | 1,008 |

At side four take the first row and column positive except for their intersection, leave that corner forbidden and take the remaining three by three negative. The result is $`D=-4`$. This tests a case with both fixed-present and forbidden edges. Atom weights independently sum to zero, vanish off nested matrices and give the asserted normalization through side four.

[dilate.py](dilate.py) counts projected integer vectors by adding projected permutation matrices and deduplicating. To see completeness, an integer optional vector in a dilation leaves integral residual margins. In a fractional completion on $P$ every vertex with a nonintegral incident edge has at least two. Follow a cycle of such edges and perturb with alternating signs until some entry reaches an integer, without crossing another integer. This preserves margins and nonnegativity, and iteration gives an integral completion. Subtract perfect matchings one at a time to decompose the full integer array. Hence the sums used by the script give exactly the desired projected points.

The polynomial degree is at most $`k=(m-1)^2`$ since the upper left subarray determines all remaining entries at fixed margins. Each exact-support count also has this bound by subtraction over supports. The script uses scales one through $k+1$, predicts $k+2$ and checks the constant against the Boolean transform for every mask through side three with the same orbit reduction. Among 1,935 cases at side three, 249 have positive counts at the last scale and zero constant.

[placement.py](placement.py) enumerates block sets and computes outside order probabilities by counting linear extensions on constrained labels. It checks two greedy matchings, with opposite scan orders. For the seven test cubes the nonzero probabilities equal the expected absolute responses at both sizes below.

| Further tests after one full row | $`(n,m)=(5,1)`$ | $`(n,m)=(10,2)`$ |
| --- | --- | --- |
| None | $1/5$ | $0$ |
| Another complete row | $0$ | $1/45$ |
| Zeros in one shared column on the remaining rows | $9/125$ | $1/25$ |
| Remaining diagonal positive | $1/400$ | $1/57600$ |
| Remaining diagonal negative | $9/400$ | $17/57600$ |
| Mixed | $7/1500$ | $11/2025$ |
| Alternating rectangle | $0$ | $0$ |

That equality fails in a useful test. For $`(n,m)=(15,3)`$ require a full first row and zeros in the first three columns of the next two rows. Only the first three rows and columns together contribute, with signed response $-2$. The survival probability is $1/207025$ and the expected absolute value is $2/207025$. Treating every surviving value as a unit would be invalid. The script also checks the tail for every matching size at the two table sizes and at $`(25,5),(160,1),(320,2),(513,3)`$.

## Literature and limits of the comparison

* [Beniamini and Nisan, *Bipartite Perfect Matching as a Real Polynomial*, Theorem 1, v2](https://arxiv.org/pdf/2001.07642v2#page=2) gives the ordinary coefficient as the matching-covered sign from the cycle rank, zero off that class. In the notation here this coefficient for $N$ is $`(-1)^{|N|}D(\emptyset,N)`$.
* [Beniamini, CCC 2022, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.1/LIPIcs.CCC.2022.1.pdf#page=2) and [Lemma 25](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.1/LIPIcs.CCC.2022.1.pdf#page=12) treat the dual polynomial and its blocks. For nonempty $N$ the coefficient in $`1-H(1-x)`$ equals $`-D(K\setminus N,N)`$ where $K$ is the full edge set. This follows by complementing the summation subset inside $N$. For (16) both fixed-present edges and edges forbidden even after adding $N$ may occur in the same difference. Neither coefficient identification alone provides that bound.
* [Beck and Sanyal, *Combinatorial Reciprocity Theorems*, Theorem 5.2.3 and §5.3](https://matthbeck.github.io/papers/crt.pdf#page=175) give reciprocity for lattice polytopes and the half-open method. The application here counts the projected optional vectors by exact support.

The shared search had stale vectors in some collections. I used the published proof at the pin and treated nearby lexical results as leads only. The academic index returned 11 citing records and 18 references in S2AG for the first matching paper, five and 35 for the second, identifying the preprint and journal or proceedings records in each case. Coverage includes a partial CS citation graph with citing year from 2020, Crossref to arXiv through July 2026 and arXiv metadata through 25 December 2026. The counts measure discovery coverage. Priority remains unresolved. The consequence verified for the order obligation is that cancellation with arbitrary real coefficients cannot evade either finite bound in the stated literal representation.

## Formal coverage and replay

The hand proof establishes the constructions and the geometric and probabilistic premises. The following Lean files verify 17 statements.

* [Rows.lean](Rows.lean) verifies the OR difference, cancellation, row coverage and cell count assuming the restricted identity and locality. It also checks the inclusion-exclusion sign given the matching values on unions of rows.
* [Cells.lean](Cells.lean) checks the subset cancellation, full-support extraction, coefficient inequality from the signed partition and face budget from dimension and simplex count.
* [Heights.lean](Heights.lean) evaluates the constant polynomial factor for every representative height. The lattice decomposition is by hand.
* [Costs.lean](Costs.lean) proves the tail from per-intersection costs and the two separate bounds from a pointwise signed evaluation, size and frequency hypotheses, including the final constants.

The instantiation on cubes, exchange argument, polyhedral partition, volume comparison, extension to total orders, sampling probabilities and transpose-complement step remain hand arguments. The finite checks are independent implementations for the ranges above. No implication needed by the reviewed square statement remains open in this reconstruction. A change to the model, source revision or conclusion needs separate assessment.

Use the repository root and the sibling `math` project with Lean 4.19.0 and the Mathlib revision below. The reported axiom lists are subsets of `propext`, `Classical.choice` and `Quot.sound`.

```sh
set -eo pipefail
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-fifteen
for script in controls geometry dilate placement
do
  python3 -B "$d/$script.py"
done
node graph/github_math.cjs "$d/review.md"
root="$PWD"
work="$root/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for name in Rows Cells Heights Costs
do
  lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
done
```
