# Peak memory for a prescribed order of whole groups

CHECK · `j20-check-consistent` · 20 December 2026. **Confirmed** [MIX (1)](j20-mix-consistent.md) at `9b1e537e0` including the [one-cut lower premise](j20-mix-memory.md) at `6b15f2dd6`. Exposure before reading comprised titles, the ticket, the [slab check](j20-check-resolution.md) at `6668d3182` and the [decoder comparison](j20-check-transfer.md) at `c11ce81ac`. This is retrospective. I registered the alternate quantile, difference and split-rounding tests after reading the proof and before trying them.

Give the entire order of $`2m`$ groups in advance. Under $U$ all signs in these groups of size $r$ are iid fair. Write $`A_i,B_i`$ for paired group sums and set

```math
T=\sum_{i=1}^m A_iB_i,\qquad S=r\sqrt m,\qquad D=\{|T|\le w\},\qquad p=U(D),\qquad s=\min(\sqrt r,S/w).
```

For $`m,r\to\infty`$, $`1\le w=o(S)`$ and peak unfinished count $`K\ge cm`$ for fixed $`c\gt0`$, the least private classical width for whole-word TV at most fixed $`0\lt\epsilon\lt1`$ from $`U(\cdot\mid D)`$ satisfies

```math
\log W_\epsilon=(1+o(1))K\log s .
```

The asymptotic estimates are uniform in the order under this peak assumption. Each step emits one entire group and the next state using fresh coins. The price includes all persistent control. Tables and computation within one step are separate. A fresh prefix law chosen by the generator is allowed.

## A lower bound without repairing the prefix

