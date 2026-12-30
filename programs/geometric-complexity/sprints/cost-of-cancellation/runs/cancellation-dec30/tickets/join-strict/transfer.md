# Transfer from a two-level exposure without counting reversals

**Premises.** Use the two specified exposures [common.md](https://github.com/amcnamara/research-complexity/blob/5db491d41715f366ace6b3a2d2549f4790895f11/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/wall-reversals/common.md) and [reserve.md](https://github.com/amcnamara/research-complexity/blob/47cbbc0bb30b5382a36df1115d89370538ea0455/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/wall-reversals/reserve.md). For numerical estimates take the face counts from the latter and [the overlapping orders](https://github.com/amcnamara/research-complexity/blob/9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md) as inputs. These are conditional applications, with no independent verdict on those inputs. The next inequality is general.

## A price that must keep both levels

Let $M$ be a nonempty polytope and $E$ a proper nonempty face. Suppose one affine height is zero on $E$ and one on every vertex outside $E$. Take the quotient by the linear space parallel to $E$, translated so $E$ goes to zero. In that quotient the other vertices are on the height-one layer. Denote their hull there by $Y$, in affine coordinates for that layer. They need not survive injectively or all be vertices of $Y$. The quotient of $M$ is exactly the pyramid over $Y$. Its dimension gives $`1+\dim Y=\dim M-\dim E`$.

For each [graph cost](rays.md) the [tie-surface budget](packing.md) gives

```math
 C(M)\ \ge\ T(Y)+1+C(E).
                                                                    \qquad (13)
```

Indeed feed the graph all quotient prices. Any addition projects with it. At some offset tie at least $T(Y)$ comparisons are strict while **all** vertices of $E$ and at least one vertex of the other level are still winning. Differentiating in unrestricted original directions leaves that full mixed face. Its own proper face $E$ costs at least one further test in codimension before retaining the cost $C(E)$, by (2)–(3) of [the first note](rays.md). In a particular graph this extra test can be realized by choosing a generic direction exposing $E$ within the mixed face. The remaining strict charge can then be placed at the same input by a smaller perturbation. A physical minimum in (13) is a budget of distinct remaining slots, without any assertion that all such slots can be strict together.

A face of $M$ containing $E$ and a competitor is the full preimage of a mixed face of the quotient. Its exposing price is constant on $E$, hence factors through the quotient after subtracting a constant. These faces correspond bijectively to nonempty faces of $Y$. The statement uses every tied competitor, including the full preimages of projected vertices.

For an ambient polytope $A$ and an exposed $M$ add $`\dim A-\dim M`$ by (3). For a fixed price exposing $M$, the directional graph retains its original tied indices. In this version one can instead add the actual number of strict tests at that price. A generic exposing price need not equal a prescribed one.

## What the boundary count buys

Write $`D_j=j(j+1)/2`$ and $`D=D_n`$. For $`\dim Y\le D`$, (10) with the identity projection and residual lower bound zero gives

```math
 N(Y)\lt 2^{b+1}\sum_{a=0}^{\dim Y}\binom{b+a}{a}
       =2^{b+1}\binom{b+\dim Y+1}{\dim Y},\qquad b=T(Y).
```

For $`b\le 2D\log_2 n`$ the binomial contributes $`O(D\log\log n)`$ bits by monotonicity in the dimension and the usual factorial estimate. Larger $b$ already suffices for either application. The comparison bound is at a **single offset tie** and allows an arbitrary fixed common summand and any number of physical gates.

* In the first exposure the published affine join has $`E\simeq C_q`$, $`Y\simeq C_m`$, $m=n-q-1$. The face-count premise at parameter $m$ gives $`T(C_m)\ge D_m\log_2 m-O(D_m\log\log m)`$ for growing $m$. Thus inside the exposure one retains $`C(C_q)+1`$ beyond this tie charge. For two comparable blocks, even using the same leading estimate for both leaves the missing cross interaction term.
* In the second exposure let $`q=\lfloor\lambda n\rfloor`$ for fixed $`0\lt\lambda\lt1`$. Use height $1-y$ in the source notation. Projection of $E$ onto the tail singles and pairs is $`C_q`$, so $`C(E)\ge C(C_q)`$ by linear substitution and projection of any addition. There is no assumed affine inverse for that projection. The supplied family of faces containing $E$ all include competitors and has logarithmic size at least $`(D-D_q)\log_2 n-O(D)`$. Hence $`T(Y)\ge(D-D_q)\log_2 n-O(D\log\log n)`$ for the **quotient** competitor. In particular

```math
 C(C_n)\ge C(C_q)+1+(D-D_q)\log_2 n-O(D\log\log n).
```

Here $C$ always denotes the same one of the four costs. The residual term can be the full physical optimum for $`C_q`$ or the optimum after a fresh addition in the positive case. If using the earlier face estimate for $`C_q`$ too, the leading terms reach $`D\log_2 n`$. This preserves the scale in the source. The refinement selects a price **on the boundary with competitors still tied**, before spending the reserve, instead of selecting records strictly inside the endpoint's winning region. It neither repeats a count of pairs of prices nor implies anything about nonzero output changes of specific gates.

The recurrence leaves the order $`D\log D`$ unchanged. For fixed $`\lambda`$ the dimensions decrease geometrically on iteration and the principal dimension differences telescope after bounding each logarithm by the starting one. Neither repeated exposure nor the quotient identifies a cheaper pair of arbitrary lifts with a signed graph. Unrestricted computation after reading all prices is outside (13).
