# A width floor on one boundary of the SWITCH body

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Fixed physical body and [direct mixtures](../../../../MODEL.md) only. Author argument under the [regional residual premise](../om-check-local/review.md#exact-geometric-input-and-cost) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c`. I use the [normal cone and tight-mask facts](payment.md) at `a6465cc9e4db66a32aa18ebc4c62b15cc588ec23`. For this conclusion the pointwise residual premise on actual mixtures suffices.

**Claim.** Write $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$, and $`C=32dU_0+2`$ for the contraction parameter of [SWITCH](../om-switch-local/local.md), where $`U_0\ge(n+2)^2`$ is of polynomial size. Fix just two labels $V$. Keep only mixtures of masks hitting $V$ once or twice. Keep only the **zero word** paired with vertices $z$ that win somewhere on the original simplex but never on a full region. For this restricted table, at every real $`\gamma\gt0`$,

```math
 \mathrm{rank}_+\,[\gamma T_z(\lambda)]_{\lambda,z}
 \ \ge\ \frac{(d-2)(d-1)(2d-3)}{6}\log_2(C/3)-O(d^2\log d)
 \ =\ \Omega(n^6\log n).                                           \qquad (1)
```

Here $`T_z=h_H(w)-w^\top z`$ with the reversed pair embedding. The same lower bound holds for **every** factorization of the full joint table at that dilation and for $`\mathrm{xc}(H)`$. No specific row or column factors are retained. The bound is polynomial and concerns this supplied geometry only.

The reason is that a typical point of this boundary needs large products of the denominators in **every** short residual description. On a single optimizer region the linear identities impose a common description. The volume of such a region involves the product of *all prefix products*. Counting them together is essential for the order in (1).

## 1. From volume to distinct missing vertices

Take the mode $01$ word on $V$. Its integer normal $b$ has coefficients $2$, $2-r$, $`(r-1)(r-2)`$ according to the number of endpoints in $V$. No coordinate is zero. Put $`W=b^\perp`$. The pair vectors of the tight masks span $W$ by [the tight hyperplane calculation](payment.md#5-why-a-separate-payment-costs-exponentially-much). Take their convex hull with zero and call it $D$. Every nonzero point in $D$ is a positive rescaling of an actual tight mixture. We work with Euclidean volume in $W$. Then

```math
         D\subset[0,1]^d,\qquad
         \mathrm{vol}_{d-1}(D)\ge 1/(d-1)! .
```

Indeed $d-1$ independent tight vectors and zero give a simplex whose Gram determinant on the edges is a positive integer.

Except on finitely many proper hyperplanes in $W$, each point of $D$ exposes an edge. For clarity, differences of any two winning vertices are parallel to $b$ by genericity. Full mixture regions cover by closure, and a vertex $y$ winning on a full region satisfies $`b^\top u\ge0`$ throughout $`N_y`$ by the [exposed-list argument](../../reports/2027-01-01-exposed-list.md#why-the-normal-cone-satisfies-all-word-signs) at `2173c2fce101ebd5ab06d2ebff9d8ccc6a3b61b5`. It cannot win uniquely here since a unique winner would persist on an open neighborhood across $W$. The edge has one full winner and exactly one boundary-only winner. In fact $b$ points toward the endpoint that wins upon perturbation to a full-support mixture. The other endpoint $z$ can only win when $`b^\top w=0`$. This proof only uses the sign statement for full winners.

Consequently it suffices to lower bound the number of different boundary-only winners on this one patch. Each gives a distinct set of zero entries on the retained columns, since there is just one such winner at each of these points. A nonnegative factorization of width $s$ gives at most $`2^s`$ zero patterns by taking supports of its row factors. Rank on a subset cannot exceed the full rank. Supporting the negative lift at these mixtures supplies this restricted table at cost at most $`\mathrm{xc}(H)`$, also with unbounded fibers and free equations.

## 2. Prefixes in a fixed optimizer region

Write $m=d-2$. Discard the intersections of $D$ with vertex normal cones that have zero volume in $W$. For each remaining region, there are common integers $`q_i\ge1`$, $`v_i\in\mathbb Z^d`$, distinct pivot coordinates $`j_i`$ and signs $`\sigma_i`$ such that throughout the region, for $`1\le i\le m`$,

```math
 R_0=w,\quad A_i=\|R_{i-1}\|_\infty=\sigma_i R_{i-1,j_i},\quad
 R_i=q_i R_{i-1}-A_i v_i,\qquad C\|R_i\|_\infty\le A_i.              \qquad (2)
```

To check this, use only [the retained intermediate hypothesis](../om-switch-local/checks.md#what-the-external-input-supplies) from [Black et al., Hexagon v1, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [equation (27)](https://hexagonmath.org/pdf/2612.00451v1#page=18), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19). Include a choice of signed pivot in the finite successful labels at actual mixtures. Some label has witnesses spanning $W$ because the region has positive volume. Its length is at least $d-1$. Indeed termination expresses all its witnesses in the span of its direction list. Linear identities on the region extend from those witnesses by span, as do zeros of the added positive-part comparisons, since every signal is linear on that normal cone. Positive rescaling preserves these identities. This gives (2), including weak contraction, without requiring that label to succeed everywhere.

At a witness with strict contractions, integrality gives $`\|v_i\|_\infty\le q_i`$, $`v_{i,j_i}=\sigma_i q_i`$ and zero at each earlier pivot. Each pivot is eliminated permanently. Also $`b^\top v_i=0`$. Induct from $`b^\top R_0=0`$, since $`|b^\top R_i|\le\|b\|_1\|R_i\|_\infty\lt A_i`$ and $`b^\top v_i`$ is an integer. Thus every residual lies in $W$. These properties of the fixed integers, including the pivot restrictions, suffice on the whole region. Compare the [earlier pivot argument](../../reports/2027-01-01-shared-regions.md#paying-the-coefficients-from-a-supplied-table) at `675d4b589b8aa2aed5d5f0ae347bd8f114321a0a`.

## 3. The determinant and the count cancel once

Fix a prefix length $`1\le h\le m`$. Let

```math
 P_h=\prod_{i=1}^h q_i,\qquad Q_h=\prod_{i=1}^h q_i^{d-i-1},\qquad
 S_h=\sum_{i=1}^h(d-i-1).
```

Omit the first coordinate $l$ that is not one of the $h$ pivots. Projection dropping $l$ has inverse on $W$ with volume multiplier $`\|b\|_2/|b_l|\le C`$. Indeed the missing coordinate is the linear function of the others with coefficients $`-b_j/b_l`$, whose graph has that area multiplier.

In the remaining $d-1$ coordinates use the signed pivot values $`A_1,\ldots,A_h`$ and the $`d-1-h`$ unremoved entries of $`R_h`$, still omitting $l$. For the specified pivots, (2) defines this as a linear map on the projected coordinates by reading the signed pivot and updating the other coordinates. At round $i$, after ordering that pivot first among the current entries, the determinant in absolute value is $`q_i^{d-i-1}`$. Its first output is the signed pivot. The remaining block is $`q_i`$ times the identity with an extra column at the pivot. The composed determinant has absolute value $`Q_h`$.

Since $`A_i\in[0,C^{1-i}]`$ and each remaining entry is in $`[-C^{-h},C^{-h}]`$, the inverse image in $W$ of this whole box has volume at most

```math
                 C\,2^{d-1-h} C^{-S_h}/Q_h.                           \qquad (3)
```

Here $`h(h-1)/2+h(d-1-h)=S_h`$. We keep the whole bounding box, allowing all its points even if the original label does not succeed there.

For fixed denominators, there are at most $`(2d)^h`$ signed pivot lists. Once these are fixed, the earlier pivots and the current pivot of $`v_i`$ are prescribed. One more coordinate, at $l$, is determined by orthogonality to $b$. Thus there are at most

```math
           \prod_{i=1}^h (2q_i+1)^{d-i-1}\le3^{S_h}Q_h
```

direction lists. No multiplicity for different comparison copies is needed, since the same integer data and pivots give the same box in (3). This cancels the determinant in (3) **only when summing over possible lists**.

## 4. Typical prefixes and the final volume

Let $`J=1+d^2\ln C`$ and put

```math
 B_0=2d(d-1)!\,C(4d)^d J^d,\qquad
 L_h=(C/3)^{S_h}/B_0.
```

The number of positive integer tuples with $`P_h\le L_h`$ is zero for $`L_h\lt1`$, and at most $`L_h(1+\ln L_h)^{h-1}\le L_h J^{h-1}`$ otherwise. Fix the first $h-1$ coordinates and bound the choices at the last by division, then sum the product of reciprocal coordinates using the harmonic bound. Thus at this length the union of **all** boxes with $`P_h\le L_h`$ has volume at most

```math
 C\,2^d(2d)^h(3/C)^{S_h}L_hJ^{h-1}\le \frac{1}{2d(d-1)!}.
```

Removing the union over all lengths and the exceptional zero-volume sets still leaves volume at least $`1/(2(d-1)!)`$ in $D$. At any remaining point, the common label of every positive-volume region containing it must satisfy $`P_h\gt L_h`$ for every $h$. Therefore

```math
 Q_m=\prod_{h=1}^{m}P_h\gt(C/3)^E B_0^{-m},\qquad
 E=\sum_{h=1}^m S_h=\sum_{j=1}^m j^2=m(m+1)(2m+1)/6.
```

Each boundary-only vertex covering part of this remainder has **one** region and hence one applicable volume bound (3) at $h=m$. Even allowing overlaps, the number of such vertices is at least

```math
          \frac{(C/3)^E}{2(d-1)!\,C\,2^d B_0^m}.
```

Taking the binary logarithm gives (1) since $`\log B_0=O(d\log d)`$. The area estimate depends on the integer residuals and rapid contraction of this specific body. There is no claim that arbitrary contact regions have small volume. The distinction also avoids the [large-box counterexample for chart transfers](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-cross/clipping.md) at `1e8c0d23991d102cdac65b97aad113435b5e3627`.

## Verification and limits

[Volume.lean](Volume.lean) checks inheritance of a tight integer equality, scalar cancellation, both triangular sums and the simultaneous inequality for the logarithms. Its five axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](volume.py) use four genuine tight masks at $r=3$, unequal denominators, tied pivots, all four prefix lengths and multiple choices of omitted coordinate. The 356 integer Jacobians matched the determinant above. These are fixtures under (2), with no assertion that the external graph selects them. The checks also verify the product and sum identities at five dimensions, positive finite counts at the specified sample parameter, and 20 harmonic estimates. The common label, external premise, volume argument, asymptotics and application to arbitrary factors are by hand.

The volume calculation adds to the [local review](../om-check-local/review.md) and [first comparison](payment.md#6-verification). I checked program and historical lexical and semantic matches for contraction, volume and integer approximations. The local history index warned of staleness. I also checked the academic index on simultaneous approximation and the [Frank–Tardos antecedent](https://doi.org/10.1007/BF02579200) with citation samples, using the same dated coverage as the first comparison. This proof only needs the explicit residual property specified above. No priority or independent review is claimed. The unrestricted polynomial-width question for this body remains open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/volume.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Volume.lean")
node graph/github_math.cjs "$d/volume.md"
```
