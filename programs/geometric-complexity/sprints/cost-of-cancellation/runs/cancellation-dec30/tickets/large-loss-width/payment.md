# Charging removal on every core face

Let $`N(P)`$ count all nonempty faces, including $P$. In the [original model](walls.md) give the correction in [the terminal test](balls.md) at most $M\ge1$ affine pieces on each line. This includes deleting the whole exposed addition if its support has at most $M$ pieces per line. Suppose a fixed $Z$ with a lift of $b$ inequalities resists all such corrections at and above $m$ retained bits.

* For universal positive width or the angular obstruction put $k=n-m$.
* For the two-prefix-row obstruction take any $k$ satisfying [walls (2)](walls.md).

For $`k\ge2`$ put $`d=\binom{k+1}2`$, $`\varphi=(1+\sqrt5)/2`$. Then

```math
 (M+1)N(C_k)\le
 \min\left\{2^b,\ 2\varphi^{b+1}\sum_{i=0}^{\min(d,b)}\binom bi\right\}.     \qquad (1)
```

Only complete deletion on a suitable image is needed for this necessary condition. No circuit or depth condition is assumed. This uses the **line** budget for an allowed correction. If correction cost is specified exclusively by lift inequalities or by physical maxima, a small number of line pieces need not guarantee an affordable correction in that different model.

## Why the two costs add

For width or angle, project onto the first $k$ bits, keeping $m$ spare. The result $K$ has a positive multiple of $`C_k`$ as a summand by [the padded edge argument](walls.md). Write $Z_0=Z$. For two rows, run the successive fresh-core test in [walls](walls.md). At some stage the projected negative face $K$ has a positive multiple of $`C_k`$ as a summand, or the two-row obstruction would already fail without removal. Let $Z_0$ be the current negative face just before this projection. In either case $K$ is an image of $Z_0$, and $Z_0$ has a lift with the original $b$ inequalities. At least $m$ target bits are still completely free outside the core being tested.

Each vertex $v$ of $K$ is exposed by a core price. Its inverse image in $Z_0$ is the whole negative face at that price. Projecting to the reserved $m$ bits sends the target face onto $`C_m`$, since any maximizing core word and any earlier choices extend with every assignment on these bits. If the negative face projected to at most $M$ vertices, its support would be a maximum of at most $M$ affine forms on any line. Set the extra summand to a point and remove the entire projected addition. The residual point fails all three tests. Therefore **every vertex fiber** has more than $M$ vertices, already after the terminal projection. This is also true in any bounded lift mapping onto $Z_0$ and then $K$, by surjectivity on each such fiber.

Here is the counting step. Let $`T:U\to K`$ be an affine surjection of polytopes such that every vertex fiber has at least $h$ vertices. At least $`h\,N(K)`$ faces of $U$ have dimension at most $`\dim K`$.

Fix a face $F$ of $K$, one vertex $v$ in it and $`y\in\mathrm{relint}(F)`$. If $F$ is a point, take $x=v$. Otherwise take $`x=(1-t)v+ty`$ for sufficiently small $t\gt0$. The fiber over $x$ still has at least $h$ vertices. Indeed expose $h$ distinct vertices of the fiber at $v$ by respective linear forms and take disjoint neighborhoods of those vertices in $U$. Every optimizer of a given form in the fiber at $x$ is eventually in its corresponding neighborhood. Otherwise compactness gives an optimizer subsequence limiting outside that neighborhood in the fiber at $v$. Its value is at least the exposed value there, by comparison with the convex combination of the chosen vertex and a fixed lift of $y$. This contradicts uniqueness. Thus each form can select a vertex in its neighborhood simultaneously for one $t$.

For each of these vertices at $x$, take its minimal face of $U$. Its direction space has no nonzero kernel vector of $T$, since the point lies in the relative interior and both small opposite moves would stay in the fiber. This gives dimension at most $`\dim F`$ as the minimal face lies over $F$. Two different chosen vertices in the same fiber cannot give the same face by this injectivity. The smallest face of $K$ containing the image of the chosen face is $F$, since the image meets its relative interior at $x$. Thus distinct $F$ also give distinct faces. This proves the count.

This strengthens the low-dimensional count used in [count-prior](../count-prior/lifts.md) at `80f6cd37f956db8de2c8b310edb52e7daf4facc5` by tracking a minimum fiber multiplicity through all relative interiors. [Dewez, Gillis and Glineur, Lemma 3.1](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) give the dimension-wise projection inequality. The multiplicity statement here is a deduction with an extra hypothesis.

## Converting to inequalities

We have $`N(K)\ge N(C_k)`$ by [whole-face recovery](../check-four/review.md) at the same pin. A point of the target summand wins precisely when its translate of the other summand meets the winning face of the sum. Apply the fiber count first to $Z_0$. Its faces pull back to distinct nonempty faces of the original lift with the restriction equations, giving at most $`2^b`$ possibilities by tight sets of inequalities.

Next apply the count to a bounded lift $U$ with dimension at most $b$ and at most $b+1$ facets. As in [the cited conversion](../count-prior/lifts.md), take an affine complement to the lineality in the equation space. Lineality projects to zero by boundedness of the image. The slack map on the complement is injective, so capping its total slack above that of one lift of each vertex of $Z_0$ makes the formulation bounded with no change to its projection.

[McMullen's upper bound theorem](https://doi.org/10.1112/S0025579300002850) compares each face number to that of a dual cyclic polytope of the same dimension and facet count. It is simple and has at most $`2\varphi^{b+1}`$ vertices by [Burton, Theorem 2.3](https://arxiv.org/pdf/1004.2605v2#page=9) and Pascal's recurrence as in the cited conversion. Count incident faces through dimension $d$ at each vertex of this comparison polytope. There are at most $`\binom bi`$ incident faces of dimension $i$. The segment and point cases satisfy the same bound directly. This proves (1).

Let $`L=\log_2(M+1)+\log_2 N(C_k)`$. By the [reviewed ordered-prefix count](../check-four/review.md) at the same pin,

```math
\log_2 N(C_k)\ge \lfloor k/2\rfloor\log_2(\lceil k/2\rceil!)
  \ge (1/4-o(1))k^2\log_2 k .
```

As $`k\to\infty`$, $`L/d\to\infty`$. If $`b\lt L/\log_2\varphi`$, the binomial sum contributes $`O(d\log(2+L/d))=o(L)`$ bits by the standard binomial estimate. In all cases

```math
 b\ge L,\qquad b\ge(1-o(1))L/\log_2\varphi .                        \qquad (2)
```

For $`m=\lceil n^{3/4}\rceil`$ and width or angle, take $`k=n-m`$. With $`M=2^{a-1}`$ this forces

```math
 b\ \ge\ (1-o(1))\frac{a+\tfrac14 n^2\log_2 n}{\log_2\varphi}.
```

Thus for example no polynomial-size blocker can resist **all** polynomial exponents $a$ chosen after seeing its size. Even an exponent strictly above $`(\log_2\varphi+\epsilon)b`$ for fixed $`\epsilon\gt0`$ suffices to defeat it for large $n$. The [reverse implication](balls.md) fixes the budget first and allows the lift cost to depend on it. Neither direction deducts the cost of a removed term from an unknown mixed positive lift.