Use two facts from the [fair comparison](j20-check-resolution.md#construction-and-order-of-limits). For $`w\le\sqrt{mr}`$ collision of opposite half scores and a central extra pair for odd $m$ give $`p\ge c_0/(r^2\sqrt m)`$. For larger $w$ one has $`p\asymp w/S`$. Thus $`\log(1/p)=o(K\log s)`$ in either case. Require separately on each side of the peak cut that the sum of squared group sums be at most $`Cmr\log s`$. The failure probability under $U$ is $`o(p)`$ by the exponential square moment in the parent, so this removes vanishing target mass.

Conditioning on the state at that cut gives a mixture of $M$ products on full prefix and suffix, $`M\le W`$. Posterior independence follows from fresh future coins and the absence of any extra persistent variable. Write $`f_j,g_j`$ for their normalized densities relative to the two fair laws and $`\alpha=1-\epsilon`$. In overlap on good words inside $D$, the part from label $j$ where $`f_jg_j\gt L`$ costs at most $`1/(pL)`$, by integrating the target bound on that set of fair probability at most $`1/L`$. Subadditivity of clipping and $`L=4M/(\alpha p)`$ give a label under whose independent factors

```math
\Pr(D,\ \mathrm{both\ good},\ fg\le L)\ge\alpha/2.
```

Call this success. Quantile-sort each density under its **own factor**, splitting ties by independent uniforms. Cut each side into $`N=\lceil16/\alpha\rceil`$ equal probability cells. More than $`2N-1`$ grid cells have conditional success at least $`\alpha/4`$, since the rest contribute at most $`\alpha/4`$ and each cell has mass $`1/N^2`$. Two such cells lie on one diagonal of constant index difference. A successful point in the upper cell bounds the product of the density suprema in the strictly lower cell by $L$, up to null sets. Condition on the lower cell and separately on local goodness. Independence remains and the product of the two probabilities of local goodness given the cell is at least $`\alpha/4`$. Thus we have independent factors with success probability at least $`\alpha/4`$ and density caps satisfying

```math
D_XD_Y\le4N^2 L/\alpha .
```

This also covers singular factors and arbitrarily small fixed overlap.

Let $`X,Y`$ be the unfinished sum vectors, and $`a,b`$ the prefix and suffix scores from completed pairs, so $`T=X^\top Y+a+b`$. Draw two independent suffixes against the same prefix. By Jensen both tests pass with probability at least $`(\alpha/4)^2`$, implying

```math
|X^\top(Y-Y')+b-b'|\le2w .
```

The suffix difference has point masses at most $`D_Y\theta^K`$ for $`\theta=C/\sqrt r`$ by conditioning on the second suffix. This pays the density cap once. The row bound is $`D_X\theta^K`$. Both vectors have norm at most $`C_c\sqrt{Kr\log s}`$. Apply the [column deletion estimate](j20-check-resolution.md#determinant-by-exchangeability). It uses only those atom and norm bounds. Indeed the determinant uses iid columns of differences, then the row ellipsoid allows any fixed offsets after sampling the full columns, including the corresponding $`b-b'`$. This yields

```math
1\le D_XD_Y\left[C_{\alpha,c}\theta^2\left(\sqrt{r\log s}+\frac{2w}{\sqrt K}\right)\right]^K\le\frac{C_\alpha M}{p}\left[\frac{C'_{\alpha,c}\sqrt{\log s}}s\right]^K .
```

Taking logs gives the claimed leading lower bound. No assumption about conditional TV at rare prefixes was used.

## One deterministic rounding for the entire path

At $`w\le\sqrt{mr}`$ keep exact sums with step $`h=1`$. Otherwise choose a dyadic power $h$ in $`(\delta\sqrt r/(2s),\delta\sqrt r/s]`$ for small fixed $`0\lt\delta\lt1`$. Round sums to nearest multiples of $h$ with ties away from zero. Define $`\widehat T`$ by multiplying rounded mates. In the latter regime split the **pairs** into two halves as equal as possible. Let $`E_1,E_2`$ be their contributions to $`\widehat T-T`$. Each pair error is centered by oddness under flipping its first group. Its absolute value is at most $`h(|A_i|+|B_i|)+h^2`$. Independence of pairs therefore gives $`\mathbb E|E_j|\le C h\sqrt{mr}`$.

A change of band membership implies $`\big||T|-w\big|\le2|E_j|`$ for at least one half. Fix that half's index in advance and union bound over the two possibilities. Given its entire word, the other **exact** half is independent. The conditional normal CDF estimate in `6668d3182` applies to it with the same order of scale $S$, giving interval mass at most $`C\ell/S+o(1/\sqrt r)`$ uniformly in interval length $`\ell\ge0`$ and location, including closed endpoints. The two endpoint intervals each have length $`4|E_j|`$. Integrating gives membership error at most

```math
C h/\sqrt r+o(1/\sqrt r)\le C\delta/s+o(p).
```

This avoids conditioning a rounding variance on a selected endpoint. It also verifies the scale in the parent, whose independent unbiased rounding has an additional $`1/\sqrt{\log s}`$ in its step and uses a summable shell bound.

Require the sum of squared integer grid indices to be at most $`B=\lceil C_{\delta} m s^2\log s\rceil`$. This holds on every good word by squaring the rounding bound, also in the exact regime. The single terminal acceptance event $F$ combining budget and rounded band thus differs from $D$ on at most $`C\delta p+o(p)`$ fair mass. Conditional TV equals $`1-U(F\cap D)/\max(U(F),p)`$, at most $`U(F\triangle D)/p`$. Choose $`\delta`$ once for the desired whole-word error.

Store time, the unfinished indices in prescribed slots, the spent budget, and the integer sum of completed index products. The latter is bounded by $`B/2`$ in absolute value. Padding with zeros and comparing disjoint unit cubes with the enclosing ball gives width at most

```math
(2m+1)(B+1)^2[C(1+\sqrt{B/K})]^K .
```

Its log has the desired leading term. The counters use $`O(\log m+\log s)`$ bits even if $`r=2^{m^3}`$ and $`s\sim\log m`$. With integer thresholds for budget and final product, the deployment needs no stored real score.

Count accepting **raw suffix words** from each state. At the terminal layer use the acceptance indicator. A preceding count sums the successor counts weighted by binomial multiplicities, counting over-budget successors as zero. Delete zero-count states. From a positive state choose the next sum in proportion to multiplicity times successor count and sample uniformly at that sum within the step. Every accepting word has probability the reciprocal of the start count by cancellation. This is [Mohri, Section 6.3, Proposition 7](https://www.cs.brandeis.edu/~cs136a/CS136a_docs/Mohri_WeightedAutomataAlgorithms_Handbook.pdf#page=30) on productive paths with the initial mass normalized. Counts use at most $`2mr+1`$ bits each and a row can have $`r+1`$ entries. These can be substantial table costs. There is no stored suffix or public random tape.

The common object with a one-cut decoder is the conditioned word. Cutting gives a product fit with the same TV. For a prescribed first marginal a posterior encoder can repair it with at most double TV, so take half tolerance for that upper comparison. The whole-order realization uses a single event and a consistent state recursion, a hypothesis missing from unrelated cut fits. Under serial composition of independent tasks states can be reused and TV allowances add. A single band on a combined score instead counts all unfinished pairs at each position. This review excludes within-group cuts and adaptive orders.

## Verification

[Python](j20-check-consistent.py) exhausts heavy-cell masks through the four-by-four grid, attaining diagonal limits one, three, five and seven. Nine controls compare raw suffix counts on histories merged into a state under three orders. They include null states, endpoint ties and coarse TV errors $`479/560`$ and $`17648/38331`$ invariant under order. [Lean](j20-check-consistent.lean) checks the endpoint split, offset elimination and cap multiplication at trust zero with standard axioms. Both parent scripts and six parent Lean lemmas replayed. Archive search covered weight pushing, conditional generation and bilinear slabs. The determinant, tail estimates and asymptotic argument are handwritten. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-consistent.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-consistent.lean)
```
