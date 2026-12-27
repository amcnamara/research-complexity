# Arbitrary placement of stages

The [large-round proof](lower.md) uses a half-set inside a single block. With shared circuitry, a pair can have its endpoints in different blocks and the erased endpoint can move between the blocks. This note gives the sampling statement used in [the paid transfer](depth.md).

Use the same block model. Cut arbitrary gates and put their answers $z$ on formal sources. Let $C_z$ denote the designated observations. Fix a background with an inner cost of $o(s)$ per block. A fixed subset of the raws are sites allowed to vary, with a fixed division into $R$ stages, $`1\le R\le n^{1/10}`$. Arbitrary positions and uneven stage sizes are allowed. The sites can have a fixed matching within stages, possibly incomplete and crossing between blocks. At most one endpoint of any such pair can differ from the background. Other sites may change freely.

Assume for every $z$ that at each stage a set of sites in the stage is **flagged** using only $z$ and earlier raw values. Suppose that along every such trajectory the total number of flags is at least $`\gamma N`$, with $`0\lt\gamma\le 1`$ fixed. A flag can name a site even when its partner is changed. Require the following joint guarantee. On any set of allowed variable sites containing at most one member of each pair, with the remaining positions at background, toggling any subset of the flagged variable sites keeps $C_z$ unchanged. Use the flags on the original trajectory. This is only required for cubes in the product of live sets that we use below, or one may assume it on every such cube.

**Claim.** If actual observations recover on the product of projections, then

```math
Q=\Omega_\gamma(H/\log(2R)).
\qquad (9)
```

The supervisor's [earlier-stage argument](../../reports/2026-12-27-093944-sampling.md#earlier-stages) at `5d5c6a19de77e6dd1386488ea383336d1ae580a1` gives the full $H$ order with specified controls and fresh whole bins per stage. [ORACLE's predictable flags](../mag-oracle-feedback/causal.md) at `7ef99f30dbdfa9b52f3d367f36f02d613dd74d17` allow arbitrary order at a smaller price. Here groups of cells within each layer share their capacity across all stages. The construction allows arbitrary placement and retains an exponential moment even for a history-dependent sequence of sets.

## Cells that support all sufficiently dense stages

