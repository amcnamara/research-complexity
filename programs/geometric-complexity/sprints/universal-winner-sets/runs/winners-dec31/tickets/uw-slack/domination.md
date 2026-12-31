# The same negative slack can dominate every forced cross entry

**SLACK · adverse test of raw bounded shifts · author proof.** Start with **any** pair for the [eligible-face question](../../../../SPRINT.md), using $a$ inequalities on $Q$ and $b$ on $R$. For each finite $`K\gt 0`$ a common addition costing $`O(b\log(2b))`$ further inequalities in total preserves both inclusions and forces

```math
 h_{Q'}(w)-w\cdot q
 \ \ge\ K\max_{x\in S_v}\big(h_U(w)-w\cdot f(x)\big)
 \qquad (v,w\text{ eligible},\ q\in (Q')^v).                       \qquad (1)
```

Here $`S_v`$ is the entire winning list at the **source**, and $w$ is the **test** price. Both prices and every optimizer may be chosen after the change. The same inequality holds when $w$ has more winners. One constant works at all separations from ties. In particular if just one member of the source list loses by a unit, even a *different member that still wins* pays at least $K$ in shift. Every nonnegative mixture inherits the comparison against its own target loss.

This is a relative statement about the supplied numerical columns. An explicit example starts at $Q=0$, $R=U$ and is expensive. If polynomial pairs exist, polynomial pairs exhibiting (1) exist. The argument neither supplies such a starting pair nor preserves a proposed exact budget. It gives no upper bound independent of the starting cost on exact nonnegative rank.

## The single matrix

