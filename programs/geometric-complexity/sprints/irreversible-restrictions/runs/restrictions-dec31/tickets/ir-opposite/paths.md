# One constant-output path can reverse quadratically many independent rows

ADVERSARY · [signed](../../../../../../OBLIGATIONS.md) · Author result. The rates for $G$ and $V$ remain **Open**.

Use the [model and resolved rows](wall.md) of `0e28cc08bf3cb6ec4893d0fe538f7e24df1ef560`. Here are two different tests of the **same** graph. All logs have base two. Here $A$ in the size bound denotes a fixed exponent. Each reversal compares strict signs at two real prices. Ranks use gap rows at the starting price only. Neither test assumes that a changed upstream gate has bounded influence.

1. **Local test.** Split one bit and fix any word $x$ on the first side. At a price where just $x$ on that side ties **all** words on the second, look in an arbitrarily small neighborhood. For $`M\le n^A`$, fixed $`A\ge 4`$, some straight segment with constant scalar output and unique winning word throughout reverses gates of rank at least $`(1/(A-1)-o(1))D_n`$. Pair prices vary. All these gates tie at the central price. Even granting any fixed space of rank $`p\le D_n`$ for free, the rank outside it can reach $`(D_n-p)/(A-1)-o(D_n)`$. In the neighborhood, at least $`D_n\log n-O_A(D_n\log\log n)`$ different gates take both signs on that flat side. This last count is across probes.
2. **Reinsertion test.** Fix the winning field **and** the common pair prices. Split $`1\le k=O(\log n)`$ bits, so $m=n+k$. At a generic center fixing all $k$ to zero let $r$ gaps be strict. If $`r\le n^{\rho+o(1)}`$ for fixed $`\rho\ge 1`$, on a single approach to a wall at least $`(1/\rho-o(1))kn`$ of those very slots must reverse with independent rows on the normal space. This strengthens [the single-challenger count (7)](wall.md) by allowing several tied challengers. The total size $M$ can be arbitrary in this test.

In each case the starting price can be common to all tested tables. Almost all tables work up to the indicated asymptotic slack. In the first test the graph could already be adapted to the pair prices. Only the second test isolates strict slots while holding all retained prices fixed.

## A counting rule for actual changes

Use a price where the winning score is linear on an open side, and a boundary point where the competing linear scores in a list tie it. Work in the indicated price space, possibly after taking a derivative. Let $U$ be the span of those competitor gradients **minus** the winning gradient. Take the boundary point generic among prices with these ties and no other winning scores. Thus every resolved gap row vanishing there belongs to $U$. The tied equations define $`U^\perp`$ and the other inequalities are strict. In the fixed-price version we choose the common parameters generically first, as justified below.

Approach the point from the open winning side, with a stable sign record for the last short interval. A compatible resolution $`\tau`$ works at the boundary by continuity. The span of its tight rows **equals** $U$. Indeed the linear output for the word agrees with the winning linear form if the probe is generic, since it then has an open neighborhood of validity. Any direction annihilating the tight rows allows small steps of either sign in that same weak resolution cone at the boundary. Every competitor stays below the linear output for both signs. Its difference therefore annihilates that direction. This proves the reverse inclusion.

Use one generic starting word $`\sigma`$ on the same open side. At ties on the approach choose the old bit. Let $R$ be the indices with opposite strict signs. Let $I$ be the indices of a basis of the tight rows at the boundary in the final word. By [triangular substitution](Switch.lean),

```math
 U\ \subseteq\ \mathrm{span}\{d_i^\sigma:i\in I\cup R\},
 \qquad |I|=\dim U. \qquad (10)
```

A tie at the start has zero row and contributes nothing. The calculation permits simultaneous switching, signed cancellation and arbitrary reads of every wire.

Suppose a family has $`g^N`$ tables. Each has $`\dim U\le L`$. We may project (10) to a fixed linear space of readings and retain just the $r$ potentially nonzero reference rows there. Assume each space of dimension $d$ in the projection contains the projected $U$ for at most $`g^d`$ tables. Give away a fixed subspace of dimension $p$. Then the number of tables on which the projected rows of actual reversals have rank at most $h$ modulo the free space is bounded by

