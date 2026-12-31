# Which comparisons have to become strict together?

**Supervisor test for [signed reuse](../../../../../OBLIGATIONS.md).** At the smaller apex wall problem on $k$ bits, consider a graph with polynomially many maxima. On one ordered approach at least $`(1-o(1))k\log_2 k`$ **different physical comparisons** must become strict. The point is where they must occur. With [stable positive supports](../tickets/po-sum-links/switch.md), we can confine each charge to a supplier or the winning input of a supplier. For [SUM's particular stable witnesses](../tickets/po-sum-links/stability.md) one supplier at each step suffices to force the count. Even there, a polynomial number of comparisons can pass the test on selected chambers. **Size stays open.**

## Setup and result

Use the [apex test](../tickets/po-sum-centers/sections.md) at `3383abdb236b32a7d2bcea2534994f72bce66141`. The graph uses inputs and zero, exact additions and binary maxima with arbitrary sharing and depth. Count each physical gate once. There are $g$ maxima, including bypassed comparisons. Every generic simple wall between the apex and a word has a nonpoint exposed face at some maximum. This is a necessary test, without any output or residual restriction.

Write $`H_xw=\alpha-\sum_{i\in x}y_i-\sum_{\{i,h\}\subseteq x}y_{ih}`$ for a word $`x\subseteq[k]`$. Write $X$ for the cone on which all these forms are nonnegative. Take the common normal fan of all maximum wires. A closed full chamber meeting the interior of $X$ in its interior is called high. Each high chamber lies in $X$, since an interior crossing would miss a relatively open simple wall patch. Their union is $X$ by closure. On each such chamber $T$ the absolute input gaps $`r_i`$ are linear and there are identities

```math
               H_xw=\sum_i\lambda_{Tix} r_i(w),\qquad
               \lambda_{Tix}\ge0,\qquad w\in T.                              \qquad (1)
```

Indeed the chosen-minus-opposite inequalities define the chamber by induction over the graph, so this is [polyhedral cone duality](../tickets/po-sum-centers/moves.md#exact-load-accounting). Omit identically zero rows. Stability means that $`\{x:\lambda_{Tix}\gt0\}`$ agrees across a shared facet of high chambers where $`r_i`$ stays positive in the relative interior. Fix one simultaneous assignment when using stability. Magnitudes may change.

Take $l$ ordered, disjoint groups $`A_j`$ of $r$ positions each, with $`lr\le k`$. For a group $A$, let $`w_A`$ have apex price one, singles one in $A$, internal pairs $-2$ and all other entries zero. Then $`H_xw_A=(1-|A\cap x|)^2`$. At step $j$ use the truncated price

```math
                     u_j(t)=\sum_{h=1}^j t^{h-1}w_{A_h},\qquad t\downarrow0 .
```

Use the eventual signs for sufficiently small positive $t$. A comparison first becomes strict at $j$ if the actual gap vanishes through the preceding truncations and is positive here. Once strict, its orientation persists at every later step. Indeed, at any full trace for the final price along arbitrarily small $t$, truncating leaves each chosen inequality either zero or positive by its first nonzero coefficient. Such traces exist by finiteness. This also proves that **one** high chamber containing the final prices along a sequence works at every truncation. The true orientations through any prefix depend just on that prefix.

Fix the previous groups. Write $U$ for their union and $D$ for their least elements, one per group. For all payloads $`a\subseteq[k]`$ use $`x(a)=D\cup(a\setminus U)`$. For the next group $`b=A_j`$ all earlier readings of $`H_{x(a)}`$ vanish, and the current one is $`t^{j-1}(1-|a\cap b|)^2`$. Thus in (1) the comparisons first strict at $j$ with positive coefficient cover precisely the payloads with $`|a\cap b|\ne1`$. No earlier strict comparison can contribute to those words, by nonnegativity at the previous truncation. This is the [leading-term observation](../tickets/po-sum-centers/levels.md).

For each step consider any of the following charges.

1. **All comparisons.** Count all comparisons first strict at this step. No stability premise.
2. **Winning inputs.** With stability, select any subset of the newly strict comparisons whose positive supports cover the indicated payloads. Count the selected gates. From each, follow only its winning input, then both inputs at sums, winners at strict maxima and **both** inputs at ties. Also count the newly strict maxima encountered there. Use a union, including under reconvergence.
3. **One winning input.** When a single newly strict supplier covers every indicated payload, take just that supplier and follow the same rule. This case will apply at every step to a specific polynomial augmentation.

Let $`V(k,g)=\sum_{3^h\le g2^h}\binom{k}{h}`$ with $`0\le h\le k`$. For the first two charges use $`B=V(k,g)`$. For the third use $`B=g`$. At a fixed prefix with $n$ positions remaining, at most

```math
                                 2^d B                                          \qquad (2)
```

possible next groups admit a charge of at most $d$, **even allowing a separate favorable continuation, high chamber and selection for each group**. For the third bound count only groups admitting such a single supplier. No comparison can be charged at two steps of the same history.

## Completing only the needed choices

Give every physical maximum one fair bit. Override those of comparisons already strict at the preceding prefix by their forced orientations. This common override does not depend on the next group. For a next group keep the fraction of completions passing the following test.

For the first charge require every newly strict comparison to choose the true winner. For the other charges resolve the graph using the bits, replacing each maximum by the chosen input. At each selected supplier require the bit to select the true winner and the resulting linear value of that input to **beat the true value of the opposite input** at $`u_j(t)`$. These tests are eventual for small $t$. The resolved value need not reach the true winning value. The probability of success is at least $`2^{-d_b}`$ for a charge of $`d_b`$ at $b$. Indeed setting precisely the counted bits to their true orientations suffices by induction on the reached inputs. Ties require both branches in the count because an unspecified bit can choose either one. Bits outside the counted set, except for the common override, are free.

Fix one completion. We show that it accepts at most $B$ next groups.

**With stability.** Suppose two accepted groups use the same supplier. Its orientation is the same. Its resolved winning input is a common linear lower bound for the true one, by monotonicity of addition and maximum. The opposite input is convex. The strict inequalities at the two truncated prices therefore persist on their whole segment in $X$. At a common sufficiently small $t$, perturb the endpoints slightly into the interiors of their chosen high chambers. Strictness persists. The new segment is interior to $X$ and can be taken transverse to the fan, missing all faces of codimension at least two. This follows by generic endpoint choices in open balls since there are finitely many such spans. Every crossed facet keeps the gap positive. Stability carries the supplier's word set along this segment. In particular both endpoints use the same payload set at that supplier. This argument uses no choice at the losing input.

Each selected supplier thus gives one rectangle, its payload set times the accepted groups selecting it. Together they cover exactly $`|a\cap b|\ne1`$. The [shattering bound](ordered-menus.md#counting-all-the-continuations) gives at most $`V(k,g)`$ accepted groups. Briefly, shattering $h$ positions requires covering $`3^h`$ disjoint pairs with rectangles avoiding singleton intersections. Each covers at most $`2^h`$ by the Kaibel–Weltge count. Apply Sauer–Shelah. When one supplier suffices, its payload set identifies $b$ exactly by testing singleton payloads. At most $g$ groups are accepted.

**Without stability, counting all new strict comparisons.** A completion specifies a full choice at every maximum. The region $C$ where these choices are all attaining is a cone of the common fan, possibly of lower dimension. To see this, take the slope produced by these choices at each maximum, and sum those slopes. The sum is a point in the sum of the maximum polytopes. Its normal cone is precisely $C$, since every summand must attain separately. Attainment at every maximum is equivalent to the input choices being valid by induction. A nonvertex point gives the cone of its minimal face.

All accepted truncated prices lie in $`C\cap X`$. One high chamber contains this entire intersection. In fact take a relative interior point of the intersection and a high chamber containing it. The chamber cuts $C$ in a face containing that point, hence containing all of $`C\cap X`$ by relative interior. Now use (1) from this **one** chamber for every accepted group, regardless of the original chambers. The previous truncations belong to it too by the leading signs. The same rectangle argument applies. This part needs all the new strict choices to ensure membership in $C$.

Double counting completions now gives $`\sum_b 2^{-d_b}\le B`$, proving (2). More generally the sum of the actual success probabilities is at most $B$. The domains of the fixed bits can be different for every group. Charging the names of these domains as extra bits would lose the estimate.

## A common history

For a uniform ordered history, condition on the preceding groups. All $`\binom{n}{r}`$ next groups are equally likely. Except on a fraction at most $`1/k^2`$ at this step, **every** allowed charge satisfies

```math
                 d_b\ge \log_2\binom nr-\log_2 B-2\log_2 k .                      \qquad (3)
```

This follows from the mass estimate, selecting a cheapest witness for each next group that has one. Thus with probability at least $`1-l/k^2`$ this holds at every step simultaneously. For $`r=\lceil(\log_2 k)^2\rceil`$ and $`l=\lfloor k/r\rfloor`$, polynomial $g$ gives $`\log_2 V(k,g)=O((\log k)^2)`$. Summing the first terms in (3) gives

```math
            \log_2 \frac{k!}{(r!)^l(k-lr)!}
                 = k\log_2 k-O(k\log\log k).
```

The subtracted terms total $`O(k)`$. At $`k=65536`$, $`r=256`$ and $`g=k^2`$, rounding (3) down per step and clipping at zero gives 354,940 distinct gates for the first two counts and 506,485 for the third when available. This is a localization result. Even the bound on all gates from the ambient dimension is already quadratic.

## A single supplier in the augmented graph

Here use the specific [SUM prescription](../tickets/po-sum-links/stability.md#choosing-all-the-coefficients) at `20d5b8c8fdb75fbd8b19fe74a532670babd00f60`. This is a further consequence of its formulas, conditional on that author proof. Let $`g_0`$ count old maxima. In (2) and (3) use the number of maxima after augmentation for $g$. At $`u_j(t)`$ sort their gaps as in that proof and take the index $q$ of the **smallest positive** one, of value $`y_q`$. Choose an old index $i$ attaining it. All ordering statements hold for sufficiently small $t$. There is a newly strict old gap by (1) on taking the empty payload, so the number of positive gaps strictly increased. Thus $`y_q`$ was zero at every previous truncation. In SUM's notation $`b_q=y_q`$ now, and the dedicated comparison has gap

```math
             G_{qi}=M b_q-\min(p_i,M b_q)
                       \ \ge\ (M-2g_0)y_q\gt0 .
```

It was zero before. On any approaching full high chamber the separated group at $q$ consists exactly of the positive old gaps at this price. This follows from the strict separation there and continuity. The prescribed support of this channel is therefore exactly $`\{x:H_xu_j(t)\gt0\}`$ by evaluating the old identity. Its payload set is the full required set. Choosing the old index with minimum positive gap matters because a fixed old gap from an earlier step might swamp the current scale. This extends the one-price check to every step. It does not impose this assignment on a size minimum.

## Why selected chambers still do not pay for full coverage

Take the [cubic control, equation (5)](../tickets/po-sum-centers/levels.md#adverse-test-for-all-reorderings). For each position $h$ append a physical comparison whose signed difference is

```math
 f_h=\min\left(y_h,\ \min_{i\ne h}|2y_h-4y_i|,\ \min_{i\ne h}|2y_i-4y_h|\right).
```

For $`k\ge2`$ the extra cost is $`O(k^2)`$ by [signed pairs](../tickets/po-transfer/audit.md). For example the minimum of $`a-b`$ and $`c-d`$ is $`a+c-\max(b+c,a+d)`$. Compare the final two slots and use no new apex-dependent comparison. All new and old comparison outputs can enter an even doubled sum.

At the least index $h$ of a group on the ordered prices, $`y_h\gt0`$ and the ratios $`y_i/y_h`$ are either tiny, one, or large. Both absolute terms strictly exceed $y_h$ for every other index, even on sufficiently close selected patches. Thus $`f_h=y_h`$ there. Earlier truncations give $`f_h=0`$. Substitute this physical row for the raw marker row in equation (5), with exactly the same coefficient $`(1-|A_j\cap x|)^2`$. On selected chambers these are the only rows of positive coefficient needed at the leading levels, since the other used rows vanish at the unperturbed prices.

Moreover, throughout a connected positive-gap region containing such a price, $`f_h`$ stays positive. Neither $`2y_i=y_h`$ nor $`y_i=2y_h`$ can occur there. Hence the set of positions with $`y_h/2\lt y_i\lt2y_h`$ is constant, and it is exactly the selected group. Even the condition that $h$ is least is determined there. Positions outside the groups have negative singles on the perturbed patches. The designated comparison thus has consistent support across all these selected uses in one component. This gives the **single-supplier** counting test on the ordered histories. No stability is asserted for residual rows on other approaches. The new comparisons ignore the apex and the old final comparison still has even pair coefficients and unit apex coefficient. The control still misses every generic simple wall of weight at least two.

A sufficient missing premise would be a justified polynomial-cost redesign with stable supports in which every history has a simultaneous selection charging at most $`k^{1/2}(1+\log_2(s+2))^a`$ newly strict winning comparisons in total for an absolute $`a\ge1`$ and original size $s$. For example take $`r=\lceil\sqrt{k}\rceil`$ and $`l=\lfloor k/r\rfloor`$. If $`\log_2(s+2)\le k^{1/(4a)}`$, then $`\log_2 V(k,g)=O(k^{1/4}\log k)`$ under a polynomial overhead, using $`g\le(s+2)^{O(1)}`$. Hence (3) forces $`(\tfrac12-o(1))k\log_2 k`$ distinct charges on one history while the proposed upper bound is at most $`k^{3/4}`$. This would force stretched exponential growth. To refute that premise on full graphs would require defeating every allowed redesign and simultaneous assignment for the proposed constants on unbounded lengths. The selected example leaves this question open.

## Verification and attribution

The ordered probes and leading readings are SUM's. The [earlier supervisor count](ordered-menus.md) uses Kaibel–Weltge and Sauer–Shelah through [face-transfer](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md). The present charge uses partial physical choices, including the strict segment test. [Lean](Winning.lean) checks the partial assignments and their exact frequencies, common support cover, mass, sparse and single-label bounds, strict interpolation and band inequalities. The fan argument, restriction to winning inputs, application of the SUM formulas, asymptotics and physical costs are written proofs. [Exact replay](winning.py) includes 729 partial orientations, 105 strict endpoints with a repeated input, 4,976 midpoint tests, a tie requiring both branches, 1,081 ordered histories and 115,232 payload checks. Independent review and priority are open.

```sh
c=3383abdb236b32a7d2bcea2534994f72bce66141
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
p=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer
t="$(mktemp -d)"
git show "$c:$p/Buckets.lean" > "$t/Buckets.lean"
git show "$c:programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/Levels.lean" > "$t/Levels.lean"
git show "ee28b8a1128b805304e853382ce610b301ec36af:$r/OrderedMenus.lean" > "$t/OrderedMenus.lean"
python3 -B "$r/winning.py"
node graph/github_math.cjs "$r/winning.md"
(
  cd lean
  export LEAN_PATH="$t:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Buckets Levels OrderedMenus
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" -o "$t/$f.olean" "$t/$f.lean" || exit 1
  done
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/Winning.lean"
)
```
