# More rows per tightening at the same budget

**RED · [slack](../../../../../../OBLIGATIONS.md) · author argument.** [Brief](../../../../SPRINT.md) · [Replacement criterion](replacement.md) at `69bcb707a334f28d7a288f711c8d4bc3390245ff` · [Coupled presentation](tightening.md) at `6815dddb37278f9dce33f2a06eb1cffd5ea2aed7`.

For all sufficiently large $n$, use the **same** $`Q=Q_0+Z`$ and $`R=C_n+Q`$ as in the coupled example. The costs were $`a=a_0+2ng`$ and $`b=b_0+4ng`$. Fix one replacement at these budgets. For **every** choice of $`k\ge\lceil24\log D\rceil`$ free physical coordinates, their assignment to logical bits, their complements and the outside fixing, the chosen coordinate cube has a partition giving zero residual with

```math
 L=O(2^k/D^{4/5}).
 \qquad (1)
```

Keep all subset columns in every group. Common exposures retaining the cube, projections, translations and prices obeying the two slack levels and true support may change per group. No single needs to be visible in the projection. All choices of columns within one group are simultaneous. The partition may depend on the coordinate cube, fixed first for (1). For each group its fixed and varying row labels must have the form proved below. This improves at logarithmic size on the two-addition cover in [the earlier note](replacement.md), which still applies at smaller sizes.

In the supplied presentation with all singles retained, even unit loss needs $`\Omega(2^k/\sqrt{k})`$ groups, including when the cube can change per group. At $`k=\lceil40\log D\rceil`$ this separates the two presentations by at least order $`D^{4/5}/\sqrt{\log D}`$. The upper bound here still greatly exceeds the useful $`L\le D`$. There is no lower bound for the optimal replacement in (1).

## Color families fixed before the cube

Use base-two logarithms. Split the $n$ positions into eight blocks of sizes differing by at most one. Put

```math
 r=5\left\lfloor\frac{\log D-8}{5}\right\rfloor,\qquad
 T=\lceil14\log n\rceil,\qquad f=4r/5 .
```

For each block choose $T$ maps from it to $r$ colors such that every subset of $`3r`$ positions sees at least $f$ distinct colors in some map. To see existence, use independent uniform colors. For a fixed subset, the chance of using at most $f$ colors on one map is at most

```math
 \binom rf (4/5)^{3r}
 \le \left(\frac{4^{11}}{5^{10}}\right)^{r/5}
 \lt 2^{-6r/25}.
 \qquad (2)
```

