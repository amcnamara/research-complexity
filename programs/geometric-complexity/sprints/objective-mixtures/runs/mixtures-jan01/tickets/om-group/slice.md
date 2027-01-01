# A single optimizer region controls bounded grouped tests after dilation

**GROUP · Candidate for [slack](../../../../../../OBLIGATIONS.md).** This applies to every real negative polytope $Q$ in the [model](../../../../MODEL.md). There is no restriction on encodings, varying labels, injectivity, optimizer changes or how the target and translation divide the loss. A sufficiently large dilation of $Q$ preserves the mixture budget. On this representative even a tiny extra row shift proportional to **one column** lets the group use just the maximum target width in one optimizer region, the negative lift and one extra factor. Different groups may use unrelated dictionaries.

## The price of one region

Use the probability simplex of the prescribed masks. Let $G$ be the matrix of target losses at every mixture $w$ on all words $x$, including $`G_w(0)=0`$. For $`p\in Q`$ write $`T_w(p)=h_Q(u_w)-u_w(p)`$ and $`K_p=\{w:T_w(p)=0\}`$. Put

```math
 R(Q)=\max_{v\in\mathrm{vert}(Q)}\mathrm{rank}_+(G|_{K_v}),\qquad
 B_{\mathrm{loc}}(n)=\min_Q \{\mathrm{xc}(Q)+R(Q)\}\le B(n).       \qquad (16)
```

Only rows are restricted. An empty restriction costs zero. The inequality follows by using just the columns with translation $v$ and rows on which it wins. The local rank uses **all** words but permits a fresh dictionary per cell. A point's cell lies in that of every vertex of positive weight in its decomposition, so points may replace vertices in this maximum. Adding a body to $Q$ can only decrease $`R(Q)`$ since a maximizing sum requires both components to maximize. If the added body has a common winner, equality holds.

The maximum can use just cells of full dimension relative to the simplex. Their union covers it by finiteness and closedness, since the union of the other cells has empty interior. For nonempty $`K_v`$ take a point in its relative interior and a full cell $`K_z`$ there. On $`K_v`$ the nonnegative $`T_w(z)`$ is affine in $w$ and vanishes at this point, hence throughout $`K_v`$. Thus $`K_v\subseteq K_z`$. This includes ties on the simplex boundary.

## Exact width of a single translated slice

Write $`a=\mathrm{xc}(Q)`$ and $`R=R(Q)`$. For every sufficiently large real $`\gamma`$, uniformly over **points** $`p\in Q`$,

```math
 R\ \le\ \max_{p\in Q}\mathrm{rank}_+\left([G_w(x)+\gamma T_w(p)]_{w,x}\right)\ \le\ R+1 .   \qquad (17)
```

If the support on the mixture simplex is nonaffine then the maximum equals $`R+1`$. More precisely, at any vertex $v$ whose cell has full relative dimension and is proper, the width is eventually **exactly** $`\mathrm{rank}_+(G|_{K_v})+1`$. At a vertex winning everywhere the width is the global target width. For affine support the interval in (17) suffices.

**Lower bound.** Restrict to a cell attaining $R$. At any vertex $v$ with a proper nonempty cell there is also a positive entry at the zero word at some row outside the cell. A product giving a positive contribution there has positive column factor at the zero word. Its row coefficient must vanish throughout the cell, since the zero-word loss vanishes there. Delete it on the restriction. This gives the extra unit. For nonaffine support no vertex wins everywhere.

**Upper bound, including variable surcharges.** For every vertex $v$ there is a finite constant $`C_v\ge0`$ and a fixed list of at most $`R+1`$ nonnegative column functions on words. With these functions one can represent

```math
                  G_w(x)+s_w \quad\text{whenever}\quad s_w\ge C_v T_w(v)          \qquad (18)
```

for all rows at once. The surcharge is constant across the words in that row. When $`K_v`$ has full relative dimension use its own local rank in place of $R$.

Take a full cell containing $`K_v`$, arbitrary if it is empty, and a minimum factorization there with nonnegative functions $`f_i(x)`$. Work first at the finite set of vertices of all the closed cells. On $`K_v`$ use the chosen nonnegative row vectors. For every other test row choose **signed** coefficients $`c_i(w)`$ giving $`G_w(x)=\sum_i c_i(w)f_i(x)`$. Indeed the chosen full cell affinely spans the simplex and the target readings are affine. No extension of the nonnegative row vectors by a fixed linear map is assumed.

Take $`H>0`$ with $`H\ge\sum_i f_i(x)`$ for every word. Choose $`C_v`$ so that $`c_i(w)+(C_v/H)T_w(v)\ge0`$ on this finite set. This is possible because every negative coefficient occurs where the deficit is strictly positive. Interpolate the signed coefficients inside each closed cell, where both $G$ and $`T(v)`$ are affine. Either interpolation works on ties. Then

```math
 G_w(x)+s_w=\sum_i\left(c_i(w)+\frac{s_w}H\right)f_i(x)
                 +\frac{s_w}H\left(H-\sum_i f_i(x)\right).                       \qquad (19)
```

Only **one** extra column function is required. Even $`s_w`$ need not be affine. Let $`C=(D+1)\max_v C_v`$. For every $p$ some vertex $v$ occurs with weight at least $`1/(D+1)`$ in a convex decomposition into at most $`D+1`$ vertices. Then $`C T_w(p)\ge C_v T_w(v)`$ simultaneously at every mixture. This proves the uniform upper bound for $`\gamma\ge C`$. For proper full cells use their own lists with (19). The threshold may depend on the body and $n$, with no bound on its precision.

## Even one column with bounded loss suffices

