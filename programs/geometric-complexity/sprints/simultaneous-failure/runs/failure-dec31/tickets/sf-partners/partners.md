# Can a negative row pay for a change of the winner?

**DUAL · structural lower bound on certificates · author argument.** The [prefix rank test](../../reports/2026-12-31-100034-prefix-rank.md) asks how to charge a positive row to the negative lift. There is an obstruction to assigning even a tiny fixed share of its payment to one negative inequality. This holds with arbitrary replacements, even when the assignment can inspect the entire tree and all its optimal multipliers.

At each of the $t$ control steps expose $m$ calibrated boundary faces successively before the usual mask face. This gives $tm$ disjoint groups of new positive rows. On one history, for almost all of the substeps, **every** positive row paying on the specified losing columns requires $`\Omega(p/\log n)`$ negative rows just to certify when it must vanish on the surviving translates. The total of the minimum certificate sizes, using one paying row per such substep, is $`\Omega(ptm/\log n)`$. These are lengths of lists that can overlap. The unrestricted physical lower bound remains open.

The proof uses nonnegativity on losing translations in addition to the fixed signed readings. It tests an entire lifted parent, including translated relative interior points. The witnesses can all be fixed as columns in advance. A test restricted to a prescribed list of vertex preimages can miss them.

## The model and the boundary prices

Use the [sprint model](../../../../SPRINT.md). Write $v$ for the display of binary singles and distinct pair products, $`C_n`$ for their hull, $D=n(n+1)/2$, $`R=C_n+Q`$ for an arbitrary nonempty polytope $Q$ in the same space. Fix any two real lifts with $a,b$ inequalities for $Q,R$ respectively, equations free, arbitrary affine outputs, sharing, real coefficients and possibly unbounded fibers. Retain the lifts and the physical row indices throughout. Set $`p=t=m=\lfloor n/3\rfloor`$ and assume $`a+b\le n^4`$ for large $n$, which includes any proposed subcubic sequence and its ordinary padding.

