# From physical erasures to old labels at the same order

This is the receiving test for [the supervisor's replicated placement (2)](https://github.com/amcnamara/research-complexity/blob/bfcfe2e10563864c362e346dc29c8dd9fb3f4f52/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-225218-hour-09.md#why-many-possible-slots-lower-the-required-rate) on the assigned **simultaneous misses**. The old population is [the one in this ticket](mark.md#orders-and-populations), with $`a=\lfloor r/2\rfloor`$, $`V=v^{512}`$ and groups of size $`2d`$, $`d=\Theta(V/(v^2\log v))`$. Here $\beta$ denotes a physical erasure probability. Keep all layout coordinates and group labels fixed.

**Direct test.** Draw $x$ uniformly from $U$. Lift each group by choosing $`d+x_i`$ uniform highs independently. Use the first $`r-a`$ dummies high, other dummies and reserve low, giving total weight $w$. Erase the negative of each physical **data** bit independently at rate $\beta$. Every positive and all other signs remain genuine. Before sampling choose a polynomial entry positive on both rails with input negations charged. Require rejection of every genuine false graph on this layout at $`w+G`$. Ask for inverse-polynomial mean after erasures. There is no guess menu in this experiment.

## Two conversions with the same old law

Compare the [empty-challenge copy (13)](copies.md), whose erasures are on old labels. Set
```math
 \alpha=1-(1-\beta)^d,\qquad H=a(d-1),\qquad H_*=r(d-1).
 \qquad (49)
```
For a source of size $S$ including input signs, both conversions use a single fixed source copy. The gate cost is at most
```math
 S+O(N+r(2d)^2+r^2+1)
 \qquad (50)
```
gates. The direct test has no menu. The conversion to the old-label test uses only $r$ high guesses. A polynomial description bound follows by including wire indices and that menu, changing the fixed exponent. All choices are fixed before evaluation.

On the outer input use $`H_i`$ for at least $`d+1`$ positives, $`Z_i`$ for at least $d$ negatives in group $i$. Require at least $d$ positives in **each** group and at least $`r-a`$ positive dummies. On any genuine false input of weight $`w+G`$ on the layout the signs are complementary. If $y$ is the high-group word, it is false. When the two floors pass,
```math
 w+G\ge (w-rd-r)+rd+|y|+r-a,\qquad |y|\le a+G .
 \qquad (51)
```
The floors and counts are binary positive thresholds paid in (50).

**From old labels to physical erasures.** Feed $`H_i,Z_i`$ to a draw of the guarded old copy, including its frozen guess and live positions, with no additional erasures. It rejects a genuine false $y$ through $`a+G`$ by [the marked high group](mark.md#the-common-population-and-the-paid-circuit). On the direct true lift both floors pass. At a high bit $`(H_i,Z_i)=(1,0)`$ always. At a low bit $`H_i=0`$ and $`Z_i`$ vanishes exactly when at least one of its $d$ zeros is hit. These losses are independent across the lows, with rate (49). Hence the averaged success is exactly the old mean. Fix one draw with at least that mean.

**From physical erasures to old labels.** Suppose the direct entry has mean $\rho$. In the outer TABLE copy take all $r$ high guesses with empty zero sets. With probability $`a/r`$ the high guess is compatible. Then both floors pass and the signs $`H_i,Z_i`$ give $x$ with low negatives lost independently at rate $\alpha$. Even the outer $G$ marks cannot disturb a high. In the entry require $`\sum_i H_i\ge a`$.

Construct a new input to the direct entry. Independently in each group choose a uniform order of the $`2d`$ positions. Use $d$ fixed highs, next a live position with rails $`H_i,Z_i`$, then $`d-1`$ zeros. Keep the prescribed outside, dummies and reserve. Choose $G$ distinct **cell names** uniformly among the $`H_*`$ group and index pairs for the last $`d-1`$ zeros. Blank their negatives and require $`H_i=1`$ for every named group. Several names may refer to the same group.

For a genuine upper false input passing these guards, the new lift of $y$ has weight $`w+|y|-a`$. Raise $`a+G-|y|`$ marked positions to reach $`w+G`$. All their groups already read high. Genuine rails dominate, proving the required rejection. This is valid for **every** fixed choice.

At a true word the cell guard passes with probability
```math
 \pi_a=\binom H G\big/\binom{H_*}G\ge 3^{-G},
 \qquad
 P_T\ \ge\ \frac ar\pi_a\big(\rho-\exp(G-\beta H/2)\big)
 \qquad (52)
```
for some fixed choice. For the first assertion $`3H\ge H_*+2G`$ eventually, so each successive conditional probability is at least one third. The probability is constant on the old weight. To prove the second, condition on the old word and cell guard, then on the new positive lift. The latter has the unmodified lift law.

* In each low group the live position is a uniform zero independent of the outer erasure event. Order the zeros uniformly and put that position first. Take an independent binomial count of parameters $`d,\beta`$ and use the prefix for product hits. Couple the outer erasure indicator to a nonempty prefix. Its conditional marginal is exactly (49) and it is independent of the order.
* Across the high groups the marked zeros are a uniform $G$-subset of their $H$ zeros. This holds even conditional on each live high since the eligible names cover all these zeros bijectively. Use the first $G$ in a uniform order and an independent binomial prefix of parameters $`H,\beta`$ for product hits. The chance of fewer than $G$ hits is at most $`\exp(G-\beta H/2)`$ by the exponential moment at minus one. Draw hits on positives independently, where they have no effect.

This preserves the product comparison conditional on the new lift and the copy marginal conditional on its guards. Except on the stated failure, the new input blanks a subset of the comparison blanks. Average before fixing the choices. No proof is specified in advance. Since $`3^G=v^{o(1)}`$, the transfer retains inverse-polynomial mean whenever
```math
 \beta H\ge2(G+\ln(2/\rho)).
 \qquad (53)
```
This replaces a demand for $G$ hits in one particular high group by a count across **all** highs. It is a redesign of the signed entry. No implication for the unchanged circuit is asserted.

## Consequences on the designated panel

Write $`s=\Theta(v^{1/4})`$ as in the tested population. This yields a distinction at exponent $`7/4`$ in the old order.

1. **Ordinary size suffices at lower rates.** If $`\beta V=O(v^{7/4}(\log v)^4)`$, then $`\alpha s\le\beta d s=O((\log v)^3)`$. [Pruning (27)–(31)](prune.md) gives inverse-polynomial mean on all these $U$ from eventual ordinary HC size alone. Its very same **exact** circuit works directly. Its data signs see exactly (49), no outer high guess is needed, and its outside check receives genuine signs. The residual evidence and the fallback are unchanged.
2. **Additional means suffice for bands at higher rates.** Fix any $`\epsilon\gt0`$ for which $`\beta V\ge v^{7/4+\epsilon}`$ is feasible eventually. Condition (53) holds for every fixed inverse-polynomial floor since $`H=\Theta(V/\log v)`$. Also $`\alpha\ge 1-e^{-\beta d}\ge\min(1/2,\beta d/2)`$. Thus (12) holds with $`\lambda=1/4-\min(\epsilon/2,1/8)`$. By (52) and [the replication proof](copies.md#consequence-at-all-starts) the direct supply on **just** the invariant misses suffices for all native starts. Conversely use the physical positive band.
3. **Exact redesign fails at those higher rates.** The following proof excludes it even with the direct masks and no initial challenge. The displacements used here are physical. They can be larger than those in (21).

### Counting array positions and refilling high groups directly

For clarity we derive the count in the direct experiment as well. In the [embedding (14)–(17)](copies.md#a-small-variable-graph-and-many-copies-per-flag) take any hidden true weight $h$. There are $`a-h`$ old constant ones, independent of the variable flags. Take one random old slot per flag and, within its data group, a uniform set of $d$ highs and then one uniform live position. Give it the flag on its positive rail and zero on its negative. Lift all other groups normally. In the constant high groups mark $G$ distinct zeros uniformly across their
```math
 H_0=(a-h)(d-1)
```
zeros and blank their negatives. Guard on flag weight at least $h$. On each low flag the live site is uniform among **all** $`d L_0`$ zeros in its array conditional on the lift. Each old slot would have the same positive group law, and each zero in that slot is equally likely. On a high flag the live high is already visible. Use independent binomial prefixes on the low arrays and the constant-high zeros as in [the supervisor's coupling](https://github.com/amcnamara/research-complexity/blob/bfcfe2e10563864c362e346dc29c8dd9fb3f4f52/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-225218-hour-09.md#why-many-possible-slots-lower-the-required-rate). The loss before freezing is at most
```math
 m(1-\beta)^{dL_0}+\exp(G-\beta H_0/2).
 \qquad (54)
```
The first term equals $`m(1-\alpha)^{L_0}`$ exactly. The second term covers all high marks even if the expected number in one group is tiny. With the powers in part 2, both terms are negligible for the choice of $\theta$ in (14). Use (17) and the greedy repetition (19), now paying $`S+O(m^2+1)`$ per fixed copy. On a false flag setting $z$ through $`h+G`$ passing the guard, the lift has weight $`w+|z|-h`$. Raise $`G+h-|z|`$ of the marks. Only rejection at $`w+G`$ is used. This gives part 2 directly.

For part 3 use instead the single minimum-clique bin from [(20)](copies.md#a-single-later-false-layer-rules-out-the-mean), so $`m-h=\Theta((\log v)^8)`$. Suppose the direct entry rejects on the fixed layout at any one extra weight $`w+\Delta`$ with
```math
 m-h\le\Delta\le\lfloor\beta H_0/4\rfloor .
 \qquad (55)
```
For the comparison alone mark $\Delta$ zeros in place of $G$. The second term in (54) becomes at most $`\exp(-\beta H_0/4)`$. Now every false $z$ passing the guard has $`0\le\Delta+h-|z|\le\Delta`$. Raise exactly that many marks and reach the asserted false layer without changing any threshold bit. The frozen positive circuit rejects the whole false flag cube. By (20) it has negligible acceptance on the minimum true law. Since $`L_0=\Theta(s/(\log v)^{18})`$, (54) with this replacement gives negligible direct mean on $U$ as soon as
```math
 \frac{\beta V}{v^{7/4}(\log v)^{20}}\longrightarrow\infty .
 \qquad (56)
```
This includes part 2. The same bin works against every polynomial price and every such displacement.

With the **separate** [degree-three matching input (24)–(26)](copies.md#narrower-range-using-the-separate-sparse-lower-input) one can replace the logarithmic power $20$ in (56) by $5$ for a different qualifying family. Indeed set $`R=\beta d s/(\log v)^4\to\infty`$ and choose $`u=\lfloor(\log v)\min(R^{1/4},\log v)\rfloor`$ or any smaller order with $`(\log v)/u\to0`$ in that construction. Now $`m\le3u`$, $h=u$ and $`\beta d L_0=\Omega(\sqrt R)`$. To make the positive comparison, order the $`dL_0`$ zeros of a low array uniformly, use the first position for the live site and use the binomial prefix for the comparison hits. In the fixed copy keep the live negative precisely when the count is zero. The count can be drawn independently even on a high array, since there the negative is already zero. Equations (25)–(26) bound the expansion at the same exponential comparison cost, while (55) handles all false inputs before expansion. One may choose $u$ growing only just faster than $`\log v`$. This leaves a logarithmic interval between the proved ordinary redesign and the obstruction to **exact** redesign under the separate premise.

## Scope and verification

The supervisor's two-part construction uses a family of lifts with more space for the arrays. It gives its own sufficient rate there. Here one must keep $`14s q_0`$ edits within the probability-bin budget. The power comparison concerns this population and the retention of extra rejection. It does not locate a threshold for arbitrary one-gap redesigns.

[Direct.lean](Direct.lean) checks (51), loss of a low sign, the sequential mark fraction and the high-group weight calculation, with only `propext`, `Classical.choice` and `Quot.sound` in the reported axioms under [the pinned setup](mark.md#verification). Run `python3 -B direct.py` for [16,716 floors, 46,232 low ranks, 304,204 mark cases including 15,670 compatible repeats, and 5,050 array masks](direct.py). The transfers and probabilistic arguments remain hand proofs.
