# One midpoint can require many negative correction entries

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** The [two-pattern bound](triples.md) counts factors when a negative vertex wins on complementary midpoints. The following test measures **which factors actually have to change**. It applies on those midpoints themselves. It needs no intermediate rows of their convex hull.

* For $r$ pairs of labels as in [the triple test](triples.md#four-columns-per-triple), assume a common negative winner at the complementary midpoints, width $`O(r^3)`$ and an average of $`O(r^2)`$ active pure coefficients. A positive fraction of the midpoints require $`\Omega(r^3)`$ **newly positive coefficients** which were zero at both endpoints. The signed normalized correction is strictly negative there. On a subset of $`\Omega(r^2)`$ of those indices the actual correction differences project onto the entire coordinate space. No nonzero kernel vector can be supported inside that set.
* With the same assumptions per block in aggregate, the [packed example](triples.md#local-means-held-fixed-in-every-block) at width $`O_c(D\log D)`$ and $`O_c(D)`$ active indices in the average of the **pure** coefficients requires $`\Omega_c(D\log D)`$ newly positive entries and $`\Omega_c(D)`$ independent directions. Here the common winner is needed only on the chosen midpoint list.
* The correction ranks in both statements are attained in order. Even a linear bound on the number of directions relative to the ambient dimension can coexist with a much larger number of changes at a single row. No common negative winner or sparse pure representation is imposed in the [full model](../../../../MODEL.md). The unrestricted [crossed bound](cross.md) works on a hull with changing optimizers and separately permits dense pure coefficients.

## A quantitative version

Take $M$ independent blocks of $d$ positions, $`d\to\infty`$, with the [four literal columns per triple](triples.md#four-columns-per-triple) at one common negative optimum. Scale columns by the reciprocal of their positive block loss. Thus there are $`N=M\binom d3`$ triples. At each of the $`2^{Md}`$ sign strings $z$, one of four columns per triple has value one, all others zero. Denote this row by $`R_z`$ and the scaled column matrix by $`F_*`$. These are selected columns of the fixed dictionary after scaling or fixed interpolation. The unscaled dictionary $F$ still contains every word and negative vertex.

Fix any pure coefficients. For the corresponding midpoint distribution on masks let $`p_z`$ be the average of its **pure** coefficients. At positive subtraction choose any actual feasible correction $`v_z`$. Write

```math
          d_z=\Delta_z v_z,\qquad c_z=p_z-d_z\ge0,\qquad
          c_z^\top F_*=R_z .
```

At zero subtraction choose $`d_z=0`$. This tests only the changes forced at positive subtraction. Let $H$ span the differences of the selected normalized corrections at positive subtraction. It lies in $`\ker F^\top`$. There is no representative rule even on identical prices. Count an index as **new** at $z$ if $`p_{z,i}=0`$ and $`c_{z,i}\gt0`$. Only indices touching at least one triple column need be counted below. Let $s$ be the expected number of such column-touching indices with $`p_{z,i}\gt0`$, over uniform strings. This definition of $s$ concerns the pure average, independently of the choice of correction.

Fix $`C\ge1`$. For some $`\delta_C\gt0`$, if $`b\le CMd^3`$ and $`s\le\delta_C Md^3`$, a fraction bounded below in terms of $C$ of the strings have the following properties together.

1. At least $`\Omega_C(Md^3)`$ indices are new, making actual positive payments.
2. Among those new indices is a set $Z$ of size

```math
                         \Omega_C\left(\frac{(Md^2)^2}{Md^2+s}\right).   \qquad (1)
```

The projection of $H$ onto $Z$ is surjective and the rows of $`F_*`$ on $Z$ are linearly independent. The latter precludes any supported motion in $`\ker F^\top`$. In particular at these strings the subtraction is positive and $`v_{z,i}=-c_{z,i}/\Delta_z\lt0`$ on every new index. The rank is measured over the collection of actual corrections. A single vector by itself has only one direction.

## Retain the frequently new factors

Let $`m_i`$ be the number of triple columns touched by index $i$, counting literal patterns. A row using that index must be positive at all those columns. If there is any such row, there is at most one pattern per touched triple. Write $v$ for the number of positions they involve. The [component argument](triples.md#four-columns-per-triple) gives

```math
        \Pr(c_{z,i}\gt0)\le 2^{-2v/3},\qquad m_i\le v^3.
```

Indeed each component fixes every sign after its first, and there are at most $`v/3`$ components. As $`N\ge Md^3/24`$ for $`d\ge4`$, choose a constant $L$ large enough that

```math
   \sum_{i:m_i\gt L}m_i\Pr(c_{z,i}\gt0)
     \le b\sup_{v\gt L^{1/3}}v^3 2^{-2v/3}\le 2^{-13}N.
```

Choose a fixed $`0\lt p\lt1`$ so small that $`bLp\le2^{-13}N`$. Keep in $J$ the indices with $`1\le m_i\le L`$ and probability at least $p$ of being new. Put

```math
     A_z=-\sum_{i\in J}d_{z,i}F_{*,i},\qquad
     R_z=A_z+U_z+E_z .                                                   \qquad (2)
```

Here $`F_{*,i}`$ denotes row $i$ of the column matrix. Use the following exact split.

* In $`U_z`$ put the pure payments $`p_{z,i} F_{*,i}`$ on $J$. Also put the actual payments on other indices of size $`1\le m_i\le L`$ with $`p_{z,i}\gt0`$. Hence $`\mathbb E|\mathrm{supp}\,U_z|\le Ls`$. These entries may be arbitrarily large.
* In $`E_z`$ put the actual payments on indices with $`m_i\gt L`$ and those on new indices of size at most $L$ outside $J$. Thus $`0\le E_z\le R_z`$ and $`\mathbb E|\mathrm{supp}\,E_z|\le2^{-12}N`$. The latter estimate uses both bounds in the preceding paragraph.

The sign in (2) is essential. Removing a pure payment of arbitrary magnitude creates a sparse error in the proof. The only discarded **actual** payments outside that sparse part are bounded by one. The factorization remains exact.

## A dimension estimate from pair signs

Use $`m=\lfloor d/2\rfloor`$. Let $t$ be the largest power of two at most

```math
                    \min\left(\frac d4,\frac{N}{4096Ls}\right),
```

ignoring the second bound when $`s=0`$. Choose $`\delta_C`$ small enough that the minimum is at least one. Write $`n_0=Mmt`$. This has the order in (1), with constants depending on $C$.

In each block randomly permute the positions. Keep two disjoint lists of lengths $m$ and $t$ and one additional position. For each pair across the lists, use the extra position as the third one. Take the signed sum of the four columns of this triple, weighting a pattern by the product of its two literals on the chosen pair in sign notation. Denote this fixed linear projection after the draw by $P$. Each coordinate of $`P R_z`$ is exactly the product of those two signs. Each sampled triple is uniform in its block. The samples need not be independent.

Read the rows as $M$ matrices of size $`m\times t`$. With $`z`$ uniform given the lists, (2) gives

```math
 \mathbb E|\mathrm{supp}\,P U_z|\le n_0 Ls/N,\qquad
 \mathbb E\|P E_z\|_2^2\le 2^{-12} n_0 .                                \qquad (3)
```

Indeed an error on any one of four columns can spoil that coordinate. In the second estimate only one column of four can be nonzero and it is bounded by one. Summing over equal-sized blocks gives the global averages even if their error rates differ.

### Use several rows at once

Choose a $`t\times t`$ sign matrix $Y$ with $`YY^\top=tI`$. Starting with the one-entry matrix, doubling by block rows $`(Y,Y)`$ and $`(Y,-Y)`$ suffices. Flip its columns by independent uniform signs, independently per block. The resulting matrix, denoted $`Y_e`$, still has orthogonal rows.

Take $t$ test strings $`z^l`$ for $`1\le l\le t`$. On the second list in block $e$ use row $l$ of $`Y_e`$. On the first use column $l$ of an independent uniform sign matrix $`X_e`$ of size $`m\times t`$. Give every remaining position independent uniform signs. Each string separately is uniform given the lists. Take further independent uniform signs $`\epsilon_l`$, and form

```math
               \frac1{\sqrt t}\sum_{l=1}^t\epsilon_l\,P R_{z^l}.
```

This is a linear combination of **table entries for the proof**. All rows tested are the original probability mixtures. In block $e$ this combination is $`X_e\,\mathrm{diag}(\epsilon)Y_e/\sqrt t`$. Right multiplication in each block by $`Y_e^\top/\sqrt t`$ is an orthogonal change of coordinates $O$ returning the sign string $`(X_e\,\mathrm{diag}(\epsilon))_e`$ of length $`n_0`$.

Let $W$ be the span of all $`P A_z`$ for these lists. Before the orthogonal change the combined $A$ term lies in $W$. The combined $U$ term is supported on the union of at most $t$ error sets in (3), of expected total size at most $`n_0/4096`$. For the combined $E$ term, averaging first over $`\epsilon`$ makes the mixed terms vanish. Its expected squared norm is at most $`n_0/4096`$ by (3), regardless of dependence among the test strings.

With probability at least $`31/32`$, both the support size and squared norm are at most $`n_0/64`$ by Markov's inequality. Fix all choices other than the $`X_e`$ to retain at least this fraction of successes. The resulting sign strings range bijectively over the cube. For each success there is a coordinate set $T$ of size at most $`n_0/64`$ such that the sign string has squared distance at most $`n_0/64`$ from

```math
                       O(W+\mathbb R^T).                                \qquad (4)
```

The subspace $`\mathbb R^T`$ consists of vectors supported on $T$ **before** the rotation. This accommodates unbounded pure payments.

### Count the signs of the subspaces

For a linear subspace of dimension $a$ in $`\mathbb R^{n_0}`$, the family of coordinate signs, assigning zero to the positive side, shatters at most $a$ positions. Any dependence of the corresponding coordinate functionals excludes one sign pattern. Orient it to have a negative coefficient, then ask for the signs of the coefficients themselves. Every product is nonnegative and one is positive, contradicting the dependence. By the [binomial count](triples.md#what-survives-arbitrary-redesign), the number of sign patterns is at most $`R(a)=\sum_{j\le a}\binom{n_0}j`$. Each wrong sign costs at least one in squared distance.

If $`\dim W\le n_0/64`$, (4) accounts for at most

```math
                     R(n_0/64)^2 R(n_0/32) \le 2^{15 n_0/32}
```

strings, choosing $T$, the wrong signs and the subspace signs. This uses $`R(\alpha n_0)\le(\mathrm e/\alpha)^{\alpha n_0}`$ for the two fractions. This contradicts the retained fraction of the cube. We have proved $`\dim W\gt n_0/64`$.

## Return to physical indices on one row

Consider the linear map taking a correction to its restriction on $J$, then multiplying by those rows of $`F_*`$ and applying $P$. On $H$ its rank is at least $`\dim W-1`$. Indeed each $`d_z`$ lies in the linear span of the selected $`v_z`$, which adds at most one dimension to $H$. Take a nonzero minor of the composite of that rank. Expanding by Cauchy–Binet gives a subset $`I\subseteq J`$ of this size whose coordinate functionals on $H$ are independent and whose projected factor rows are independent. The unprojected rows are therefore independent too.

The expected number of new indices in $I$ is at least $`p|I|`$. With probability at least $`p/2`$ there are at least $`p|I|/2`$ such indices. Retain just these for $Z$. Both independence statements persist. This proves (1) using actual **negative** corrections at that same midpoint.

For the simultaneous count choose a second constant $`L'\ge L`$ so large that the expected number of triple entries covered by indices with $`m_i\gt L'`$ is at most $`pN/64`$. Decrease $`\delta_C`$ further so $`L's\le pN/64`$. At any row the remaining indices that were already positive in the pure average can cover at most $`L'`$ entries each. By Markov, except on a fraction at most $`p/16`$ of rows, at least half of the $N$ positive entries need new indices of size at most $`L'`$. This requires $`N/(2L')`$ new indices. The two events occur together with positive probability bounded below in terms of $C$.

## Sharpness at quadratic pure activity

Use the [two-pattern dictionary](triples.md#a-local-payment-for-two-patterns) with the following choices. In the direct case $`M=1`$, $`d=r`$ test positions and the dictionary uses the original $`k=3r`$ mask bits. In the packed case take $`M=N_{\rm grid}^2`$ ordinary blocks, $`d=\lceil c\log_2 n\rceil`$, and freeze the extra block. Use the common optimum on the list from that note. Pure coefficients use just the majority polynomial, the segment and count deficits, and auxiliary target rows where needed. Hence $`s=O(Md^2)`$. In the packed case this counts the union of the supports after averaging, including $`O(D)`$ auxiliary indices, $`O(\sum_e d_e)`$ local lift indices and at most $`O(\sum_e d_e^2)`$ majority indices. The frozen extra block fits this bound. There is genuine subtraction at every tested midpoint, since the relevant bit segments have opposite pure preferences with positive mass.

At each midpoint average the paired payment rules for the two orders of the patterns in a block. Every row entry arising from a paired indicator now depends on at most three signs of that block and is invariant under their simultaneous reversal. Such functions are linear combinations of one and the pair products. For example summing opposite three-sign indicators gives

```math
                \frac{1+xy+xz+yz}{4}
```

after absorbing the literal signs into $`x,y,z`$. Fewer signs only remove terms. In the direct layout a position and its companion are opposite signs, so this remains true with repeated or fixed inputs. Lift coefficients at the midpoint are constant, as all the local means are fixed. The pure averages depend on at most two positions per polynomial term. In the packed case complementary arrays together also use both balancing choices per address, and the anchor contribution is fixed. Hence the unnormalized corrections lie in a span of dimension at most $`1+M\binom d2`$. Normalizing each row cannot increase this linear span, and all normalized corrections pair to one on any column. Their affine dimension is at most $`M\binom d2`$.

In fact for $`d\ge5`$ equality holds already on the new indices at any one midpoint. On a chosen triple word in a block the fixed hit count there is zero, and the predicted total at the common optimum is three. In [equation (4)](triples.md#why-three-positions-suffice-even-at-a-wrong-count) the entire paired payment there comes from triple terms. Choose one paired indicator for each triple matching the fixed midpoint's three signs, taking the corresponding literal column. These indicators are unused on pure rows. Across midpoint rows their symmetrized coefficients are fixed positive multiples of the displayed expression, with literals adjusted to the chosen signs. Their linear span as functions has dimension at least $`M\binom d2`$ by looking at pair coefficients alone. Indeed if numbers on pairs sum to zero on each triple, subtract the equations for $`\{a,i,j\}`$ and $`\{b,i,j\}`$. The differences $`w_{ai}-w_{bi}`$ for indices outside $`a,b`$ sum to zero two at a time, so all vanish since there are at least three. All pair numbers then agree and are zero. The distinct pair products are independent by averaging against uniform signs. Choose this many triple functions with independent pair coefficients. No nonzero combination of these functions is constant. The subtraction is constant on these midpoints. Indeed the global segment supports have constant pure average by fixed cardinality, and each local segment and count lift has constant pure support average by complementary bits and fixed block masses. Thus taking differences loses none of these independent directions.

The matching upper bound concerns the specified midpoint list. Charges based on another optimizer, another choice of pure coefficients, or the whole convex hull need their own comparison.

## Evidence and scope

* The [earlier crossed proof](cross.md) uses open cells with changing negative optimizers. This proof uses a single common optimum and the literal triple rows of [the two-pattern control](triples.md) at `9d84989ccc4c1601f8964398bae3daea0d3bc1ea`. Low pure activity allows the unbounded term in (2) to be charged to a small coordinate space. The tradeoff is inconclusive for dense pure payments at the cubic scale.
* The sign count uses the classical Sauer–Shelah bound, also stated in [VC-saturated set systems, Theorem 1](https://arxiv.org/pdf/2005.12545#page=1). The proof here uses the elementary induction in the preceding note. I compared the program semantic index for sign patterns, subspaces and shattering, academic titles and the linked primary preprint. I sampled references and citations for `10.1016/0097-3165(72)90019-2`, `arxiv:2005.12545` and `10.1016/j.ejc.2022.103528`. The [snapshot limits](corrections.md#evidence-and-comparisons) apply, including missing reference records under the original DOI. I did not collate the journal editions. Priority and independent review are open.
* [Midpoints.lean](Midpoints.lean) checks the square budget for an arbitrary orthogonal array, the coordinate identity, the wrong-sign count, the dependence obstruction, the split with omitted terms and the three-sign identity. Six declarations passed Lean 4.19.0 at trust zero with warnings as errors and only `propext`, `Classical.choice` and `Quot.sound`. Concentration, projections, the support argument, minor selection and sharpness remain hand proofs.
* [midpoints.py](midpoints.py) verifies 5,832 splits with pure entries up to $`10^{30}`$, the orthogonal identities and second moments through order eight and 175,136 literal entries. Integer elimination on one active set per layout gives ranks 10, 15, 21 and 28 at five through eight positions, and 20 for two blocks of five. These tests cover the local identities and active indicator ranks, with no inference from small sizes to general growth. Run `python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/midpoints.py` and substitute `Midpoints.lean` in the [Lean replay](corrections.md#evidence-and-comparisons).