Use the [selector root](../sf-partition/flag.md#one-flag-and-the-independent-changes) with one selector and zero spare bits. At the beginning of step $h$ denote the three current faces by $`C,Q_0,R_0`$. The target words at label $j$ have the earlier controls prescribed by the previous masks. The bit $`c=x_h`$, all later controls and the payload $y$ are free. Let $z$ collect those later controls and the payload. Write $`\sigma\in\{0,1\}^p`$ for the next mask. On these words put

```math
 \begin{aligned}
 M&=(c-\sigma_j)^2,\qquad D_i={\bf1}_{j=i}M,\\[0pt]
 G_k&=(c-\sigma_j)(y_k-\sigma_j),\qquad
 \bar G_k=(c-\sigma_j)(1-y_k-\sigma_j).
 \end{aligned}                                                       \qquad (1)
```

All are nonnegative affine readings on the display, using the selector bits for label indicators. We minimize the readings, equivalently maximize their negatives. Both $`G_k`$ and $`\bar G_k`$ vanish on a match. At a mismatch the former is the indicator of $`c=y_k`$ and the latter its complement. They sum to $M$. For $`d_k=(c-\sigma_j)y_k`$, the price tests $`M+d_k`$ and $`M-d_k`$ are $`G_k+\sum_{i:\sigma_i=0}D_i`$ and $`\bar G_k+\sum_{i:\sigma_i=1}D_i`$.

These are part of an exact description of the closed cone. On the target parent, any affine gap zero on all matches has the form

```math
       (c-\sigma_j)(u_j+\theta\cdot z).                              \qquad (2)
```

Indeed at fixed label the quadratic in the bits has common quadratic terms on $z$ and common $cz$ coefficients. Setting $`c=\sigma_j`$ and testing the whole binary cube of $z$ kills the quadratic terms and fixes the constant and linear terms. For nonnegative gaps, subtract the positive parts of the slopes times the corresponding $G$ readings, and the negative parts in absolute value times the corresponding $`\bar G`$ readings, allowing any bit of $z$ in (1). On each mismatching label the resulting constant is its minimum gap over $z$. The remainder is therefore a nonnegative combination of the $`D_i`$.

Each $G$ or $`\bar G`$ exposes a facet of $C$. Vanishing on the extra half of the mismatches kills every other slope and determines every intercept from the remaining slope. Thus affine functions vanishing there form a line on $C$. The same holds for $`D_i`$ when $`p\ge2`$, by testing all mismatches at another label. We may keep the directions of $`Q_0`$ inside those of $C$ by generic exposures at the root and at the end of each mask, as in [the projection argument](../../reports/2026-12-31-083034-mask-faces.md#1-both-faces-have-exactly-the-prescribed-directions-after-a-common-projection). Then the corresponding facets are also facets of $`R_0=C+Q_0`$.

For clarity about changing optimizers, let $`g,\bar g`$ be the maximizing prices of the two complementary gaps, with $`g+\bar g`$ the price of $M$ up to constants. For $`X=Q_0,R_0`$ put $`S_X(w,x)=h_X(w)-w\cdot x`$. On both lists of actual columns,

```math
 \begin{aligned}
 S_X(g,x)+S_X(\bar g,x)&=S_X(g+\bar g,x)+\Delta,\\[0pt]
 \Delta&=h_{Q_0}(g)+h_{Q_0}(\bar g)-h_{Q_0}(g+\bar g)\ge0 .
 \end{aligned}                                                       \qquad (3)
```

The target has simultaneous winners, so it adds no surplus. Each marginal slack in (3) has a nonnegative multiplier on the respective lifted parent. At any negative optimizer for the sum, the separate slacks sum to $`\Delta`$. It is zero exactly when the two negative prices have a common optimizer. We never require that equality.

## One tree, including every change of optimizer

At each original parent and for each $`\sigma`$ apply the $`G_k`$ of (1) in order $`k=1,\ldots,m`$, each time minimizing on the preceding faces of all three bodies. Then minimize $M$ and, if needed, refine generically without changing its target winners. Choose the entire tree before following a path. Every substep can equivalently be exposed on its original parent by a positive linear combination of the readings through that substep, using successively sufficiently small weights. The same finite gaps at vertices justify this simultaneously for the three bodies. The coefficients then apply to **all** columns in the parent. There is no change of a coefficient according to the terminal test.

Write $`C_k,Q_k,R_k`$ for the substep faces and $`C_0=C`$. In particular $`R_k=C_k+Q_k`$. Besides all matches, $`C_k`$ still contains every mismatch with $`y_1=\cdots=y_k=\sigma_j`$. The ordinary mask face at the end still contains the entire payload cube on every label. The construction of this flag uses only restrictions of the given lifts by equations.

Let $E,Y$ be the full lifted preimages of $`Q_0,R_0`$, with affine outputs $q,r$ and slacks $`d_\ell,s_i`$. At substep $k$ take a price $w$ exposing the cumulative faces on this parent as above. Fix any nonnegative optimal multipliers $`\mu,\lambda`$ for this price on the two parents. For every $`u\in E`$, $`v_0\in C`$ and $`b_0\in Y`$ with $`r(b_0)=q(u)+v_0`$,

```math
     \sum_i\lambda_i s_i(b_0)
       =\sum_\ell\mu_\ell d_\ell(u)+h_C(w)-w\cdot v_0 .                \qquad (4)
```

This follows from support additivity and linear programming duality. Both dual optima are attained since their primals are feasible with finite attained optima. The losses of the negative lift are those of its actual successive preimage faces.

Use any $`q_*`$ in the final negative face after all $t$ steps. At any label take $`c=1-\sigma_j`$, earlier payload bits equal to $`\sigma_j`$ and $`y_k=c`$. All later bits are free. Such a word $`v_-`$ is in $`C_{k-1}`$ and loses at $k$. At $`q_*+v_-`$ the negative term in (4) vanishes and the positive total is strictly positive. Call any row contributing there a paying row. It is zero throughout the full preimage of $`R_k`$ and was strict somewhere over $`R_{k-1}`$. Along a history, the groups of these newly tight positive rows at the $tm$ substeps are disjoint. This holds for **any** choices of the shown preimages and multipliers.

## Whole-parent certificates

A bank $L$ consists of negative indices tight throughout the preimage of the terminal negative face. This includes every subset of the newly tight negative rows at the substep, and allows even later losses. Put

```math
 E_L=\{u\in E:d_\ell(u)=0\ \text{for all }\ell\in L\}.
```

Say the bank certifies paying row $i$ if

```math
   s_i(b_0)=0
   \quad\text{whenever}\quad
   u\in E_L,\quad v_0\in C_k,\quad b_0\in Y,\quad r(b_0)=q(u)+v_0.    \qquad (5)
```

This is an exact test with unrestricted negative input in the **original** parent of the mask. The full support of $`\mu`$ in (4) always certifies. Certifying solely on the preceding substep would make the earlier losses free.

**Theorem.** Put $`s=\lfloor p/(8\log_2(a+2))\rfloor`$. On a single history, for all $h$ and all but $`O(\log^2 n)`$ of the same payload indices $k$, no bank of at most $s$ indices certifies **any** paying row. The tree is fixed beforehand. The multipliers, losing probes, translations and banks can all be chosen after the history is known. For each such bank in a parent one negative input suffices to defeat it simultaneously at all those $k$. The positive columns witnessing failure can be fixed before choosing the bank or any dual multipliers.

### A price detected by the bank

Take $`u_L`$ in the relative interior of $`E_L`$, and $`v_+`$ in that of $`C_k`$. Take a relative interior preimage over $`q(u_L)+v_+`$ in $Y$. If $`s_i`$ vanishes there it vanishes throughout that fiber. It also vanishes over the minimal face of $`R_0`$ containing the point. In fact the point is relatively interior in that face, so a short extension of the segment from any other point in the face gives a convex combination proving the assertion by nonnegativity. Consequently any price exposing this minimal face has the following properties.

* Its negative maximizing face contains $`q(E_L)`$ and its target maximizing face contains $`C_k`$. This follows by additivity and the two relative interior choices.
* Its positive gap is strictly positive on $`q_*+v_-`$. Otherwise the chosen positive preimage with $`s_i\gt0`$ contradicts the face property. Its target gap at $`v_-`$ is therefore positive since $`q_*\in q(E_L)`$.
* The price admits a positive multiplier using $i$ and a negative multiplier supported on the **closure** of $L$, the rows vanishing identically on $`E_L`$. For the first assertion subtract a sufficiently small multiple of $`s_i`$ from the support gap on $Y$. The difference stays nonnegative because the gap vanishes only where $`s_i=0`$. More explicitly, on finitely many generating points and rays of $Y$ take the smallest positive ratio where needed. On rays both differentials vanish since the output is bounded and every ray can be added at an optimum. Duality now gives the remaining multipliers. The negative assertion follows by evaluating any optimal negative multiplier at $`u_L`$. Degeneracies can force zeros outside $L$.

Conversely, a common price as in the first bullet with a positive multiplier using $i$ implies (5). In particular the relative interior test is equivalent to (5). At a single facet $`G_k`$ taken first, this price must be proportional to that facet on the parent modulo constants. In general it may combine several of the rays.

All relative interior columns needed for these finite tests can be selected once, including a relative interior preimage at each repeated output. For fixed $L$ in a parent, $`u_L`$ does not depend on the payload index or the paying row. A failed test for every paying row therefore makes them all strict together.

The price of the first two bullets is zero in gap on all matches, so its gap has form (2). Testing all mismatches in $`C_k`$ shows that every slope outside the first $k$ payload bits vanishes. Moreover $`\theta_k\ne0`$, since toggling $`y_k`$ at $`v_-`$ gives a winner in $`C_k`$. Thus the price detects the new bit even if $L$ was chosen in response to one particular payment.

### Free directions at the terminal negative face

Fix any full history. For each label refine its terminal target face to that label, so the controls are its prescribed word and all $m$ payload bits are free. Expose the same refinement in the negative and positive faces, with a generic price preserving exactly these target winners. On the negative refinement all differences lie in the direction space of the target refinement. Indeed within the orthogonal complement of the latter space there is a relatively open set of exposing prices. Avoid the finitely many tie hyperplanes of negative vertex differences outside the target direction space.

We use the [payload projection proof](../../reports/2026-12-31-083034-mask-faces.md) with a direct correlation bound. Define

```math
       l=\lceil 2\log_2(b+2)\rceil,\qquad d=l(l+1)/2 .
```

The negative directions on this refinement have rank at least $m-d+1$ on the payload singles. Otherwise there are $d$ independent linear forms on these singles vanishing on the directions. Choose $d$ pivot positions and normalize there to the identity. Fix the other bits to zero by a target face, then on the pivot positions require $l$ free bits and the distinct pair products of these bits. A bit $z$ is forced to be $uv$ by zero loss in $uv-2uz-2vz+3z$. Take full preimages under the same refinements. Projection by the normalized forms makes the negative image a point and the target image $`C_l`$. The positive face would project onto a translate of $`C_l`$ at cost at most $b$, impossible since $`(3/2)^l\gt b+1`$ by [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). This rectangle lower bound holds for our affine and possibly unbounded lifts as well. Optimal multipliers and one preimage per word give the same nonnegative cover for each nonempty test set in their proof, since the corresponding inequality has a tight word. One extra rectangle covers the empty test set. Here $`d=O(\log^2 n)=o(m)`$.

At a given label call $k$ available if some negative direction in the refinement has earlier payload singles zero and $k$-th single one. These are exactly the rank increments in reading the singles in order. At most $d-1$ indices are unavailable per label. Call $k$ good if available on all but at most $p/16$ labels. At most $16(d-1)$ indices can fail this test on any history. This same list works at every time.

### A bank limits the masks

At an original parent fix $L,k$. Consider masks with **some completion** in which $k$ is good, the terminal negative preimage keeps $L$ tight throughout, and the bank certifies at least one paying row at $k$. If the family is nonempty, take the price above from just one witness mask $`\sigma`$. For any other witness mask $`\tau`$, the entire terminal negative face is contained in $`q(E_L)`$, so that same price is constant there. At a label where $k$ is available on this second history, evaluate its differential on the indicated negative direction. By containment in the target refinement directions the reading is

```math
                       0=(\tau_j-\sigma_j)\theta_k .                  \qquad (6)
```

Thus the second mask differs from the first at most $p/16$ times. The price is fixed even if the other history uses a different paying row, different optimizer and different multipliers.

There are at most $`2^{p/2}`$ such masks for large $p$. Indeed weighting the binomial sum at radius $p/16$ by $`8^{-i}`$ bounds it by $`8^{p/16}(9/8)^p\lt 2^{p/2}`$. There are at most $`(a+2)^s`$ banks of size at most $s$ by padded lists. Therefore the fraction of masks excluded by **all** the small banks and all $k$ at this parent is at most

```math
       m(a+2)^s 2^{-p/2}\le m2^{-3p/8}.
```

Choose a remaining mask at each successive parent. The exclusion already allowed all future completions. In fact a uniform full history works except with probability at most $`tm2^{-3p/8}`$. This proves the theorem.

## Which partner rules fail?

For a paying row $i$ and a bank $L$ of at most $s$ actual losses, even a positive fraction $`\rho`$ independent of the future input cannot satisfy, with any finite $A$,

```math
          \rho\,\lambda_i s_i(b_0)\le A\sum_{\ell\in L}\mu_\ell d_\ell(u)
          \quad\text{on the matching translates in (4)}.              \qquad (7)
```

The one relative interior witness makes the right side zero and the left side positive. The same argument applies to a nonnegative sum on the left containing this term. Hence it rules out splitting a payment into fixed fractions to individual negative partners, even with unlimited congestion and with the fractions chosen separately at each substep after seeing the lifts, the whole history and all columns. It also allows a different set of at most $s$ candidate partners per paying row with arbitrary allocation **within** that set. A response that can choose among more rows after the negative input is known escapes the argument.

The total minimum size of one certifying bank per good substep is at least

```math
               t(m-16(d-1))(s+1)=\Omega(ptm/\log n).
```

If the banks can be chosen with each physical negative position used at most $B$ times, this is bounded by $Ba$. A bounded $B$ would already improve the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). The existence of such banks has **not** been established. In particular, a list can keep billing the negative rows lost at the start of a mask for all later substeps of that mask. No incidence total here is a lower bound of that order on the number of physical inequalities. This leaves the [cubic decision](../../../../SPRINT.md) open.

The theorem applies afresh after [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at cost at most $a+2b$ or any polynomial-cost replacement of either lift. On the padded bodies the negative parent contains the target parent as a summand, so (6) holds at every label directly. No auxiliary common summand retaining extra directions is needed. The proof uses the whole payload cube and makes no assertion on the three one-hot restriction. The failure of (7) need not follow if only arbitrarily preselected vertex columns are tested.

## Checks and provenance

[Partners.lean](Partners.lean) checks the two bit tests, the shared surplus identity at an optimum, the bit isolation in (6), the fixed-fraction contradiction, the Hamming radius and the conditional incidence arithmetic. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound` on the six declarations. The polyhedral and counting arguments remain hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-partners
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Partners.lean")
node graph/github_math.cjs "$d/partners.md"
```

The starting [prefix rank report](../../reports/2026-12-31-100034-prefix-rank.md), the [prescribed continuations countertest](../../reports/2026-12-31-094534-continuations.md) and the [payload projection report](../../reports/2026-12-31-083034-mask-faces.md) are pinned at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. The [earlier group test](../sf-partition/flag.md) at `d4c9a3ce842877664036ec14304cceef430820ff` uses local negative zeros, and its [interval obstruction](../sf-partition/result.md) at `4e5f5c1bb32c5e1192715d11a032e6ddd7b97175` concerns the supplied group structure and exceptional starts. Here the bank is arbitrary even after the history, new paying rows are forced at each payload bit, and the same negative face must explain a calibrated slope on every alternative using that bank. A tree with faces chosen after seeing a restricted list of paths does not have the required quantifiers. The supervisor supplied the calibrated price test. This argument adds the successive refinements and the off-winner obstruction.

Common exposed faces of sums are classical, see [Fukuda, Proposition 2.1](https://www.cs.mcgill.ca/~fukuda/download/paper/minksum031007jsc.pdf#page=5). [Fiorini et al., Section 2](https://arxiv.org/pdf/1111.0444v2#page=5) compare face lattices and slack covers. The correlation input is the established [Kaibel–Weltge result](https://doi.org/10.1007/s00454-014-9655-9), version 6 above. I searched the program and historical indexes and the semantic paper index under selector masks, face certificates, nonnegative factorizations and cut facets. The historical index flagged staleness, so I also checked the pinned files directly. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) covers arXiv 316 through 29 December 2026, S2AG CS v2 of 10 November 2026, July Crossref links and selected updates. I checked indexed references and citations for the Fukuda DOI and both arXiv and journal identifiers for 1307.3543 and 1111.0444. Older publications and non-CS links have partial coverage. Priority remains open.
