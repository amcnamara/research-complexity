# A selected law with unrestricted direct inequalities and overlapping private lifts

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate on [the exact signed promise](../../../../MODEL.md). The private model here includes **every direct affine reading of all bits and all shared statistics**. Compare [the all-laws theorem](../cc-marginal-coupling/coupling.md) at `40d790857fd93590e367000b2fee15cab73212bc`. Here completeness may select **one** law separately at each required encoding.

## Result

At a binary input, use one vector $w$ with arbitrary real entries. Accept if all direct rows and private blocks pass at that same vector.

* Direct equations and $`s_0`$ inequalities may jointly read all signed bits and $w$.
* Private block $j$ observes both raw fields on an arbitrary fixed graph of at most $`r^{2-\delta}`$ edges, for fixed $`0\lt\delta\le1`$. At each pattern it can impose any polyhedron on the entire decoded array $Y$ and $w$, with a private real lift of $`s_j`$ inequalities, arbitrary equations and potentially unbounded fibers. The blocks may overlap.
* At each required input some nonnegative measure $q$ giving those pairs must have $`w=w_*+\sum_A q_A u_A`$ feasible, for prescribed vectors on **unordered** masks. These can include every inclusion mass. It suffices to prescribe them at the one mass in the proof. Private variables are unrestricted. No condition on other feasible vectors is imposed. At forbidden inputs every vector must fail.

For sufficiently large $r$ put $`l=\lfloor r^{\delta/27}\rfloor`$. Then

```math
              s=s_0+\sum_j(s_j+1)\ \ge\ \exp(\Omega(l)).           \qquad (1)
```

This excludes polynomial and quasipolynomial cost in this model. In an ordinary affine system eliminate the private variables of equation-only blocks to direct equations, then $s$ is at most twice the inequality count. With only direct rows take $`l=\lfloor r^{1/14}\rfloor`$. The same larger choice works if each block reads edges incident with at most $`\lfloor l/32\rfloor`$ labels. All lower bounds require completeness only on rigid arrays at one integer mass, with support at most $`O(l^{24})`$. There is no restriction on the coefficient precision or how the lift is generated.

## Test points, locations and scale

