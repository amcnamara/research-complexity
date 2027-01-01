# A direct payment on the actual two support lists

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author deduction.** Fix the outer body of [initial blocks](../../reports/2027-01-01-patches.md#one-fixed-outer-body-from-all-initial-blocks) at `8bd9ff454d74f5863d36d87f713f1431b28a03a7` throughout. Here is a way to pay one signed decrease, including its nonnegative excess, directly on that lift. A Boolean certificate on the packed outputs pays **once per wire even with arbitrary sharing**. The certificate can restrict the required winners. The payment always uses all marked facets and a single cone. The missing case is polynomial cost for all winners together.

## Actual coordinates

Use $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$. The pure masks are the $r$-subsets of the labels. Their pair indicators generate $K$. Let $W$ be the cone of readings nonnegative on every [direct word loss](../../../../../objective-mixtures/MODEL.md). The body $H$ is the [flags lift](../tp-escape/flags.md) with the [separate comparisons](../../reports/2027-01-01-forced-bits.md#one-outer-body) and the **bounds of the grid** at [`aacbdcb52`](../tp-escape-residual/grid.md#statement),

```math
 H_0=d!\,2^{k(d-1)},\quad U=2^{\lceil d(d+1)/4+d\log_2(8H_0)\rceil},
 \quad J=\lceil\log_2(4H_0U+2)\rceil,\qquad L=2^J .
```

Use $s$ copies of the comparison graph. Write $p$ for the total lift inequalities, two per retained maximum, counting the full-dimensional coordinate summand. This is a supplied cost and may exceed $`\mathrm{xc}(H)`$. Each rounding bit and signed magnitude output bit $t$ at scale $A$ has distinct tests $`\max(t,0)`$ and $`\max(A-t,0)`$. The zero branch of each gives one of two slots. Use the original nonnegative flow lift. Its positive total at every gate and its gap identity give a factorization of the whole facet slack at the vertices of interest,

```math
 S(F,z)=\sum_{i=1}^p \Delta_i(F)s_i(z).
```

Here $`\Delta_i(F)`$ is the branch gap at the facet normal and $`s_i(z)`$ is the flow in a fixed maximizing allocation at a strict exposure. A facet is marked if its normal is outside $W$. A winner is a vertex winning on a relatively open set of mixtures. Fix a sublist $`Z'`$ of these vertices. The two binary lists are

```math
 x_i(F)=\mathbf1_{\Delta_i(F)\gt0}\quad(F\text{ marked}),\qquad
 y_i(z)=\mathbf1_{s_i(z)=0}\quad(z\in Z').
```

The permitted rectangle for slot $i$ is precisely $`x_i=1,\ y_i=0`$. Only the flows at the winners can be chosen. They are fixed across all marked normals.

## From bits to an increasing circuit

For a successful copy write $`v_j`$ for the signed output vector at round $j$ and $`Y_j=\sum_{i\le j} L^{d-i}v_i`$ for the initial packed integer ray. The last active round is the last one at positive scale. Every successful copy terminates within $d$ rounds. Use the following facts from [the grid proof](../tp-escape-residual/grid.md#2-why-the-grid-can-be-fixed-before-seeing-the-witness) and [the truncation argument](../../reports/2027-01-01-patches.md#one-fixed-outer-body-from-all-initial-blocks).

* Every nonzero direction has a successful copy. On any copy whose rounding bits are endpoints through all active rounds, the rational approximation guarantees hold through termination.
* For each integer form of one-norm at most $`H_0`$, every initial block has either zero reading or the original sign. At the last active round the signs agree including zeros. Thus true prefixes belong to $K$, and the last active prefix at a marked normal lies outside $W$.

Suppose Boolean tests $`T_j`$ on the output bits through $j$ have the following properties. They can inspect the whole sequence of initial vectors.

1. If $`Y_j\notin W`$ on any successful copy at a marked facet through its last active round $j$, the test rejects.
2. For each $`z\in Z'`$ there is a strict genuine exposure and a successful copy there on which every test through its last active round accepts.

No binary requirement at later zero scales is used. These conditions give one monotone circuit accepting all $x$ and rejecting all $y$, of size

```math
             b=O\left(dp+s\sum_{j=1}^d(1+|T_j|)\right).              \qquad (1)
```

To prove it, in the indicated copy of each winner use the zero branch whenever maximizing at the separate comparisons, and otherwise allocate to a maximizing branch, in reverse order. Positivity of the gate totals makes the following table exact. Read the two zero-branch slots in the order of the two tests above.

| Situation | On gap input $x$ | On chosen winner input $y$ |
|---|---|---|
| Positive scale, bit zero | $`(0,1)`$ | $`(0,1)`$ |
| Positive scale, bit equal to scale | $`(1,0)`$ | $`(1,0)`$ |
| Interior bit | $`(1,1)`$ | unused on the chosen copy |
| Zero scale | $`(0,0)`$ | $`(0,0)`$ |

On a copy, take the OR of these contradictions.

* Some rounding or output pair has both entries one.
* At some prefix, every bit pair through that length has at least one entry one and the rejecting output of $`T_j`$ is one. Compute the output and its complement in parallel using the two literals of each bit. A negation swaps the wires and AND and OR use each other's dual on the complement wires.

Take the AND of these copy outputs. On a marked row, every copy either violates the endpoint requirement or supplies the terminal contradiction by property 1. On a winner, the designated copy has no contradiction by property 2 and the presence guard excludes every longer prefix. The other copies have no bearing on this rejection. All operations on the *actual inputs* are monotone. Prefix guards can use all bits again at each step within (1). Taking OR across successful histories at one winner would have the wrong quantifier.

## Accounting for the whole circuit

More generally take any such monotone binary circuit with $b$ gates, simplifying constants first. Let $`t_v(F)`$ be the Boolean value at wire source $v$ on a marked input. For a fixed winner input put one unit of demand at the false output. Sum incoming demands at each gate and process it once.

* At a false OR send the full demand to each child.
* At a false AND send the full demand to one false child selected only from the winner input.

Denote total demand at $v$ by $`q_v(z)`$ and demand sent from $v$ to a child $u$ by $`q_{vu}(z)`$, counting repeated wires separately. Only false nodes receive demand. On a row $F$ the excess of sent value over received value at a gate with children $u,w$ equals

```math
 \begin{aligned}
 (t_u+t_w-t_v)q_v &\quad\text{at OR},\\[0pt]
 (t_u-t_v)q_{vu}+(t_w-t_v)q_{vw} &\quad\text{at AND}.
 \end{aligned}
```

These are at most two nonnegative products per gate. Summing over gates cancels internal values exactly. Since $`t_{\rm out}=1`$ on the marked list, the remaining identity is

```math
      \sum_{i=1}^p x_i(F)q_i(z)=1+E(F,z),\qquad
                    \mathrm{rank}_+(E)\le2b .                        \qquad (2)
```

Each left product lies on the required rectangle because a demanded input is false at the winner. This gives [the common cone](../tp-price-shrink/supports.md#a-separation-problem-with-one-shared-cone) with at most one real dimension per slot and at most $2b$ nonnegative generators. Path counts and coefficients may be arbitrarily large. No weight discount or convexification over solutions occurs.

For a direct physical realization, extend each left product by zero to unmarked rows. Replace old term $`\Delta_i s_i`$ by the average of

```math
               (\Delta_i\pm t x_i)(s_i\mp t q_i).
```

For one sufficiently small common $`t\gt0`$, the signs are legal by the supports on finite lists. Add the products of $`t^2 E`$ on marked rows alone. The result is the entire shifted table with common shrink $`t^2`$ at width $`2p+2b`$. Empty lists need no test. This is the explicit version of the [gate comparison](../tp-price-shrink/gate.md) at `5a5b53d018223b85aba43807c22c47d54577c76b`. The relation of monotone Boolean circuits to linear programming was already given by [de Oliveira Oliveira and Pudlák, CCC 2017, Section 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.3/LIPIcs.CCC.2017.3.pdf#page=4).

By [facet shrink](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column), the resulting inner body lies inside $H$, contains $`Z'`$ and avoids all marked facets. A single finite dilation pays all word translations. At **every mixture** where some retained vertex wins, the inner and outer supports agree, so supporting multipliers of the outer lift pay all word and vertex columns including ties and strict losers. The inner lift and outer lift are both charged, at most $`3p+2b`$ in total. A conclusion about all of $B$ requires coverage of all mixtures. Even then no upper bound on $`V(C_n)`$ follows.
