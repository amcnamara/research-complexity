# Covering marked facets by inward translations costs exponentially much

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · [direct mixtures](../../../../MODEL.md) · Author argument at `e9ff5e8c031554319fbde7f3814c1784cfe371fa` under the stated zero-function premise.

Fix the [comparison polytope](../om-switch-local/local.md) $H$ with [all retained comparisons](../om-switch-local/checks.md), in pair coordinates. A facet normal $y$ is marked when $`y^\top a_x\lt0`$ for some word. Let $P$ be **any real polyhedron** of directions satisfying

```math
 w_A^\top u\ge0\quad(u\in P,\ \text{all masks }A),\qquad
 \forall\text{ marked }y\quad\exists u\in P:\quad y^\top u\lt0.    \qquad (1)
```

Here $`w_A`$ is the mask's pair vector. Then $`\mathrm{xc}(P)\ge 2^{\Omega(r)}`$. One can allow a different direction for every facet, arbitrarily small sign gaps, free equations, and unbounded $P$ and fibers. Even the sublist of marked facets used below suffices.

This rules out one method of [shrinking the outer body](../../reports/2027-01-01-facet-shrink.md). A test of the form $`q-\delta u\in H`$ for $`\delta\gt0`$ preserving all open winners requires the first condition, by taking supports on actual mixtures. To supply a strict margin on a given facet **by its own translated inequality** requires the second sign there. The theorem also rules out a polynomial list of such tests, since its convex hull costs at most the list length. An intermediate lift may impose the margins by other constraints, including interactions among facets. There is no general bound here on its size.

## Model and first adverse tests

At $`r=\lfloor n/12\rfloor\ge3`$ put $k=3r$, $`d=\binom k2`$ and $L=r(r-1)$. The four direct losses at $`j=|A\cap V|`$ are $`\binom j2`$ in modes $00,11$, $`1-j+\binom j2`$ in mode $01$ and $`j+\binom j2`$ in mode $10$. Each is nonnegative at integer hits. Zero wins on the whole simplex. Since the incident pair sums equal $r-1$ times the singles and total mass in pairs is $L/2$, every mixture has loss $`w^\top a_x`$ with

```math
 L a_{x,ij}=2t(1-s)+r(s-t)(v_i+v_j)+L v_i v_j .
```