Use the [old columns, signed rows and repairs](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at size $l$ with $`m=\lfloor l/4\rfloor`$ disjoint five-label groups and now $`B=2^{l^4}`$. This larger choice only strengthens the reserve estimates. Write $`M\le2^{3l}B^{14}`$ for the old mass. Use the [common integer scale](thin.md#a-common-integer-scale) $`K=D B^6`$ with $`\log_2 D=O(l^3\log l)`$. Use [the rigid extension](states.md) at `acc8a7206985142a717e0422131c32a2cd63c221`, including its $b$ possible change sets $`F_c`$, side size $L$ and linear map $E$. Put

```math
 \widehat q=E(Kq),\qquad S=KL^2,\qquad
 W=32l^4,\qquad \mathcal F=\bigcup_c F_c .
```

All the measures after scaling have integer weights. The new mass is $`SM\lt 2^{W-1}`$, since $`\log_2 S=6l^4+o(l^4)`$. We use only $W$ low bits of each much wider field. Label memberships fixed by the extension need no extra precision. Each disjoint pair of subsets $x,y$ of $[m]$ gives one signed measure

```math
               Q=V_x-M_{D_y},\qquad
               Y(Q)=H+B^{11}\sum_i E_{i,1-x_i}-\Delta .           \qquad (2)
```

Its old pairs depend only on $x$, with the same mass and singletons for all $x,y$. Its extension has loss $-S$ on the old cut $`S_x`$ since the negative unit on the old cut scales by $S$. Even the extended pairs are nonnegative. Any individual pair depends on at most two old labels. The genuine old column comparison leaving the groups of these labels fixed agrees on this pair after extension. The proposed common vector is always $`w(\widehat Q)`$, with affine evaluation on the signed measure. This choice is the same for all blocks.

Assume $`s\lt 2^l`$, since larger cost suffices. Place the $`O(l^{13})`$ variable physical labels by a uniform injection into the $3r$ positions. For each observed graph, restrict to edges between these variable labels. With positive probability all restricted graphs have a vertex cover of size at most $`l/32`$. Indeed put $`k=\lfloor l/64\rfloor`$. A matching of size $k$ in such a graph would be the image of one of at most $`(C l^{26})^k`$ ordered choices of disjoint pairs. For each, revealing one pair after another, the probability of hitting only observed edges is at most $`(C' r^{-\delta})^k`$, since $`k=o(r)`$. The product is at most $`(C''/l)^k`$. Sum over fewer than $2^l$ blocks. Outside this event the endpoints of a maximal matching give the cover. Fix one such placement. For the smaller star budget in the statement the supplied anchors already suffice without random placement.

## Private blocks

Choose a cover as above. Each of its labels uses at most one old label, so remove the old groups it touches, leaving $`h\ge m-l/32`$ groups. Freeze $x,y$ outside these groups separately for this block. The observed bits of (2) after extension will be fixed in this comparison. In detail, all pair readings incident with constant labels depend only on fixed singletons and mass. A variable edge meeting the cover reads at most one old pair with at least one endpoint fixed outside the remaining groups, or reads no old pair. No hidden trade in [the common columns](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift) or [the two repairs](../cc-marginal-coupling/coupling.md#the-two-integral-repairs) changes such an old pair. The fixed trade $`-\Delta`$ is already included in all of these comparisons.

Use one extension choice $c$ missing all the cover labels. There are at most three unavailable choices per label and $`b\ge l^6`$. For **each** comparison $`P_z,R_0,R_1`$ use the rigid arrays for this choice. They have the very same observed readings. Copy the actual bits there, including cancellations. The required input has a unique law at each such array, so averaging at the fixed pattern forces the block to pass at the desired extended vector. This works even when the law chosen at the reference comparison itself was different.

Fix a private lift of each $`\widehat P_z`$ at its vector before varying the remaining row. By the [old slack and order proof](../cc-marginal-coupling/coupling.md#from-private-choices-to-physical-inequalities), the fraction of all disjoint pairs rejected by this block at the proposed vector is at most

```math
                   3(s_j+1)\rho^{-h},\qquad \rho=3/2^{3/2}\gt1 .
```

Indeed the repair identity is affine and the extension is linear, so for a separating reading the slack of column $y$ still exceeds $B^3$ times each one-hit competitor's slack. Farkas' lemma represents the slacks by the same $`s_j+1`$ nonnegative physical scores on all the fixed columns. One score must give that strict order, as $`s_j+1\lt B^3`$. The prefix bound then applies. The encodings specified below are fixed functions of the relevant readings and locations on the signed rows, so freezing leaves the promised observed patterns unchanged.

## The cost of varying only the correlation edges

It remains to handle direct rows. On $`\mathcal F`$ choose one reference encoding simultaneously for **every** signed row. The values on these edges depend only on the common singletons and mass. The same will hold for every direct repair we use. Here is the needed property of the chosen encoding.

> Given a genuine repair $q$ with $Kq$ integral and these same singletons and mass, take **any** encoding of $`Y(\widehat q)`$ outside $`\mathcal F`$. Each direct row holds there with the reference encoding on $`\mathcal F`$ and $`w(\widehat q)`$.

The rigid calibrations proving this may differ between direct rows. A dense inequality can charge for every bit that changes, so copying only the unaffected bits does not prove the assertion.

**Affine mean of bits.** Put $`T=2^{W-1}`$. For an integer reading $`0\le n\lt T`$, encode by the positive and negative fields $`(v+n,v)`$ with $v$ uniform from zero to $T-1$. Every bit below the top of these $W$ bits has mean $1/2$ in each field. At the top the means are $n/T$ and zero. Hence the mean bit vector is affine in $n$. By convex combination in $`\mathbb R^{2W}`$ it can be retained on at most $2W+1$ encodings by dropping affine dependencies.

**Simultaneous choice.** Independently for each edge $`e\in\mathcal F`$ sample **uniformly on that reduced support**, ignoring the convex weights. Fix an inequality written as nonnegative slack. Let $`m_e`$ be the minimum of its bit contribution on the reference value over the allowed $W$-bit encodings. Let $`d_e\ge0`$ be the contribution at the affine mean minus $`m_e`$. Write $`D_c=\sum_{e\in F_c}d_e`$. The chosen encoding should cost at least

```math
                       \sum_{e\in\mathcal F}m_e+\min_c D_c .        \qquad (3)
```

If any $`D_c`$ is zero this is automatic. Otherwise put $`a_e=\sum_{c:e\in F_c}d_e/D_c`$. Then $`\sum_e a_e=b`$, $`0\le a_e\le3`$ and $`a_e\min_c D_c\le3d_e`$. Let $`I_e`$ indicate cost at least $`m_e+d_e`$. At least one encoding in the support reaches the convex mean, so these indicators are independent with probability at least $`1/(2W+1)`$. Whenever $`\sum_e a_e I_e\ge3`$, (3) follows. Using the exponential moment of minus one third of this sum, the probability of failure is at most

```math
           \exp\left(1-\frac{(1-\exp(-1))b}{3(2W+1)}\right).
```

Indeed $`1-\exp(-a/3)\ge a(1-\exp(-1))/3`$ on $`[0,3]`$. Since $`b\ge l^6`$ this bound sums to less than one over the direct inequalities.

**Paying the minimum.** For the given inequality use the rigid mixture of $`\widehat q`$ with a minimizing choice $c$. Keep the specified bits outside $`\mathcal F`$. On $`\mathcal F\setminus F_c`$ take minimizing encodings. On $`F_c`$ take the affine-mean distribution at each actual value in the rigid mixture. Their combined mean price is exactly the right side of (3), by affinity. Their combined statistic vector is the prescribed one by rigidity and the full barycenter identity. The averaged slack is nonnegative. The price on the reference encoding is at least as high, proving the claim.

**Equations.** For each single edge in $`\mathcal F`$ there is a choice missing it. A rigid component then has its reference value. Varying just its encoding forces the bit contribution to each direct equation to be constant over all encodings of that value. Thus it already equals its affine-mean price. Averaging as above gives equality at the reference with no union bound on equations.

## The direct repairs and the common order

Use a fixed filler $f$ present in every $`D_z`$ and marker $a$ in every cut, absent from all these masks. Write

```math
    D'_z=(D_z\setminus\{f\})\cup\{a\},\qquad
    C_z=\delta_{D_z}-\delta_{D'_z}.
```

These columns have zero mass and **identical singleton changes**. For $`|x\cap z|=1`$ and $`x\cap y=\varnothing`$ take the repair

```math
                   q=Q+\frac{2^i}{S}(C_y-C_z).                    \qquad (4)
```

It preserves all singleton prices. The negative atom $`D_y`$ is repaired, and the two subtractions at $`D'_y,D_z`$ are on tight masks. Their reserves exceed $`B^{10}-2`$. Use the $l+2$ consecutive levels starting at $`\lceil\log_2 S\rceil+4`$. The coefficient lies between $16$ and $`2^{l+7}`$. The same checks work for two distinct levels added together. Also $Kq$ has integral weights because $`2^i/L^2`$ is integral. Thus the previous section applies to these repairs on the grid.

Let $G$ consist of physical pairs whose reference reading has a nonzero old pair coefficient. This is disjoint from $`\mathcal F`$. For $`e\in G`$ write the coefficient in the scaled reading as $`S\sigma_e 2^{-j_e}`$ for $`\sigma_e=\pm1`$ and $`j_e\in\{0,1,2\}`$. Write $`t_e(z)`$ for the old pair reading of $`C_z`$ at that old pair, multiplied by $`\sigma_e`$. On each old pair the single swap either does nothing, adds one fixed sign when a certain third label belongs, or subtracts that indicator. Hence $`t_e(y)-t_e(z)\in\{-1,0,1\}`$. The change in the physical reading in (4) is exactly

```math
                         2^{i-j_e}(t_e(y)-t_e(z)).
```

No pair outside $G$ changes at the reference.

On $G$ encode the scaled center positively and its signed correction from $`-\Delta`$ on the appropriate low field. The center terms are divisible by $`B^{11}/4`$ by the parity averages and the base weights, and the correction has magnitude at most $S$. Thus every position $`i-j_e`$ in the chosen band is clear on both fields. Use the same cancellation bit $`(1-\tau_i)/2`$ on both fields there across the edges, with $`\tau_i=\pm1`$. Elsewhere outside $`\mathcal F\cup G`$ use ordinary positive encodings. All choices on each edge of a signed row are fixed by its location and reading, since the correction is independent of the row.

Fix a direct inequality. At level $i$ let $`p_{ie},q_{ie}`$ be its two bit coefficients at the shifted position on $e$. Choose a minimizing $i$ for $`d_i=\sum_{e\in G}|p_{ie}+q_{ie}|`$. As in [the original discount proof](../cc-marginal-coupling/order.md#how-a-failed-inequality-induces-a-fixed-order) one can fix the signs for all inequalities so each has a **different** level from its minimizing level at which toggling a subset of the cancellations reduces its slack by at least $d_i/2$. The two sign options at each such level offer discounts summing to at least $d_i$. Independent signs fail for one row with probability at most $`2^{-l-1}`$, sufficient for the simultaneous choice.

Write $H$ for the linear part of this inequality on the shared coordinates and $U(q)$ for the linear part of $`w(\widehat q)`$ in the old measure. Give the columns the single score

```math
            A(z)=\frac{2^i}{S} H(U(C_z))
                         +\frac12\sum_{e\in G}(p_{ie}-q_{ie})t_e(z).
```

If this inequality fails at the signed point, change to (4) by flipping one bit per changed edge at its shifted level. For difference $`v=\pm1`$ the two bit increments are $`(\tau_i+v)/2,(\tau_i-v)/2`$. The slack change on these bits and the vector is $`A(y)-A(z)`$ plus error of magnitude at most $d_i/2$. Take the other level's discount as well. By (3) and (4) the resulting slack must be nonnegative, so $`A(y)\gt A(z)`$ for every one-hit competitor. This is one order per physical inequality. For an equation use two levels separately and together, without a discount. The changes add in both the bits and vector. Equality on those three repairs implies equality at the signed point whenever there is a competitor.

## Conclusion and checks

Retain only $`|x|\gt l/32`$, a fraction $`1-o(1)`$ of disjoint pairs by the binomial row count. Each block has a free selected index, hence a competitor even after freezing. A direct inequality accounts for at most a fraction $`3\rho^{-m}`$ by the [prefix count](../cc-marginal-coupling/order.md#an-order-count). Together with the private estimate this gives

```math
                   3s\ge (1-o(1))\rho^{m-l/32}.
```

Otherwise one forbidden encoding passes all direct rows and has simultaneous private lifts at the **same** signed vector. This proves (1). The reference has no correctness obligation at fractional bits or in the free gap. All applications of completeness used actual rigid inputs, and the argument allows arbitrary additional feasible vectors. The estimates use all encodings of genuine inputs. Single canonical encodings alone are insufficient for the discounts used here.

[dense.py](dense.py) checks the affine means on 21,844 encoding pairs, the overlap payments on 300 price draws, 40 repaired measures using the earlier fixed-mass examples, and 4,608 signed bit changes. [Dense.lean](Dense.lean) checks the weighted payment implication, swap and price identities and strict comparison. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The simultaneous tail, matching placement, projection and complete order proof are manual. See [the extension checks and comparison](states.md#verification-and-comparison), [the controls and branch comparison](edge.md#common-controls-and-checks) and [the earlier order attribution](../cc-marginal-coupling/order.md#checks-and-attribution). The new deductions concern selected unordered statistics, correlation prices and the common singleton-preserving repair. Priority and independent verification remain open.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected
python3 -B "$D/dense.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Dense.lean")
```

The [central exact cone](edge.md#inserting-the-forced-columns) still gives exponential cost. The [ten-label simulation](../cc-marginal-coupling/choice.md) on its specific centers still works. These rigid arrays enlarge the domain on which the same lift must succeed. Neither that simulation nor (1) prices a fully unrestricted private lift with all raw bits, so the unrestricted separator question remains open.
