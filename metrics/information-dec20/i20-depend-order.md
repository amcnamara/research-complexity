# Two quadratic components suffice despite a linear matching of strong rows

Seat 6 · DEPEND · 20 December 2026 · Family 442 · Ticket i20-depend-order · Start `0b2dc1e0f`. The [cubic count construction](i20-synth-cubiccounts.md) at `fad863332` is due to SYNTH. The supervisor identified its implication using the eight slices separately and suggested extending to $d$ populations. This note proves a two-component comparison, its necessity for small fixed error and the extension to every fixed $`d\ge3`$. Compare the [adaptive test](i20-depend-adaptive.md) at `e3004101e` checked at `b6a928229` and the [uniform floor calculation](README.md#0845-utc-reserve--a-sufficient-condition-for-stability-under-pinning) at `8e18e1f5b`. Author proof with partial checks. Independent review of this comparison and priority remain open. No class obligation changes.

## Conclusion

The proposed implication **fails without a global floor**, already for positive binary cubic targets versus mixtures of visible pairwise laws. For every fixed $`d\ge3`$ there are positive laws $P$ on $n$ binary sites, with log density of order $d$, having the following properties.

* In a predetermined disjoint matching, a positive fraction of the $d$-sets have strong full conditional rows with probability tending to one. The floor and contrast parameters are independent of $n$. Even the orientation of the contrast on each matching set is fixed across all exteriors.
* Two positive quadratic components give a law $Q$ with $`\max_x P(x)/Q(x)\le1+\exp(-\Omega_d(n^{d-2}))`$. This bounds the reverse second moment $`\sum_x P(x)^2/Q(x)`$ by the same quantity and gives exponentially small TV.
* One component has TV bounded below by a positive constant, even allowing all factors on at most $`d-1`$ sites, arbitrary cross interactions and limits. Thus the eventual minimum count at sufficiently small fixed positive TV tolerance is **exactly two**. Only the mixture label is hidden. Sampling time and randomization are unrestricted.

## Counts and strong rows

Put $`m=\lfloor n/d\rfloor\ge2`$. Use $d$ populations of sizes $`m_j\in\{m,m+1\}`$ summing to $n$. Write $`t_j`$ for the count of ones in population $j$ minus $`\lfloor m_j/2\rfloor`$. Fix $`2\le a\le e`$ and define the following weights on **individual words**,

```math
L=m^{d-2},\quad S=\sum_j t_j(t_j-1),\quad D=\sum_j(t_j-1)^2,\quad u=a^{-10LS+\prod_j t_j},\quad P=u/Z_u.
```

Here $Z$ with a subscript sums the indicated weights over words. At $`a=e`$ and $`d=3`$ this is exactly the first construction of SYNTH. Expanding in bits gives order $d$. The individual order-$d$ coefficients are bounded. In fact after using idempotence each nonconstant monomial on $k$ distinct sites has coefficient $`O_d(n^{d-k})`$, by expansion of the product and the two lower-order count terms. Distribute each coefficient equally over the $`\binom{n-k}{d-k}`$ sets containing it. This realizes a sum of bounded potentials, one per $d$-set. Their total incident strength need not be bounded.

On the count cube $`t\in\{0,1\}^d`$, the weights are one except at the all-ones count vector where the weight is $a$. Off the cube, $`S\ge2`$ and $`\max_j |t_j|^2\le 2S`$ by integrality. As $`|t_j|\le m`$,

```math
|\prod_j t_j|\le 2LS,\qquad u\le a^{-8LS}\le a^{-16L}.
```

The central count $`t=0`$ alone supplies $`Z_u\ge 2^n/(m+2)^d`$ by maximality of the central binomial coefficient in each population. Thus the probability off the cube is at most $`(m+2)^d a^{-16L}`$.

Match equal position indices in all populations for the first $m$ positions. At a cube word a matching set whose bits equal $t$ has exterior with every count equal to its center. Its conditional probability at letter $b$ is

```math
p(b)=\frac{a^{\prod_j b_j}}{2^d-1+a}.
```

Its floor is $`s=1/(2^d-1+a)`$. On **every** exterior the alternating log sum is $`(-1)^d\log a`$ by the mixed difference. Given the counts, the populations are independent uniform slices. In each, the chance a particular bit equals $`t_j`$ is at least $`1/2`$ and equals $`1/2+O(1/m)`$. Two distinct positions both match with probability at most the square of the single-position probability by sampling without replacement. Multiplying across populations shows the variance of the number of qualifying positions is at most its mean. Its fraction therefore tends in probability to $`2^{-d}`$. In particular at least $`m/2^{d+1}`$ strong disjoint sets occur with probability tending to one. This probability exceeds any fixed TV tolerance less than one.

## The two components

Set

```math
v_0=a^{-8LS},\qquad v_1=(a-1)a^{-8LD},\qquad v=v_0+v_1,\qquad Q=v/Z_v .
```

Normalize each term and use label probabilities $`Z_{v_j}/Z_v`$. Both log weights are quadratic. The two labels separate the baseline on the whole count cube from its extra mass at the one exceptional vector. They do not specify the entire count vector. For every word,

```math
0\le v-u\le a^{1-8L}.
```

At the exceptional vector equality $`v=u`$ holds. Elsewhere on the cube $`u=v_0=1`$ and $`D\ge1`$. Off the cube $`u\le v_0`$, $`S\ge2`$ and $`D\ge1`$. This proves both bounds. Hence

```math
\frac{P(x)}{Q(x)}\le\frac{Z_v}{Z_u}\le 1+(m+2)^d a^{1-8L}.
```

Summing the positive part of $`P-Q`$ gives the TV guarantee. The comparison is one-sided and does not bound the maximum of $`Q/P`$.

For context, [Montúfar, Kybernetika 49 (2013), discussion of facial sets](https://dml.cz/bitstream/handle/10338.dmlcz/143238/Kybernetika_49-2013-1_3.pdf#page=5) relates supports in closures of exponential families to faces of their sufficient-statistic polytopes. Here the baseline and spike sets maximize separate quadratic scores. The finite-strength estimate also controls the small tail at every word, which a support description alone does not give.

## Why a single component fails

Fix one matched set. Its central exterior event has probability under $P$ at least

```math
2^{-d}(1-(m+2)^d a^{-16L})
```

by the single-position calculation. For any order at most $`d-1`$ component each positive conditional row on this set has zero alternating log sum, because every restricted factor omits some bit. For a limit this holds on any strictly positive row at a supported exterior by continuity. Use a uniform row at component-null exteriors. A row $q$ with a zero already has TV distance at least $s$ from $p$. Otherwise if this distance is below $`s/2`$, both rows have floor $`s/2`$ and

```math
\log a\le(2/s)\sum_b |p(b)-q(b)|=(4/s)\mathrm{TV}(p,q).
```

In both cases the distance is at least $`s\log(a)/4`$. For exterior probabilities $`A,B`$ the triangle inequality gives $`A\|p-q\|_1\le\|A p-B q\|_1+|A-B|\le2\|A p-B q\|_1`$. This remains true for $`B=0`$. Integrating yields a TV lower limit at least $`2^{-d}s\log(a)/8`$. This proves necessity at any fixed tolerance strictly between zero and that constant.

## The stability premise

The unrestricted implication with a **uniform singleton floor** follows from the supervisor's interpolation estimate and the checked adaptive theorem. A singleton floor $`\rho\gt 0`$ bounds the absolute log ratio of two completions of any tested set by $`d\log(1/\rho)`$ through single-site changes. As a polynomial of independent switches on disjoint changes of the exterior, its expected value when each switch is activated with probability $t$ has bounded degree and bounded range on $`[0,1]`$. Interpolation bounds its derivative at zero. Separating positive from negative changes and partitioning the sites into many random bins gives arbitrarily small expected worst logit change in one bin. The adaptive theorem then applies at a sufficiently small fixed density.

Here adding a bit when its population is already at the upper cube level and the other counts are at their lower levels has odds $`a^{-20L}`$. In particular even the true mean absolute singleton logit diverges. Conditional on the lower count vector, which has probability bounded away from zero by the binomial bounds, changing an actual one to zero costs $`20L\log a`$ and a constant fraction of bits are ones.

The actual resampling condition of the adaptive theorem fails directly. Start at any matched strong cube row described above. At fixed free probability in $`(0,1)`$, force the test free. The chance of leaving the cube under true conditional resampling is at most $`2^n a^{-16L}`$ using the original word in the denominator. With probability tending to one each population has a linear number of free sites whose original fraction of ones tends to one half. This follows by the independent mask and is uniform over those starting words. Given any fresh cube counts the free counts change by at most one in each population. The fresh free slices are independent uniform, so the chance of matching the new count vector is $`2^{-d}+o(1)`$. On mismatch some alternative leaves the cube and has conditional probability at most $`a^{-16L}`$ relative to the actual letter. Thus the mean TV drift has lower limit at least $`(1-2^{-d})s`$. This explains why a lower bound on just the strong rows does not replace the interpolation premise.

## Checks

[Lean](i20-depend-order.lean) checks domination given the product estimate, central leakage away from the spike, normalization and the row-to-joint TV comparison with standard axioms on Lean 4.19.0 at trust zero. [Exact replay](i20-depend-order.py) uses $`a=2`$ for seven sizes of orders three through five, including unequal populations. It checks 1,344 count vectors and 517 exterior count vectors, weights, matching probabilities, finite TV and all alternating differences on the nominated sets. Concentration, drift and the remaining proof are handwritten. Reopen a positive implication only with additional control on the exteriors that can have huge logits. The example does not test bounded true mean absolute logits.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-order.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-order.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
