# Forcing a first column with a logarithmic strip

Fix the [named laws and conditional integer counts](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md#exact-hypotheses) at $`n=2cs^2`$ for the one-isolate compiler. Use only the [local counting, walk and transport steps](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) of the previous argument. These steps require a constant number of names for the basic facts and charge the actual lengths of the paths for larger comparisons. In particular they apply **before** the linear-in-side budget used there.

There are $`m=s^2`$ root hubs in conditional expectation. There is one corner in the same sense and two different observed names cannot both be corners. Each observed root has directed moves $h,v$ with inverses, the commuting identity and all the [local letter checks](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used). Names of neighbours and letters are recovered by reading the induced ball. An elementary comparison uses additional first-tail queries if necessary. None of these assertions supplies a global grid.

For a rooted observable $F$ let $`[F]`$ denote the sum over names of the expected value on the event that the name is a root, under any retained positive transcript. We have $`[1]=m`$ and $`[F\circ h]=[F\circ v]=[F]`$ by double counting the move and its inverse. These identities still apply after further conditioning when the combined requests fit. Adaptive paths are sampled by the chain rule. A fixed positive branch is just a tuple on the set of names it asked for. For each comparison use the joint law on the union, never demanding a sample for all names. In particular a **single** positive observation of a root with a property makes the mass of that property at least one after retaining the observation.

## A horizontal propagation rule

Let $`L=2\lceil\log_2(6m+1)\rceil`$. Suppose an event $E$ readable from a root by at most $b$ requests satisfies the following on supported comparisons, conditional on a fixed positive transcript of size $a$.

* $E$ is impossible at any first column $X$.
* If $`E(hx)`$ holds then $`E(x)`$ holds.

Then $E$ is impossible everywhere. In particular any observable unchanged on uncut horizontal steps takes only values also occurring at $X$. For the latter statement apply the rule to a missing value. A sufficient budget is
```math
 k\ge a+100(b+L+1)
```
for these comparisons and their local walk certificates, assuming the two premises on that support. Extra proof costs to establish the premises themselves must be counted separately. The reflected implication holds for propagation from the last column.

**Invariance and vertical room.** By equality of the two masses, the one-way implication implies $`E(hx)=E(x)`$ almost surely on roots. Hence both directions hold on every positive comparison and remain true upon conditioning. For any vertical offset of absolute value at most $L$, transport $E$ to that height by the corresponding inverse vertical path. This translated event is horizontal-invariant by the commuting diamonds. It also avoids $X$ by vertical constancy of $X$. With $Z$ the indicator of sign zero, the sign rule says
```math
 {\bf1}_{+}(hx)-{\bf1}_{+}(x)=Z(x)-X(hx).
```
Summing on each translated event shows that there is no zero at any of these heights of an $E$ root. Two successive $Y$ marks in this vertical interval would force a zero on the cut segment starting at the earlier one and ending just before the later one, including for adjacent marks. Thus at least one of the two length-$`L`$ paths forward or backward has **no cut on its edges**. These paths have disjoint sets of target offsets and cuts are tested at the target.

Freeze such a direction, using the same test at all roots under consideration. List heights in increasing vertical order, from $0$ to $L$ in strip notation, regardless of which end is the original root. Freeze the word of the $L$ multiplier pairs $`(p_i,q_i)`$ at the sources. This defines a subevent $U$ of $E$ that is horizontal-invariant, since $Y$ is preserved by $h$, $X$ is absent vertically and the pairs pass across uncut horizontal edges. At least one such $U$ has positive mass if $E$ does.

## The phase of a strip

For this word set
```math
 P=\prod_{i=0}^{L-1}p_i,\qquad Q=\prod_{i=0}^{L-1}q_i,\qquad
 w_i=\prod_{a\lt i}q_a\prod_{a\gt i}p_a,\qquad
 H(x)=\sum_{i=0}^{L-1}w_i A_i(x).
```
Products use the word indices only. Here $`A_i`$ denotes the left carry in strip row $i$. The [digit rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit), with $`B_i(x)=A_i(hx)`$, gives after multiplication and cancellation
```math
 H(hx)-H(x)=P D_0(x)-Q D_L(x).
```
Every factor pair is $`(2,1)`$ or $`(1,3)`$. Thus $P$ and $Q$ are coprime, and $`M=\max(P,Q)\ge2^{L/2}\gt6m`$. This works even on an exceptionally unbalanced word. If $`M=Q`$ take phase $`\phi=P^{-1}H\bmod Q`$ and digit $`D=D_0`$. If $`M=P`$ use $`\phi=-Q^{-1}H\bmod P`$ and $`D=D_L`$. In both cases
```math
 \phi(hx)=\phi(x)+D(x)\pmod M,\qquad 1\le D(x)\le6 .
```
No rational approximation, constraint on row averages or choice of canonical carries is needed.

## Flux after conditioning

For a residue $r$, let $`F_r(x)`$ indicate $U$ and membership of $r$ in the cyclic interval
```math
 \phi(x),\ \phi(x)+1,\ \ldots,\ \phi(x)+D(x)-1 .
```
The interval contains no repeats. On the conditional laws we have
```math
 [F_r]-[F_{r-1}]
 = [{\bf1}_U{\bf1}_{\phi=r}]
   -[({\bf1}_U{\bf1}_{\phi=r})\circ h]=0 .
```
Thus every $`[F_r]`$ is the same, with sum at most $`6m`$. If $U$ occurs, retain one positive observation of its event and strip at a specific name, **then** use this argument under that conditioning. For its start residue we have $`[F_r]\ge1`$, contradicting $`M\gt6m`$. An unconditional stationary distribution by itself would have no such lower bound. This proves the propagation rule. In the reflected case invariance first excludes both endpoints of the cut, and the same forward phase calculation applies.

## Applications and budget

For a fixed vertical segment of at most $b$ cells, record all row tags, multipliers and $Y$ flags. These are constant along the corresponding uncut horizontal comparisons, since $X$ is constant in the vertical direction. Any positive such observation has a witness at $X$, even while retaining another fixed short transcript. In particular on a **marked** row $Y$, every such record agrees with the one at the unique corner whenever that record is retained. To prove this, exclude a given different word at $X$ by comparing to the corner, then propagate its exclusion. This yields consistency arbitrarily far across the row for these fields, without making a long walk. It does not include head marks or tape symbols.

There cannot even be positive mass on a locally detectable class of roots invariant under both moves and avoiding corners. Indeed restrict to this class. Its intersection with $Y$ satisfies the horizontal rule, so is empty. Summing the vertical sign difference $`{\bf1}_{-}(vx)-{\bf1}_{-}(x)=Z(x)-Y(vx)`$ on the class excludes zeros. Then the horizontal identity excludes $X$, and the horizontal rule eliminates the class. The hypothesis of local detectability matters here.

For the cost, a vertical segment asks for one named root at each height. Translating it by one column uses a second such segment. To compare diamonds one may test one alleged discrepancy at a time by adding a constant number of neighbouring root and tail answers, then restrict back. The invariance and zero tests need two $E$ readings, two vertical paths of length at most $L$, and these local witnesses. In the final conditioning keep one further $E$ reading and strip. Even allowing six event readings, ten paths of length $`L+1`$ and twenty additional names suffices within the displayed budget. Every step uses finite laws at bounded sets of actual names. No mass estimate requires storing all the targets. At the scheduled sides, $`L=O_d(\log(j+2))`$.

The multiplier is the one in the [Kari construction, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4). Compare [Siefken, Proposition 3](https://arxiv.org/pdf/1410.1572#page=5) for row averages and [the inverse-limit phase and Proposition 12](https://arxiv.org/pdf/1410.1572#page=14) for the parametrization of a subsystem. The finite congruence above uses arbitrary legal carries in a short strip. The additional contradiction uses the conditional finite mass of the named observations.
