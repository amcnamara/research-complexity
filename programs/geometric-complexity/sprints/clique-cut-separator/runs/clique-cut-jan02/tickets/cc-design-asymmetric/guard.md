# Encoding a guarded copy of arbitrary pair data

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [projection](projection.md) · [costs](simulation.md) · [replay](guard.py)

A larger genuine array can force a directed rule, **at one specified reveal**, to expose the information needed for a symmetric rule on the original data. This construction places a four-value record for each original pair in the mask. With the guard present all the records are accurate. The unguarded part lets us specify the observed array without knowing any original third or fourth moments. Separately, an ordered copy preserves every original cut even if the rule stops before any reveal.

## Inputs and dimensions

Use the [registered grid](../../../../MODEL.md#the-registered-test) with $r$ slots, $k=3r$ labels, $`d=\binom k2`$ and unsigned width $w$. Subtract the two fields on each edge, allowing all cancellations. Reject a negative entry. Accept zero. For the rest put

```math
 H=2\sum_{i\lt j}Y_{ij},\quad D_i=\sum_{j\ne i}Y_{ij},\qquad
 h_i=\frac{rD_i}{H},\quad z_{ij}=\frac{r(r-1)Y_{ij}}H .
```

On a genuine input these are inclusion probabilities in any realizing law after normalization. For each $`i\lt j`$ form the four numbers

```math
 p^{ij}_{00}=1-h_i-h_j+z_{ij},\qquad
 p^{ij}_{01}=h_j-z_{ij},\qquad p^{ij}_{10}=h_i-z_{ij},\qquad p^{ij}_{11}=z_{ij}.
```

Reject if any is negative. All are nonnegative on genuine data. Early rejection in the free gap is permitted.

Use $`R=3d+2r+1`$ slots on $3R$ labels. In the following table the last column counts occupied labels per mask.

| Labels | Available | Occupied |
|---|---|---|
| Data labels $`x_i`$ and a pool of dummies | $k+r$ | $r$ |
| One register for each $ij$, four cells $`00,01,10,11`$ and one blank | $5d$ | $d$ |
| Guard $g$ and its alternative | $2$ | $1$ |
| Independent copy with one group per position | $rk$ | $r$ |
| Compulsory padding | $2d$ | $2d$ |

Use zero rows for the rest. The spare count is $`2d+2r+1-rk\ge0`$. Name cell $11$ in register $ij$ by $`c_{ij}=c_{ji}`$. Register bits always refer to their named labels regardless of orientation.

## The background and guard

Define events to be individual data labels and **nonblank** register cells. A data label asserts that its index is present. A cell prescribes presence or absence at its two indices. Events are compatible when they agree wherever both prescribe a value. Two distinct cells in one register are incompatible.

Use a background of partial patterns containing the empty pattern, every singleton and every compatible pair of events. To complete a pattern, use a blank in each unfilled register. With $l$ data labels present take $r-l$ uniformly chosen distinct dummies. Write $b=d+r$. Give each partial pattern unit weight, with extra weight $`\binom{b-1}2`$ on the empty pattern. Denote the total by $`N_b`$ and normalize by it. This fixes **all** moments of the data, dummies and registers up to order two. No incompatible pair can occur.

Give the guard mean $`1/N_b`$. Its pairs with the data and register cells are respectively $`h_i/N_b`$ and $`p^{ij}_{uv}/N_b`$, and its pairs with blanks and dummies are zero. The guard alternative has the complementary mean and joint entries and zero joint entry with the guard. These entries are nonnegative. Each event has background mass at least one before normalization and each prescribed conditional mean is at most one. Each conditional register sums to one and the data means sum to $r$.

**Why this is genuine on every genuine input.** In the proof only, take an arbitrary random old mask. Let $B$ be the $b$ events comprising its data labels and its correct register cells. To include $B$ with guard present while keeping the other moments fixed, subtract the expected signed combination

```math
 \Gamma(B)=\sum_{\{i,j\}\subseteq B}[\{i,j\}]
    -(b-2)\sum_{i\in B}[\{i\}]
    +\binom{b-1}{2}[\varnothing]                                      \qquad (1)
```

from the **unnormalized** background. Brackets mean uniform completion as above. Give the remaining background the guard alternative, add the law of $B$ with the guard, then divide by $`N_b`$. The remainder is nonnegative. Each compatible pair loses at most one unit, singleton weights can only grow, and there is enough empty mass.

The combination (1) has mass one, incidence one at every event in $B$ and joint incidence one at every pair in $B$. All other event incidences vanish. This matches the full pattern through degree two. A blank indicator is one minus the sum of the four cell indicators. Conditional on a pattern, one dummy has mean $`(r-l)/r`$ and two distinct ones have joint mean $`(r-l)(r-l-1)/(r(r-1))`$, with $l$ linear in the data indicators. Thus every needed completed moment is still of degree at most two. This proves the cancellation including all dummy and blank pairs. Although the proof chooses a law to demonstrate existence, the output array is **identical** for all such choices.

## Ordered copy and stopping before the guard

Independently place the original labels in $r$ position groups, one per position. Give option $(p,i)$ mean $`D_i/H`$. The joint for $(p,i),(q,j)$ is $`Y_{ij}/H`$ for distinct positions and distinct labels, zero otherwise. This is the [position construction](../cc-design-closure/transfer.md#arbitrary-original-arrays-by-positions) without its extra deterministic groups. Its law on genuine inputs comes from an independent uniformly ordered old mask. Use products of the means across the two blocks and extend by compulsory and unused labels. This gives the correct degree equations for the full size. Indeed the background and ordered copy have their fixed counts, the guard pair with its alternative totals one in singleton units, and conditioning on the guard preserves the background count. All of this still holds algebraically on the remaining nonnegative arrays.

For any old cut $S$ take every copy of its labels in the position groups and nothing else. Its loss is exactly

```math
 1-\frac{r}{H}\sum_{i\in S}D_i+
       \frac{r(r-1)}{H}Y(E(S))=F(S).
```

Thus any safe terminal at the large root already certifies the old array. Strict loss and equality both survive. The map can send a free input to either side of the new promise. It never requires a new answer for a different representation of the same old law.

## Bit account

All background counts and $`N_b`$ take $`O(\log r)`$ bits. There are $`O(r^4)`$ sparse patterns, and the fixed conditional incidences of dummies are obtained by the two formulas above. Form the counts by enumerating these patterns and accumulating each pair in polynomial bit time. Clear the new array by

```math
 W=N_b\,r(r-1)H^2 .
```

The two factors of $H$ cover the independent products. Every resulting edge value is an integer in $[0,W]$. Use that integer and zero for its two fields. Its width is at most $`2w+O(\log r)`$, fitting the larger grid for all sufficiently large $r$. For example, the registered formula gives $`\Theta(r^7)`$ unsigned width as a function of mask size, since $`\log_2 H_0=\Theta(r^3)`$, $`\log_2 U=\Theta(r^5)`$ and $`w=dJ`$ with $`d=\Theta(r^2)`$. Thus the new width is $`\Theta(r^{14})`$. The constants and ceilings can be generated by integer powering and bit lengths as in [the sprint controls](../../../../controls.py). Finitely many smaller sizes can use a fixed table.

For each edge compute the cleared expression with a bounded number of additions and products once the $`D_i,H`$ and background counts are ready. Use signed intermediates of $`O(w+\log r)`$ bits. With $`N_R`$ the new total bit count, $`O(N_R+R^2(w+\log r)^2)`$ bounded fan-in gates suffice by schoolbook operations, including comparisons, padding bits and selection on early exits. Constants, gates and wire addresses have polynomial generation cost. [Simulation](simulation.md) accounts for the common Boolean or linear decision, including bypass of an arbitrary real lift.

The signed replacement is finite inclusion-exclusion. Compare the moment and cell inversion in [Drton and Richardson, equations (11) and the inversion that follows](https://academic.oup.com/jrsssb/article-pdf/70/2/287/49780251/jrsssb_70_2_287.pdf#page=8). Here the partial patterns have size at most two, including in the completion calculation. Only the conditional data at the guard use the old array.
