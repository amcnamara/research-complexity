# Several observed edges and the price of a shared switch

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate for the [full signed test](../../../../MODEL.md). Use the [selected-law model](edge.md#precise-interface) at `4545d3ef2d38528abeddfb005a083565cbbefdb0`, allowing each private block to read the raw fields of **any** $a$ edges, besides all decoded pairs and the common vector. With

```math
                   a\le r/(128\log_2 r)
```

the cost is still $`\exp(\Theta(r))`$. The lower bound needs completeness only on inputs of a single integer mass having a **unique** representing measure of support $`O((a+1)\log(a+2))`$. It allows arbitrary private real choices and statistics of unbounded order. It does not include dense direct bit inequalities. We give a different treatment of those separately.

## Preserving a list of integer readings

Take nonnegative integer weights on finitely many atoms. Prescribe the sums of $d$ binary features, including one constant feature. The measure is a convex combination of integer measures with exactly those sums and support at most

```math
                       8d\log_2(4d).                              \qquad (1)
```

Indeed if the support size $s$ exceeds this bound, then $`2^s\gt(s+1)^d`$. At the bound this follows from $`(4d)^8\gt 8d\log_2(4d)+1`$ and the ratio increases thereafter by logarithmic differentiation. Two subsets have equal feature sums. Subtract their common part. Both remaining sets are nonempty by the constant feature. Move along the difference of their indicators in both directions until the first zero in each direction. Both step lengths are positive integers and both supports shrink. Mix the two endpoints in inverse proportion to the step lengths, then recurse. This retains the full measure in the average even for features outside the list.

This is the subset collision in [Shmonin, 2007, Theorem 5.2, pp. 53–54](https://www.epfl.ch/labs/disopt/wp-content/uploads/2018/09/Shmonin2007.pdf#page=61), compare [Eisenbrand and Shmonin, 2006](https://doi.org/10.1016/j.orl.2005.09.008). We need the two opposite moves and use a loose constant. Duplicate feature columns cause no difficulty.

## A common integer scale

Write $`l=\lfloor r/2\rfloor`$. Work first at mask size $l$ on $3l$ old labels with $`m=\lfloor l/4\rfloor`$ disjoint groups of five as in [the anchor placement](../cc-marginal-coupling/coupling.md#placing-the-trades) at `40d790857fd93590e367000b2fee15cab73212bc`. Use $`B=2^{l^3}`$, the old mass $`M\le 2^{3l}B^{14}`$, signed measures $Q$ of (2), genuine columns $`P_z`$ of (3) and repairs $`R_\nu`$ of (5) there. The following scaling works also for any sufficiently large old size $l$ used below.

There is one integer $K$ with $`\log_2(KM)=O(l^3\log l)`$ making **every atom weight** of these measures integral after multiplication. In [the correction calculation](../cc-marginal-coupling/faces.md#all-completions) choose one nonsingular incidence minor for each number of fixed indices from zero to $m$. The tight families at the same number are isomorphic by a label permutation, since every variable has one literal of each polarity. Use permuted copies of these bases. Let $D$ be the product of their absolute determinants, each at most $`\binom{3l}{2}!`$. The initial padded measures in [the reserve construction](../cc-marginal-coupling/faces.md#integer-pairs-with-reserves-on-every-tight-mask) are integral before correcting the array. The column corrections also solve for integral right sides using the prescribed minor. Thus all the weights in the center measures, $Q$ and $`P_z`$ have denominators dividing $D$. In the two repairs the extra denominator divides $`B^6`$. Take $`K=D B^6`$. The same argument permits any further polynomial factor.

## Forcing the shared readings separately in each block

Append $`L=r-l`$ pairs of new labels. Choose one label from each pair by independent fair bits. Leave the remaining $L$ labels unused. Write $`E(q)`$ for the product extension of an old measure $q$, multiplied by $`K2^L`$. This is a linear map also on signed measures. Each pair reads a multiple of an old pair, singleton or total, or zero. In particular all comparison vectors fit the grid, and the old negative cut on old labels alone has its loss multiplied by $`K2^L`$. The mass and singleton normalization used here is exact since each new mask has size $r$.

Fix a block and let $b$ of the new positions have a label on some observed edge, so $`b\le 2a`$. For each genuine comparison $q$ extend $Kq$ just to these positions, with one copy of its weights for each of the $`2^b`$ choices. Use (1) on the mass and the observed edges, with $`d\le 1+a`$. For large $r$ there are at least $`8d\log_2(4d)`$ unused positions. In each resulting measure assign a different unused position to each atom. Set its bit to one on that atom alone and put zeros elsewhere. Multiply the weights by $`2^{L-b}`$. Independently flip any subset of these $`L-b`$ positions on **all** atoms together.

Each resulting array has the right mass and observed entries. Copy their actual observed bits, cancellation included. The law is forced. Each designated position has a label indicating the event of its own atom, even after a flip. These events are pairwise disjoint by their zero intersections and exhaust the mass by their singleton readings. On each event every label is pinned by its pair with the indicator. Thus the shared vector for this law works. Average uniformly over flips and then over the thinning decomposition. Each original atom receives independent fair bits on the remaining positions in this average. We recover $`E(q)`$ exactly. Convexity at the fixed observed pattern gives the block the desired vector for **that** measure. No correctness of the separator at intermediate fractional inputs is needed.

## Applying the count

Each block meets at most $2a$ of the five-label groups on old labels. Freeze the outside indices as in [the column argument](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift), leaving $`h\ge m-2a`$ untouched. The hidden trades use those groups only. The signed row, genuine columns and two repairs have the same observed bits within that comparison. Indeed the remaining edges involving new labels read only constant singletons and mass. The mandated lifts of the columns can be fixed before the remaining row indices. All signed comparisons remain affine after applying $E$ and the shared readings. In particular any valid affine reading $F$ that separates $`E(Q)`$ at its signed vector must satisfy

```math
                 F(E(P_y))\gt B^3 F(E(P_z))
```

for each one-hit competitor $z$, by averaging the two repairs. Here the shared vector is included in the argument of $F$. The [physical score argument](../cc-marginal-coupling/coupling.md#from-private-choices-to-physical-inequalities) applies literally. With $`\rho=3/2^{3/2}`$ each block with $`s_j`$ inequalities rejects at most a fraction $`3(s_j+1)\rho^{-h}`$ of disjoint pairs at the one proposed signed vector, unless already above the claimed cost.

Retain rows with $`|x|\gt 2a`$. Under uniform disjoint pairs the row size is binomial with mean $m/3$ and variance $2m/9$. Thus we retain $`1-o(1)`$ of the pairs. Every retained row has a free selected index for each block, so there is a one-hit competitor. A constant score cannot win and a block of equations alone cannot reject. Therefore $`6\sum_j s_j\ge(1-o(1))\rho^{m-2a}`$. The upper bound is [the central cone description](edge.md#inserting-the-forced-columns).

## Extra unrestricted shared coordinates

Let $q_0$ blocks of total size $s$ use up to $a$ raw edges each, and allow $b$ extra real coordinates with no prescribed value. For fixed input and true shared statistics project each block onto these $b$ coordinates. Helly's theorem makes simultaneous feasibility equivalent to feasibility of each subfamily of size at most $b+1$. Use one private copy of those coordinates per subfamily with the original private inequalities. This also preserves rejection for every proposed common vector. The result gives

```math
 a(b+1)\le r/(128\log_2 r)
 \quad\Longrightarrow\quad
 (1+s)(1+q_0)^{b+1}\ge \exp(\Omega(r)).
```

For polynomially many polynomial-size one-edge blocks, at least $`\Omega(r/\log r)`$ freely shared coordinates are necessary even with all true statistics available. This quantifies why the [paid union of fixed branches](edge.md#the-cost-of-switching) changes the model. This conclusion uses the thinned calibrations or full completeness. The two-mask-only lower bound in [the one-edge result](edge.md) alone does not imply this tradeoff for extra variables.

## Checks and scope

[thin.py](thin.py) checks the exact averaged measure and reconstructs 1,536 unique laws on three projections involving two raw edges, including a touched new position. The full option checks 393,216 laws. [Thin.lean](Thin.lean) checks preservation of a prescribed sum, the two-endpoint identity and zero mismatch. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The general decomposition, scale, counting and switching bounds are manual. No uniform construction of these test points is required. Their enumerations can be exponential. No claim about unrestricted separator price or independent review follows.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected
python3 -B "$D/thin.py"
python3 -B "$D/thin.py" --full
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Thin.lean")
```

I compared [the earlier attribution and index snapshots](edge.md#common-controls-and-checks), integer cone supports and the DOI above. The offline citation index gave 63 citing records and no reference list for the DOI. I found no separate preprint identifier in the records checked. The additional use here is to preserve the law on average while making each exposed input rigid in one common enlarged instance. Priority remains open.