```math
 g^{p+h+L}\sum_{j=0}^{\min(r,h+L)}\binom rj. \qquad (11)
```

Indeed select the basis of reversals modulo the free space and add the indices in $I$ that survive projection. They need not be the same on different paths. Count the possible index sets and apply the assumed bound to each resulting span. The cost of the final tight rows is essential even for an exact scalar.

In both applications $`g=\lfloor n/\log n\rfloor`$, $`L=O(N/\log n)`$, and $`N=n^{b+o(1)}`$. If $`r\le n^{a+o(1)}`$ with $`a\ge b`$, the log of (11), for $`0\le h\le N`$, is at most

```math
 \big(p+(1+a-b)h+o(N)\big)\log n. \qquad (12)
```

Use $`\sum_{j\le l}\binom rj\le(e r/l)^l`$ for $`1\le l\le r`$, bounding $`l\log(N/l)`$ by $`O(N)`$. If $l$ exceeds $r$, use $`2^r`$. Since $`\log g=\log n-O(\log\log n)`$, every fixed positive fractional shortfall from $`(N-p)/(1+a-b)`$ leaves a vanishing fraction of tables. One may let that shortfall tend to zero sufficiently slowly.

## Local test with free pair prices

Take $`c=(a_*,0,0,L_x(a_*,0))`$ with $x$ the unique winner for $`a_*`$. In the derivative at $c$ use directions $`(\delta a,b,J,s)`$ where $`L_x(\delta a,J)=0`$. Choose $`\delta a=0`$ if $x$ is zero, otherwise put $`-J\cdot p(x)`$ in a single position selected by $x$ and zero elsewhere. Then the derivative is

```math
 \max(0,s+h_n(b,J)).
```

So the open side $`s+h_n(b,J)\lt 0`$ is convex and the output there is zero. Choose **any** generic starting direction there. End just inside the same side at a generic point near a selected boundary price, for instance by decreasing the offset slightly with a generic inward perturbation. Take a straight segment. All finitely many direction segments can be scaled by one sufficiently small positive number and added to $c$. The strict slots at $c$ then stay strict throughout. All ties there follow their directional graph exactly, by induction on the gates and boundedness on the finite union of compact segments. The parent value is constant on each segment. In particular the observed ranks are on a linear slice of actual comparison rows, which can only decrease rank.

### Many orders with few tied words

Use the [overlapping selector blocks](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md) of `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e`. The following change permits repeated ranks. Divide $`n-O(\log^2 n)`$ data bits as equally as possible into $`q=\lceil\log n\rceil`$ blocks $`I_r`$. Reserve enough other bits for one mode $`z_r`$ and a binary count $`c_r`$ of up to $`|I_r|`$ per block, with zero padding bits $v$ as needed. Write $`u_r`$ for the block sum and $`J_r`$ for the set of **later** data bits, distinct from the price vector $J$. Impose a large negative multiple of the penalty

```math
 H_0=\left(\sum_r z_r-1\right)^2+
 \sum_r\left[(u_r-z_r-c_r)^2+z_r\left(c_r+\sum_{l\lt r}u_l\right)\right]+\sum_i v_i.
```

Dropping constants is harmless, since $s$ is free. At zero penalty there is one active mode $r$, a single selected bit $`i\in I_r`$, no earlier data bits and arbitrary later payload. Other counts are uniquely determined. This follows term by term by nonnegativity, and every such payload extends. The quadratic prices are legal after replacing squares of bits by themselves.

Give every selector $`i\in I_r`$ an arbitrary bin label $`z_{ij}\in\{1,\ldots,g\}`$ for each $`j\in J_r`$. Empty bins are allowed. The number of entries is

```math
 N=\sum_r |I_r||J_r|=D_n-O(D_n/\log n).
```

Set within-block pair weights to one. Working backwards in $r$ with all later pairs already positive, set

```math
 B_r=1+\sum_{\{j,l\}\subseteq J_r}w_{jl},\qquad
 w_{ij}=B_r-\sum_{l\in J_r,\ z_{il}\lt z_{ij}} w_{lj}
              -\tfrac12\sum_{l\in J_r\setminus\{j\},\ z_{il}=z_{ij}}w_{lj}.
```