Fix $`\eta>0`$ and $`\gamma\ge\max(1,C/\eta)`$. On $`\gamma Q`$ consider the whole actual joint table $`S_\gamma(w,x,q)=G_w(x)+\gamma T_w(q)`$ using $`q\in Q`$ in unscaled coordinates. Let $`e_w`$ be **any** convex combination of columns with the same weights at every row. Then

```math
 \mathrm{rank}_+\left([S_\gamma(w,x,q)+\eta e_w]_{w,(x,q)}\right)
                       \le R+1+a.                                                \qquad (20)
```

Indeed take $p$ to be the same combination of the unscaled negative points. Then $`e_w\ge\gamma T_w(p)`$ by nonnegativity of every target loss. Thus the first term $`G_w(x)+\eta e_w`$ costs at most $`R+1`$ by (18). For the remaining $`\gamma T_w(q)`$ take one fixed preimage per negative vertex in its real lift and nonnegative support multipliers for every mixture. The optimum is attained since the image is a polytope. Equations and possibly unbounded fibers give no residual. Convex interpolation supplies all further points. This pays all losing columns, including those outside the grouped test. The dictionary can depend on the anchor column. The dilation threshold does not.

Conversely the worst width on the left of (20) is at least $R$, or $`R+1`$ in the nonaffine case, by anchoring at the zero word and a full cell attaining $R$, then using its translation across the slice. Here the scale on that slice becomes $`(1+\eta)\gamma`$. The gap in these two bounds is at most the negative lift cost in the nonaffine case. The small shift may not be removed by taking $`\eta`$ to zero at fixed scale.

## Consequence for the grouped route

Consider any $`m,L`$ and $`\rho\ge1`$. Each of $L$ groups may choose its own convex joint column for each subset, and its rows may choose arbitrary mixtures and positive scales. Suppose the nonempty logical rows $A$ are covered and the **total** losses after dividing by each scale $`\alpha_A`$ are $`1+\delta_A`$ on misses and $`\delta_A`$ on single hits, $`0\le\delta_A\le\rho-1`$. Use the empty subset column as the anchor in each group. It is a miss for every row, so (20) gives the whole group with one extra normalized row shift $`\eta(1+\delta_A)`$. The new disjoint level is at most $`(1+\eta)\rho`$ and the gap stays one. The [reviewed argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) therefore gives

```math
                L\big(a+R+1\big)+1\ge 2^{m/(8(1+\eta)\rho)} .                    \qquad (21)
```

This prices group membership even when word encodings, points or scales change with the dilation. At fixed $`n,Q,m,L,\rho`$, if such tests exist for arbitrarily large dilations, take $`\eta`$ down to zero in **(21)**. There is no limit of factorizations asserted here. The same argument applies to the [sparse estimate](sparse.md) with new gap fraction $`1/((1+\eta)\rho)`$. In particular if a proposed criterion has a finite menu of raw tests forcing more than $`a+R+1`$ per group after the group charge, choose $`\eta`$ small enough to retain the strict inequalities for every menu option. No such test can survive this dilation.

For a fixed physical $Q$ with joint width $b$, the [zero-word dilation](model.md#three-different-changes-of-body) has the same negative price and joint width **at most** $b$. Hence a universal grouped argument using these actual supports on every affordable table must force the required price already in $`a+R`$ for those starting bodies, up to the displayed units. To infer an unconditional floor on the minimum in (16) by this reasoning one needs the witnesses for **all** bodies of low $`a+R`$, even if the original joint width is large. These quantifiers differ. Knowing only $R$ gives no simultaneous solution for all columns without the shift.

For the [actual positive addition](model.md#three-different-changes-of-body), whenever $`C_n+Q`$ also has a lift of cost $c$, take $`Q'=Q+\tau(C_n+Q)`$. The maximum local rank stays $R$. Every new winner gives an old winner, and every old winner persists at the scaled point by the common target zero word. A new anchor has loss at least $`(1+\tau)T_w(p)`$ for a common $`p\in Q`$. Thus (20)–(21) apply for sufficiently large $`\tau`$ with $`a+c`$ in place of $a$, paying the actual negative lift of the sum. The full price can reach $`a+2c`$. As that bill includes $c$, this last variant alone gives no improvement over paying for the original positive lift. None of these conclusions concern a recomputed support on a tightened domain.

## Scope, sources and verification

[GLUE on closed cells](../om-glue/cells.md) at `0a8d48db7c1d276ec9bdf208c3f3ddba938a7626` records the finite interpolation with shared column functions. [The completion example](../../reports/2027-01-01-completion.md) at `32b999167` uses a large common constant on a separate part of the simplex. [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957#page=7) relates the slack rank of a nested pair to a lift up to one, with a constant term from affine validity. Here the adjustable row shift is controlled by one actual support deficit which may vanish or be arbitrarily small. The extra factor in (19) is a complement of the local factors. The lower bound comes from a product inactive on the entire winning cell. Local history, program, academic and public checks on shifts and nonnegative rank supplement [the earlier coverage](model.md#sources-and-checks). Priority is unresolved.

[Slice.lean](Slice.lean) proves a common scale for signed coefficients on a finite set, (19) including nonnegativity for arbitrary dominating surcharges, and the inactive product at the zero word. Three axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Affine spanning and interpolation, the geometry, ranks, lift application and grouped transfer are by hand. [The exact check](test_slice.py) uses $`r=1`$ and a negative triangle with two full cells and a vertex winning just at the boundary midpoint. Each full cell has local width three by its three affinely independent rows, using the three pure loss coordinates realized by words. All 32 displayed words are included. The test checks 32,384 anchored slice entries and 97,152 translated entries, including a near tie at distance of order $`10^{-40}`$. No independent review.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group
python3 -B "$d/test_slice.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME"/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$d/Slice.lean")
```
