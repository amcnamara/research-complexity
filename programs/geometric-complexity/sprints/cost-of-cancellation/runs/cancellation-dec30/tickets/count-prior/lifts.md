# A sharper published route through face numbers

The positive lift can be charged more than one inequality per bit of target face count when the logarithm of that count grows faster than the dimension. The reason is that only the **low-dimensional faces** of a bounded lift need to be counted. The key prior result is [Dewez, Gillis and Glineur, Lemma 3.1](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) ([Discrete Applied Mathematics 303, 2021, pp. 22–38](https://doi.org/10.1016/j.dam.2020.09.028)). They prove $f_k(T(P))\le f_k(P)$ for a linear image of a polytope, dimension by dimension. Their Theorem 3.8, Corollary 3.10 and Lemma 3.11 already combine this principle with the upper bound theorem for extension lower bounds. Their Remark 3.6 identifies an earlier exercise in Grünbaum, *Convex Polytopes*, second edition (2003), p. 37. This attribution is via their reference [18].

Here is a consequence for the two counts in [the conversion comparison](conversion.md). Write $\varphi=(1+\sqrt5)/2$. Suppose $A+Q=R$ for nonempty polytopes in $\mathbb R^D$ and a polyhedron with $b$ real inequalities and free equations maps affinely onto $R$. No bound is imposed on $Q$. Then

```math
 N(A)\le N(R)\le
 2\varphi^{b+1}\sum_{k=0}^{\min(D,b)}\binom bk . \qquad (1)
```

In particular, for $L=\log_2 N(A)$ and $L/D\to\infty$,

```math
 b\ge (1-o(1))L/\log_2\varphi . \qquad (2)
```

These are deductions from prior methods. The factor in (2) already occurs in the [sparse price-region argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/regions.md) at `b63ca8dd2a97f3987d300b82608e3486eb0328af`. For exact Minkowski identities the published projection inequality works directly. No choice of a small price box, perturbation of a lift, or proof that target faces are facets is required. Conversely, this argument requires a genuine image and gives no analogue by itself for approximate agreement on a restricted price set.

## Derivation

**Bounding the lift.** In the equality space quotient out the common kernel of all inequality rows by using an affine complement. Every lineality direction projects to zero by boundedness of $R$. The slack map is now injective. For each vertex of $R$ pick one preimage. Cap the sum of all slacks by a number larger than its value at every chosen point. The image still contains all vertices and is contained in $R$, hence is exactly $R$. Bounded slacks imply bounded coordinates on the complement. The resulting polytope $U$ has dimension $d\le b$ and at most $b+1$ facets. This adapts the cap used in the sparse argument. A projection with lineality can have no vertices before this step.

**Using only small faces.** The first inequality of (1) is common-direction face recovery. For the second, sum the projection inequalities of Dewez, Gillis and Glineur through $\dim R$ after removing the translation of the projection. Here is a short proof of the needed summed version. In each face $F$ of $R$, choose $x$ in its relative interior and a vertex $u$ of its fiber in $U$. The minimal face $H$ of $U$ at $u$ maps inside $F$ since it is contained in the exposed pullback of $F$. Its image contains $x$, so the smallest face of $R$ containing the image is exactly $F$. This recovers $F$ from $H$. A nonzero kernel vector in the direction space of $H$ would permit movement both ways from $u$ inside the fiber, contradicting extremality there. Thus $\dim H\le\dim F\le D$. This works also for the whole face. The **full** preimage of a vertex of a segment under projection of a square can be an edge. Counting full preimages as faces of the same dimension would be wrong.

**Counting.** For $d\ge2$ and actual facet count $s\le b+1$, the dual of the cyclic $d$-polytope with $s$ vertices maximizes each face number by [McMullen, 1970](https://doi.org/10.1112/S0025579300002850). It is simple, so a vertex belongs to $\binom dk$ faces of dimension $k$. By [Burton, v2, Theorem 2.3, (2.1)](https://arxiv.org/pdf/1004.2605v2#page=9) its vertex count is

```math
 \binom{s-\lfloor(d+1)/2\rfloor}{s-d}+
 \binom{s-\lfloor(d+2)/2\rfloor}{s-d}\le 2\varphi^s .
```

Indeed, after complementing the lower index each binomial $\binom pq$ has $p+q\le s$. Pascal induction gives $\binom pq\le\varphi^{p+q}$ using $\varphi^{-1}+\varphi^{-2}=1$. Compare [Goucha, Gouveia and Silva, v2, §2 and Corollary 2.7](https://arxiv.org/pdf/1610.09868v2#page=6) for the earlier vertex-count asymptotic. Count each face at any incident vertex and sum through $\min(D,d)$. The point and segment cases satisfy (1) immediately. The simple polytope is an extremal comparison for each face number. The actual lift can be nonsimple. For example, its apex in a three-dimensional square pyramid has four incident edges.

If $b\ge L/\log_2\varphi$ we are done. Otherwise the log of the sum in (1) is $O(D\log(2+L/D))=o(L)$ by the binomial bound when $b\ge D$ and the trivial bound $2^b$ when $b\lt D$. This proves (2).

## What the circuit comparison gains

Let $c$ be the leading lower coefficient of $L$ in units of $n^2\log_2 n$ and let $D=n(n+1)/2$. The [balanced proposal](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` has $c=1/4$. The [block proposal](../../reports/2026-12-30-045327-startup.md) at `a87172cab578d9420cabbd9796f929329804ba3e` would give $c=1/2$. Each column below is conditional on its own count. Entries bound the liminf in the same units.

| Resource and proof | Balanced | Blocks |
|---|---|---|
| Positive inequalities by (2) | $1/(4\log_2\varphi)$ | $1/(2\log_2\varphi)$ |
| Physical maxima via (2) and V1 Theorem 4.1 | $1/(16\log_2\varphi)$ | $1/(8\log_2\varphi)$ |
| Physical maxima via (2) and V1 positive side | $1/(8\log_2\varphi)$ | $1/(4\log_2\varphi)$ |
| Physical maxima via paired rows or direct compression | $1/4$ | $1/2$ |

Thus the whole-sum and positive-side entries improve on the elementary conversions by $1/\log_2\varphi$. Even the improved positive-side size conversion loses a factor $2\log_2\varphi$ compared with the direct coefficient. Keeping the paired inequalities at actual evaluations avoids that loss. None of these comparisons gives a superpolynomial lower bound.
