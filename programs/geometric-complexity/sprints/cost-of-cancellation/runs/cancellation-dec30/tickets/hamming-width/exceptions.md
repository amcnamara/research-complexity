# How many payments must depart from constant cuts?

**Author bound.** Use [(6)](completion.md) with $`m=\min(t,p,q)`$ and actual width $r$. A directed cut means a product whose entries are exactly $`\lambda c(A)(1-c(B))`$ with $`\lambda\gt0`$ and $c$ a Boolean function. Constant magnitudes on the two nonzero sides are required, but the function may mix arbitrarily many input bits. Count a zero product as a trivial cut. Let $b$ be the number of other slots. This count is unchanged by reciprocal rescalings. Then

```math
 \boxed{\qquad r(m+b)\ge c_0 m^4\qquad}                              \qquad (14)
```

for an absolute $`c_0\gt0`$. Thus a bounded number, or even $O(m)$, of exceptions costs cubic width in balanced sizes. At $`r=O(m^2\log m)`$ one needs $`b=\Omega(m^2/\log m)`$. This holds for *every* representation and every positive perturbation through the first-moment conversion in the [Hamming report (3)](../../reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`. In the perturbation case classify the products of the **averaged factors**. No price scale occurs in (14).

There is a stronger rank statement. Discard coordinates with identically zero signed row or identically zero signed column **only for the purpose of recording the masks**, retaining the full distance equality. Let $a$ count the non-cut slots still used for the maps. On the subcube varying the first $m$ by $m$ square and fixing remaining bits at zero, let $P$ project orthogonally off the span of the constant and the individual square bits. Put

```math
 H=\sum_{\ell\ \mathrm{not\ a\ cut}} f_\ell g_\ell^\top,\qquad
 h_0=\mathrm{rank}(PHP)
```

with all functions restricted to the subcube. One may replace $b$ in (14) by $`a+h_0`$, at the cost of an absolute constant. In particular, if all map slots are directed cuts as in [the parity redesign](mixing.md), the lower bound applies to the **ordinary rank** of the projected residual, regardless of how finely it is split.

## Why intervals suggest this test

If a nonzero product is additive on every Hamming interval, it is a directed **single-bit** cut. In fact some oriented edge has positive payment, by summing along a shortest path between a positive pair. Every antipodal pair oriented the same way on that bit has a shortest path through the edge. Nonnegativity forces positive row and column factors on the two whole half cubes, respectively. Diagonal zeros exclude any other support. Along any shortest path crossing that bit only its crossing can pay. Comparing paths for an antipodal pair through arbitrary crossings proves equality of their values.

Thus if all products were individually subadditive on intervals, exact equality of their sum would make every product additive. On a directed single flip the matrix has rank $q$, so this would cost at least $2tpq$ slots, exactly met by the elementary construction in the report. In fact allowing arbitrary mixed directed cuts without exceptions does not help, since each satisfies the triangle inequality. The issue is how much the exceptions can repair. Counting the total mass of skipped intermediates misses even the case of no such intermediates in [the complete redesign](completion.md).

## What exact distance buys

Use $`N_0=m^2`$ free bits. Let $C$ be the matrix with one row per free tuple and one Boolean mask column per retained signed slot. For a directed cut take its defining bit. Otherwise choose any admissible completion in (7), for instance the row-support indicator. Write $`C_g`$ for the cut columns, and include also the unused cut columns in a matrix $`C_{\rm all}`$. From the **exact** distance equality,

```math
 P H P=(P C_{\rm all})\,\mathop{\mathrm{diag}}\nolimits(\lambda)
                 (P C_{\rm all})^\top .                              \qquad (15)
```

Indeed $P d P=0$ because distance is affine on either side. The projected column of each complementary bit is the negative of the projected bit. Zero products can use a zero mask and positive weight. All weights are positive, however small. Consequently

```math
 h:=\mathrm{rank}(PC)\le \mathrm{rank}(P C_g)+a\le h_0+a\le 2b .
```

This is the only step depending on the distance equality. We next lower bound $h$ using the maps on the very same slots.

For any two free tuples the squared Euclidean distance between their mask rows obeys

```math
 \|C(A)-C(B)\|^2\ge 2q\,\mathrm{rank}_{\mathbb R}(A-B).              \qquad (16)
```

Only the directed difference contributes to the matrix product, each slot with rank at most one. Use both directions. This is the report's (4). Compare also [the binary code bound](../hamming-prior/codes.md) at `e157a104fca99942e00679674c26812bef128fe3`. We need a lower bound on the part left after removing *all affine input dependence*, so a packing of the full code by itself will not suffice.

## Many nearby, rank-separated tuples

In the mask output space let $Q$ be orthogonal projection onto the row space of $PC$. Write a mask row as $L(A)+Z(A)$ using projections $I-Q$ and $Q$ respectively. Then $P C(I-Q)=0$, so

```math
 L(A)=u_0+\sum_{j=1}^{N_0} (-1)^{A_j}u_j,\qquad
 \sum_j\|u_j\|^2\le r/4 .
```

The inequality follows by orthogonality of the input signs and contraction of variance. Each Boolean mask has variance at most $1/4$ under the uniform law.

Take $`\beta=2^{-16}`$. It suffices to treat $`r\le\beta m^3/8`$ since otherwise $rm$ already suffices. We have $`r\ge N_0`$, so in this range $m$ is large. Set

```math
 l=\left\lfloor\beta N_0^2/r\right\rfloor,\qquad
 M=N_0/l,\qquad J=\lfloor m/128\rfloor .
```

Thus $`l\ge4m`$ and $`M\ge2^{16}`$. Flip a uniform $l$-set of entries of a uniform $A$ to form $B$. The expected squared change of $L$ is $`(4l/N_0)\sum_j\|u_j\|^2\le\beta N_0`$. Fix a center $A$ at which at least three quarters of the flip sets have squared change at most $`4\beta N_0`$.

We also require that no union of at most $J$ rows and $J$ columns contains more than half the flipped positions. Any such region has at most $`N_0/64`$ positions. In sampling without replacement, a specified collection of $`\lceil l/2\rceil`$ draws lies there with probability at most $`64^{-\lceil l/2\rceil}`$. The union bound over draw indices and regions is at most $`4^m 2^l 64^{-l/2}=4^{m-l}\lt1/4`$. Hence at least half the $`\binom{N_0}{l}`$ neighbors meet both tests.

Fix one such neighbor $B$. To count other retained neighbors $B'$ with $`\mathrm{rank}(B'-B)\le J`$, specify pivot rows and columns for a nonsingular minor of size equal to this rank. The entries in these whole rows and columns determine the difference matrix. Indeed the pivot columns span the column space, and the pivot rows determine each coefficient vector by the minor. Rank zero needs no entries. For the specified rows and columns, it suffices to record the flips of $B'$ from the fixed center on their union. There are at most $l/2$ such flips. The number of close neighbors including $B$ is therefore at most

```math
 4^m\sum_{j\le l/2}\binom{N_0}{j}\le 4^m(2\mathrm e M)^{l/2}.
```

The last estimate follows by weighting the binomial expansion by $`(1/(2M))^j`$. Greedily taking a neighbor and removing all these close ones gives a family of pairwise rank differences above $J$ of cardinality at least

```math
 \frac{M^l}{2\cdot4^m(2\mathrm e M)^{l/2}}\ \ge\ M^{l/4},
```

using $`\binom{N_0}{l}\ge M^l`$, $`l\ge4m`$ and $`M\ge2^{16}`$.

## Packing only the nonlinear part

For two members of the family, the squared difference of $L$ is at most $`16\beta N_0`$ by the center test. By (16) their squared mask distance is at least $`N_0/64`$. The two projections are orthogonal, so the squared difference of $Z$ is at least $`N_0/128`$. Yet all $Z$ lie in an $h$-dimensional ball of radius $`\sqrt r`$. Disjoint open balls of half the separation around them lie in the ball enlarged by that radius. Comparing volumes gives

```math
 M^{l/4}\le\left(1+2\sqrt{128 r/N_0}\right)^h\le M^h
```

since $`r/N_0\le\beta M`$. Thus $`h\ge l/4\ge\beta N_0^2/(8r)`$. Together with (15) this proves (14), for example with $`c_0=\beta/16`$.

The projection estimate forces nonlinear dimension of the *vector* of masks, even if every single mask changes on most edges. Conversely the count of exceptional slots is allowed to be comparable to the full width. The argument gives no bound on that fraction under arbitrary redesign. In particular the conditional cubic case is consistent with the known subcubic upper bound.