The first inequality after the binomial uses $`\binom rf(4/5)^f(1/5)^{r-f}\le1`$. The last holds by raising to the power $`25/r`$. The chance of any failure is below $`8n^{3r}2^{-6rT/25}\lt1`$ eventually. Fix a successful list deterministically. This is an existence result for real formulations. It uses no randomness in the formulation or in the extraction. The general technique of using a fixed list of colorings to distinguish positions appears in Alon, Yuster and Zwick [Section 4, March 1995 manuscript](https://www.math.tau.ac.il/~nogaa/PDFS/col5.pdf) ([JACM](https://doi.org/10.1145/210332.210337), [STOC](https://doi.org/10.1145/195058.195179)). A partial separation suffices for (2).

Some block contains at least $`3r`$ free bits. In one of its maps choose $f$ free positions $J$ of distinct colors. Partition the nonempty rows by their membership outside $J$. Thus there are at most $`2^{k-f}`$ groups, giving (1). The full construction uses all maps on all eight blocks, independently of which are used in this partition.

## Parities and the corrections on other groups

We implement [equations (2)–(3) of the replacement criterion](replacement.md#2-an-additive-construction-with-no-change-to-either-body). Each nonnegative row function below costs one new inequality. The group may use signed column coefficients on functions vanishing on its rows, since the negative minima of those coefficients can be absorbed by offsets. All other coefficients must be nonnegative. On **every** row the unshifted signed expansion must be exact. This last condition explains the pair corrections.

Index all rows by $`a_i\in\{0,1\}`$ for membership of physical position $i$, an orientation $`\theta_i\in\{0,1\}`$ per position and arbitrary $`e_{ij}\ge0`$ for excess penalties. At a physical word $p$ let $`b_i^t`$ be its bit at $i$ complemented if $`t=1`$. Take the affine extension of

```math
 S(p)=1-\sum_i a_i b_i^{\theta_i}
       +\sum_{i\lt j}(a_i a_j+e_{ij})b_i^{\theta_i}b_j^{\theta_j}.
 \qquad (3)
```

The desired rows use zero excess off active pairs. The grouping fixes membership $`c_i`$ outside $J$ and one orientation vector $`\eta`$ consistent with all active labels. Set $`c_i=0`$ on $J$. Write $`b_i=b_i^{\eta_i}`$.

**Shared functions.** For each unordered pair and each two orientations take $`e_{ij}`$ times their joint indicator. Use the corresponding product of true literal bits as coefficient, always nonnegative. To change from $`\theta`$ to $`\eta`$ in the remaining linear and pair terms use $`a_i`$ times each orientation indicator and $`a_i a_j`$ times each joint orientation indicator. Their coefficients are the differences of the respective linear or pair coefficients for those orientations and the chosen ones in $`\eta`$. Every function with a nonzero correction coefficient vanishes on the group. With the excess and these corrections accounted for, the remaining slack is $`F(\sum_i a_i b_i)`$ with $`F(t)=(t-1)(t-2)/2`$.

**Readout for a map.** Write $h$ for a map on a block $W$. Use signs and their color products

```math
 x_i=1-2a_i,\qquad y_t=\prod_{i\in W:\ h(i)=t} x_i,\qquad
 s_t=\prod_{i\in W:\ h(i)=t} (1-2c_i).
```

Use $`2^r`$ row functions, the indicators of the possible vectors $y$. For a group using $h$, predict the row by

```math
 \widehat a_i=c_i\quad (i\notin J),\qquad
 \widehat a_i=(1-s_{h(i)}y_{h(i)})/2\quad(i\in J).
 \qquad (4)
```

On the group (4) is exact because at most one bit of each color varies. The coefficient for $y$ is $`F(\sum_i\widehat a_i b_i)`$, always nonnegative even away from the group. The maps used by other groups can stay idle. All products defining $y$ are fixed real coefficients on the **row** side. They are never computed from a continuous output.

**Exact expansion away from the group.** Add $`-(a_i-\widehat a_i)b_i`$ for each single and $`(a_i a_j-\widehat a_i\widehat a_j)b_i b_j`$ for each pair. Use the following slots.

* For a fixed position, $`a_i-c_i`$ is either $`a_i`$ or $`-(1-a_i)`$. Include those two nonnegative functions for all $i$. For any pair with one fixed position, writing that one first, use

```math
 a_i a_j-\widehat a_i\widehat a_j=(a_i-c_i)a_j+c_i(a_j-\widehat a_j).
```

Include $`a_i a_j`$ and $`(1-a_i)a_j`$ for every ordered pair. These slots and the preceding fixed-position slots are shared over all maps.

* For each map and each position in its block use positive and negative parts of $`x_i-u y_{h(i)}`$ for both signs $`u\in\{-1,1\}`$. This handles all varying single differences by choosing $`u=s_{h(i)}`$. For two varying positions put $`X_i=s_{h(i)}y_{h(i)}`$ and similarly for $`X_j`$. Then

```math
 4(a_i a_j-\widehat a_i\widehat a_j)=
 -(x_i-X_i)-(x_j-X_j)+(x_i x_j-X_i X_j).
```

Include both parts of $`x_i x_j-u y_{h(i)}y_{h(j)}`$ for both signs $u$ per unordered pair in the block. This uses just four slots per pair.

Every used correction function vanishes on all desired rows. This proves the exact signed expansion on every row. Offset the correction slots by the nonnegative part of minus their minimum over all words for this group. The resulting column vectors are nonnegative. The offsets vanish after multiplication by the desired rows. They are bounded as the word and group data range over finite lists, even though the row parameters $`e_{ij}`$ can be unbounded. Interpolate the signed vectors on the zero, singleton and pair words to get the affine map in the criterion. Append the same loose physical bounds for pins as in [the earlier proof](replacement.md#4-all-coordinate-cubes-with-arbitrary-legal-prices). Thus the old lift remains exact and every required price reaches zero residual after tightening. One physical preimage of a translation and one selected representative per distinct projected column suffice for the whole group.

## Counting all inequalities

Each map on $m$ positions uses $`2^r+4m+4\binom m2`$ inequalities. Shared orientation, excess, fixed-position corrections and physical bounds use at most $`6n+18\binom n2`$. With $`M=\lceil n/8\rceil`$ the total surcharge is at most

```math
 \begin{aligned}
 6n+18\binom n2+8T\left(2^r+4M+4\binom M2\right)
 &\le\left(14\left(\frac{8}{512}+\frac28\right)+o(1)\right)n^2\log n\\[0pt]
 &=\left(\frac{119}{32}+o(1)\right)n^2\log n.
 \end{aligned}
 \qquad (5)
```

Here $`2^r\le D/256`$. A mass-one product copy costs $`2ng`$ on top of the starting positive formulation and saves the other $`2ng`$. That saving is at least $`2n\log((2n-2)!)=(4+o(1))n^2\log n`$. Thus (5) fits inside the original budget. The negative formulation is unchanged. This holds with arbitrary initial formulations and independent of all their coefficient sizes.

**If a single set of positions can be designated at redesign**, a simpler bound is $`L=O(\max(1,2^k/(D\log D)))`$. Fix $`f'=\min(k,\lfloor\log(ng)\rfloor)`$ positions in advance. Use a single map assigning each of those positions its own color on a block consisting of just those positions. Use $J$ equal to that block, so $`2^{f'}`$ readout slots suffice and the other costs are $`O(D)`$. This fits in $`2ng`$ eventually. It works for every coordinate cube containing the designated positions. This is a separate replacement. The uniform guarantee (1) keeps all choices of the physical cube open.

No cheap starting pair is assumed available. If it were available below a strict ceiling, adding the coupled term would still need room for $`6ng`$ combined inequalities. This example counts all of that cost. It gives no improvement of the unrestricted lower bound.

## Reproduction

[Integer checks](colors.py) expand all entries of (3) with a common denominator four on two four-position colorings, including all orientations, strings and row masks. Across 393,216 entries, 41,472 satisfy the group conditions. The checks include nonnegativity after shifting and zero offset on the designated rows. They also check the numerical inequalities in (2), (5) and a finite lower estimate for the saved budget at 81 powers of two. [Lean](Colors.lean) verifies both pair identities, the one-label decoding step, the cleared numerical bound in (2) and the leading constant in (5). These five reports use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19 at trust zero and fatal warnings. The full covering, quantifiers and construction remain hand proofs. Priority and independent review are open.

```sh
t=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red
python3 -B "$t/colors.py"
(cd lean && LEAN_PATH="$`(printf '%s:' "`$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$t/Colors.lean")
node graph/github_math.cjs "$t/colors.md"
node --test graph/test_markdown_math.cjs
```