Let $`\xi=\rho=\gamma/100`$, $`\kappa=\gamma/1000`$. Choose $G$ as the least power of two at least $`2R/(\rho\xi)`$. Choose a transition length $`k=O_\gamma(\log(2R))`$ for the [lazy walk](lower.md#conditional-walks) with $`\lambda^k\le\kappa\xi/(2R)`$. Put $r$ equal to the largest power of two at most

```math
\frac{\log n}{4\log(4R/\xi)} .
```

This is at least one eventually in the stated range. We have $`r=\Theta_\gamma(\log n/\log(2R))`$. Take $`cs/4\lt J\le cs`$ as in the large-round argument so that $`M=B/(Jr)`$ is a square power of two, for a sufficiently small constant $c$ depending on $`\gamma`$. Then $G$ divides $J$ eventually. Each block has $`J/G`$ groups, each group has $r$ layers, and each layer has $G$ cells of $M$ positions each. In particular $`M=\Omega(n^2)`$ and

```math
N/M=LJr=\Theta_\gamma(H/\log(2R)).
```

In block $i$ let $`d_{it}`$ be the fraction of its $B$ positions that are sites of stage $t$, using $t$ locally as a stage index. Call this stage dense in the block if $`d_{it}\ge\xi/R`$. Ignore all other incidences, losing at most $`\xi N`$ sites in total.

As before, apply a uniform invertible affine suffix permutation in each block. Discard a group if some cell in it has a count for some dense stage outside $`(1\pm\xi)d_{it}M`$. By the variance bound for sampling without replacement and a union bound, the chance of discarding any specified group is at most

```math
GrR\cdot\frac{R}{\xi^3 M}=o(1).
```

Also, the probability that a fixed pair lies in a common block and common group is at most $`G/J=o(1)`$. Choose the permutations so the total number of positions in discarded groups and endpoints of pairs internal to single groups is at most $`\xi N`$ by expectation. The latter pairs will be left fixed, without imposing any extra balance condition. In each retained cell choose, for every dense stage, a subset $A$ of its sites of size $`\lfloor(1-\xi)d_{it}M\rfloor`$. Its cell density $a$ lies between $`(1-2\xi)d_{it}`$ and $`d_{it}`$. In total this truncation drops at most another $`2\xi N`$ sites. Counts of possible losses may overlap.

## Allocation and visits

In each retained group in block $i$ give every dense stage $t$ a distinct set of

```math
m_{it}=\lfloor\rho d_{it}G\rfloor\ge \rho d_{it}G/2
```

walk labels, out of $G$ labels. At most $`\rho G`$ labels are needed because the stage densities sum to at most one. In every layer assign the labels injectively to cells by a uniform permutation, independent across layers and groups. This is done in stage order by taking uniform distinct cells among those still available, without exposing the remaining assignments. At each stage a label now specifies a sequence of $r$ cells in its group, one per layer.

Conditional on the assignments to this stage, run an independent walk per label, with $k$ transitions between layers and uniform start on the grid of $M$ positions. Condition on visiting the corresponding stage subset $A$ of its assigned cell at each layer. This uses only assignments from the current and earlier stages. By [the conditional density bound](lower.md#conditional-walks) the conditioning probability is at least $`(a-2\lambda^k)^r`$, since $`\lambda^k\le\kappa a`$. The same-group paired sites are included in this sampling if present in $A$ but will not be used as data.

For each pair with endpoints in **different** groups, discard both visits if both endpoints were visited. This decision can be made within that stage, since pairs respect stages. Discard also all visits to same-group paired sites. Use an independent fair data bit at each remaining visit, XOR with the background there, and keep every other position fixed. All visits are distinct by construction.

Let $P$ be the number of double visits to different-group pairs. For a specified site its probability of a visit, even conditional on the cell allocations, is at most

```math
\frac{1}{M(a-2\lambda^k)^r}
\le\frac{(4R/\xi)^r}{M}\le\frac{n^{1/4}}M .
```

The numerator before conditioning uses stationarity at a specified layer. At most one walk can reach its cell. Walks in distinct groups are independent conditional on the allocations, which can equivalently all be sampled before any visits. Thus $`\mathbb E P\le N n^{1/2}/M^2=o(N/M)`$. This estimate is for the common sample, independent of $z$.

## A conditional moment with global loss

For fixed $z$ and a stage $t$, evaluate its flags on earlier data **after** the discards. Let $f_t$ count flagged sites in the sets $A$ of still available cells in retained groups, omitting same-group paired sites. The sum satisfies on every history

```math
\sum_t f_t\ge (\gamma-4\xi-\rho)N\ge\gamma N/2.
\qquad (10)
```

Indeed the incidences below the density threshold, discarded groups and same-group endpoints, and truncations cost at most $`4\xi N`$. The occupied cells from earlier assignments occupy at most $`\rho G`$ places per group and layer at any time. Equivalently every site lost to earlier assignments lies in one of the cells eventually assigned, whose **total** number of positions is at most $`\rho N`$. Each site has only one stage. This does not assume any uniform distribution of the flags themselves.

Let $Z_t$ count visits to these flags **before** the different-group double-visit deletions. In a cell let $v$ be the fraction of its chosen stage set $A$ counted by $f_t$. By [the weighted path bound](lower.md#conditional-walks), given the assignments for the current stage the conditional mean of $`2^{-Z_t}`$ is bounded by a product over assigned cells of factors

```math
\frac{1-v/2+\kappa}{1-2\kappa}
\le \exp(5\kappa)(1-v/2).
```

Indeed $`1-v/2\ge1/2`$ and $`(1+2\kappa)/(1-2\kappa)=1+4\kappa/(1-2\kappa)\le 1+5\kappa`$. The slack in the coefficient matters when $v=1$.

For any group and layer, averaging the product of $`1-v/2`$ over its $`m_{it}`$ distinct choices gives at most

```math
\left(1-\frac{\sum v}{2G}\right)^{m_{it}}
\le \exp\left(-\frac{\rho}{4M}\sum |A|v\right),
```

where sums are on the still available cells there. The mean product without replacement is at most the power of the arithmetic mean. To see this, equalize a largest and smallest entry by replacing both by their mean. With all other entries fixed the sum of products over subsets depends on these two entries through their sum and their product with nonnegative coefficients, so it cannot decrease. Repetition converges to all entries equal since each step reduces the sum of squared deviations by half the squared range. There are at most $G$ available cells and $`m_{it}/G\ge \rho d_{it}/2\ge\rho |A|/(2M)`$, giving the displayed estimate.

Let $C_t$ be the deterministic total number of visits in the stage. Assignments across groups and layers are conditionally independent at this point, so

```math
\mathbb E[2^{-Z_t}\mid\text{past}]
\le\exp(5\kappa C_t-\rho f_t/(4M)).
```

Multiply by the inverse predictable factor before iterating. Use (10) and $`\sum_t C_t\le\rho N/M`$ to obtain

```math
\mathbb E\,2^{-\sum_t Z_t}
\le \exp(-\gamma\rho N/(16M)).
\qquad (11)
```

This calculation never conditions on any later choices or eventual flag sets.

## From the moment to answers

Fix a realized sample without fixing any data bits. The remaining marked data positions form a cube. For each data assignment let $w$ be its number of flagged positions on the cube, for the hypothetical string $z$. This number can depend on the assignment, but $`w\ge\sum_t Z_t-2P`$ at that assignment. The fiber of $C_z$ through it has size at least $`2^w`$ by joint toggling. Only one assignment in the fiber can have true answers $z$, by recovery.

Consequently the conditional probability of true answers $z$ given the sample is at most the mean of $`2^{-w}`$ over its fair data bits. Indeed the mean reciprocal fiber size counts nonempty fibers divided by cube size, and each reciprocal is at most $`2^{-w}`$ pointwise. This works even if flags change elsewhere in the same fiber.

Take the common event $`2P\le\gamma\rho N/(32M)`$, of probability tending to one. On this event the reciprocal estimate costs at most a factor $`2^{\gamma\rho N/(32M)}`$ over the integrand of (11). Integrating with the event indicator gives

```math
\Pr[\text{true answers}=z,\ 2P\le\gamma\rho N/(32M)]
\le\exp(-\gamma\rho N/(32M)).
```

The indicator is common to all strings, so summing over the $`2^Q`$ possibilities proves (9). Conditioning the stage process in advance on having few deletions could have invalidated (11).

## Why the filled words are live

Ignore the address prefix and use the fixed affine permutation in the block. Give every group $G$ records of each of two types.

1. Indexed by cell number within a group, store the **inverse** assignment for that cell in each layer, or a disabled code. Each record uses $`O(r\log(2G))=O_\gamma(\log n)`$ bits.
2. Indexed by label within a group, store its walk start, all moves and $r$ data bits. This takes $`\log M+4k(r-1)+r=O_\gamma(\log n)`$ bits. Zero unused data, including all deletions. No test for deletion is needed at evaluation time.

On a suffix query obtain the first record and select the label at the given layer. Use the group and this label to obtain the second record. Simulate the walk and toggle the background by the indicated bit precisely at the visited cell coordinate in that layer. Each table has $J$ rows. The two successive lookups together cost $`O_\gamma(J)+O_\gamma(n\log n)`$ by [chunk grouping](lower.md#inner-cost), with leading constant independent of $c$. The affine map, layer selection, arithmetic and comparisons cost only $`(\log n)^{O(1)}`$. Since the background costs $o(s)$, take $c$ sufficiently small for the full inner circuit to cost at most $s$ including all negations and constants. The inverse table permits independent choices in every layer at a cost of order $`\log(2R)`$ bits per visit. Encoding an arbitrary cell number among all $J$ at each layer would instead spend order $`\log n`$ bits there.
