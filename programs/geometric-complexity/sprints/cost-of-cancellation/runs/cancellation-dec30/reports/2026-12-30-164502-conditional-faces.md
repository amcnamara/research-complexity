# Geometry · What is lost by averaging conditional faces?

**Supervisor candidate, 30 December 2026, hour seven.** [Proof register](../../../../../OBLIGATIONS.md) · [Strict comparisons](2026-12-30-163022-strict-profiles.md) · [Outside words](2026-12-30-112327-outside-words.md). Entry revision `80caca00aa0ec206b6070de25a6fb7f38115402b`. Independent verification and priority open.

**Decision.** For any $`C_n+Q=R`$, averaging certain projected maximizing faces of $R$ requires $`\Omega(n^3)`$ inequalities, or as many physical binary maxima for the support. A lift of $R$ at counting cost, even after imposing **all affine equations satisfied by the lifted averages**, must overestimate a bounded test by an inverse polynomial. There is a finite precision tradeoff. The aggregate is a different body from $R$. A joint representation of the conditional faces would have to retain the coupling to each outside word to give a bound on $R$ itself.

There is a consequence for a graph computing the positive support $`h_R`$ under arbitrary choice of $Q$. If the graph is small then a linear excess over dimension in simultaneous strict comparisons is forced at prices on the outside singles alone. The result for the scalar difference follows with $`Q=\{0\}`$. A cheap lift alone gives no such graph.

## 1. A single support with many fixed outside words

Use $s$ outside and $f=n-s$ free bits, both counts positive. For each $`x\in X\subseteq\{0,1\}^s`$ take any outside price $`w_x`$ on the singles and all outside pairs selecting exactly this outside word on $`C_n`$. Other prices are zero. All $f$ free bits remain arbitrary. Take the **whole** maximizing face of $R$ there, and project to the $f$ rows of free singles and their crosses with the outside bits. Write $`P_x`$ for the result, $`K_x`$ for the corresponding projection from $Q$, and $`\bar x=(1,x)`$. For any positive weights summing to one define the Minkowski average $`P=\sum_x\lambda_x P_x`$. Its support in the row prices $y$ is

```math
 h_P(y)=\sum_x\lambda_x\left(\sum_{i=1}^f [y_i\cdot\bar x]_+ + h_{K_x}(y)\right).
                                                                        \qquad (1)
```

The maximizing face of a sum is the sum of the maximizing faces. Every free word occurs on the target and choices in the added face are independent of it. Thus (1) holds for all the primary prices simultaneously even with different optimizing faces of $Q$, and without requiring any tie to be broken. We retain the same full identity before projection. The free pair coordinates are unpriced in this test.

Let $`\ell=\log_2 |X|`$, with $X$ nonempty. If $B$ counts the inequalities of a lift of $P$, or the binary maxima in a signed affine graph for its exact support, then for any integer $`1\le r\le\ell`$

```math
             B\ \ge\ f r(\ell-r),\qquad B\ \ge\ f(\ell^2-1)/4.               \qquad (2)
```

For the second bound round $`\ell/2`$ to a nearest integer, rounding halves up. The singleton claim is trivial. Either resource counts a physical inequality or maximum only once.