These weights are positive. Use the score $`\sum_{i\lt j} w_{ij}x_ix_j-\sum_r B_r z_r\sum_{j\in J_r} x_j`$ on data and modes, with the penalty multiplier greater than the total pair weight. In mode $r$ with selector $i$, a later pair in different bins contributes minus its weight if the later bin member is selected without the earlier one, zero otherwise. Within a bin the contribution is minus half the weight for unequal bits and zero otherwise. Thus exactly the prefixes of complete bins tie, including the empty payload. Set $s$ so the best score ties zero. There are at most $`L=n(g+1)`$ winning words on this side. Generic perturbation preserving exactly that face is now allowed.

### Why overlap costs each dimension only once

For a proposed $d$-space $W$ of rows containing $U$, let $`W_r`$ be its subspace zero on all earlier cross blocks $`I_l\times J_l`$ with $`l\lt r`$. Project $`W_r`$ to $`I_r\times J_r`$, of image dimension $`d_r=\dim W_r-\dim W_{r+1}`$. Thus $`\sum_r d_r\le d`$.

For each $i$ in the current block, subtract its empty-payload normal from each of its prefix normals. Sum these differences over selectors in the block and thresholds $`1,\ldots,g`$, including repeated prefixes. This vector is in $`W_r`$. Earlier data bits are zero. On the current cross block its entry at $`(i,j)`$ is exactly $`g+1-z_{ij}`$, since only the row for $i$ contributes. Later blocks can carry arbitrary extra entries. The image contains at most $`g^{d_r}`$ vectors of this grid, by projecting to independent coordinates. Multiplying gives at most $`g^d`$ tables. [Grid.lean](Grid.lean) proves the grid bound for any injectively embedded finite alphabet.

Apply (11) to the unprojected derivative rows with $`r\le M`$, $`a=A`$ and $b=2$. This proves the local rank claim. For the count of distinct gates, let $f$ gates take both strict signs on the open zero side. Fix a single legal choice for every other gate there, including ties. There are at most $`2^f`$ words on that side with this convention. Each word and at most $L$ tight indices specify the span $U$ itself by the equality preceding (10). For each such span there are at most $`g^L`$ tables. Consequently

```math
 g^N\le 2^f g^L \sum_{j=0}^{\min(L,M)}\binom Mj,
 \qquad f\ge D_n\log n-O_A(D_n\log\log n). \qquad (13)
```

This uses $`L=O(D_n/\log n)`$. Counting the entire generic tie record as unconstrained would lose the estimate for large polynomial degrees.

## Reinsertion test with the retained prices fixed

Use $n$ retained bits and $k$ split bits. For a split subset $T$ the score on a retained word $y$ is

```math
 L_y(a,J)+\sum_{j\in T}(s_j+d_j\cdot y)+
             \sum_{\{j,l\}\subseteq T} R_{jl}.
```

Here $`d_j`$ is a star and $`R_{jl}`$ is a split-pair price. Let $E$ be the price subspace with $`a=J=0`$. Choose $q$ generic in the open part of $E$ where all scores for nonempty $T$ are negative. Let $S$ be its strict slots. Every resolution respecting them has all other rows zero on $E$. Fix one generic $`(a,J)`$ with all pair prices strictly positive and with a prescribed unique winning word $x$ for the empty split. Choose it once for all the finitely many tests below.

Each split singleton $j$ receives its own arbitrary assignment of the $n$ bits to $g$ bins. For each retained pair, charge its positive price to the later bin endpoint, or half to each endpoint in the same bin. Set $`a+d_j`$ to the negatives of those total charges. The same two-bit identity as above makes exactly the complete bin prefixes optimal for that singleton. Choose $`s_j=L_x(a,J)`$ so they tie the empty-split score. Use a sufficiently negative common $`R_{jl}`$ to exclude every larger split subset strictly. The choice exists by finiteness. This uses only actual translates.