Pair words give the coordinate vectors. Pure readings span by [the two exchanges](../om-check-local/review.md#coordinates-and-the-two-small-layers). Fixed preimages of all sums in a sum lift and dual multipliers for finite attained supports give $`B\le V(C_n)`$ with the same negative lift, even for unbounded fibers. This gives no floor on $B$. For [one fixed old order](../om-switch/orders.md#1-scope-of-the-price-comparison) both reading images are precisely the mask quadratics. Direct slots supply constants, singles and pairs, and differences of old second-part words supply the direct readings since weight-one and weight-two moment vertices span. Linear sections preserve all deficits under mapping the body. The fixed first-part target loss costs one extra factor, giving $`B\le\widetilde B\le B+1`$ only at that order. None of these checks restrict signed kernel corrections.

In the [box and segment](../../reports/2027-01-01-facet-shrink.md#adverse-check-and-limits) at $r=2$ use $`[-1,0]^{15}+[0,e_1-e_2]`$. The two open winners are the segment endpoints. The lower coordinate facets and lower sum facet on the first two slots are marked. The upper bounds are unmarked and some are tight at both winners. Halving just the box gives lower margins at least $1/2$ per slot and one on the sum. Dilation six pays all losses since each slot costs at most three. The omitted vertex $`-e_3`$ ties at $`w=e_5`$ and fails at every scale for the third pair word. Strict box signs with only the third negative and $`w_1\lt w_2`$ certify that it is a vertex, as a geometric incidence check.

At the same actual tie $`w=e_5`$ take the point $`-e_2-e_3-e_4`$. The third and fourth lower facets meet there with different outward pair words. **Every** $`0\le t\le1`$ gives a preimage

```math
 t(e_1-e_2)-(t,1-t,1,1,0,\ldots,0).
```

The segment can be at either endpoint or in its interior. Tightness of an endpoint bound at a chosen preimage need not persist. Both marked lower equalities do persist. The halved box avoids both for all extra points.

## A marked ray close to each tight average

Use the [external zero-function input](../om-check-local/review.md#exact-geometric-input-and-cost) with $`U\ge(n+2)^2`$ and $C=32dU+2$. We need just the first residual step on **the full cones of the supplied geometry**, as in [DUAL, section 2](../om-dual-losers/payment.md#2-one-orientation-per-word-on-each-normal-cone). This is the intermediate property of [Black et al., Hexagon v1, 4 December 2026, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10) and [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19), V4, EXTERNAL-PREPRINT. A guarantee only at actual mixtures would need an extra argument at omitted cones. Facet normals enter only as geometric tests.

On each vertex normal cone $N$ of $H$, the retained signals are linear. The convex summands of the support sum have nonnegative convexity gaps adding to zero. The cone is full dimensional, and among finitely many labels one successful copy and first integer data $q,v$ work on a spanning subset. Thus the linear residual identity and the vanishing of the retained positive part of the contraction violation extend throughout $N$. With $`q\ge1`$ this gives

```math
 \left\|q\frac{y}{\|y\|_\infty}-v\right\|_\infty\le1/C
 \quad(0\ne y\in N).
```

The normalized diameter is at most $2/C$. Full dimension of $H$ also follows from [exposed-list (1)](../../reports/2027-01-01-exposed-list.md) with the zero and unit words.

For each size-$`r`$ label set $V$, take the average $`w_V^*`$ of two uniform distributions of pair vectors, one on masks hitting $V$ once and the other twice, with equal weights. Its mode $01$ loss for $V$ is zero. Some vertex cone containing this point has a facet normal of $H$ as a ray $`y_V`$ with strictly negative pairing against that word. Indeed, approach the point from across its word hyperplane. Finiteness and closure give one incident cone containing points on the negative side. It is generated by its incident facet normals, one of which must pair negatively.

Choose $`u_V\in P`$ covering that ray and normalize to $`\|u_V\|_1=1`$ by positive scaling. This last step scales the eventual table column, without requiring membership after scaling. Write $`m_j`$ for the mean of $`f(A)=w_A^\top u_V`$ over masks with $j$ hits. Then

```math
 0\le (m_1+m_2)/2=(w_V^*)^\top u_V\le2/C .                      \qquad (2)
```

Use the normalized diameter, the negative sign at $`y_V`$ and $`\|w_V^*\|_\infty\le1`$. This uses only facet signs. No simultaneous contact of the chosen direction with all the tight masks is assumed.

## Controlling all coefficients by three layers

For **any** pair array $u$ with $`f(A)=w_A^\top u\ge0`$ put $m=m_0+m_1+m_2$. We claim

```math
                         \|u\|_1\le43d\,m .                       \qquad (3)
```

Let $O$ be the $2r$ outside labels. In the following averages take all indicated labels distinct and uniform within their prescribed pools. Take $i$ inside or outside, $h$ outside, and put $`D_j=u_{ij}-u_{hj}`$ on the remaining outside labels. Write $a$ for the indicator that $i$ is inside. With $S$ a uniform set of $r-1$ remaining outside labels,

```math
 (r-1)\mathbb E_j D_j=\mathbb E_S[f(S+i)-f(S+h)] .
```

Here $+$ adjoins a label. After taking absolute values and averaging over $i,h$, the mean of $`|\mathbb E_j D_j|`$ is at most $`(m_a+m_0)/(r-1)`$. For distinct remaining outside $j,l$ take $T$ of size $r-2$ on the unused outside labels. The exchange identity is

```math
 D_j-D_l=f(T+i+j)-f(T+h+j)-f(T+i+l)+f(T+h+l).
```

Thus $`\mathbb E|D_j-D_l|\le2(m_a+m_0)`$, also for conditionally independent draws allowing equality. In both steps each mask marginal is uniform in its hit layer by symmetry. Nonnegativity permits adding the means. Bounding the centered difference by the mean absolute difference gives $`\mathbb E|D_j|\le5m_0`$ for outside $i$, and at most $3m$ for inside $i$.

* Two independently uniform outside edges have mean absolute coefficient difference at most $10m_0$. Condition on the overlap. One shared endpoint needs one exchange, disjoint edges need two through a cross edge, and identical edges need none. The signed outside mean is $`m_0/\binom r2`$, so the mean absolute outside coefficient is at most $11m_0$.
* The inside-to-outside difference bound now gives mean absolute cross coefficient at most $14m$.
* Use the displayed second exchange with $i,j$ both inside and $h,l$ outside. The four evaluations have total mean $`m_2+2m_1+m_0\le4m`$. Move the other three coefficients to the opposite side. The mean absolute inside coefficient is at most $`4m+28m+11m=43m`$.

Summing proves (3). In particular $`C\ge1032d`$, (2) and (3) give

```math
              m_0/2-m_1\ \ge\ 1/(86d)-6/C\ \ge\ 1/(172d).          \qquad (4)
```

## Charging the common lift

Use the matrix $`M_{AV}=w_A^\top u_V`$ with both sets of size $r$ in $[3r]$. Its entries lie in $[0,1]$. A lift of $P$ with $p$ inequalities gives width at most $p+1$ by taking preimages **before** normalization, using duality for each nonnegative mask functional with one extra constant for its minimum, then scaling each column. A finite minimum on this polyhedron is attained.

Apply [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, p. 10](https://arxiv.org/pdf/1204.0957v3#page=10) with $`\epsilon=1/2`$ to each nonnegative product in a factorization of $M$. Each product is bounded by one. For the layer change take $`l=\lfloor r/2\rfloor`$, a core of $4l-1$ labels and two disjoint private pads of $r-l$ labels each, disjoint from the core. This uses at most $3r$ labels. Adjoin one pad on each side to the two $l$-sets. For each fixed injection the entries are still a product. Averaging the inequality over uniform injections makes the two conditional distributions exactly uniform on disjoint and one-hit ordered pairs of $r$-sets. Summing the product bounds and applying (4) yields

```math
 \frac1{172d}\le\frac12\mathbb E[M\mid 0]-\mathbb E[M\mid 1]
 \le (p+1)2^{-l/(64\ln2)+O(\log l)} .
```

This proves the exponential obstruction. [DUAL, section 5](../om-dual-losers/payment.md#5-why-a-separate-payment-costs-exponentially-much) forces exact proportionality at a shared edge for a separate repair of a fixed negative body. Here the fixed body is outer and the covering vector can have strictly positive loss on **every** actual mask. Small average loss suffices. The [shifted facet test](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone) still allows a new lift of the entire intermediate body. The family of all permissible translations of such a body may itself be expensive.

## Verification

[Exact arithmetic](menu.py) checks 8,192 box inequalities, nine preimages at the shared face, 425,472 direct entries, 2,608 arrays for (3) and 6,300 exchange identities. It checks a neighboring outward direction, with no claim that this fixture is a facet of $H$. [Lean](Menu.lean) checks the normalized diameter estimate, passage to a tight mean, the finite centering inequality and the final scalar gap. Four trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The external input, geometric assembly, layer averages and rectangle comparison are outside the formal coverage. Independent review and priority are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/menu.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Menu.lean")
```
