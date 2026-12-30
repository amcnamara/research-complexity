# A maximum in place of a sum

Use the $k$ retained sectors and the common columns of [the centered table (16)](center.md) at width $R$ on a polytopal price family. Write $p(w)$ for the pair of planar evaluations. The following bound charges the original $r$ factors a constant number of times plus the exceptional oscillations in [equation (17)](center.md) and a cost for the sector switches. In particular it need not pay $kr$.

**Claim.** If no tested price annihilates the plane, the full width is at most $8R+k+12$. The same conclusion holds with an annihilator slice provided the compatibility test below holds. On the fractional box a plane that reads **any** payment variation satisfies the unconditional bound

```math
 r(W)\le 2(8R+k+12)+3pq+t(p+q)+4 .                                    \qquad (18)
```

This last statement requires no ratio between the payment and weight coefficients. It still depends on $k$ and $R$. In contrast, [payment compensation (6)](payments.md) has no such dependence under its stronger hypothesis.

## Separating the angles

Cut the circle of planar directions into four quadrants. Clip each closed sector to them and discard pieces without a strict price in the respective interior. A single sector covering the full family can be used immediately. Otherwise there are at most $k+4$ nontrivial pieces since only four new cuts were made in disjoint open arcs. Their closures cover $W$ by density and segments to strict anchors. In each quadrant list the pieces in angular order and use odd and even positions as separate lists. The arcs in a list have positive angular gaps. There are at most eight lists. Every nonempty list contains a price patch spanning $U$.

In one list choose coordinates $u,v\ge0$ in the quadrant. On nonzero directions the intervals in $u/(u+v)$ are disjoint. Choose one breakpoint strictly in each gap. Lines of consecutive integer slopes with intercepts chosen for adjacent lines to cross at their breakpoint have a unique upper line for every point of each corresponding interval. Indeed the adjacent differences switch in order. Multiply by $u+v$ to get linear forms $`w\cdot a_s`$ with $`a_s\in E`$. For any piece $s$ and any other piece $j$ in this list, $`w\cdot(a_s-a_j)`$ is strictly positive on $s$ unless $p(w)=0$.

## The shared boundary and the cost of the switches

Use rows of (16) designated by $s$ on piece $s$. Denote their heights by $`H_j^{s}(w)`$. Use the piecewise affine choices there. The **compatibility test** for this list is

```math
 H_j^{s}(w)\le H_s^{s}(w)
 \quad\text{for every }j,s\text{ in the list at }p(w)=0 .               \qquad (19)
```

One may first translate each local addition, adding its linear evaluation to its heights. On a shared annihilator slice (19) forces the translated local supports to agree there. It also requires the selected rows to attain those heights on the other blocks. The [two-scale example](shadow.md) shows why even the support condition cannot be assumed. Its different interior kinks cannot be made equal by translations.

On each piece $s$ choose a single sufficiently large positive $M$ for the whole list so that the following numbers are nonnegative for every $j$ in the list.

```math
 D_j(w)=H_s^{s}(w)-H_j^{s}(w)+M w\cdot(a_s-a_j).                       \qquad (20)
```

To see this, check the finitely many vertices of the affine cells of the heights clipped to that piece. At zero planar evaluation use (19), and at all other vertices take a maximum of finitely many required ratios for $j\ne s$. Extend by linear interpolation. In particular there is no assertion of a positive uniform angular margin in the original price space near zero.

Take $Q$ equal to the convex hull of the translated additions $`Q_j+Ma_j`$ in this list. On piece $s$ its support equals $`H_s^{s}(w)+Mw\cdot a_s`$, by (16) and (20). For a column in block $j$ use its old column together with the $j$th unit vector. Append the values $`D_j(w)`$ to the row. The resulting dot product is

```math
 H_j^{s}(w)-w\cdot b_{jc}+D_j(w)=h_Q(w)-w\cdot(b_{jc}+Ma_j).
```

Thus the old $R$ entries are used only once across the list. Interpolate and fix a representative for every sum. The switch cost can even be the joint nonnegative rank of the table of (20), by factoring it before appending. The number of pieces is a simple upper bound. Use [the outer sum (4)](sectors.md) only across lists, with one bounding cut per list. This gives $8R+k+4+8$ as claimed.

If a nonzero planar vector evaluates to $\ell$, the same proof covers all prices with $`|\ell(w)|\ge c`$ for any fixed $c\gt0$ without using (19). Take quadrants with one coordinate $\ell$, clip each piece to $`|\ell|\ge c/2`$ within its quadrant, and retain pieces having a strict point with $`|\ell|\gt c/2`$. The larger threshold $c$ ensures coverage by those closures even on quadrant boundaries. These patches still span, and the enlarged cap on the tested set gives a uniform nonzero projection.

## Reserving just one selector

On the [fractional box](payments.md) suppose a planar functional $\ell$ has $`A_i\gt0`$ for some selector $i$. There is no condition on its coefficients at other selectors. Keep all weights and every other selector unchanged. Define two linear price maps $`R_+,R_-`$ replacing the payments at $i$ by the edgewise maximizing or minimizing payments for $\ell$. Choose a fixed end at ties. These are functions of the weights alone. Relative to even payment at $i$, the two evaluations differ from the midpoint value by

```math
 \pm\tfrac12\sum_{a,j}X_{aj}|d_{iaj}|.
```

Choose the positive map on the closed half of prices where the midpoint evaluation is nonnegative and the negative map on the other half. Thus $`|\ell(R_\pm w)|\ge (1-\delta)A_i`$ on the respective halves. Use the clipped construction at this positive threshold.

On each half pull the addition back by $`R_\pm^\top`$ with a fixed preimage for each point. Sole active selectors other than $i$ keep their ordinary losses exactly. On all remaining words use the zero-word columns for just the deficit. Combine the two half witnesses on the target consisting of the retained words and zero, by [the two-outer formula](sectors.md#cost-of-one-recombination). Each half with a strict point spans, and if only one half is needed use that one. Add $2pq$ ordinary products for selector $i$ and $pq+t(p+q)+2$ for other selector counts using the [explicit losses](payments.md#pullback-and-one-simultaneous-column). This proves (18), including a single column for each visible sum. The original price may annihilate the plane.

**Implication after redesign.** For planes seeing payments, any gap larger than a constant times $r+D$ requires a large number of sectors or a large total of the exceptional oscillations in (17) on every successful sequence. A sharper test uses the ranks of (20). Large values for one supplied sequence are insufficient to prove a gap. For a pure weight plane meeting the box at zero, (19) remains an additional hypothesis of this route.
