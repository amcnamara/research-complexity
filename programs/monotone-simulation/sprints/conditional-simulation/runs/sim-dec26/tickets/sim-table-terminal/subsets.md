# The winning entry may price a different subset

Use [the original quantifiers](counts.md). Each $`E_j`$ is fixed before the graph but can be different, overlap arbitrarily and be much smaller than $F$. The proof may depend on the entire graph. Even grant entry $j$ free access to **both signs of every position outside** $`E_j`$ for this lower bound. Assume its remaining positive access for each cheap partial evaluation is as in (2), with $`k_j`$ queries and polynomially many mechanisms in total.

Let $l$ be the number of occupied dyadic scales of $`m_j`$. For all sufficiently large orders a complete list requires at least one entry with

```math
k_j\ge c\,\frac{m_j}{l\log_2 M},\qquad 1\le l\le 1+\lfloor\log_2 M\rfloor
\qquad (14)
```

for an absolute $`c\gt0`$. The extra factor $l$ is a cost of the following layout. A bounded range of size ratios gives the same order as (5) at the winning size. We do not claim optimality for growing $l$. The proof also works on one fixed star forest by the cited placement.

## Groups of several sizes

Choose a small absolute $`\eta\gt0`$. For each occupied scale $`u=2^i`$, covering $`u\le m\lt2u`$, take

```math
H_u=\lfloor\eta u/l\rfloor
\quad\text{groups of size}\quad
2d_u=2\lceil M/u\rceil .
\qquad (15)
```

Use disjoint groups across **all** scales. Their total size $B$ is at most $`4\eta M`$. Place these positions by a uniformly random permutation of $F$. Require at least $`d_u`$ ones in **each** group. For low samples put exactly $`d_u`$ uniform ones in every such group independently.

The AND of the thresholds is realized by **one** fixed graph layout for each placement, for every word on the groups. Indeed [the linear-size placement for one threshold](https://github.com/amcnamara/research-complexity/blob/5d4f7863ce58f98825ebe91c7fd48d45dbc98e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest/law.md#why-the-physical-layout-fits) applies separately to the binary counts within the groups. Summing the linear bounds and including the final AND still costs $`O(B)`$ gates in the layout verifier. Keep each used center as one singleton and each used leaf as its value-one record, using a fresh zero record. Gate compatibility and the output restriction allow exactly the subwords meeting the conjunction. By increasingness this is equivalent to the supplied word meeting it. For small enough $`\eta`$ the initial vertices number at most $`V/64`$. Fill to $K$ parts with joined singletons and use independent spares meeting representatives in at most $`K-2`$ parts. The core has at most $`K+V/64`$ vertices. There are at least $`K-V/64`$ added singletons and $`V-K-V/64`$ spares. Thus even with every group bit high the core has fewer than $`N/3`$ links, and with them all low the available links exceed $`2N/3`$ by counting the joined singletons and optional spare links. Fix exactly $`w-B/2`$ ones off the groups. Unused forest positions are fixed as dictated by this layout and count toward mask costs when requested.

## Conditioning one entry at a time

Fix $E$ of size $m$ and its scale $u$. A group is usable if both of its two prescribed halves contain a member of $E$. Under independent membership with probability $`m/M`$, the chance per group is at least $`(1-e^{-1})^2\gt1/4`$, independently between groups. Conditioning on exactly $m$ members has cost at most $`M+1`$, since the binomial mass at its mean is a mode. This conditional law of occupied slots is that of the random placement. In particular

```math
\Pr[\text{fewer than }H_u/8\text{ usable}]
\le (M+1)\exp(-H_u/32).
\qquad (16)
```

This uses the half-mean binomial lower tail, also for independent success probabilities bounded below by $`1/4`$. The endpoint $`m=M`$ is deterministic. Since $`H_u\ge\eta m/(4l)`$ eventually, we may fix **one** placement simultaneously good for the whole polynomial list.

For this entry pick one member of $E$ in each half of each usable group by position alone. Expose all other bits, and the sum of the two chosen bits. A sum of one occurs independently with probability

```math
2\binom{2d_u-2}{d_u-1}\big/\binom{2d_u}{d_u}
=d_u/(2d_u-1)\ge 1/2.
```

With failure probability at most $`\exp(-H_u/128)`$ at least $`r\ge H_u/32`$ such pairs are active. Indeed there are at least $`H_u/8`$ trials and the probability of losing half the mean is at most the exponential of minus one eighth of the mean. Conditional on what was exposed, active orientations are independent fair bits. All signs outside $E$ are now fixed. Missing one pair leaves its group below threshold regardless of additions at other active pairs. Thus the precise hypotheses of [the crossing test](counts.md#crossing-with-the-exact-upper-weight) hold since $`r\ge\eta m/(128l)`$ and $`b+g+2=o(m/l)`$.

For the fixed layout the probability that this entry wins is at most

```math
e^{-H_u/128}
+\max_{H_u/32\le r\le H_u}
2^{-r} R\,(m+1)^{b+1}(r+1)^{2k}.
\qquad (17)
```

If every $`k_j`$ violates (14) with sufficiently small $c$, the second term is exponentially small in $`m/l`$, since $`(b+1)\log(m+1)=o(m/l)`$. Summing over polynomially many indices leaves total probability below one. Each conditional experiment analyzed the **same** low distribution. It does not require the chosen pairs, exposures or winners of distinct entries to agree.

Alternatively use (15) over **all** scales from the start, with $`l=1+\lfloor\log_2 M\rfloor`$. Then the law including the random placement precedes even the price sets. Include (16) in the failure bound for each set. This yields (14) with this larger $l$. Neither version fixes a set after seeing the input.

## A bounded number of arbitrary weights

There is also a smaller range requiring **no bound on numerical precision**. For each fixed outside, cheap $T$ and paid mechanism fix $k$ lists of arbitrary nonnegative real weights on $E$. Assume that from a successful orientation, increasing all $k$ weighted sums while avoiding $T$ suffices for acceptance with that mask. This includes positive use of arbitrarily many threshold comparisons of those same sums. The lists here must be fixed before the active orientations, without adaptation to the sum values.

If $`k\le g+1`$, on $r$ active pairs as above there are at most

```math
R\left(\sum_{i=0}^b\binom mi\right)(2r+1)^{2k}
\qquad (18)
```

winning orientations. Remove the active positions of $T$ from each ordered list and sort the rest of the active positions by nonincreasing weight with fixed ties. For an orientation let the prefix stop **just before the second zero** in this order. There are at least two available zeros. Every active high must lie in at least one such prefix.

Indeed, if a high $e$ is missed by all prefixes, for each sum there are at least two zeros outside $T$ of weight at least that of $e$. Choose one avoiding its partner. Delete $e$, add the union of these choices and complete to $`g+1`$ distinct added zeros still avoiding the partner and $T$. There is room by $`r\ge b+g+2`$. All sums dominate the original ones. The word misses that pair and has weight $q$, a contradiction. The same proof with no sums just fills after the deletion.

Record each prefix length and its single exceptional zero, with a null symbol allowed. Their union after those exceptions is exactly the high set. This proves (18) and excludes such bounded mechanisms also in (17), since $`g\log M=o(m/l)`$. This argument uses monotonicity **in the sums**. Without it a single real sum with distinct binary place values can distinguish every subset, and the gate cost of its decoding becomes essential.

[Finite occupancy, conditioning and weight checks](subsets.py)