For each table, the differences of the winning gradients from the empty-split winner span $U$ with $`\dim U\le L=k(g+1)`$. Its projection to $`E^*`$ is injective. Indeed for a given singleton the distinct prefix vectors with appended coordinate one are independent by consecutive differences and disjoint nonempty bins. Different singletons occupy disjoint star and offset coordinates. Hence every small change of $`(a,J)`$ admits a compensating change of the split prices preserving the ties. A formal row outside $U$ either varies along the tie-preserving directions in $E$, or is a combination of the tied differences plus a nonzero row on $`(a,J)`$ alone. Avoid the latter zeros in the common generic choice, then avoid the former at each table. All inactive inequalities remain strict on relatively open sets.

For a boundary price $w$ so obtained, take the path $`w+tq`$ for $`t\gt0`$. The winner stays $x$ in the empty split, with constant value. At large $t$ all tables have the same resolution since the strict slots agree and the remaining rows read only $`(a,J)`$. At small $t$ take a stable resolution. If a formal row vanishes throughout the last interval it lies in $U$ and vanishes at $q$. Genericity of $q$ makes its restriction to $E$ zero, so the row itself is zero. Thus the open-cell argument for (10) applies. One can use a common large starting **price** $`(a,0,J,0,0)+t_0q`$ in coordinate order $`(a,d,J,s,R)`$ and join it directly to each small-end probe. Both endpoints have the same strict winner and retained prices, so this straight segment works too.

In (10) project onto the star coordinates of $E$. Only the $`r=|S|`$ strict slots can contribute. Summing the projected singleton normals over thresholds $`1,\ldots,g`$ gives a full $`k\times n`$ table of complementary bin numbers as before. Thus $`N=kn`$, the grid bound applies, and (12) with $`p=0`$, $`a=\rho`$, $b=1$ proves the claimed rank of strict reversals. The proof grants every later response to the adversary, including changes that never reach the final linear output.

## Which result could pay for a child?

Use either actual fixing center from [the one-bit test](wall.md). With several splits use $q$ above, differentiate with all split terms set to zero, and keep all retained prices. The child is exact on the whole smaller space and costs at most $M-r$. The reinsertion test alone cannot increase the elementary $`r\ge kn+k(k+1)/2`$ from injectivity. It shows how much of that budget has to respond on one path.

For the local test let $`P_0`$ bound the maximum reference rank of the actually reversed rows **outside** the strict set of one chosen fixing, across the specified probes. All rows in this bound are read on the local slice at $c$. With $m=n+1$ and $`M\le n^A`$ the same child satisfies

```math
 M-M'\ \ge\ r_0\ \ge\ (1/(A-1)-o(1))D_n-P_0. \qquad (14)
```

This criterion uses one path per witness. In particular with $`M\le n^{3+o(1)}`$, the coefficient is $`1/2-o(1)`$ by (12). At record lows tending to zero for cubic or near cubic, each of the two fixing sets would have $`o(D_n)`$ strict slots. Even after discarding their union, **one** path would still reverse shared rows of rank at least $`(1/2-o(1))D_n`$. The union is used only to identify common survivors. Bounding their contribution by a sufficiently smaller fraction could force one deletion of order $`D_n`$. The tests alone do not give that upper bound or growth beyond rank.

## Checks and comparison

The [reviewed comparison record](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` encodes all faces via bits and tied rows. The [generic tight span](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` concerns a single incident execution. The overlapping-orders source above supplies the legal mode and count bits. Here half charges cut the tie rank, and the grid projections count actual sign changes against one reference, on one open side. These are author deductions. No independent review or priority conclusion is claimed.

[Grid.lean](Grid.lean) verifies the finite grid estimate including extraction of independent coordinate functionals. With Lean 4.19.0 the only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The table exposures, span argument, path construction and asymptotics are hand proofs. [bins.py](bins.py) checks all 4,096 tables on three two-bit blocks with 172,032 payload subset tests, including interference in later blocks. The fixed-price test checks 81 rows on four bits with 1,296 subsets, giving 6,561 ordered pairs of rows by product. It does not simulate a minimum graph.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-opposite
python3 -B "$d/bins.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean"
)
node graph/github_math.cjs "$d/paths.md"
```