Use $`U=U_n`$ with the singles, unordered products and prime tags of the [encoding](../../../../TRANSFER.md#1-polynomial-dimension-and-arbitrary-lists), $`n\ge2`$, $`k=2^{\lfloor\log_2 n\rfloor}`$. Write $`L_P(w,z)=h_P(w)-w\cdot z`$ and $`G(w,x)=L_U(w,f(x))`$. For any eligible $v$ take **every** $`q\in Q^v`$ and every $`x\in S_v`$. Include the two columns $q$ on $Q$ and $f(x)+q$ on $R$. The latter inclusion uses the forward half of (1) of the brief. The reverse half ensures that mixtures give the whole winning face. At every eligible $w$ the two entries are

```math
 D(w;v,q)=L_Q(w,q),\qquad P(w;v,q,x)=D(w;v,q)+G(w,x).               \qquad (2)
```

Keep $`x\notin S_w`$ as well as $`x\in S_w`$. A winning word gives $P=D$, not necessarily zero. A single preimage per indexed point suffices across all rows, with independent choices allowed on repetitions. In a lift $`Fy\le g`$, $Ey=e$ with affine output, strong LP duality at $w$ gives nonnegative inequality multipliers $`u_w`$. Evaluated at any chosen preimage $y$, the support slack is $`u_w^\top(g-Fy)`$ since the equations and affine constant cancel. The optimum is attained because every output maximizer lifts. This works with unbounded fibers. Zero extending the two blocks gives one nonnegative factorization of width at most $a+b$, also for arbitrary extra feasible columns and all attained support rows. We bill each physical inequality once. There is no rank charge per list. We use (2) only where scalar equality is known.

**Ordinary padding first.** For $`t\gt0`$, $(Q+tR,(1+t)R)$ still satisfies the face identity, at cost at most $a+2b$. At $v$ write an arbitrary new optimizer as $q+t(u+p)$ with $`q,p\in Q^v`$ and $`u\in U^v`$. Its shift at $w$ becomes

```math
 L_Q(w,q)+tL_Q(w,p)+tL_U(w,u).                                      \qquad (3)
```

Choosing $u$ to average the entire list pays at least $`t\max_{S_v}G(w,x)/k`$. But with $Q=0$ and overlapping distinct lists, a common word used for $u$ keeps the shift zero. With a source-only word it can become arbitrarily large on the very same test. Thus (3) does not force (1) over all choices. The following argument works starting either at the original pair or after this change, which only adds $b$ to the stated account.

## What is true at larger ties

Let $E$ consist of prices having **at least** $k$ winning words. For any $`v\in E`$ and any $`x\in S_v`$ choose $k$ winners including $x$. A price zero on their used tag positions and $-1$ on all unused tag positions, zero elsewhere, exposes just them. Indeed any other word shares a bucket with a given member at fewer than $n$ of the first $`n^2+1`$ primes, by the bound on the product of distinct prime divisors of a nonzero difference smaller than $`2^n`$. A bucket unused by all members therefore exists for that outsider. Adding a positive multiple of the exposing price to $v$ gives exactly that sublist.

Let the multiplier tend to zero. By continuity $`h_R(v)=h_U(v)+h_Q(v)`$. By compactness or eventual stabilization of the finitely many faces there exists **some** $`q_x\in Q^v`$ with $`r_x=f(x)+q_x\in R^v`$. In particular

```math
 G(w,x)\le L_R(w,r_x)\quad(w\in E),\qquad
 R^v\subseteq R^w\ \Longrightarrow\ S_v\subseteq S_w
 \quad(v,w\in E).                                                     \qquad (4)
```

The inequality follows by dropping $`L_Q(w,q_x)`$. No equality of faces, common $`q_x`$ across all words, or new obligation at a limit was assumed.

## A single scale on whole cones

Use the face-ordering lemma of [sf-pin, Sections 1–2](https://github.com/amcnamara/research-complexity/blob/c196584f8e55e25da36f050f5be18122e70b62f2/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-pin/faces.md). Only its conclusion for $R$ is needed. There is an auxiliary polytope $H$, with a lift of width $`p\le b+2s(b)`$ for a sorting network of size $`s(b)=O(b\log(2b))`$, such that

```math
 H^v\cap H^w\ne\varnothing
 \ \Longrightarrow\ R^v\subseteq R^w\ \text{or}\ R^w\subseteq R^v.     \qquad (5)
```

For clarity, this part does not use a full Minkowski identity. Parametrize the lift's affine hull, discard constant rows and quotient lineality, which has zero output. In the resulting full-dimensional pointed system $`Ay\le g`$ replace the right side by $`g+\epsilon d-\epsilon^2 r`$ with $r$ in the permutahedron of $`1,\ldots,b`$ (use the surviving row count). Keep the old affine output. For any basis the slack of a row outside it is affine in these right sides with coefficient one on that row. Generic $d$ makes all first-order coefficients nonzero. For small fixed $`\epsilon\gt0`$, all signs are stable over the bounded permutahedron. Feasible bases stay feasible for every $r$ and were feasible at zero. Strict feasibility persists. The joint recession cone has zero change in $r$ and zero output. Hence the projection $H$ is a nonempty polytope.

A common maximizing output admits a single preimage with fixed $r$. In that fiber take a vertex of the common maximizing face. Both prices have nonnegative multipliers supported on its basis. Keeping the basis feasible for every other $r$ shows that this $r$ minimizes the dot product with each multiplier vector. One permutation in its convex decomposition minimizes both. Positive multipliers must precede zeros in increasing rank by the two-position exchange. The two positive supports are nested. At the old basis vertex each old optimal face is exactly the tight locus of the rows with positive multipliers. Projecting yields (5). The comparator charge uses [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). For polynomial preservation alone the convex hull of permutations is also the sum of the all-ones point and the segments $`[e_i,e_j]`$ for $`i\lt j`$, by sorting the score coordinates to compare supports. This gives a quadratic fallback without a sorting theorem.

**Relative bound.** Fix a vertex $z$ of $H$ winning at some $`v\in E`$ and a member $`x\in S_v`$. If $`w\in E`$ contains a winner $`y\notin S_v`$ and $`L_H(w,z)=0`$, (5) and (4) force $`S_v\subseteq S_w`$. Thus $G(w,x)=0$.

To get one quantitative bound take the common linearity cones of $`h_U,h_H`$ on $E$, keeping a specified winner $y$. These are a finite cover by closed polyhedral cones. For example impose that $k$ specified words including $y$ all maximize and one fixed vertex of $H$ maximizes. Take finite generating rays, including both signs for lineality. Let $C$ be one plus the sum of $`G(g,x)/L_H(g,z)`$ over all generators $g$, all words $x$ and all vertices $z$ with strictly positive denominator. On every generator of a cone keeping that outsider $y$, a zero denominator forces zero numerator by the preceding paragraph. Nonnegative combination on the cone and convex combination in $`H^v`$ give

```math
 G(w,x)\le C L_H(w,z)\quad
 (v,w\in E,\ x\in S_v,\ z\in H^v,\ S_w\not\subsetneq S_v).           \qquad (6)
```

Indeed if there is no outsider under this condition the lists are equal. The argument neither takes a minimum over open cones nor assumes a lower bound on the angle between prices.

Now $Q'=Q+MH$, $R'=R+MH$ for $`M\ge KC`$ cost at most $a+b+2p$ in all. Every optimizer of $Q'$ at $v$ decomposes as $`q_0+Mz`$ with each component maximizing there. Its loss is $`L_Q(w,q_0)+M L_H(w,z)`$. This proves (1) and the larger scope in (6), because an eligible source has the minimum cardinality in $E$. Face equality is preserved at every required price by addition of the entire face $`MH^w`$. Full sum equality is preserved if originally true. No restriction on later lift changes for these bodies is necessary.

**Boundary.** The exclusion of proper sublists matters. For the full sum at source $v=0$, all words and all negative points win. Take any eligible test $w$, choose a negative winner there and a word losing there. The target loss is positive and the shift zero, after *any* common addition. Likewise at an eligible source, if one independently inserts an off-source word with that source's optimal translation into the full sum, the same failure occurs at the source row. In the eligible-only problem this latter translated point is not even guaranteed to be present. The theorem covers all columns supplied by the winning faces, including their off-list **tests**. It does not extend to an unrestricted product of words and negative points.

## Numerical consequences

Use the changed pair in (2). Include negative columns too by giving them zero target contribution. Write $J=D+G$ for this whole table with $D$ repeated across words as needed. One has

```math
 0\le K G\le D\le J\le (1+1/K)D.                                    \qquad (7)
```

* The joint zero pattern equals that of $D$. Between distinct eligible lists **every** entry is strictly positive, including entries of shared words. At a fixed list a change of optimizer may still change the shift.
* Nonnegative row and column maps, including row scales and separate mixtures of point columns, preserve (7) on the transformed summands. Thus at even one cell of target loss at least one, a target-unit shift at most $B$ fails for $`K\gt B`$. This defeats all groupings of these columns with bounded shifts on misses, even if choices depend on the new pair. A bound solely on the exact hits is different. The normalized gap must come from $G$ for this argument. An unrelated pattern in $D$ is not excluded.
* For a signed combination with coefficients $`c_i`$ on entries, target value $`\sum_i c_iG_i\ge1`$ and shift $`\sum_i c_iD_i\le B`$, its negative terms must remove at least $K-B$ of shift. Indeed the positive terms alone have target value at least one. This is a mass bound, not an inequality count. Even a single subtraction can be arbitrarily large.
* For every finite subtable the self-scaled bound of [Fawzi and Parrilo, Definition 2 and Theorem 2](https://arxiv.org/pdf/1404.3240v1#page=6) satisfies

```math
 \tau_+(J)\le\tau_+(D)+\frac{2^n}{K+1}.                              \qquad (8)
```

To see this, any linear test bounded by one on all nonnegative rank-one products below $J$ is valid below $D$. For each word keep just its columns of $G$, zero everywhere else. This is a single product since the target loss does not depend on $q$ or $v$. Multiplying by $K+1$ still fits below $J$. Add the test bounds. Thus even after choosing signs in light of the scale the extra value can be arbitrarily small. The inequality passes to matching nonnegative images by the same argument, using the image of $D$. The negative block can itself be costly. There is no analogous rounding of fractional weights here to a small exact nonnegative rank.

**First gap.** An obstruction exceeding every polynomial in $n$ at arbitrarily large lengths could still come from the negative geometry itself, an exact product constraint invisible to (7)–(8), or a paid reoptimization. The sharp issue is whether a change of both bodies or a common subtraction preserving nonnegative factors can restore small shifts at low cost. Removing the particular extra summand in its product presentation is easy. No conclusion about the best such redesign, the minimum $W(n)$ or the full sum cost follows. The coordinate count $`D_n=O(n^5\log(n+1))`$ includes the $n$ companions per residue and is at least $n$. The overhead preserves polynomial order in either parameter. $M$ may depend on all real lift data. Neither the bit length of prices nor a uniform generation bound is being used.

## Sources and checks

The starting revision was `838e8edcaf69575fd5b0c04c9acc4dd84edf111e`. The earlier [positive padding](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) preserves old tightening witnesses. The [grouped review](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) uses bounded shifts at both specified levels. The face-ordering argument cited above separates two crossed exact winners with normalized losses on a full sum. Here individual witnesses at larger ties suffice to compare a whole source list with every test, even with arbitrarily small target losses. Compare also [the register approximation argument](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-energy/joined.md) for (8). Priority is open.

[Domination.lean](Domination.lean) checks the individual-witness transfer, the uniform finite-ray argument given (5) and the stated expansion, convex averaging, scaling and contradiction to a bounded shift. The perturbation, lift geometry, existence of the rays, cost and (8) are hand arguments. [replay.py](replay.py) tests canonical prices and both padding choices with exact integers, and a four-word order example using rational arithmetic. These are adverse examples, not simulations of arbitrary lifts.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-slack
python3 -B "$d/replay.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Domination.lean")
node graph/github_math.cjs "$d/domination.md"
```

**Finite scope.** The canonical replay uses the full-sum example $Q=0$, $R=U$ and first adds $`10^{30}U`$. As a separate illustration of the stronger padding, also add $`10^{30}`$ times the image of the hypersimplex of subsets of $k$ words. This image is the hull of the sums of $k$ distinct word vectors. Its unique optimizer at an eligible source is the sum on that list. Its loss on any eligible test is exactly the sum of target losses there, hence dominates their maximum. This illustration uses exponentially many word coordinates and does not verify the general lift cost. The runs for $n=2,3,4$ checked 144, 3,136 and 52,998,400 cells respectively, including 24, 336 and 5,270,720 zeros between different lists after ordinary padding alone. Among 10,368 four-word order tests, 480 had a proper sublist test with zero auxiliary loss and some positive target loss. Here the four words form a simplex by the indicator coordinates, so any order of word scores is available. Lean 4.19.0 returned only `propext`, `Classical.choice` and `Quot.sound` or fewer for all six printed declarations at trust zero with warnings fatal.

**Attribution at this scale.** [Eppstein, Goodrich and Hirschberg, WADS 2005, Lemma 1](https://ics.uci.edu/~goodrich/pubs/C-107.pdf#page=4) use residue tests with product of coprime prime powers at least the item count to the defective bound. Here the product is at least $`2^{n^2+1}`$, exceeding $`(2^n)^k`$. Only the indicator coordinates are needed for the perturbation in (4). [Maksimenko, 2013, English version 2014, abstract](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper) gives neighborliness through $`p+\lfloor p/2\rfloor`$ for the Boolean hull of degree $p$. To use this guarantee for $k$ of order $n$ on $n$ bits needs degree of order $n$, already exponentially many monomials. The fixed-neighborliness face comparison there does not provide a growing-list cancellation lower bound. Neither residue test counts nor the number of simplices charge the physical inequalities after cancellation.

Local lexical and semantic comparisons included shifted unique disjointness, nonnegative rank and row shifts, with a staleness warning on the historical shard. I checked the cited project arguments in the checkout and the primary statements above. The offline academic sample covers arXiv 316 with changes through 29 December 2026, S2AG CS of 10 November 2026, July Crossref links and selected updates. Title and two-way citation checks included arXiv cs/0505048, 1404.3240, the WADS and [journal](https://doi.org/10.1137/050631847) records, the [neighborliness DOI](https://doi.org/10.1007/s10958-014-2171-x), [Goemans](https://doi.org/10.1007/s10107-014-0757-1), [Fawzi–Parrilo](https://doi.org/10.1007/s10107-015-0937-7) and [Braun–Pokutta](https://doi.org/10.1007/s00453-016-0132-0). The neighborliness DOI had no direct S2AG match in the citation lookup despite two title records. Several reference lists were empty. I did not reconcile all editions or audit the external proofs.
