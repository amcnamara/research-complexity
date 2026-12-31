# Arbitrary reselection forces amplification on recovered directions

**SPAN · extension using RIGIDITY.** Replace the entire list after seeing the masks. For common orthogonal projections the same near-perpendicular subspaces as in [the simultaneous test](escape.md) still exist, even if each query may now use almost $`u^2`$ arbitrary labels. For unrestricted common maps there is a quantitative exception. The recovered directions that avoid this test must concentrate in a part of the image with singular values above an arbitrarily prescribed scale. Projector balance makes that part large.

This uses RIGIDITY's [global pivot subtraction and block count (37)–(40)](https://github.com/amcnamara/research-complexity/blob/8659cd4bbd1e785b1ffc5afeadc3a6d2684e964c/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/block.md), building on the [whole-grid argument](https://github.com/amcnamara/research-complexity/blob/6304cb9fe35f9019f31e14f29df33c6d7f83eba5/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/global.md). RIGIDITY allows a fixed fraction of dimensions erased by orthogonal projection. The argument below uses vanishing fractions, arbitrary distortion, a set of just $u$ independent queries, arbitrary list corrections and a uniform conclusion for every line in a tested span. It is an author deduction from those published ideas.

## Statement

Use (1) of [the masked block construction](obstruction.md), for instance [the full cubic example](addresses.md). Fix any constant $`0\lt\delta\lt1`$, any scale $`B=B(u)\ge1`$ and any tolerance $`0\lt\eta=\eta(u)\lt1`$. Work with $`h=o(D)`$, $`1\le k\le h/4`$ and $`D=u^2`$. For each query choose **any** one list of at most $`(1-\delta)D`$ labels, shared by all outputs. There is no limit on how frequently a label may occur. Partially selected blocks are allowed. Keep the arbitrary correction spaces $`F_a`$ with $`\mathbb E\dim F_a=o(u)`$. Use either of the following rules for the combination before adding a correction.

* Use any $k$ labels of this list with arbitrary real coefficients.
* Use a [fixed finite menu](shared.md) of rational formulas with $k$ individual reals per new line and [shared names](reuse.md) with

```math
                 H_*=\sum_i\min(p_i,1/u)=o(uh).
```

Here the output coefficient vector must vanish outside that query's list. Rescaling the whole combination is free. This charge allows $`o(Dh)`$ globally shared real parameters in addition to $`o(uh)`$ parameters on average for each query. It can be more restrictive than (29) because block frequencies are now uncontrolled.

Fix $`r=o(D)`$. Take any common map $T$ of rank at least $`D-r`$. Rescale it to make its $`(D-r)`$-th singular value one in decreasing order. Let $Q$ project onto its left singular directions with singular value greater than $B$. Use $`d_a(V),j_a(V)`$ as in [the escape test](escape.md), now for the chosen new permissions. For sufficiently small common $`\epsilon`$ we have

```math
 \mathbb E_a \sup_V\space
 \left(d_a(V)-j_a(V)-\frac{\mathrm{tr}(Q P_V)}{1-u^{-2}}\right)_+\space
                         =o(u).                                  \qquad (31)
```

Choose the bounds on the little-oh budgets, menu, scale and tolerance before choosing $`\epsilon`$. Thereafter (31) is uniform over all lists, corrections, common maps and choices of paid coefficients. The sparse case needs no menu. One can impose the earlier bounds on the same dictionary by reducing $`\epsilon`$ further.

When $T$ is an orthogonal projection we have $`Q=0`$. In general if $`V\subseteq T V_a`$ and the available spaces have balanced projectors $`\mathbb E\Pi_{T V_a}\preceq cI`$, then

```math
          \mathbb E(d_a(V)-j_a(V))\le\space
                 c\,\mathrm{rank}(Q)/(1-u^{-2})+o(u).             \qquad (32)
```

Thus with $`\eta=u^{-6}`$, a positive mean output fraction at mean squared frame error $`o(u)`$, even with unlimited repetitions, requires $`\Omega(u/c)`$ singular values above $B$ by (28). This includes low ordered overlap. The balance supposition applies to the spans available after reselection. It need not hold for a map balancing different lists. The conclusion is conditional on using the given masked dictionary. The original problem permits a new dictionary and unlimited distortion.

## From a missed subspace to bounded tests

As in the proof of (27), for the supremum it suffices to take $V$ spanned by the admissible lines in it. Passing to their span can only decrease the trace penalty. Choose a half-maximum-volume basis $Y$ of unit images there, with $`m=\dim V`$. For $`m\gt0`$ let $J$ be the left singular subspace inside $V$ with singular values at most $`\eta/(2\sqrt m)`$. Every admissible unit vector in $V$ has coefficient norm at most $`2\sqrt m`$ in this basis. Hence $`\dim J\le j_a(V)`$. For $`m=0`$ take $`J=0`$.

Restrict the recovered output tests to the linear space with images perpendicular to $J$, losing at most $`j_a(V)`$ dimensions. On this space consider the map $`z\mapsto T(az^\top)`$. Each left singular direction with singular value above $`uB\|a\|`$ has squared projection on $Q$ at least $`1-u^{-2}`$, since $`\|(I-Q)T\|\le B`$. These directions are orthonormal in $V$. Their count is at most the trace penalty in (31). Omitting their right singular directions leaves a space of tests of dimension at least the positive part in (31). On unit tests the images have norm at most $`uB\|a\|`$ and can be expressed in $Y$ with coefficient norm at most $`2\sqrt m\,uB\|a\|/\eta`$. A zero image uses zero coefficients. This is bounded as $`\epsilon\to0`$ at fixed size.

