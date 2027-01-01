# Which factors must change between tied winners?

**Candidate for [slack](../../../../../../OBLIGATIONS.md).** With polynomial total cost, near **every** pure price a single mixture needs $`n^{2-o(1)}`$ distinct pairs of positive factors making opposite changes on comparisons of tied winners. These are genuine payments on losing columns at that mixture. The same comparisons force distinct indices of the negative lift. There are paths through neighboring optimizer cells with independent changes even when measured just on the losing parts of the payments.

There is a limit to the locality of the assertion. Each selected first crossing spends new indices on the actual losses. The two opposite mixed changes can occur on different steps. A [three-vertex example](#a-middle-cell-can-use-an-old-index) shows the distinction even with the exact losses and all mixtures. The result leaves the unrestricted cost order open.

## What is counted

Use [the direct mixture table](../../../../MODEL.md) and [model checks](cube.md#checks-on-the-model) at `54b4f41ec6d4a88aedce4147bbfa309058a097cd`. Take **any** nonempty polytope $Q$ and fixed nonnegative columns $`f(x,q)\in\mathbb R^b`$, $`j(q)\in\mathbb R^a`$ for all words and all vertices, with nonnegative coefficients at every mixture satisfying

```math
 c_\lambda^\top f(x,q)=H_\lambda(x)+T_\lambda(q),\qquad
 d_\lambda^\top j(q)=T_\lambda(q)=h_Q(u_\lambda)-u_\lambda(q).
```

A negative lift supplies $j$ by taking one preimage per vertex and using support duality. Equations are free and fibers may be unbounded. One may also use $`j(q)=f(0,q)`$, $`d_\lambda=c_\lambda`$, $a=b$ to obtain the positive conclusions without a bound on negative cost. In that case the two lists refer to the same dictionary and their counts cannot be added. There is no restriction on branchwidth, on redundancy or on the signed corrections in the model. Every assertion applies afresh to each redesign.

Fix a pure anchor $`A_0`$ and the [grid](grid.md#an-array-in-the-permitted-simplex) of `939d2bacc2accc1f995ca48e74a1c719db7830c4`. It has $N$ slots of $m$ positions with $`3\mid m`$. Use one sufficiently small common $`\theta\gt0`$, arbitrarily close to zero. An array $B$ prescribes an $`m/3`$-subset $`B_e`$ per slot, and we write $B$ also for its mixture. With $`\sigma=\theta/N`$,

```math
        H_B(x(e,Y))=\sigma g(|B_e\cap Y|),\qquad
        H_B(0)=0,\qquad g(l)=(l-1)(l-2)/2 .
```

Use only words $`x=x(e,Y)`$ with $`|Y|=m/3`$ in the comparison. For each such $x$ take the simplex on the pure masks at which $x$ wins, scaled about $`A_0`$ by $\theta$. It contains every array with $`|B_e\cap Y|=1`$. The target words $x,0$ both win throughout it. All its negative winners belong to the anchor face. Group vertices with identical readings there. A **cell** is the closure of a full-dimensional region with one winning class, relative to this simplex. Fix one vertex of each class. Neighboring cells share a relative facet. Their representatives simultaneously maximize at the wall. This use of adjacency permits persistent ties, and does not require a physical edge of $Q$ or a facet of the unrestricted normal fan.

Fix the observer $B$ and its coefficients. Write $I,K$ for the positive supports of $`c_B,d_B`$ respectively. Define the payment difference at each vertex by

```math
 P_i(x,q)=c_{B,i}\big(f_i(x,q)-f_i(0,q)\big).
```

It sums to $`H_B(x)`$. The mixed change on a step $`q\to q'`$ is $`P_i(x,q)-P_i(x,q')`$. Neither the column vectors nor the observer coefficients are changed along a path.

## Statement

For any integer $`h\ge1`$ put

```math
 \rho=b(m+1)^2\,2^{-m/6},\qquad
 \eta=(1+a+b)^{5h}\rho^N,\qquad \gamma=\frac{\sigma}{2b^2}.          \qquad (1)
```

Outside a fraction at most $\eta$ of arrays, **every** pair of observer certificates admits $h$ successive comparisons as follows. Index lists start empty. At a step the earlier lists are denoted by $`J\subseteq I`$ and $`L\subseteq K`$. A new index on either side is outside its earlier list.

1. There is a word $x$ with one hit at both $B$ and another array $C$ in its slot. Some certificates at $C$ still use every index in $J,L$ with strictly positive coefficient. Take a representative $q$ of a cell containing $C$ in the word's tie simplex. It is a winner at $C$ and a strict loser at $B$.
2. Two new indices $`i_+,i_-\in I`$ satisfy
```math
               P_{i_+}(x,q)\gt b\gamma,\qquad
               P_{i_-}(x,q)\lt-\gamma .                               \qquad (2)
```
3. A path of neighboring cells leads from this cell to one containing $B$. The loss $`T_B`$ strictly decreases at each transition of representatives. Already on the **first transition**, $`q\to q'`$, there is a strict payment drop on a new positive index for $x$, a new positive index for $0$, and a new negative index for $j$. The two positive drop indices can coincide with one another or with the signed pair in (2). Every index just named is absent from **every** corresponding certificate at $C$ and at the anchor. Append all of them to their respective lists, with repetitions removed.
4. If $`T_B(q')\le\gamma`$, the two indices in (2) have opposite mixed changes on this first transition. Without this assumption, their changes still have opposite signs over the path. The two lists of signed indices from (2) are disjoint and each has rank at least $h$ on actual adjacent mixed changes. The negative list of drop indices has rank at least $h$ on adjacent negative slack changes. Details including clipping appear below.

Thus there are at least $2h$ distinct positive indices and $h$ distinct negative indices in the two separately supplied dictionaries. The starting vertices and first directed transitions are distinct within this sequence. This counts actual indices once. Ranks on overlapping tests may still share indices.

For $`a+b\le n^P`$ at fixed $P$, take $m$ the first multiple of three at least $`24(P+1)\log_2 n`$ and use the [grid dimensions](grid.md#optimizer-cells-and-rates) there with this new $m$. Then $`\rho\le2^{-m/12}`$ eventually. With

```math
             h=\left\lfloor\frac{Nm}{128\log_2(1+a+b)}\right\rfloor
```

we have $`\eta\le2^{-Nm/32}`$ and $`h\ge n^2\exp(-O_P(\sqrt{\log n\log\log n}))`$. Only the named arrays are counted. The exceptional fraction is not a measure on the whole simplex.

## Why some change must evade every short list

**A threshold bound.** On one slot let both rows and columns come from the $`m/3`$ layer and let $`U=\binom m{m/3}`$. A test chooses an initial segment in one fixed column order separately for each row. If it accepts no singleton intersections, it accepts at most

```math
                         (m+1)2^{m/2} U
```

disjoint entries. Indeed, index columns from zero. Compare the index with the length of the segment in $m+1$ bits. A selected index has zero where the length has one at the first difference. For each such position and common prefix, this is a rectangle. At fixed position the rectangles from different prefixes use disjoint row sets and disjoint column sets. For a rectangle with side sizes $s,t$, the number of disjoint entries is at most both $2^m$ by the [rectangle induction](cube.md#which-rows-break-this-completion) and $st$ by area. Use $`2^{m/2}\sqrt{st}`$ and sum by Cauchy–Schwarz, then sum over positions. The same bound holds on any subfamily by giving omitted rows empty segments.

Each row has $`\binom{2m/3}{m/3}\ge2^{2m/3}/(m+1)`$ disjoint columns. Hence $b$ such tests covering all disjoint pairs on a subfamily while avoiding its singleton hits imply a row fraction at most $\rho$. This version uses **two fixed layers**. It avoids a distributional inequality in the [earlier nested test](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-tied-swaps.md#4-a-nested-test-on-disjoint-pairs).

**Choose comparisons before looking at the observer.** For each pair of lists $J,L$ totaling at most $5h$ indices and every word $`x(e,Y)`$, fix the following data once. If possible, choose an array $C$ with one hit at $x$ admitting positive and negative certificates whose supports contain $J,L$, respectively. Choose a representative $`q_{J,L,x}`$ of any cell in this word's tie simplex containing $C$. Such a cell exists by closed coverage. If there is no such array, use an arbitrary vertex for the column and mark it as a fallback. The choices do not depend on $B$. The existence criteria range over **all** certificates for the fixed table.

Fix the lists. Call a row captured if it admits certificates using $J,L$ such that on every one-hit word at that row

```math
              P_i(x,q_{J,L,x})\le \frac{\sigma}{2b}
                         \qquad\text{for every }i .                    \qquad (3)
```

For those words $B$ itself is eligible as $C$, so no fallback occurs. At every disjoint word the payment sum at the chosen column is $\sigma$, including at fallback columns and arbitrarily large losses. Some index strictly exceeds (3). For each slot and each projected row take one realizing captured array with its certificates. For factor $i$ order the columns in decreasing order of

```math
                f_i(x,q_{J,L,x})-f_i(0,q_{J,L,x}).
```

This order is fixed for the entire projection. Thresholding its product with the nonnegative observer coefficient above $`\sigma/(2b)`$ selects an initial segment, empty for coefficient zero. Thus all disjoint pairs are covered and all singleton hits avoided. The threshold bound applied at each slot and the product of projection sizes give captured fraction $`\le\rho^N`$ for these same lists. Encoding the two sets of indices in one ordered list with side tags and blank padding costs at most $`(1+a+b)^{5h}`$ names. This proves (1) by a union bound. No union bound over real coefficients is needed.

## How the earlier indices are excluded

Choose an uncaptured observer and any certificates there. At each step both current lists are in the observer supports. Failure of (3) gives a one-hit $x$ and a positive payment exceeding $`\sigma/(2b)=b\gamma`$ at the chosen $q$. At $C$ this column and its anchor are tight. Nonnegativity makes **each** of $`f_i(x,q),f_i(0,q)`$ zero for $`i\in J`$, and $`j_l(q)=0`$ for $`l\in L`$. The payment sum is zero at $B$ on that word because $x$ wins at $B$, even though $q$ can lose. Some negative payment must be below $`-\gamma`$, since otherwise $b$ terms could not offset the positive one. Both indices are outside $J$. The two total payments at $x,0$ equal $`T_B(q)`$, so that loss exceeds $`b\gamma`$.

In particular a prescribed set of up to $5h$ active indices across both sides can never meet all such comparisons. For a single comparison we can initialize the lists with precisely that set. The new signed indices and the first loss drops below avoid the entire set.

Take a generic relative interior point of the chosen starting cell and a segment from it to $B$ inside the tie simplex. It crosses only relative facets before its endpoint. To justify this, for every face of codimension at least two avoid the affine span of that face with $B$ when choosing the starting point. There are only finitely many proper subspaces to avoid. One can first subdivide by all nonidentical equality hyperplanes and then ignore crossings without change of maximizing class. A change from $q$ to $`q'`$ occurs where their affine score difference switches sign strictly before the endpoint. The new score is strictly larger at $B$, hence $`T_B(q')\lt T_B(q)`$. The last representative wins at $B$ by continuity. There is at least one change because the starting loss is positive.

At the first crossing the sum of each of the three payment vectors drops by that same positive amount. A coordinate with zero starting payment cannot decrease. This supplies the three new drop indices, including a negative index with positive starting slack. The signed pair and the three drop indices each have a strictly positive starting entry at one of the two words or on the negative side. This excludes them from all certificates at $C$, at the crossing itself and at the anchor, by tightness. Each later comparison has all earlier indices active at its array, so its starting vertex has zero anchor slack at the earlier negative drop indices. It differs from every earlier starting vertex. At most five indices were added, as required for induction.

The absolute value of any $`P_i(x,q')`$ is at most $`T_B(q')`$, since it is a difference of two terms each in the interval from zero to this loss. This proves the first-transition assertion under its additional bound.

## Rank on adjacent changes

For every chosen path take its starting vector $`(P_i(x,q))_i`$. The final vector is zero on **all** coordinates because $x,0$ and the final vertex win at $B$. Thus the starting vector is the sum of the adjacent mixed changes in the path orientation. Project this matrix of starting columns onto the $h$ positive pivots $`i_+`$ in order. It is triangular, with nonzero diagonal by (2) and zeros on every earlier index in each later column. The other $h$ pivots $`i_-`$ give a second triangular matrix with nonzero diagonal. So each projection has rank at least $h$ on the union of actual steps. Both are measured on the same columns. We make no claim of rank $2h$ on the union of the projections.

The same argument works on the positive pivots after replacing the vertex profiles by $`\max(P_i,0)`$ **before differencing**, and on the negative pivots with $`\max(-P_i,0)`$. A nonzero step of the second kind changes the original mixed profile and has a negative value at one endpoint, where this index pays strictly for the anchor loss. In each of the two clipped matrices a nonzero determinant term gives distinct index to step assignments, with steps indexed by the word and the pair of adjacent representatives. Different words on the same geometric transition are different columns. For the negative dictionary, telescope $`d_{B,l}j_l(q)`$ on the $h$ negative drop indices. Its starting matrix is triangular with positive diagonal, and the last vertex has zero payment. These changes have rank $h$ even without a word label. Positive rescaling of the selected rows has no effect on any rank.

## A middle cell can use an old index

Here is a local counterexample to inferring two fresh opposite changes on one edge just from their presence on a path with the old index zero at both ends. It obeys the entire mixture table but uses exponentially many target factors. It does not refute a claim needing a small global budget.

Take $`r\ge2`$, a pin and two other labels. Write $u,v$ for the unit coordinate directions of $`tv_i`$ for the two labels and $D,E$ for their nonnegative inclusion frequencies. Use the triangle with vertices

```math
          q_0=0,\qquad q_1=(-u+3v)/2,\qquad q_2=-2u+2v .
```

The three readings are $`0,(-D+3E)/2,-2D+2E`$. Write $`T_0,T_1,T_2`$ for maximum reading minus each of them, and $`z=\min(T_0,T_1)`$. Let $x$ be the special word with $`(s,t)=(0,1)`$, the pin alone and unused bits zero. Use one target row factor per mask with coefficient its mixture weight and column its pure target loss at the word, independent of the vertex. For the remaining loss take these six coefficient and column pairs. Column entries are indicators.

| Index | Row coefficient | Column set |
|---|---|---|
| $1$ | $z$ | $x$ at $`q_0`$ |
| $2$ | $z$ | Every word other than $x$ at $`q_0,q_1`$ |
| $3$ | $`T_1`$ | $x$ at $`q_1`$ |
| $4$ | $`T_0-z`$ | All words at $`q_0`$ |
| $5$ | $`T_1-z`$ | Every word other than $x$ at $`q_1`$ |
| $6$ | $`T_2`$ | All words at $`q_2`$ |

Summing gives precisely $`T_l`$ at vertex $`q_l`$ on every word at every mixture. Charge three inequalities for the triangle and $`\binom{k}{r}+6`$ positive factors. In particular at an anchor containing the pin and neither label the three vertices tie. Take two other masks containing the pin and, respectively, just the first or just the second of the two labels. Mix each into the anchor with the same positive weight $\theta$ to form $C,B$. On the chord from $C$ to $B$ the frequencies are $`\theta(1-s'),\theta s'`$. The winning vertex changes from $`q_0`$ to $`q_1`$ at $`s'=1/4`$ and from $`q_1`$ to $`q_2`$ at $`s'=3/4`$. No other neighboring transition jumps over the middle cell in the whole pin tie simplex. The two outer readings can tie for the maximum only at $D=E=0$, of codimension at least two there.

Take $`J=\{3\}`$, active at $C$ and $B$. At the observer $B$ the payment differences between $x$ and the zero word have only the first three coordinates nonzero somewhere. In units of $`\theta/2`$ they are

```math
          (1,-1,0),\quad(0,-1,1),\quad(0,0,0).
```

The two new signs occur at the starting vertex. On the first transition only index $1$ changes among fresh indices. On the second only index $2$ changes among them. Each uses the old index with the opposite sign. This is why the proof sums actual changes along a path before applying the triangular rank argument. At the first neighbor $`T_B(q_1)=\theta/2`$.

## Scope and evidence

The three starting points below are compared at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`.

* [Winning swaps, Sections 3–7](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-tied-swaps.md) already use a common name across slots, a nested threshold decomposition and winning columns at both ends. Their masks are realized on a different facet family. Here the name specifies supports that must remain in use at later comparisons. We get disjoint signed pairs, real drops of negative payments and ranks on paths of adjacent cells in the prescribed simplex. The rate here in $n$ is weaker than their logarithmic losses on their own layout. The [unit cube completion](cube.md) tests the missing losses separately.
* [Mixed-only, Sections 1–2](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-only.md) compare at a fixed reference and require a generic price exposing a two-bank face to control cuts. That reference can lose at the tested price. Our comparisons are between two winning sums at their respective prices, with both actual losses charged at the observer. No upper bound on cut width is used or derived.
* [Earlier rank review](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) verifies active ranks using an entire table, including a larger space with affine dependencies, for full-sum facets. It provides the rectangle induction, without certifying these selection, path or charging claims.

The [order-array comparison](../om-split/orders.md) at `cf47aff1990803018b363831c81ca6c15104c773` distinguishes supports on the direct simplex. It also illustrates why many pairwise differences need not add. Our count concerns mixed payments on optimizer changes, including clipped profiles. Its growth is below the direct order-array size bound. The missing step is to force more distinct indices across observers or to limit reuse of a previously charged index at intermediate cells. The triangle blocks an inference based solely on the two endpoint supports. No implication for arbitrary signed prices beyond the checked size inequality, or for circuit or class questions, is claimed.

**Attribution.** See the [grid comparison](grid.md#comparison-and-checks) and [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). The fixed-layer estimate uses their rectangle bound and the earlier prefix decomposition with a different area estimate. On 1 January 2027 UTC, local text, vector and academic checks covered winning swaps, Hamming offsets, nonnegative rank, correlation polytope, induced matchings and triangle-free hypergraphs. The snapshot included arXiv 316 with changes through 29 December 2026, July 2026 Crossref links and S2AG CS of 10 November 2026 with citing years from 2020. Preprint and journal identifiers for Kaibel–Weltge, the Erdős–Frankl–Rödl DOI and the Alon–Moitra–Sudakov preprint and conference identifiers were checked for citation leads. Several outgoing lists were empty. The cited primary proofs were compared directly. Coverage of editions and references is incomplete. Priority and independent verification are open.

**Replay.** [Overlap.lean](Overlap.lean) checks extraction of a fresh large term, the opposite sign, a fresh drop, the first-interval sign estimate, vanishing and telescoping. Lean 4.19.0 with trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. [Integer checks](adjacent.py) import [cube.py](cube.py), check 403,200 entries on the triangle including repeated endpoints, the two switches, the old index and 2,880 binary prefix rectangles with 14,400 entries. The latter test uses unequal layers to check the decomposition separately. The general threshold count, geometry, matrix ranks and conclusions are hand arguments.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-overlap
python3 -B "$T/adjacent.py"
node graph/github_math.cjs "$T/overlap.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Overlap.lean")
```