**Proof.** In one row take the central hyperplanes perpendicular to the $`\bar x`$. There are at least $`2^{r(\ell-r)}`$ different spans of $r$ independent normals, by the [sublist count in §3](2026-12-30-112327-outside-words.md#3-cost-of-using-the-same-polytope-on-many-rows). Indeed a space of dimension $d$ contains at most $`2^{d-1}`$ such words when $`d\ge1`$, using independent coordinate readings on the first-coordinate-one slice. At each of $r$ steps at least half the list is available. Each final span accounts for at most $`2^{r(r-1)}`$ ordered choices.

The number of open regions is at least the number of distinct intersections of subfamilies, counting the whole space. To see this, add one new distinct hyperplane. Every new intersection is an intersection in the arrangement restricted to that hyperplane. Each open region of this restriction splits a distinct old region in two, by convexity and the strict signs of the other hyperplanes there. Induct from the empty arrangement, dropping duplicates. Orthogonal complements of the spans above are distinct intersections. Choose the open regions independently across the $f$ rows.

For representatives of any two different resulting regions at least one summand hinge in (1) has opposite strict signs at its inputs. It has a strictly positive midpoint deficit, meaning the average of the endpoint values exceeds its value at the midpoint. All other terms have nonnegative deficit. Thus the two representatives cannot maximize at the same point of $P$. A lift with $B$ inequalities has at most $`2^B`$ nonempty faces by taking all always-tight indices of each face. An exposed vertex of its image pulls back to a distinct such face, even with free equations, lineality or unbounded fibers. Select one winning vertex per representative. In a graph choose one incoming slot at each maximum, breaking ties arbitrarily. Two prices with the same binary record give an affine response on their segment by induction on the graph. There are at most $`2^B`$ records. This proves (2).

## 2. Bounded tests with a quantitative loss

Set $`s=p+q`$, $`p\ge1`$, $`q\ge2`$, $`N=2^q`$. Use the uniform list of $pN$ words $`x=(e_a,\mathrm{bits}(j))`$ for $`1\le a\le p`$ and $`0\le j\lt N`$. The bits have weights $`1,2,\ldots,2^{q-1}`$. Take an integer $`1\le u\lt q`$. Choose an $`f\times p`$ array $k$ with entries independently in

```math
                 \{0,N/2^u,\ldots,(2^u-1)N/2^u\}.
```

Take zero free singles, prices $`-k_{ia}/N`$ on selector crosses and $`2^{h-1}/N`$ on code crosses $`h=1,\ldots,q`$. Every secondary price in this test and every pairwise midpoint has infinity norm at most one. Write $`y(k)`$ for the price.

One entry contributes to the target part of (1) exactly

```math
           \frac1{pN^2}\sum_{j=0}^{N-1}[j-k_{ia}]_+
               =\frac{(N-k_{ia})(N-k_{ia}-1)}{2pN^2}.
```

The entries are even, so the midpoint is integral in this scale. The midpoint deficit of $`h_P`$ for $k,l$ is at least

```math
                 \frac{\sum_{i,a}(k_{ia}-l_{ia})^2}{8pN^2}.                \qquad (3)
```

This follows by expanding the quadratic. Added support functions cannot decrease it. In particular exact cost is at least $`fpu`$ by using **all** the arrays.

For a larger tolerance take a greedy packing with pairwise Hamming distance at least $`fp/4`$. Each selection excludes at most $`2^{fp}2^{ufp/4}`$ arrays by choosing changed positions and their new symbols. Thus the logarithm of the packing size is at least $`(3u/4-1)fp`$. Two distinct selected arrays have deficit at least $`\Delta=f2^{-2u}/32`$. Consequently whenever

```math
                   B\lt(3u/4-1)fp,                                        \qquad (4)
```

* every outer polytope containing $P$ with a $B$-inequality lift **overestimates** some test midpoint by at least $`\Delta`$,
* any support of a polytope with such a lift, or any signed affine graph with $B$ binary maxima, has absolute error at least $`\Delta/2`$ at some tested endpoint or midpoint.

Use the same binary records or winning vertices as in (2), now for the proposed answer. Two endpoint prices must agree in their record or vertex. Their proposed answer is affine between them. The true answer has deficit at least $`\Delta`$. In the outer case both endpoint errors are nonnegative, so the whole deficit appears as excess at the midpoint. Two-sided uniform error can account for at most twice that error. This proof needs no scaling limit, slope bound or bound on the coefficients of $Q$.

Take $`p,q,f=\Theta(n)`$. At $`B=O(D\log D)`$ with $`D=n(n+1)/2`$, choose $`u=\Theta(\log n)`$ with constant large enough for (4). Some excess is at least inverse polynomial, with exponent depending on the budget constant. Taking $`u=\Theta(n)`$ gives a cubic charge at exponentially small tolerance. The prices use dyadic fractions. The values contributed by $Q$ may be arbitrarily large, so the error here is absolute.

## 3. What this forces inside any one positive lift

Let $T$ be any lift of $R$, using $b$ inequalities, with projection $\pi$. For each $x$ choose a subset of the preimage of the corresponding winning face whose row projection still covers $`P_x`$. The entire preimage works. Denote these sets by $`T_x`$. Write $`A=\sum_x\lambda_x T_x`$. Then

```math
                 A\subseteq T\cap\mathrm{aff}(A) .
```

The row projection of $A$ is exactly $P$. The right side imposes **every possible affine equation** valid on the chosen averages. Its row projection is bounded since it is contained in the row projection of $R$. With $`b\lt(3u/4-1)fp`$ it contains a point overvalued at some midpoint by at least $`\Delta`$ compared with the best average. This holds even when the witnesses and equations are chosen after the lift. It remains true after adding $k$ further inequalities, even with auxiliary variables, provided the new projection still contains $P$ and (4) holds with $`B=b+k`$. In particular a cheap exact disaggregation using only affine equations on one copy is impossible.

A common exact nonnegative slack factorization of width $b$ gives the same test. Equate the facet slacks of $R$ to the facet-row factors applied to a nonnegative $b$-vector, in the affine hull of $R$. The projection lies in $R$ and contains every vertex. For each actual sum use the designated column, identical across objectives. Its average with the other designated columns is a feasible preimage by linearity. The argument above allows all affine equations these averages obey. Thus one must still price or exclude the extra points. **An unrestricted factorization is under no obligation to exclude them.**

Two adverse tests locate the gap.

* Even in the full model, keeping every exterior single and pair mean of the averages is insufficient. For $`q\ge3`$ replace the target word distribution by conditioning three code bits to have odd parity. Their single and pair moments are unchanged, including with the other code and selector bits. Keep the average of the optimizing $Q$ points fixed. Price those three crosses by one in every row and the free single by $-2$. The target value per row is one just when all three are on. It increases from $`1/8`$ to $`1/4`$. Free bits can realize each conditional choice simultaneously. The new point lies in $R$ and preserves the exterior means. It need not satisfy extra equations on lifted coordinates.
* A tractable control uses $f$ independent stars with their exterior readings averaged. For each star let $c$ be its center, $x$ its own exterior bits, and record the crosses $`d_j=c x_j`$. Its hull has $`0\le c\le1`$ and $`0\le d_j\le c`$, $`0\le x_j-d_j\le1-c`$. Split between $`c=1`$ and $`c=0`$ with conditional marginals $`d_j/c`$ and $`(x_j-d_j)/(1-c)`$ on the positive-weight branches. Thus the projected product costs $`O(fs)`$ inequalities. The scalar support also costs $`O(fs)`$ maxima by comparing two sums of hinges per star. At strictly signed exterior singles all stars choose the same prescribed exterior word. The conditional average has exactly the hinge terms in (1), hence the cubic charge in the balanced case. The control lacks general outside pair prices and a shared exterior assignment on arbitrary secondary inputs. The additional cost of averaging can be real even for cheap original data.

## 4. A transfer that works for actual signed graphs

Take any signed affine graph with $G$ physical binary maxima computing **the positive support** $`h_R`$ under any addition $Q$. A uniformly bounded absolute error on all real prices suffices by taking the homogeneous limit, dropping constants gate by gate. Strictness below refers to that limit. At generic prices on exterior singles alone, let $`s+j`$ be the maximum number of strict comparisons. Then

```math
                s\ \le\ j\log_2 6+\sqrt{1+4(G-s)/f}.                       \qquad (5)
```

Indeed apply [the pivot change and profile count, §§2–3](2026-12-30-163022-strict-profiles.md#2-hold-the-actual-pivot-gaps-fixed). The raw exterior rows span $s$ dimensions because the exterior projection contains a translated cube. Its width on each nonzero line is positive. Fix the actual gaps of the $s$ independent pivot rows. Group generic exterior prices by the ternary signs of all nonpivots. There are at most $`6^j`$ profiles, including persistent ties. Choose one primary price for each strict exterior word inside an open branch cell and away from all proper walls of the exterior projection of $R$. In particular the **exterior single projection** of its maximizing face is a single vector $`\rho_x`$, even if its other coordinates tie.

For one profile let $t$ count the nonpivot ties. Hold the pivot gaps fixed and vary the secondary row prices from zero along a ray in direction $y$. The derivative of the output $`A(y)`$ and the derivative $`B(y)`$ of the inverse exterior price map are computed jointly by one graph of at most $t$ maxima. Each strict nonpivot passes a linear derivative or zero, each tied one retains a hinge and all pivot inputs are fixed. The derivative computation depends only on the profile. On the original support the same ray gives

```math
                    h_{P_x}(y)=A(y)-\rho_x\cdot B(y).
```

Indeed for a sufficiently short ray the inverse is affine, and differentiating the support maximizes the perturbation over the original winning face. The exterior term is constant there. Thus **one affine readout** returns the exact support of the average over the words of this profile. Their primary optimizing points may all differ.

By (2) this profile covers at most $`2^{\sqrt{1+4t/f}}`$ words. Since $`t\le G-s`$, summing the word capacities proves (5). No gate charges have been added across profiles. For balanced $s,f$ and $`G=O(D\log D)`$ there are at least $`s+(s-O(\sqrt{n\log n}))/\log_2 6`$ strict comparisons at one exterior price. Conversely $`j\le(1-\epsilon)s/\log_2 6`$ with fixed positive $\epsilon$ implies cubic cost. The [earlier direct bound](2026-12-30-163022-strict-profiles.md) is tighter when $`Q=\{0\}`$. The extension here allows arbitrary interference by a positive summand. It does not assert a near-cubic bound without a restriction on strictness.

## 5. Comparison and replay

The full-cube threshold count is classical. See [Baldi and Vershynin, v3, §1.4 and Lemma 2.2](https://arxiv.org/pdf/1803.10868v3#page=3) on Zuev's result and the region comparison. The elementary sublist count in (2) reuses [the earlier outside-word proof](2026-12-30-112327-outside-words.md) at `e7a2d40a01d6135bdf73a3013000ccd4b8fa2be4`. Here we price a weighted average of different **positive** faces, derive the finite bounded-price loss and show when one tied graph computes that average. The earlier test obtained a bound on $R$ itself under a common projected negative optimizer. This distinction persists under common additions. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) compare total network and virtual formulation costs. Equation (5) concerns simultaneous strict comparisons on one designated subspace. No novelty ruling.

[ConditionalFaces.lean](ConditionalFaces.lean) checks eight local statements in Lean 4.19 with trust zero and warnings as errors. [conditional_faces.py](conditional_faces.py) checks 508 integer sums, 14,311 paired deficits, all 32,640 pairs of 256 arrays on two rows with an added support changing by word, and 126 parity tests preserving singles and pairs. The general packing, face count, lift and profile transfers are written proofs.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/conditional_faces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/ConditionalFaces.lean")
```