Suppose (31) fails, with a fixed positive fraction of $u$ in expectation on an unbounded sequence of sizes for arbitrarily small $`\epsilon`$. There is then a fixed $`\alpha\gt0`$ such that a positive fraction of queries admit $`\lfloor\alpha u\rfloor`$ independent orthonormal tests of this kind. The supremum can be approximated to within one. Split the names at frequency $`1/u`$. There are at most $`uH_*=o(Dh)`$ frequent names and the expected number of others available is at most $`H_*=o(uh)`$. By Markov we may retain a positive fraction of queries each having $`o(uh)`$ other names and correction dimension $`o(u)`$. For example use the geometric means of the two mean bounds with $`uh`$ and $u$ respectively, keeping zero budgets zero. A proper subspace has density at most $`1/u^4`$ on the grid. Choose $u$ linearly independent retained queries. Across these queries only $`g=o(Dh)`$ names in total and a combined correction space of dimension $`o(D)`$ are needed.

## A joint rank count on the retained queries

At each such fixed size take a sequence $`\epsilon\downarrow0`$. Fix the queries, list choices and discrete data on a subsequence, relabeling the finitely many active names. The test vectors may vary. Pass to limits of their orthonormal systems. Let $`F_\epsilon=MW+\epsilon H`$ denote the whole masked array with $W$ block diagonal, using (1). Let $C$ concatenate the coefficients of the chosen unit basis images **before** adding corrections. Project in the input space off the bottom $r$ right singular directions of $T$ and the combined correction space. Call this orthogonal projection $P$ with nullity $`r'=o(D)`$. Each column of $`P F_\epsilon C`$ has norm at most one. Indeed one may put the correction back before applying $P$, and on the retained right singular directions the singular values are at least one.

Pass to subsequences fixing ranks as necessary and taking singular value limits for $C$. For $b$ diverging singular values use the $b$ pivot columns $`C_*`$ from the [singular minor argument](obstruction.md#3-uniform-control-of-unbounded-coefficients). When $`b\gt0`$ their smallest singular value tends to infinity. A basis $X$ of their limiting span costs at most $`kb+g`$ parameters over the unmasked field including menu constants. This follows by taking limits of the rational projectors as in (4), since individual rescalings cancel. Boundedness of $`P F_\epsilon C_*`$ gives $`\mathrm{rank}(MW X)\le r'`$ by passing to the limit of $P$ and orthonormalizing the pivot span with coefficients tending to zero. For $`p=\mathrm{rank}(W X)`$, the two counts of RIGIDITY (38) give

```math
             h(b-3p)\le kb+g,\qquad (D-r')(p-r')\le kb+g .
```

Indeed the first counts the constraints on unused rows of $W$ as in (4). The second charges the rank loss on $p$ independent columns of $`W X`$ after specifying $W$ and $X$. Consequently $`b/4\le p+g/(3h)`$ and $`p\le r'+2(kb+g)/D`$. Since $`k=o(D)`$ and $`g=o(Dh)`$, this gives $`b=o(D)`$.

Subtract the same pivot columns from every column as in RIGIDITY (39). If $R$ consists of the top $b$ right singular rows of $C$ and $`R_*`$ is their pivot minor, set $`C'=C-C_*R_*^{-1}R`$. Its top left singular components in the coordinates of $C$ vanish. The rest are bounded since $`R_*^{-1}`$ is bounded. For $`b=0`$ set $`C'=C`$. For each of the retained tests take the same bounded linear combination of columns of $`C'`$ as used in its own query basis. Pass to limits of these coefficient vectors, forming the columns of $U$. Before the limit the discrepancy between the untransformed demand and $`F_\epsilon`$ applied to this combination belongs to

```math
                     \ker P+\mathrm{range}(F_\epsilon C_*).
```

Indeed $`\ker T`$ and all corrections lie in $`\ker P`$. Pass to a limit of the projectors onto these sums. The $`\epsilon H`$ part on bounded residuals disappears. The limiting demand matrix therefore satisfies

```math
                     Y_0=MWU+Z,\qquad\mathrm{rank}(Z)\le r'+b .
```

The $`u\lfloor\alpha u\rfloor`$ columns of $`Y_0`$ are independent by independence of the queries and orthonormality within each test space. Choose $`t=\mathrm{rank}(WU)=\Omega(D)`$ independent product columns. For these $t$ columns the corresponding part of $U$ costs at most

```math
                   (1-\delta)Dt+kb+g+bt
```

parameters. Before the limit each is supported on a **single** query list up to a linear combination of the same $b$ pivots. Charge arbitrary entries on that list and $b$ multipliers per test, absorbing the free scalar factors into the multipliers. The unscaled pivots together use at most $`kb+g`$ parameters. Even if both summands diverge, a polynomial relation for any larger set of entries persists in the finite limit of their differences by the fixed rational formulas. This uses the same argument as (4).

Given $W$, describe $M$ by its action on the $t$ independent columns of $`WU`$ and an arbitrary completion to a basis. The actions on those columns use only the tests, costing $`ut`$ parameters, and the rank correction. Algebraic independence of $M$ therefore requires

```math
               Dt\le (1-\delta)Dt+kb+g+bt+ut+(r'+b)(D+t).
```

All terms after the first on the right are $`o(Dt)`$. This contradicts fixed $`\delta\gt0`$ and proves (31). The proof is by hand. No conclusion of RIGIDITY or of this argument gives an upper bound on the condition number needed for a balancing map.
