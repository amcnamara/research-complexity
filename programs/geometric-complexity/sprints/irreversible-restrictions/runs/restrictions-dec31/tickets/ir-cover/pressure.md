# How much of the parent witness space has to disappear?

[Definitions and proof of compatibility](star.md) at `0adaf46bde28831b7b97f5f114299993d736dc5e` · [Merge test](merge.md) at `49dfc25f8e0ff7f0c9fe5ebb931552f447eaf050`

Fix a genuine prefix in a minimum parent and a particular parent coloring into $`t=B+1+e`$ blocks as in (11). Here $B$ is the physical suffix length and $e$ pays for any excess over the original suffix. Choose a generic ordinary bit fixing, and $P$ disjoint pairs of blocks **both present** on its star. Pair membership concerns their assigned cells, even when a reading also touches other cells. Use the named parent readings for each pair maximum. Let $D$ be their parent response rank with the full blocks. In the child use their derivatives and the associated restricted blocks, with response rank $`D_q`$.

## An equality of row sets

Take the parent test for just those $P$ pairs. Allow positive terms only on actual incident cells of the tested pair. Allow negative terms only in the union of **all actual incident cells**. Require the same signed balance on all parent prefix features and the same target normalization to one. Evaluate these tests on the parent pair maxima. The resulting row set is **exactly** the child row set used to compute $`D_q`$.

The forward lift of a child test in [the star proof](star.md#exact-transfer-of-the-obstructing-tests) lands in this set, including the correction at the center. It preserves the rows since both readings of every pair agree at the center and the local expansion also applies to their maximum. Conversely, on these incident cells all retained strict signs are respected and $`h_m=h_F`$. Thus restriction back to child directions preserves the unit discrepancy, with no renormalization. Every surviving reading has shift $`v\cdot e'`$ along the normal space, in the notation of (1) with normal component $`e'`$ and $`v\in F`$. Indeed its derivative agrees with the target on an open set of full parent dimension, so the two linear shifts coincide. This holds for both readings of each pair, so their maximum also has this shift. Retained prefix signals coincide with their homogeneous directional versions on the incident cells. Hence the pair evaluations are preserved after canceling the common shift by raw balance.

Use full closed cells containing the center for this assertion. An equal type elsewhere in the fan need not itself be incident. For arbitrary projections use the corresponding slice for the equality. A parent minimum gives the following lower bound on the **full-space** table, with no matching claim on a proper slice.

## One loss on one child

By (13) of the merge test applied at the parent and the row inclusion just proved,

```math
              P-e\le D\le P,\qquad D_q\le D.
```

Let $`L_q=D-D_q`$, the codimension lost from this particular row space. Compute the compressed child prefix, retaining rank $r$ from $p$ parent gates, then $`D_q`$ paid pair maxima, and a tree combining the $`t-Z-P`$ remaining readings. This gives

```math
       M-M'\ \ge\ (p-r)+Z-e+(P-D)+L_q.                               \qquad (15)
```

In particular for an exact-cost parent cover, every surviving pairing starts at rank $P$, and the rank loss buys that many gates *in addition* to empty blocks and prefix losses. Dropping an exhibited basis of witnesses is insufficient. Other tests supported on the incident cells might still span all those rows. This gives a test using the same parent's signals, global domination and a choice of one center. There is no summation of codimensions over centers.

A static coloring failure is equivalent to a monochromatic incompatible group in **every** partition into the budgeted number of colors. For the more flexible (15), failure to reach $R$ forces every surviving pairing for every inherited coloring to satisfy

```math
       L_q\le R-1+e-(p-r)-Z-(P-D).                                   \qquad (16)
```

If even one right side is negative the child is already cheap enough. Large response rank for a single list of candidate repairs by itself gives no lower bound on a different list or on unrestricted redesign.

## A two-round test at the requested scale

Write $`\alpha`$ for a sufficient loss fraction, $`R=\lceil\alpha M\rceil`$, $`b=\lceil2\alpha M\rceil`$. Take $`0\lt\alpha\lt1/3`$ with enough ties to omit $b$ if $`I\lt R`$. This holds at large lengths for the fractions below. If strict elimination alone suffices, use it. Otherwise omit exactly the last $b$ ties in a legal derivative order. This part works with (10) directly, without a parent coloring or a requirement of liftability of the order.

Suppose there is an initial cover by at most $`b+1`$ blocks, for example inherited surviving blocks. Pair as many as possible twice, using the full span including the paid first-round signals in the second test. If $`D_1+D_2\le\lfloor b/4\rfloor`$, the final tree costs at most $`\lceil(b+1)/4\rceil-1=\lfloor b/4\rfloor`$ comparisons, so

```math
 M'\le r+2\lfloor b/4\rfloor\le M-\lceil b/2\rceil\le M-R.             \qquad (17)
```

All comparisons actually added are included. More generally with $u$ initial blocks and $j$ such rounds it suffices to have $`\sum_i D_i+\lceil u/2^j\rceil-1\le b+\ell-R`$. This allows an initially more expensive cover. These replacement rules may work even when there is no sufficiently cheap maximum tree of the **old** readings. The first missing step is to force enough concentration or simultaneous rank loss on some derivative and cut of every large putative record. The surviving ranks may stay full and the starting cover may cost more than $`b+1`$.

## Quantifiers for growth

Compare with [the strict record test](../../../../SPRINT.md#the-test-at-a-hard-length), using only the final graph on that child. For a positive increasing $f$, at a strict record low of $`G(m)/f(m)`$, every exact child costs strictly more than $`M f(m-k)/f(m)`$. Arbitrarily small such records would exist if $`G\notin\Omega(f)`$. Here are the fractions to test on one $`k\le c_0\log_2 m`$, $`k\ge1`$.

| Target | Sufficient $`\alpha`$ |
|---|---|
| Every fixed integer $`A\ge4`$, without an upper limit on $A$ | $`Ak/m`$, by $`1-(1-k/m)^A\le Ak/m`$ |
| Cubic, including the pinned one-bit test | $`3k/m`$, hence $`b=\lceil6M/m\rceil`$ for one bit |
| Near cubic | $`1-(1-k/m)^3(\log_2(2m)/\log_2(2(m-k)))^2`$ |
| A first diverging gain | $`1-f(m-k)/f(m)`$ for $`f(m)=m^2\log_2(2m)\log_2\log_2(4m)`$ |
| Fixed fraction without a polynomial promise | A constant $`0\lt\delta\lt1/3`$ at **every** sufficiently large minimum |

The first line would exclude every polynomial bound since one can choose an exponent above any proposed degree. For the last line restart from a minimum at each new length. Reaching half the initial size needs at least order $`m/\log m`$ steps, each multiplying cost by at most $`1-\delta`$. Positivity at the smaller length would give $`2^{\Omega(m/\log m)}`$. There is no inference here that initial winning words or gate identities survive such restarts.

There is a scale restriction in the opposite direction. By [the missing-direction clique](directions.md#what-this-forces-before-a-cut), at a polynomial record any successful **static** cover at these cuts must leave at most $`O(\log^2 m)`$ price dimensions unseen by its prefix on every further Boolean copy. Without a polynomial promise use $`O(\log^2(2M))`$ instead. For a repaired cover apply the restriction *after* its new gates, counting their raw rows too. This localizes an obstruction to a proposed cut. It does not prove either the existence or the impossibility of a successful late cut at minima.
