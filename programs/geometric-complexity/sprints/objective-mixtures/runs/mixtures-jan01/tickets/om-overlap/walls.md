# Fresh opposite signs on individual walls

**OVERLAP · author result for [slack](../../../../../../OBLIGATIONS.md).** In the [direct mixture model](../../../../MODEL.md), if the positive width is polynomial, one observer arbitrarily close to **any** pure price needs $`n^{2-o(1)}`$ disjoint pairs of active positive indices, with opposite mixed changes on **individual crossings between neighboring optimizer cells**. At each crossing an actual edge of $Q$ in the wall face also carries opposite changes. The negative representation spends a different active index at each crossing. All selected target words still win at the final observer.

The [path argument](overlap.md) at `3258ba22303c3f2f4ff979b3e4010063b1a64286` permits an earlier index to mediate a later change on an intermediate cell. Its triangle shows the problem with taking a pair from the two endpoints of a path. Here we spend a new slot at each stage. **Every earlier active index is zero on both sides of each later comparison.** A finite support argument keeps these comparisons visible at one final price, even if the certificates change completely. The last section bounds the reach of this method.

## Statement

Use the notation and geometry of [the grid](grid.md) at `939d2bacc2accc1f995ca48e74a1c719db7830c4`. Fix a pure anchor $`A_0`$ in the $r$-subsets of $`[k]`$, where $`r=\lfloor n/12\rfloor`$, $k=3r$. Take any admissible grid with $N$ slots of length $m$. For slot $e$, subset $J$ and word $`x(e,Y)`$ the pure losses are

```math
 H_{A(e,J)}(x(e,Y))=g(|J\cap Y|),\qquad
 H_{A(f,J)}(x(e,Y))=0\quad(f\ne e),\qquad H_{A_0}(x(e,Y))=0,
```

where $`g(l)=(l-1)(l-2)/2`$. The zero word wins throughout the entire mixture simplex.

Take any nonempty polytope $Q$ and fixed nonnegative columns with

```math
 H_w(x)+T_w(q)=c_w^\top f(x,q),\qquad
 T_w(q)=d_w^\top j(q)=h_Q(u_w)-u_w(q)
```

for every mixture $w$, every word $x$ and every vertex $q$. Coefficients are nonnegative. The positive dictionary has $b$ indices. The negative one has any finite length $a$. The [model checks](cube.md#checks-on-the-model) at `54b4f41ec6d4a88aedce4147bbfa309058a097cd` give the application to arbitrary redesigned real lifts, including unbounded fibers, free equations and all ties. No width hypothesis on hidden spaces, certificate rule or sign restriction on kernel corrections is imposed. The positive conclusions alone need no separate negative dictionary, by restriction to the zero word.

Assume

```math
                \beta=b(2/3)^m\lt 1 .
```

In every neighborhood of the pure anchor there exists one mixture $`w_*`$ with the following property for **every** choice of its coefficients $c,d$. For each slot $e$ there is a word $`x=x(e,Y)`$ winning at $`w_*`$ and a crossing in that neighborhood in the simplex of mixtures keeping $x$ tight. Use full-dimensional chambers **relative to that simplex**, merging vertices of $Q$ with identical affine readings there. At the wall two neighboring chambers share a relative facet.

* There are representatives $q,q'$ of the two winning classes with the following properties. They win together on the wall. There is also an oriented edge $`[p,p']`$ of $Q$ contained in the face winning at that wall. The edge endpoints may be additional ties. Both comparisons are between vertices in the negative face of the pure anchor.
* For an ordered comparison $`v\to v'`$, consider the mixed payment
```math
 M_i(v,v')=c_i\big(f_i(x,v)-f_i(0,v)-f_i(x,v')+f_i(0,v')\big).
```
  There is an index $i$ with $`M_i(q,q')\gt0`$ and $`M_i(p,p')\gt0`$. On **each** comparison another index has strictly negative mixed payment. The two compensating indices may differ.
