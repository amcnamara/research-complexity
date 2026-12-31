# One price and one selected difference per projected crossing

**The stronger countertest.** [The endpoint test](endpoints.md) keeps visible locations and [the hidden test](hidden.md) keeps all lifted edge directions. Here discard the locations and choose **just one witness on each projected crossing**, afresh. Even the **positive parts of the normalized payments** on a supplied lift at **one fixed price** can have an expensive convex hull. This survives grouping the physical rows in any fixed partition up to a prescribed block size.

Let $H$ satisfy [the complete cone condition (2)](boundary.md), with any lift $Y$ of $b$ inequalities. Use the unbounded dimensions, horizontal zonotope $Z$ and strict winner hull $F$ of [the graph test](endpoints.md#2-filtering-the-locations). Write $J$ for the number of segments, $`J=O(d^4)`$. For any integer $`s\ge1`$ there is a lift of $`H'=H+Z`$ adding $`O(sJ(b+J))`$ inequalities with this property.

1. Partition the inequalities of the new lift into blocks of at most $s$ rows in any way. Fix the partition across witnesses.
2. For each projected crossing in direction $`b_{\varnothing}`$, take **any** two points on it with positive height difference and **any** preimages. Use any optimal dual certificate at the fixed price of Section 2, even a different one per witness. For inequality $i$ record its multiplier times the upper slack minus its multiplier times the lower slack, divided by the projected height rise, as in [(10)](blocks.md#1-from-projected-edges-to-signed-tables). Sum within each block.
3. The hull of the resulting vectors has extension complexity $`2^{\Omega(d^2/\log d)}`$. The same holds if every block sum is replaced by its positive part. It suffices to include one witness per crossing, and extra such witnesses are allowed whenever the hull is a polytope.

This also applies to a hull recording all normalized projected directions together with their payments. Expose the zero-word direction by the negative sum of the projected singles. For the raw lifted differences alone, take singleton blocks and the linear readout of the indicated slacks below. This gives the same obstruction for any selection covering the projected crossings, even without retaining price certificates. In all cases the assertion concerns a supplied lift. Changing that lift can remove the obstruction.

## 1. Split a common addition without changing it

Write the segments of $Z$ as $`[0,g_j]`$. Write $h$ for the projected height in the old lift. For each $j$ use $t$ new scalar variables and one more compensating variable. The bounds and output contribution are

```math
 \begin{aligned}
 0\le y_{jr}&\le l_{jr}(h)=\frac1{t+1}+a_{jr}h
                    &&(1\le r\le t),\\[0pt]
 0\le y_{j0}&\le l_{j0}(h)=\frac1{t+1}-h\sum_{r=1}^t a_{jr},
 &\qquad& g_j\sum_{r=0}^t y_{jr}.
 \end{aligned}                                                        \qquad (18)
```

Take all $`a_{jr}\gt0`$ small enough that every length stays strictly positive throughout the bounded range of $h$. The lengths sum to one for each $j$, independently of the old point. Thus the new output, adding the displayed contributions to the old output, is exactly $`H+Z`$. Horizontal padding does not change height. The original hidden fibers can be unbounded. There are $`2J(t+1)`$ new inequalities.

At a price exposing a projected crossing alone, $Z$ must have a unique winner $v$. Otherwise its exposed face supplies a nonzero horizontal direction in the edge. Every generator has strict sign at this price. Thus on the **entire** crossing and for **every** preimage,

```math
              y_{jr}=l_{jr}(h)\,\xi_j,\qquad
              \xi_j\in\{0,1\},\qquad v=\sum_j g_j\xi_j.                 \qquad (19)
```

This follows by maximizing each interval independently at the given old point. The same bits hold at the endpoints and between them. As crossings in the zero-word direction vary, these $v$ generate exactly $F$. In detail, an exposing price for each such crossing is in the relative interior $U$ of the corresponding facet. Conversely every strict winner on $U$ has an open patch there. Avoiding the finitely many nonparallel old tie hyperplanes in that patch leaves an old face lying on a line, with a crossing by [(3)](boundary.md#1-exact-recovery). Addition translates the edge. This is [the argument for (7)](endpoints.md#3-earlier-refinements-hidden-choices-and-the-limit) and uses no large-scale limit here. It even suffices to meet each strict patch in this way.

## 2. A single certificate price

Use $`z_*=(-1,w_*)`$ with all single coefficients $-1$ and all pair coefficients $-2$. This is in $`\mathrm{int}\,N`$. For the doubleton vectors of [the graph test](endpoints.md#1-the-available-prices) every evaluation is four. Hence $`v_j=z_*\cdot g_j`$ is four on vertex segments and $-8$ on graph-edge segments. Every $`v_j`$ is nonzero. The boundary price with height coefficient zero also works.

For any optimal dual at $`z_*`$, the multipliers on the upper and lower bounds of each variable in (18) must be $`[v_j]_+`$ and $`[-v_j]_+`$. Keeping the old maximizer fixed, compare the two ends of that interval. Their support slacks from this variable differ by the signed price times its length, and the inactive bound at the maximizing end has multiplier zero. Equivalently evaluate the tight support certificate at each end with all other variables maximizing. This proves the assertion without choosing a basis.

The sum of the two weighted slacks at a witness point is therefore $`l_{jr}(h) f_j`$, where

```math
                f_j=[v_j]_+-v_j\xi_j\ge0.
```

For $`r\ge1`$ the nonzero-multiplier row has normalized payment difference $`a_{jr} f_j`$, always nonnegative. The compensating payment is $`-(\sum_r a_{jr}) f_j`$. This uses (19) for **any** positive rise. Subdivision of a projected edge, including the diamond in [the adjacency test](boundary.md#2-a-projected-direction-need-not-join-adjacent-preimages), does not alter the formula.

## 3. Every fixed small grouping still reveals the vertex

For now put $B=b$. Discard from the payment readout all blocks meeting an old row or a compensating row. At most $`B+2J`$ blocks are discarded. Take

```math
                         t=s(B+3J).
```

Each generator has at least $`t-s(B+2J)=sJ`$ surviving positive-slope rows with nonzero multiplier, in at least $J$ different blocks. In every retained block the sum is nonnegative, including after adding the zero-multiplier rows. The retained vector is $`Mf`$, where entry $`M_{ij}`$ is the sum of the slopes of the retained active copies of generator $j$ in block $i$.

For every partition simultaneously, the slopes can be chosen so that this matrix has full column rank. For each partition pick a different incident block for each generator, possible greedily by the $J$ choices per generator. The corresponding square minor has a nonzero determinant polynomial in the slopes. A monomial from the chosen assignment cannot cancel since each variable occurs in just one matrix entry. There are finitely many partitions and the product of these nonzero polynomials cannot vanish throughout the open box of allowed positive slopes.

For an explicit check, one may instead assign a different nonnegative integer $u$ to every positive-slope copy and use slopes $`\tau 2^{2^u}`$ with a common sufficiently small $`\tau\gt0`$. In each determinant expansion, after removing $`\tau^J`$, the distinct monomials are distinct powers of two by binary expansion. The largest exceeds the sum of the smaller ones. This check makes no polynomial bit claim.

A linear left inverse now recovers $f$ on the retained blocks. The formula $`\xi_j=([v_j]_+-f_j)/v_j`$ recovers the bits affinely, and (19) gives $v$. Thus the hull maps **onto** $F$, proving the bound by [the graph face projection](endpoints.md#2-filtering-the-locations), using [Göös, Jain and Watson, Theorem 1](https://arxiv.org/pdf/1604.07062v1#page=3). The left inverse can depend on the partition. There is no restriction on how preimages or certificates vary.

## 4. Genuine sum, cost and exact erasures

For the full tagged example start from the vertex weights of $`U_n`$ and a point as negative term. Use the right inverse into $`\ker u`$ of [Section 3 of the transfer](boundary.md#3-which-costs-survive) to install the very same common addition on both sides. Use (18) on the positive side with $h$ read through $P$ on the old output, choosing slopes over its whole height range. The negative lift just uses ordinary intervals. This is a full sum before any exposure. Restricting to the first face recovers the specified lift of $`K+Z`$ with repeated base words.

Above the zero-word crossings only the $k$ list weights and the $k$ zero-word completion weights can vary in the old lift. Indeed the old component of a crossing point is on $`[0,b_{\varnothing}]`$ and has zero singles. All other surviving base words have a positive single. The remaining old rows therefore have zero **difference** regardless of their multipliers. Discard blocks meeting just those $`2k`$ potentially varying old rows and the compensating rows. We may take $`B=2k`$ in Section 3, for total supplied cost at most

```math
                           2^n+O(sJ(k+J)).
```

For polynomial $s$ the lower bound on the payment hull exceeds every polynomial in this total cost and $d$ along the unbounded sequence, since $`n=d+O(\log d)`$. The price also comes from a genuine eligible price $`u+\epsilon P^\top z_*`$ for small positive $`\epsilon`$. It selects just the list on the tagged hull. In the ambient payment test the added interval prices all acquire the same positive factor $`\epsilon`$, which can be removed in the readout. Starting instead with an arbitrary earlier pair, the same padding respects (1) and the argument with $B=b$ applies on its projection. No assumption of polynomial cost for the starting pair enters either example.

**Countertests to the proof.**

* With equal slopes and two generators, pair corresponding positive-slope rows across generators. Both columns on those blocks coincide. Merely counting surviving copies would fail to justify recovery. A common partition across crossings is also used in taking the left inverse.
* Combine all corresponding copies of a generator, including its compensating copy. The block sum is identically zero on every crossing. This may use many rows but has ordinary rank zero. Using an independent product with $Z$ instead makes every added difference zero on the crossings. Even in (18), scaling all slopes arbitrarily close to zero preserves exact recovery while shrinking all added payments. There is no uniform stability conclusion.
* Using the exposing price of each crossing itself for the payments makes all weighted differences vanish by complementary slackness. Keeping only one crossing for the **direction** $`b_{\varnothing}`$ gives just one point. Neither operation supplies the fixed-price hull over all projected crossings. The latter hull is the one ruled out as a cheap intermediate object.

**Evidence.** [The earlier single-row padding](../uw-cones/padding.md) at `daed91481a9abedefc45f6af4e24ad3a5c002c0e` concentrates costs for selected preimages. Here the paid vector itself affinely reveals a hard polytope for **every** selection, with the simultaneous coverage requirement stated above. This is an author deduction, priority open. [Payments.lean](Payments.lean) checks endpoint evaluations, normalization, sign and inversion, cancellation and recovery on nonnegative blocks given injectivity. Its five printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. [payments.py](payments.py) checks 720 subsegment payments and all 9,496 partitions into singletons and pairs for two generators with four rising copies each and two compensating rows in total. After discarding groups meeting the latter rows, all retained maps have full rank with the specified unequal slopes. Equal slopes lose rank in 240 cases. The general rank argument, polyhedral assertions and external lower bound are manual.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary
python3 -B "$d/payments.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Payments.lean"
)
```
