# Every selector can miss the same physical inequalities

**RED · Adversarial test for [slack](../../../../../../OBLIGATIONS.md).** On one pair, all selector failures can draw their prices from a fixed set of at most $288D$ inequalities. This holds for **every new choice of optimal support multipliers**, even on the full price list. Both lifts can use separate factors. The actual exposed faces can still require exponentially many inequalities.

The [face result](faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` survives every replacement of the lifts for the padded bodies. The result below concerns particular presentations, allows arbitrary starting lifts and tests a repair by reoptimizing all support certificates. The [cubic decision](../../../../SPRINT.md) remains open.

## 1. The claim and the charge it excludes

Use $`C=C_n`$, the hull of the bits and distinct pair products $p(x)$, and $`D=n(n+1)/2`$. Begin with **any** fixed real lifts of $`Q_0`$ and $`R_0=C+Q_0`$, costs $a,b$ respectively, $s=a+b$. Allow free equations, arbitrary coefficients, sharing, affine outputs and unbounded fibers. Use a common padding on both sides and call the resulting bodies $Q,R$. The overhead below is charged in full. The cost is at most $619s$ including the starting pair. This only compares presentations of an adversary with the starting budget. An expensive starting pair stays expensive.

Let $P$ contain one normalized price per distinct ray with score

```math
                    -\left(x_z-\sum_{i\in A}x_i\right)^2
      \qquad(\varnothing\ne A\subseteq[n]\setminus\{z\}).
```

This includes **every** panel, with no limit on the size of $A$. All these prices expose facets of both padded bodies. There are independent slack systems for the bodies with the following properties.

1. At most $`2a+400D`$ physical inequalities altogether can have positive multipliers at **any** price in $P$. Every other inequality has a strictly positive slack at a lifted winner for each such price. One winner per price and body works for all its other inequalities simultaneously.
2. There is one fixed set $K$ on the positive side with $`|K|\le288D`$. For each word $x$ fix a vector $`v_x`$ of differences of feasible slacks on those coordinates, the same for every panel and price law. Let $`U_R`$ consist of **any** optimal nonnegative inequality multipliers on a finite $W$ containing $P$ and all required facets. The signed $`f_B`$ of the [reviewed dual](../sf-matrix/proof.md#3-exact-dual) can use all $W$. If their sum is a law $`\pi`$ on $P$, set $`g_B=U_R^\top f_B\ge0`$ and $`p_B=\sum_w f_B(w)w`$. Then

```math
                   p_B\cdot p(x)=-\sum_{i\in K}g_{Bi}v_{xi}
                   \qquad\text{for every }B,x .                         \qquad (1)
```

The right hand sides determine every component of the prices, by reading singletons then pairs. They also give the entire dual objective by summing the evaluations at the designated columns, since $`\pi^\top h_C=0`$. The claim includes **all maximizers**. It applies even to physical nonnegative splits of the same total outside the row span, provided each part induces its stated price modulo the lift equations.

Thus any proposed cubic charge made up of nonnegative weights on the **contributing coordinates** in (1), normalized to sum to one for each paid test, has total test weight at most $288D$ at unit capacity per physical coordinate. This allows arbitrary test repetitions, panel choices, price laws and adaptive optimal multipliers. The conclusion applies when the proposed bound has to survive this choice of representatives. Counting the union of all used coordinates without requiring a nonzero contribution in (1) instead gives $`2a+400D`$.

**Actual failure on this example.** For the sprint let $`k=\lceil24\log_2D\rceil`$, $m=4k$ and take the origin and the selector-one words of data size at most $k$ in that panel. Whenever $`2a+400D+1\lt D^{3/2}`$, every choice of the optimal multipliers has $`E\gt1-1/D`$ in (2) of the brief, simultaneously on every panel for all sufficiently large sizes. More generally $`E\gt1-\beta`$ for a law giving every family shattering no $k$ labels mass at most $`\beta\lt1`$. This applies unconditionally to the example starting with $`Q_0`$ a point, $`R_0=C`$, despite its expensive full positive lift. By the [face count](faces.md) each selector face there needs at least $s$ inequalities even after changing the presentation. It also applies along any hypothetical subcubic sequence because $`a\le s`$ and the total cost after this test is at most $`619s=o(D^{3/2})`$.

To see this implication restrict the factors to the chosen panel and discard the identically zero coordinates there. A feasible offset of mean at most $`1-\beta`$ would be at most one on mass strictly exceeding $`\beta`$, by nonnegativity from the origin. Select a shattered set, use one row per nonempty trace and keep all subsets of the shattered set as columns. One extra factor fills out a shift of one and the empty row. [Braun and Pokutta, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) requires at least $`2^{k/16}\ge D^{3/2}`$ factors. Only the restricted coordinates were needed. The [uniform-law count](../sf-matrix/proof.md#2-a-sufficient-panel-for-the-lower-bound) gives $`\beta\lt1/D`$ eventually. This also proves failure for **any replacement** whose combined restricted width plus one is below the same threshold.

## 2. What is fixed before any multipliers are chosen

Write $`N=\binom n2`$ and $`M=\lfloor N/2\rfloor`$. Use three common summands.

* Use the product of regular polygons in the quadratic coordinate planes of [the face test](faces.md), priced there together with the base at $13s$. The number of polygons is $M$.
* Use the signed-literal zonotope $Z$ in [the earlier translation control, equations (12)–(15)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) at `4508d253cdbcad025c179c64da823afbc0fe6a4b`. That author argument supplies at most $L=40N$ segments and a nonnegative factorization of the support slacks of $C+Z$ on $P$ for **all** its points. Indeed select the positive literals in $A$ and the complemented selector, with no pins. For $`t=1-x_z+\sum_{i\in A}x_i`$, the earlier score $`2t-t^2`$ is one plus our score. The additive constant cancels from the slacks. The cited count for these columns is at most

```math
       6L+3\left(1+4n+3\binom{2n}{2}\right)+2n+12N
       =288N+23n+3\le288D.                                                \qquad (2)
```

* Use the segments $[0,g]$ described next. Each direction is specified by its linear reading on price space. Write $`u_i`$ for single coefficients, $`b_{ij}`$ for unordered pair coefficients, $`T=\sum_i u_i`$ and $`H_i=\sum_{j\ne i}b_{ij}`$. Take each single, each pair, $`u_i-u_j`$ once per pair, and $`b_{ij}\pm2u_i`$ for each ordered pair of distinct indices. Also take

```math
                 L_i=H_i+2(T-u_i),\qquad F_i=H_i-2T+6u_i .
```

There are $`G=3n+6N\le6D`$ directions, counting occurrences. These segments make both bodies full dimensional. At a selector price, every segment of zero reading lies in its exposed face up to translation. The orthogonal complement of those directions is the selector line. Indeed the zero coordinates stay zero, the nonzero singles must be equal by the differences and every nonzero pair is fixed relative to an endpoint by a vanishing form $`b_{ij}\pm2u_i`$. Thus each such face has dimension $D-1$, even after adding the other terms.

Use two sets of facet equations in each slack system. The first set uses exactly $P$. The second uses the remaining facet normals, one per ray, denoted $O$. Use the union of both bodies' facet rays here, so both sets of equations have the same price indices. Including a redundant supporting row costs no additional factor in the argument below. A set of rows with slack vector $h-Wy$ and nonnegative left factor $U$ means the equations $`Uz=h-Wy`$ with physical inequalities $`z\ge0`$. The variables for the two sets are separate with the same output $y$. As in the [reviewed full matrix argument](../sf-check/review.md), feasibility for every point of the body and all the facet inequalities give exactly that body. This fixes actual presentations before the tests. Both support systems apply at all prices, including ties.

On $P$, each polygon has at most eight nonzero price patterns since each pair coefficient belongs to $`\{0,2,-2\}`$. Its slacks use one indicator per nonzero pattern. Segment slacks use the two signs of each reading. On the negative side use the starting $`Q_0`$ slacks and each added term separately. On the positive side use $`Q_0`$ and the slacks of $C+Z$ in (2), together with the polygons and the last $G$ segments. Slacks of summands add on any fixed decomposition. The two widths on $P$ therefore sum to at most

```math
                 2a+2L+288D+16M+4G \le 2a+400D .                         \qquad (3)
```

Use the positions in (2) for $K$. For every translated point $p(x)+q$, fix the decomposition of $q$ once and take the corresponding preimage on these rows. Compared with $0+q$, only $K$ needs to change on $P$. Nothing here assumes shared physical coordinates between the bodies.

It remains to show why fresh support optimization cannot use the other facets' coordinates. Putting zeros into a chosen list of multipliers would by itself leave that question unanswered.

## 3. Recognizing the price rays by their zeros

For each segment reading $l$ use the three nonnegative functions $`[l]_+`$, $`[-l]_+`$ and $`|l|`$. The following tests consist of sets of those functions. A test fires if **all** its functions are positive. In the table each displayed form means its absolute value except in the first row.

| Indices | Functions in one test |
|---|---|
| Each label $i$ | $`[u_i]_+`$ |
| Each pair $`i\lt j`$ | $`u_i,u_j,u_i-u_j`$ |
| Each ordered pair $`i\ne j`$ | $`b_{ij},b_{ij}+2u_i,b_{ij}-2u_i`$ |
| Each pair $`i\lt j`$ | $`u_i,u_j,b_{ij}+2u_i,b_{ij}-2u_i`$ |
| Each label $i$ | $`u_i,L_i,F_i`$ |
| All labels together, twice | All $`L_i`$ in one test and all $`F_i`$ in another |

There are $`J=2n+4N+2\le4D`$ tests. **Precisely the nonzero rays of $P$ pass without firing any test.** Here we consider nonzero prices only.

Indeed the first four families make the nonzero singles equal to some $`-c\lt0`$ and the nonzero pairs exactly the pairs among these labels, each of magnitude $2c$. If no single is present, every pair is zero. Let $r$ be the number of present labels and $`d_i`$ the degree in the graph of positive pairs on them. Direct calculation at a present label gives

```math
        H_i=2c(2d_i-r+1),\qquad L_i=4c(d_i-r+1),\qquad F_i=4c(d_i-1).
```

At an absent label the last two values are $`-2rc,2rc`$. Thus each present degree is $r-1$ or one, with both types present. This excludes $r=1$. For $r=2$ the one positive edge works with either selector. For $`r\ge3`$ two vertices of degree $r-1$ would contradict the existence of a vertex of degree one. The positive edges therefore form exactly the star of one selector. Conversely a selector has all the stated zero readings, so no test fires.

## 4. One strict winner excludes every other-facet coordinate

Work on one body at a time. On its rows $O$ use the original arbitrary lift of $`Q_0`$ or $`R_0`$ respectively, the polygons and $Z$ separately, and the three loss functions per last segment. These are preliminary factors $`u_i(w)`$ with column coefficients $`v_i\ge0`$. For a segment parameter $`\lambda\in[0,1]`$ the coefficients of its three functions in the order above are

```math
       1-\lambda-\mu,\quad\lambda-\mu,\quad\mu,\qquad
       \mu=\tfrac12\min(\lambda,1-\lambda).
```

They give precisely $`[l]_+-\lambda l`$. All columns may use arbitrary fixed decompositions and preimages in the starting lifts.

Partition $O$ by assigning each row to one firing test. Let $`A_{ji}`$ be one on the function positions used by test $j$ and zero otherwise. Put $`D_j(w)=\epsilon\sum_i u_i(w)`$ on the rows assigned to $j$ and zero elsewhere. Use one sufficiently small $`\epsilon\gt0`$ for the finite list so that on each assigned row its debit is at most every function in that test. This is possible by strict positivity there. Replace the preliminary list by

```math
         r_i=u_i-\sum_j A_{ji}D_j,\qquad D_j .
```

All entries are nonnegative. The coefficient lists $`v_i`$ and $`\sum_i A_{ji}v_i`$ give the original column. This pays one additional coordinate per test. In particular every point has a preimage on $O$. On both bodies together the cost of these sets of rows is at most $`13s+4L+6G+2J\le13s+204D`$. Adding (3) gives the stated $619s$, since $`D\le s`$ and $`a\le s`$.

Fix now **any** $`p\in P`$. Choose a maximizing point in each summand, using the segment midpoint whenever the reading at $p$ vanishes. The absolute-value coefficient on such a segment is $1/4$. The positive-part coefficient for a nonpositive single is at least $1/4$, including a zero single. Every test has at least one such position, as it fails to fire at $p$. Hence $`\sum_i A_{ji}v_i\ge 1/4`$ for each $j$. On **all** rows of $O$ the same winner has the alternative coefficients

```math
            v_i'=v_i+\epsilon/8,\qquad
            z_j'=\sum_i A_{ji}v_i'-1/8 .
```

Every coefficient is strictly positive. In fact

```math
 \sum_i r_i v_i'+\sum_j D_j z_j'
    =\sum_i u_i v_i'-\tfrac18\sum_j D_j
    =\sum_i u_i v_i
```

because $`\sum_j D_j=\epsilon\sum_i u_i`$ on each row. Combine with any preimage of the same output on $P$. At this winner the support slack vanishes. Every optimal dual has nonnegative inequality multipliers, so it vanishes on **all** coordinates of $O$. This includes certificates chosen after seeing the other lift, all columns and all ties. If redundant inequalities are deleted while the feasible set stays unchanged, one can extend an optimal multiplier by zeros, so the same conclusion holds on the retained coordinates.

## 5. Which information can be charged

Take any optimal rows on all of $W$. Fix one $`q\in Q`$ and choose feasible preimages of $p(x)+q$ as in Section 2. Let $`\Delta_x`$ denote the difference of their full physical slacks from those for $0+q$. Then

```math
       U_R\Delta_x=(-w\cdot p(x))_{w\in W}.
```

Each $`g_B`$ is nonnegative, and $`\sum_Bg_B=U_R^\top\pi`$ vanishes on $O$ by Section 4. Each $`g_B`$ therefore vanishes there separately, even if $`f_B`$ uses negative entries outside the panel. On the $P$ coordinates outside $K$, $`\Delta_x=0`$. Pairing with $`f_B`$ proves (1) with $`v_x=\Delta_x|_K`$. The same evaluation on two preimages proves the claim for any nonnegative physical split inducing a price modulo free equations, with the sign convention that slack differences equal the negative objective change. Other chosen preimages cannot alter the price. The equation uses price differences, and does not say that $`h_C`$ itself factors through $K$.

For the canonical rows there is a stronger observation. Express every price outside those fixed equations by a nonnegative combination of facet normals of $R$ tight at a maximizer. This same combination respects both support values and all slack columns. Use the fixed union of facet rays, keeping the given equations on every such row. Pull the signed split back to these facet rows. The part on $O$ pairs to zero with each factor there, hence with every slack column. Differences of translated columns span the price coordinates. The zero word and one fixed translation then recover the separate support moments. Thus **all** these moments, the objective and allocations are realized on $P$ alone. Conversely extend a split on $P$ by zeros. For these canonical rows even the optima agree. For independently reoptimized extra rows, (1) and the physical support statement suffice. No common facet representation of the new multipliers is assumed.

**Coupled padding.** On replacing $(Q,R)$ by $`(Q+R,2R)`$ take the product on the negative side and double the positive output. The combined cost is at most $1238s$. Each constituent optimizer is still optimal and admits the strictly positive other-facet coordinates. On the positive side take the midpoint of each chosen preimage with one fixed preimage of a point of $R$. The new difference of slacks is half the old one, still zero outside $K$ on the selector coordinates. The price readout therefore uses the same $K$. This is the [midpoint test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) applied after the strictness argument.

**Independent replacement.** The proof used arbitrary starting formulations and fresh support optimization on the exhibited presentation. Replacing its $P$ factors before the test by any exact panel factorizations of widths $`l_Q,l_R`$ still confines all support multipliers to these $`l_Q+l_R`$ positions at total cost at most $`13s+204D+l_Q+l_R`$. The particular readout (1) uses the decomposition in Section 2. Arbitrary changes of the entire padded lift need not preserve either localization. The [lower bound on both actual face costs](faces.md) does survive them. The claims are distinct.

## 6. At the same budget, the opposite behavior

Use the point $`Q_0=\{0\}`$ and the ordinary vertex simplex of $C$, with $`s=2^n`$. Keep the very same padded bodies. As an independent control take the original product of this simplex and the common additions, with separate factors on the two sides. Using the same polygon counts as above, this costs at most $`s+4M(h+1)+4L+4G`$, already covered by the counts allocated in Section 4 alone. Here $`h=\lceil2s/M\rceil`$ as in [the face argument](faces.md). There is no subcubic cost premise on this control.

For **every** optimal support certificate at $w$, the positive multiplier on simplex position $x$ is exactly $`H_x(w)=h_C(w)-w\cdot p(x)`$. Evaluate the slack identity on this simplex vertex and fixed maximizing points of the other summands. The remaining contribution is nonnegative and independent of $x$. At a maximizing word it must vanish. Thus $`H_x`$ itself is an available factor on all rows. In (2) of the brief the zero offset works and $E=0$ for every panel.

Across selector prices every nonzero word pays on its simplex coordinate. If a zero bit exists, use it alone as the data set and a one bit as selector. For the all-ones word take two data labels and another selector. In each case the slack is one. Thus at least $`2^n-1`$ coordinates are accessible across all the panels of the brief for large $n$. In the presentation of Sections 2–4, at most $400D$ are accessible and every panel fails. Both assertions quantify over **all** optimal choices for their respective physical systems. This disproves extending either assertion from one of these systems to every replacement in the same budget. It leaves intact the lower bound on the actual face cost in both.

## 7. Dependencies and replay

[The starting reduction](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` and its [review](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85` fix (2)–(4) of the brief. The shifted rank input is [Braun and Pokutta, ECCC TR13-056, revision 5, 23 June 2016, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) ([journal](https://doi.org/10.1007/s00453-016-0132-0)). For all subsets on both sides, values $2,1$ at zero and one hit, arbitrary nonnegative entries elsewhere, its bound is $`2^{k/16}`$. I checked the statement. [The earlier grouped review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) and [the padding argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) were read at `7640c81f7cd1f9186b8feccc37c0f4814f85907b`. The polygon cost and external inputs for the separate face conclusion are in [the face note](faces.md). The signed-literal control in Section 2 is an earlier project argument. I checked its stated price domain and the algebra of its application here and replayed its finite tests. That replay does not supply an independent verdict on the general factorization.

[Localization.lean](Localization.lean) checks the two incident-sum identities, the coefficient expansion, strict reallocation, complementary vanishing, price evaluation from differences, and the simplex equality. All seven declarations report only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0. [The arithmetic replay](test_localization.py) checks 91,124 nonzero integer prices on three labels, 41,650 choices of active labels and edge signs through six labels, 748 exact reallocations, 498 nonzero simplex words and the budget formulas through $n=499$. The all-size classification, geometry, quantifiers on the lifts, external results and consequences for the dual remain hand arguments.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-red
python3 -B "$t/test_localization.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Localization.lean")
git show 4508d253cdbcad025c179c64da823afbc0fe6a4b:programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.py | python3 -B -
node graph/github_math.cjs "$t/localization.md"
```
