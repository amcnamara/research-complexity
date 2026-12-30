# Many simultaneous price witnesses after the same exposures

This is the geometric input to [the endpoint defect test](protection.md). Fix $`D_n=n+\binom n2`$. For $r\ge1$ the library consists of all vectors with zero singles, supported on products between two disjoint sets of positions of size at most $2r$ each, and given there by the outer product of two vectors with entries in $`\{-1,0,1\}`$. Include both signs. Call these vectors masks. Their number is at most $`(2n+1)^{4r}`$ by padding two ordered signed lists with zeros.

Consider the exact restrictions in [the statement](protection.md) with $`m\ge n-k`$. Pull every face score back along all preceding affine maps. Surviving generators maximize those scores successively in order. This follows by taking the maximizing generators in a finite hull and commuting affine images with convex hulls. Choose one surviving source word for each terminal generator. Every such generator is extreme by its singles. The chosen set $S$ has density $`2^{m-n}\ge\rho=2^{-k}`$ in the binary cube. The composite linear part $A$ has rank $`D_m`$ because the target affinely spans by the zero, one and two-bit words.

When four chosen words form a rectangle in a row and column block with all other positions fixed, take their correlation vectors with alternating signs. The singles, within-block pairs and terms involving fixed positions cancel. The cross terms are

```math
(x-x')(y-y')^\top .
```

If both Hamming differences have size at most $2r$, this is a mask. Every pulled score annihilates it since the four words tie at each step. Its image under $A$ is an alternating sum of four terminal binary correlations, so no coefficient bound on the intervening maps is needed for its **readings** against the terminal rows. This use of rectangles follows [FACE](../vary-selector/windows.md#a-small-library-of-directions) at 3f4cf0acfbd04c10782285618089db6f81e4c054. The task here needs many witness directions with short support at once.

## One split

For any disjoint row and column blocks of sizes $a,b$, fix the other positions so that the slice of $S$ has density at least $\rho$. This is possible by averaging over those positions. Put

```math
H=r\lceil (4/\rho^2)^{1/r}\rceil.
```

The Hamming ball of radius $r$ on $H$ coordinates has size $`B_0\ge4/\rho^2`$. Just select one position from each of $r$ equal groups. A pair of elements of the ball differs in at most $2r$ places.

Call a pair of distinct rows good if they differ in at most $2r$ bits and their common columns occupy at least $`\rho^2/2`$ of the column cube. The span of differences of good row pairs has codimension **less than** $H$ in $`\mathbb R^a`$. Suppose otherwise and choose $H$ coordinate axes independent in the quotient by that span. Fix the other row bits and a ball center on those axes so the table restricted to that ball still has density at least $\rho$. Uniform choices give the original density in expectation by regularity of the ball. If column $j$ has $`d_j`$ marks in the ball, their mean $\mu$ is at least $`B_0\rho\ge2`$. By the second moment inequality,

```math
2^{-b}\sum_j d_j(d_j-1)\ \ge\ \mu(\mu-1)\ \ge\ B_0^2\rho^2/2 .
```

There are fewer than $`B_0^2`$ ordered pairs of distinct ball rows. Some pair therefore shares the required fraction of columns. Its nonzero difference is in the span and supported on those independent axes, impossible.

For each good pair its common column set has density at least $`\rho^2/2`$. Its differences of weight at most $2r$ likewise span a subspace of codimension less than $H$ in $`\mathbb R^b`$. Otherwise choose $H$ column axes independent modulo that span and average a ball over them and all fixed complementary assignments. The expected number of common columns in the ball is at least $`B_0\rho^2/2\ge2`$. Two of them contradict independence. Both codimension statements are automatic in blocks of size less than $H$.

Choose independent good row differences and, separately for each, independent short common column differences. The resulting outer products are independent. A dual functional to any chosen row difference isolates the corresponding column list. Thus the witnessed span within the $ab$ cross coordinates has dimension at least

```math
\max(0,a-H+1)\max(0,b-H+1),
```

and its codimension there is at most $H(a+b)$. The construction uses only masks chosen in advance. No point selection rule is required to find a rectangle in applications of the inequality.

## All pairs

Recursively split the $n$ source labels into halves of sizes differing by at most one until singletons. Apply the preceding argument separately to each split. The choice of fixed outside bits may vary by split, since all differences are supported within its cross coordinates. The sets of cross pairs are disjoint and cover all source pairs. At each level the block sizes sum to at most $n$. Hence the total codimension in source coordinates of the witnessed span $V$ is at most

```math
n+nH\lceil\log_2 n\rceil .
```

The first $n$ pays for every single. This codimension bound also holds for $W=AV$ in terminal coordinates because $A$ is onto. The price masks need not stay independent after mapping. This estimate is a device for counting possible common low-defect rows. It uses no assumption on their distribution or on the exposing fan.

## Localized selector

If the final map just selects terminal coordinates, take any $2H+2$ of those labels and split them into equal blocks. Fix the rest of the **source** positions by the same averaging argument, including any deleted labels. The one-split bound supplies at least four independent masks supported entirely on those pairs. They are carried unchanged by the selector. In particular two independent readings are available within any allegedly shattered set of that size. This is the second use in [the row price bound](protection.md#from-readings-to-the-row-count).

## Limits, precedents and checks

The density hypothesis on the source follows only from the number of different terminal vertices. The transfer of real rank uses their full affine span. With the mixed family, one can first place the addition by the linear part of the inverse in [the mixed path transfer](../face-transfer/paths.md) at 7cecdb211e36eaa20dd5b92ace30cbc71a817810. Every normal exposing that prescribed face annihilates this linear part, because ties hold on a full affinely spanning correlation image. The coordinate selector then restores the original addition. This costs $`O(n^2)`$ copies or signed entries with $`O(\log(2n))`$-bit indices on the clique path, using intermediate outputs before copying. The mixed transfer is conditional on that specified first face. Later maps are arbitrary as in the statement.

The [supervisor row comparison](../../reports/2026-12-30-015116-rows.md) at 852994d9c6557baa4041336cc4929bfba6617723 and [RED's plane test](../aligned-addition/planes.md) at 52440b3f7756e1ac2bcaa0e2320109752d47e68a concern simultaneous spans. The new use here is the subset of terminal **scores** on which a single point can have small error. The rectangle pattern is shared with FACE. The additional estimate uses averaging on a Hamming ball of independent coordinate axes in a quotient.

Run `python3 -B sparsetest.py` and `python3 -B chord.py` here. The first checks all 255 nonempty two-by-one-bit tables, five seeded four-by-four-bit samples giving ranks 16, 16, 16, 16 and 4, and 1056 independent price pairs for the simple determinant comparison. It also includes the [opposing register](escape.md). The second tests 2720 ordered matrices including 1360 negative determinants and 21760 strict triples on the rescaled integer chord. [Chord.lean](Chord.lean) verifies the two readings, pivot lower bound, ratio numerator, robust curvature contradiction and scalar collision inequality given the second moment premise. Use the [Lean command](controls.md#checks-and-provenance) with `Chord.lean`. All five `#print axioms` lists contain only `propext`, `Classical.choice` and `Quot.sound`. The quotient argument, induction on restrictions, circuit count and terminal distributions are human proofs.