* On both comparisons $`T_{w_*}(v)\gt T_{w_*}(v')`$. On each, at least one active negative index satisfies $`d_l(j_l(v)-j_l(v'))\gt0`$. There are positive payment drops as well, separately on $x$ and $0$. The indices for different drops in one slot need not differ.
* All indices just required can be chosen **disjointly across slots**, within each dictionary. Thus there are at least $2N$ positive indices and $N$ negative indices when charging the two dictionaries separately. In either list of comparisons the positive pivots give rank $N$ on the corresponding mixed payment columns. The compensating pivots separately give rank $N$. The negative drops give rank $N$ on the corresponding negative payment changes. The two mixed ranks may overlap.

The representatives and signs can depend on the terminal coefficients. One can select the comparisons within a common strictly descending chain of $N+1$ negative faces, starting at the anchor and ending at $`w_*`$. In particular the physical edges for different slots are distinct. The neighborhood, mixtures and witnesses may depend on the table. We give no lower bound on the radii or sizes of the changes.

For fixed $P$ and $`b\le n^P`$, take $`m=\lceil 8(P+1)\log_2 n\rceil`$ and the [grid dimensions](grid.md#optimizer-cells-and-rates) with this $m$. They give

```math
                N\ge n^2\exp(-O_P(\sqrt{\log n\log\log n})).
```

Only the subset version of the grid is used here, so divisibility of $m$ by three is unnecessary.

## Three observations about one price

**Support inclusion.** At any mixture $w$, for every sufficiently nearby $w'$ the support of **any** certificate at $w'$ contains the support of **some** certificate at $w$. This holds for the two representations separately. For a subset of indices take the prices admitting a certificate supported inside it. This is a closed set. Indeed, the full row of desired entries is continuous and must lie in the cone spanned by the corresponding fixed profiles on the finite column list. The cone is closed by finite generation. Equivalently, delete zero profiles and bound each coefficient along a convergent sequence of rows using one column of strictly positive value in its profile and nonnegativity of the rest. Avoid the finitely many closed sets that miss $w$. The assertion follows by using the actual support at $w'$ as a subset. In particular, this is independent of any selected correction in the signed kernel.

**Nested faces.** Write $F(w)$ for the maximizing face of $Q$. In a sufficiently small neighborhood of $w$, all winning vertices lie in $F(w)$ by strict gaps on the other vertices. If a word $x$ wins at $w$, then at every vertex $`v\in F(w)`$, every positive index active in any certificate at $w$ has $`f_i(0,v)=f_i(x,v)=0`$. Every active negative index has $`j_l(v)=0`$. These facts use both actual nonnegative losses.

**Following a wall.** Restrict to the simplex of masks keeping a particular word $x$ tight. Start inside a generic chamber and head along a segment to a price $B$ in this simplex, possibly on the boundary. One can choose the start generically so that before reaching $B$ only relative facets are crossed. Avoid the affine spans of $B$ with the finitely many faces of codimension at least two in the subdivision by nonidentical pairwise score equalities. Ignore equality crossings where the winning class stays the same.

At each change, the current representative $q$ is a vertex of the wall face $W$ of $Q$. On $W$ the score just beyond the wall has the same ordering as $u_B$, since the wall score is constant there. Outside $W$ strict gaps persist for a sufficiently short step. Therefore the next chamber's winning vertices are precisely the maximizers of $u_B$ on $W$. The strict reversal excludes $q$ from that set. Walk inside $W$ on edges strictly increasing $u_B$ until a maximizing vertex $q'$ is reached. Such a step exists at each nonmaximizing vertex. For example, slice the tangent cone there by a nearby separating hyperplane cutting each incident ray. Its section is the convex hull of the edge intersections, so some incident ray must improve if any point improves. There are finitely many vertices and every edge of a face is an edge of $Q$. Use the reached vertex in the next chamber, retaining it up to the next change. This avoids imposing a favorable preimage on either end of a persistent tie. The last representative wins at $B$ by continuity.

## One stage forces opposite signs on the same transition

Order the slots. Start with $`w_0=\delta_{A_0}`$. Suppose the first $t-1$ slots have been used and the current mixture is $`w=w_{t-1}`$. It is supported on the anchor and one mask for each used slot. All words of unused slots still win. Work in a convex relative neighborhood of $w$ small enough to ensure the two support and face properties above, as well as all earlier neighborhood requirements. Use slot $e$ next. Fix a single small $`0\lt\epsilon\lt1`$ such that all

```math
             B_J=(1-\epsilon)w+\epsilon\delta_{A(e,J)}
                    \qquad(J\subseteq[m])
```

lie in that neighborhood. The target losses on slot $e$ are $`\epsilon g(|J\cap Y|)`$.

For every $Y$ fix a representative $`q_Y`$ from a generic chamber in the neighborhood in the tie simplex of $`x=x(e,Y)`$. Such a chamber exists because $w$ belongs to that simplex. The start can avoid the exceptional affine spans for all finitely many $`B_J`$ with one hit there. Choose these vertices **before** selecting $J$ or its certificate.

Call $J$ bad if some positive certificate at $`B_J`$ has

```math
         c_{B_J,i}\big(f_i(x,q_Y)-f_i(0,q_Y)\big)\le0
              \qquad\text{for every one-hit }Y\text{ and every }i.
```

Choose one such certificate per bad row. At every disjoint pair the sum is $\epsilon$, so some term is positive. For each index the positive entries form a rectangle because $`q_Y`$ depends only on the column. These $b$ rectangles avoid all singleton intersections in the bad rows. The [Kaibel–Weltge count](cube.md#which-rows-break-this-completion) bounds their disjoint pairs by $`b2^m`$. Thus

```math
      \sum_{J\ {\rm bad}}\frac{2^{m-|J|}}{3^m}\le\beta .               \qquad (1)
```

The weights sum to one over all $J$. Choose a good $J$ and set $`w_t=B_J`$. For **any** positive certificate there is now a one-hit $Y$ and index $i$ for which the displayed payment difference at $`q_Y`$ is strictly positive. In particular $`q_Y`$ loses at $`w_t`$, since $x$ and the zero word both win. This proves $`F(w_t)\subsetneq F(w)`$ because $`q_Y\in F(w)`$.

Use the segment and the wall walks above with $`B=w_t`$. At the last vertex both payments vanish. The positive starting difference is the sum of its drops at the transitions between successive chamber representatives. Choose a transition with a strictly positive drop. Within the walk on that wall the same drop is the sum of the changes on its physical edges. Select an edge with a strictly positive drop of the **same** coordinate. At both scales the mixed change sums to zero over the positive dictionary, by cancellation of the negative losses at each fixed vertex. So at each scale there is a strictly negative term as well. This gives the opposite signs on individual comparisons, without presuming that a particular endpoint pair from [the earlier test](overlap.md#a-middle-cell-can-use-an-old-index) changes together.

The score strictly improves at both scales. On each comparison the three sums of payments, for $x$, for $0$ and in the negative representation, all fall by the same positive amount. Choose an index with a strict drop in each sum. Every positive index thus used is in the chosen support at $`w_t`$, and every negative index used is in the chosen negative support there. Require that all subsequent prices lie in a neighborhood of $`w_t`$ preserving strict score comparisons on the finitely many strictly ordered pairs of vertices at $`w_t`$, as well as the two properties above. This is possible independently of which certificate and edge will be used. At each next stage choose a smaller neighborhood contained in all prior ones. Only finitely many stages are needed.

## Why one final certificate sees the entire chain

Take $`w_*=w_N`$ and arbitrary terminal certificates. For each $`w_t`$ choose certificates there supported in the respective terminal supports. The nested neighborhoods guarantee these choices simultaneously. Apply the one-stage argument with these certificates. Every selected sign or strict payment drop persists under the terminal coefficients. Each nonzero row has merely been multiplied by a positive ratio **on the selected coordinate**. There is no assertion that the full coefficients are proportional or that a single correction vector works. The terminal score still strictly improves on all selected directed comparisons. The chosen $x$ from each stage wins at the terminal price, since later masks are from other slots.

Every vertex compared at a later stage lies in $`F(w_t)`$. The word of that later stage was already tight at $`w_t`$. Therefore every earlier active positive index vanishes at both later vertices on both later words, and every earlier active negative index vanishes at both later vertices. This proves disjointness across stages even for lists including both the wall and the physical edge. The starting vertex of each physical edge is outside $`F(w_t)`$ by strict improvement at that stage, so the edge cannot recur. The same argument works for the two chamber representatives.

On the $N$ mixed comparison columns put the successive positive pivots in stage order. The resulting square matrix has strictly positive diagonal and zeros at every earlier row of a later column. It has rank $N$. Repeat with the negative signs of the mixed changes, and separately with the drops on the negative dictionary. This argument applies to the physical edges as well as the chamber comparisons. It uses the same original rows throughout and does not add ranks of overlapping submatrices.

There are many terminal choices. Fix all stage scales and starts as functions only of the past. At each stage (1) permits conditional mass at least $`1-\beta`$ of good choices under independent inclusion probability $1/3$ per position. The surviving arrays have mass at least $`(1-\beta)^N`$. For any fixed vertex, arrays on which it wins at the terminal mixture have mass at most $`\beta^N`$. Indeed on each slot projection the same vertex gives a rectangle cover as in (1), now because every singleton-hit entry at that vertex is zero. The target scale for disjoint entries is still positive, possibly different per array, by the positive weight on each chosen mask. Multiply the projection bounds for the product measure. Thus covering the surviving terminal choices requires at least $`((1-\beta)/\beta)^N`$ distinct winning vertices.

## Limits and checks

The [three-vertex example](overlap.md#a-middle-cell-can-use-an-old-index) can reuse an index on two edges inside a stage. Its endpoint condition does not supply the nested faces that exclude reuse **between** stages. Our price depends on the supplied table. Neither uniform perturbation radii nor a preassigned winning translation are assumed.

There is a direct ceiling on this way of counting. A strictly descending face chain of a body in dimension $D$ has at most $D$ strict steps. More specifically, any exact isolated slots as above with all subset tests satisfy, for $`r\ge2`$,

```math
                   N\left(1+m+\binom m2\right)\le\binom k2 .
```

Indeed the pure target matrix on their words is block diagonal. Each block has the form $`U\mathop{\mathrm{diag}}(1,-1,\ldots,-1,1,\ldots,1)U^\top`$, with $U$ the constant, singles and distinct products of the subset bits. The columns are independent by evaluation on sets of sizes at most two, so a left inverse gives the claimed block rank. In the original mask layer every target column is quadratic. Constants and singles are linear combinations of pair products since the mask size is fixed and at least two. This proves the ceiling. Thus simply enlarging the packing or summing one pair per strict descent cannot beat order $`D\log D`$. A larger price would require an additional cost inside stages or across different chains with a justified bound on reuse.

The [prior comparisons](overlap.md#scope-and-evidence) and [grid attribution](grid.md#comparison-and-checks) apply. The change here is to choose the next nearby price only after fixing the preceding one and to use closed supports for the **terminal** observer. No new external input or priority claim. Earlier results do not certify this argument.

[Walls.lean](Walls.lean) checks support persistence given finitely many closed sets, ordering just beyond a tie, the strict step of a finite walk, compensation and the triangular independence implication. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The polyhedral applications, grid, quantitative count and simultaneous quantifiers are hand proofs.

[Exact replay](walls.py) checks 537,600 entries on a separate two-stage illustration using the [cube helpers](cube.py). Take $r=2$ with labels numbered from zero. Use segments with readings equal to the inclusion frequency differences of labels $2,3$ and $4,5$, realized on the corresponding $`tv_i`$ coordinates. The square costs four inequalities. For each coordinate the actual deficit is its positive reading part times the complementary vertex bit plus its negative reading part in absolute value times the bit. Duplicate these four terms for the pin-only word and its complement in the word list separately. The word uses $`(s,t)=(0,1)`$ and label $0$. Add one pure loss factor per mask with coefficient the mixture weight. This identity covers the full simplex. The successive score pairs in units of $1/32$ are $`(0,0),(8,0),(7,4)`$. At the last price the two crossings carry opposite pairs of magnitudes $7,4$ in those units on distinct indices, and distinct actual negative drops. This illustrates the accounting only. The small example does not satisfy the asymptotic hypothesis.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-overlap
python3 -B "$T/walls.py"
node graph/github_math.cjs "$T/walls.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Walls.lean")
```
